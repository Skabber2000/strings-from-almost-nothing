"""Generate cinematic B-roll via xAI Grok Imagine — video by default.

Default mode: VIDEO. Uses `grok-imagine-video` (api.x.ai/v1/videos/generations),
polls until done, downloads 720p 16:9 clip. Each shot in broll_prompts.json
becomes a real generated motion clip — Discovery-channel feel.

Fallback mode: IMAGE + Ken-Burns. Uses `grok-imagine-image-quality` for stills
and ffmpeg `zoompan` for synthetic motion. Used automatically if the video
endpoint returns 4xx/5xx, or explicitly via `BROLL_MODE=image`.

USAGE  (API keys live in env vars, never in source files or chat surfaces):

    export XAI_API_KEY=sk-…
    python demo/gen_broll.py                    # all shots, video mode
    python demo/gen_broll.py br_funnel_filters  # one shot
    BROLL_MODE=image python demo/gen_broll.py   # force still + ken-burns
    FORCE_BROLL=1 python demo/gen_broll.py …    # re-render even if cached

Outputs:
    demo/assets/broll/<key>.png              (still, only if image mode used)
    demo/assets/broll/video/<key>.mp4        (final motion clip, either path)

Reference: https://docs.x.ai/developers/model-capabilities/video/generation
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

try:
    import requests
except ModuleNotFoundError:
    raise SystemExit(
        "missing 'requests' — install project deps:\n"
        "  pip install -r requirements.txt"
    )

ROOT = Path(__file__).resolve().parent
PROMPTS = json.loads((ROOT / "broll_prompts.json").read_text())
STILLS_DIR = ROOT / "assets" / "broll"
VIDEO_DIR = STILLS_DIR / "video"
STILLS_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_HOSTS = {"api.x.ai", "x.ai", "imagedelivery.net", "grok-cdn.x.ai"}


def _assert_safe_https(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme != "https":
        raise ValueError(f"refusing non-https URL: {parsed.scheme!r}")
    if not parsed.netloc:
        raise ValueError(f"refusing URL with empty host: {url!r}")


def _api_key() -> str:
    key = os.environ.get("XAI_API_KEY")
    if not key:
        raise SystemExit(
            "XAI_API_KEY not set. Export it in your shell environment first:\n"
            "    export XAI_API_KEY=sk-…\n"
            "Never commit keys to source or paste them into chat surfaces."
        )
    return key


# ---------------------------------------------------------------- VIDEO PATH

def xai_generate_video(prompt: str, out_path: Path, duration_s: float = 8.0,
                       resolution: str = "720p") -> Path:
    """POST to /v1/videos/generations, poll until done, save MP4.

    Per docs.x.ai (Feb 2026): duration 1–15 s, resolution 720p or 480p.
    Async: returns request_id; GET /v1/videos/<id> until status == 'done'.
    """
    key = _api_key()
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}

    submit_url = "https://api.x.ai/v1/videos/generations"
    _assert_safe_https(submit_url)
    duration = max(1, min(15, int(round(duration_s))))
    body = {
        "model": "grok-imagine-video",
        "prompt": prompt,
        "duration": duration,
        "aspect_ratio": "16:9",
        "resolution": resolution,
    }
    r = requests.post(submit_url, headers=headers, json=body, timeout=60)
    r.raise_for_status()
    payload = r.json()
    req_id = payload.get("request_id") or payload.get("id")
    if not req_id:
        raise RuntimeError(f"no request_id in response: {payload}")
    print(f"  request_id={req_id}", file=sys.stderr)

    poll_url = f"https://api.x.ai/v1/videos/{req_id}"
    _assert_safe_https(poll_url)
    deadline = time.time() + 600  # 10-min budget per shot
    video_url = None
    while time.time() < deadline:
        time.sleep(6)
        pr = requests.get(poll_url, headers=headers, timeout=30)
        pr.raise_for_status()
        st = pr.json()
        status = st.get("status", "unknown")
        print(f"  [{int(time.time() - (deadline - 600))}s] status={status}", file=sys.stderr)
        if status == "done":
            data = st.get("data") or st.get("result") or st
            video_url = (
                data.get("url")
                or data.get("video_url")
                or (data.get("video") or {}).get("url")
            )
            break
        if status in ("expired", "failed"):
            raise RuntimeError(f"video job {req_id} ended status={status}: {st}")

    if not video_url:
        raise RuntimeError(f"video job {req_id} timed out without completing")
    _assert_safe_https(video_url)

    vr = requests.get(video_url, timeout=180, stream=True)
    vr.raise_for_status()
    out_path.write_bytes(vr.content)
    return out_path


# ---------------------------------------------------------------- IMAGE PATH

def xai_generate_image(prompt: str, out_path: Path) -> Path:
    key = _api_key()
    api_url = "https://api.x.ai/v1/images/generations"
    _assert_safe_https(api_url)
    resp = requests.post(
        api_url,
        json={
            "model": "grok-imagine-image-quality",
            "prompt": prompt,
            "n": 1,
            "response_format": "url",
        },
        headers={"Authorization": f"Bearer {key}"},
        timeout=120,
    )
    resp.raise_for_status()
    img_url = resp.json()["data"][0]["url"]
    _assert_safe_https(img_url)
    print(f"  url: {img_url[:80]}…", file=sys.stderr)
    img_resp = requests.get(img_url, timeout=120, stream=True)
    img_resp.raise_for_status()
    out_path.write_bytes(img_resp.content)
    return out_path


MOTIONS = {
    "pan_right_zoom_in": (1.00, 1.15, +0.10, 0.0),
    "zoom_in_slow":      (1.00, 1.18, 0.0, 0.0),
    "zoom_in_micro":     (1.00, 1.06, 0.0, 0.0),
    "pan_left":          (1.05, 1.05, -0.12, 0.0),
    "pan_right":         (1.05, 1.05, +0.12, 0.0),
    "static_subtle":     (1.00, 1.04, 0.0, 0.0),
    "rotate_slow":       (1.00, 1.10, 0.0, 0.0),
}


def ken_burns(still: Path, duration_s: float, motion: str, out_mp4: Path,
              width: int = 1920, height: int = 1080) -> Path:
    z0, z1, dx_frac, dy_frac = MOTIONS.get(motion, MOTIONS["zoom_in_slow"])
    fps = 30
    frames = int(duration_s * fps)
    z_step = (z1 - z0) / max(frames, 1)
    z_expr = f"min({z0:.3f}+{z_step:.6f}*on,{z1:.3f})"
    x_drift = f"({dx_frac:.3f})*iw*on/{frames}"
    y_drift = f"({dy_frac:.3f})*ih*on/{frames}"
    x_expr = f"iw/2-iw/zoom/2+({x_drift})"
    y_expr = f"ih/2-ih/zoom/2+({y_drift})"
    pre_w = width * 3
    vf = (
        f"scale={pre_w}:-1,"
        f"zoompan=z='{z_expr}':d={frames}"
        f":x='{x_expr}':y='{y_expr}'"
        f":s={width}x{height}:fps={fps},"
        f"format=yuv420p"
    )
    cmd = [
        "ffmpeg", "-y",
        "-framerate", "1",
        "-loop", "1",
        "-i", str(still),
        "-frames:v", str(frames),
        "-vf", vf,
        "-r", str(fps),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "18",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL,
                   stderr=subprocess.DEVNULL)
    return out_mp4


# ---------------------------------------------------------------- ORCHESTRATE

def make_one(shot: dict, mode: str) -> None:
    key = shot["key"]
    clip = VIDEO_DIR / f"{key}.mp4"
    if clip.exists() and not os.environ.get("FORCE_BROLL"):
        print(f"[skip ] {key} — {clip.name} cached")
        return

    if mode == "video":
        print(f"[video] {key}  ({shot['duration']}s, 720p)")
        try:
            xai_generate_video(shot["prompt"], clip,
                               duration_s=float(shot["duration"]))
            return
        except Exception as exc:
            print(f"  video path failed ({exc}); falling back to image+kenburns",
                  file=sys.stderr)

    # IMAGE + Ken-Burns fallback
    still = STILLS_DIR / f"{key}.png"
    if not still.exists():
        print(f"[image] {key}")
        xai_generate_image(shot["prompt"], still)
    print(f"[motion] {key}  ({shot['duration']}s, {shot['motion']})")
    ken_burns(still, float(shot["duration"]), shot["motion"], clip)


def main(only_keys: list[str] | None = None) -> int:
    mode = os.environ.get("BROLL_MODE", "video").lower()
    if mode not in {"video", "image"}:
        print(f"BROLL_MODE must be 'video' or 'image' (got {mode!r})",
              file=sys.stderr)
        return 2

    shots = PROMPTS["shots"]
    if only_keys:
        shots = [s for s in shots if s["key"] in set(only_keys)]
        if not shots:
            print("no shots matched", only_keys, file=sys.stderr)
            return 2

    print(f"mode={mode} · {len(shots)} shot(s)")
    for shot in shots:
        make_one(shot, mode)
    print("done.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or None))
