"""Render per-beat narration via F5-TTS (MPS on Mac).

Adapted from einstein-stargate/demo/synthesize.py and
forest-ear-presentation/video/synth_narration.py.

USAGE:
    python demo/synthesize.py                       # all beats
    SFN_REDO=06_four_assumptions,11_quad_theoretical python demo/synthesize.py

Outputs:
    demo/audio/<key>.wav            (48 kHz, mono, F5-TTS native)
    demo/audio/<key>_48k.wav        (sox/ffmpeg-normalized)
    demo/audio/durations.json       (beat → seconds, used by assemble.sh)
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from text_normalize import normalize  # noqa: E402

ROOT = Path(__file__).resolve().parent
SCRIPT = json.loads((ROOT / "script.json").read_text())
AUDIO = ROOT / "audio"
AUDIO.mkdir(parents=True, exist_ok=True)

REDO = set(filter(None, os.environ.get("SFN_REDO", "").split(",")))


import shutil


def _find_f5tts_cli() -> list[str]:
    """Return argv prefix that invokes F5-TTS, cross-platform.

    Prefers `python -m f5_tts.infer_cli` (works inside any venv on any OS);
    falls back to the console script `f5-tts_infer-cli[.exe]`.
    """
    # Probe module first — most portable.
    probe = subprocess.run(
        [sys.executable, "-c", "import f5_tts.infer_cli"],
        capture_output=True,
    )
    if probe.returncode == 0:
        return [sys.executable, "-m", "f5_tts.infer_cli"]

    for name in ("f5-tts_infer-cli", "f5-tts_infer-cli.exe"):
        found = shutil.which(name)
        if found:
            return [found]

    # Last resort: alongside python in the venv's Scripts/ dir.
    venv_bin = Path(sys.executable).parent
    for name in ("f5-tts_infer-cli.exe", "f5-tts_infer-cli"):
        candidate = venv_bin / name
        if candidate.exists():
            return [str(candidate)]
    return []


def synthesize_f5tts(text: str, out_wav: Path) -> Path:
    """Use F5-TTS with bundled basic reference audio."""
    cli = _find_f5tts_cli()
    if not cli:
        raise SystemExit(
            "F5-TTS not available. Install with:\n"
            "    pip install f5-tts\n"
            "(Mac: install ffmpeg first via brew.)"
        )
    # Default 0.92 (≈9% slower than F5's stock pace) — F5-TTS reads at ~170 wpm
    # at speed=1.0 which is too fast for documentary narration. Override with
    # SFN_SPEED=… if you want different pacing.
    speed = os.environ.get("SFN_SPEED", "0.92")
    cmd = cli + [
        "--model", "F5TTS_v1_Base",
        "--gen_text", text,
        "--output_dir", str(out_wav.parent),
        "--output_file", out_wav.name,
        "--speed", speed,
        "--remove_silence",
    ]
    ref = os.environ.get("DEMO_REF_AUDIO")
    if ref:
        cmd += ["--ref_audio", ref]
    subprocess.run(cmd, check=True)
    return out_wav


def normalize_to_48k(in_wav: Path, out_wav: Path) -> Path:
    """Resample to 48 kHz mono and apply EBU R128 loudness normalisation."""
    cmd = [
        "ffmpeg", "-y", "-i", str(in_wav),
        "-ar", "48000", "-ac", "1",
        "-af", "loudnorm=I=-18:TP=-1.5:LRA=11",
        str(out_wav),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL,
                   stderr=subprocess.DEVNULL)
    return out_wav


def duration_seconds(wav: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(wav),
    ]).decode().strip()
    return float(out)


def main() -> int:
    durations: dict[str, float] = {}
    for beat in SCRIPT["beats"]:
        key = beat["key"]
        raw = AUDIO / f"{key}.wav"
        norm = AUDIO / f"{key}_48k.wav"

        if REDO and key not in REDO and norm.exists():
            durations[key] = duration_seconds(norm)
            continue
        if not REDO and norm.exists():
            print(f"[cache] {key}")
            durations[key] = duration_seconds(norm)
            continue

        raw_text = " ".join(beat["lines"])
        text = normalize(raw_text)
        if text != raw_text:
            print(f"[norm] {key} expanded numerics")
        print(f"[tts ] {key}  ({len(text)} chars)")
        synthesize_f5tts(text, raw)
        normalize_to_48k(raw, norm)
        durations[key] = duration_seconds(norm)
        print(f"        → {durations[key]:.2f}s")

    (AUDIO / "durations.json").write_text(json.dumps(durations, indent=2))
    print(f"wrote {AUDIO / 'durations.json'}")
    total = sum(durations.values())
    print(f"total narration: {total:.1f}s  ({total/60:.1f} min)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
