"""Build per-beat SRT in English from script.json + audio/durations.json.

The narration is rendered one beat at a time, so each beat's narration WAV
has a known duration. We split each beat's text into ~one-line cues, then
distribute that beat's runtime across the cues proportionally to character
length.

The video opens with a silent TITLE scene before any narration. All cues
are offset by SFN_TITLE_OFFSET seconds (default 9.0) so they line up with
the audio in the assembled video.

Output: demo/transcripts/strings_from_almost_nothing.en_US.srt
        (Facebook-format filename: <basename>.<locale>.srt)
"""

from __future__ import annotations

import json
import os
import re
from datetime import timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = json.loads((ROOT / "script.json").read_text())
DURATIONS = json.loads((ROOT / "audio" / "durations.json").read_text())
OUT_DIR = ROOT / "transcripts"
OUT_DIR.mkdir(exist_ok=True)

TITLE_OFFSET = float(os.environ.get("SFN_TITLE_OFFSET", "9.0"))


def split_sentences(text: str) -> list[str]:
    """Split text into reader-friendly cues (sentences capped at ~110 chars)."""
    raw = re.split(r"(?<=[.!?…])\s+", text.strip())
    cues: list[str] = []
    for s in raw:
        s = s.strip()
        if not s:
            continue
        if len(s) <= 110:
            cues.append(s)
            continue
        # split a long sentence on commas
        for part in re.split(r"(?<=,)\s+", s):
            part = part.strip(" ,")
            if part:
                cues.append(part)
    return cues


def fmt_ts(seconds: float) -> str:
    td = timedelta(seconds=max(0.0, seconds))
    total_ms = int(td.total_seconds() * 1000)
    h, rem = divmod(total_ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_srt(locale: str = "en_US") -> Path:
    cumulative = TITLE_OFFSET   # video starts with a silent title scene
    lines_out: list[str] = []
    idx = 1

    for beat in SCRIPT["beats"]:
        key = beat["key"]
        beat_dur = float(DURATIONS.get(key, 0.0))
        if beat_dur <= 0:
            print(f"[warn] {key} has no narration duration — skipping cues")
            continue
        text = " ".join(beat["lines"])
        cues = split_sentences(text)
        if not cues:
            cumulative += beat_dur
            continue
        char_lens = [len(c) for c in cues]
        total_chars = sum(char_lens) or 1
        local_t = 0.0
        for cue, n_chars in zip(cues, char_lens):
            share = (n_chars / total_chars) * beat_dur
            start = cumulative + local_t
            end = start + share
            lines_out.append(str(idx))
            lines_out.append(f"{fmt_ts(start)} --> {fmt_ts(end)}")
            lines_out.append(cue)
            lines_out.append("")
            idx += 1
            local_t += share
        cumulative += beat_dur

    out_path = OUT_DIR / f"strings_from_almost_nothing.{locale}.srt"
    out_path.write_text("\n".join(lines_out), encoding="utf-8")
    print(f"wrote {out_path}  ({idx - 1} cues, {cumulative:.1f}s total)")
    return out_path


if __name__ == "__main__":
    build_srt("en_US")
