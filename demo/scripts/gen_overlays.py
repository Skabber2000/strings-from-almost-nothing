"""Render the title scene + per-beat bullet overlays as transparent PNGs.

Replaces ffmpeg drawtext (which requires freetype-enabled ffmpeg builds — the
default Homebrew 8.1.1 ships without it). assemble.sh overlays these PNGs
via the standard `overlay` filter with `enable='between(t,a,b)'`.

Output:
    demo/build/overlays/title_line1.png       (full-width centered text)
    demo/build/overlays/title_line2.png
    demo/build/overlays/title_line3.png
    demo/build/overlays/<beat_key>__b<i>.png  (one per bullet)
    demo/build/overlays/overlays.json         (timing manifest for assemble.sh)
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
DEMO = ROOT / "demo"
OUT = DEMO / "build" / "overlays"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1920, 1080

# Mac system font
FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Helvetica.ttc",
    "/System/Library/Fonts/HelveticaNeue.ttc",
    "/Library/Fonts/Arial.ttf",
]


def _font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def _hex_to_rgba(s: str, alpha: int = 255) -> tuple[int, int, int, int]:
    s = s.lstrip("#").lstrip("0x")
    if s.lower() == "white":
        return (255, 255, 255, alpha)
    if len(s) == 6:
        r, g, b = int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)
        return (r, g, b, alpha)
    return (255, 255, 255, alpha)


def render_centered(text: str, size: int, color: str, stroke: bool = True) -> Image.Image:
    """Full-frame transparent PNG with centered text."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = _font(size)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]
    x = (W - text_w) // 2 - bbox[0]
    return _draw_text_image(text, size, color, stroke, anchor_y_frac=None,
                            x_override=x)


def _draw_text_image(text: str, size: int, color: str, stroke: bool,
                     y_pos: int = None, anchor_y_frac: float = None,
                     x_override: int = None) -> Image.Image:
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = _font(size)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]
    x = x_override if x_override is not None else (W - text_w) // 2 - bbox[0]
    if y_pos is not None:
        y = y_pos
    elif anchor_y_frac is not None:
        y = int(H * anchor_y_frac) - text_h // 2 - bbox[1]
    else:
        y = (H - text_h) // 2 - bbox[1]
    fg = _hex_to_rgba(color)
    if stroke:
        draw.text((x, y), text, font=font, fill=fg,
                  stroke_width=2, stroke_fill=(0, 0, 0, 180))
    else:
        draw.text((x, y), text, font=font, fill=fg)
    return img


def render_at_y(text: str, size: int, color: str, y_pos: int) -> Image.Image:
    return _draw_text_image(text, size, color, stroke=True, y_pos=y_pos)


# ----------------------------------- TITLE SCENE PNGs ---------------------
# Override any line by setting env vars:
#   SFN_TITLE     — top headline (default "STRINGS FROM ALMOST NOTHING")
#   SFN_SUBTITLE  — second line  (default cites the source paper)
#   SFN_BYLINE    — third line   (default empty — set your own byline)

title_l1 = os.environ.get("SFN_TITLE", "STRINGS FROM ALMOST NOTHING")
title_l2 = os.environ.get(
    "SFN_SUBTITLE",
    "A look at the 2024 – 2026 result by Cheung, Hillman & Remmen",
)
title_l3 = os.environ.get("SFN_BYLINE", "")

render_at_y(title_l1, size=72, color="0xFFFFFF", y_pos=380).save(OUT / "title_line1.png")
render_at_y(title_l2, size=28, color="0xCCCCCC", y_pos=485).save(OUT / "title_line2.png")
if title_l3:
    render_at_y(title_l3, size=24, color="0x888888", y_pos=560).save(OUT / "title_line3.png")
else:
    # Write a transparent placeholder so assemble.sh's overlay layer still works.
    Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(OUT / "title_line3.png")

# ----------------------------------- BEAT BULLETS ------------------------

script = json.loads((DEMO / "script.json").read_text())
durations = json.loads((DEMO / "audio" / "durations.json").read_text())

overlays_manifest: dict[str, list[dict]] = {}
headers_manifest: dict[str, dict] = {}

# Render BIG section headers for beats that need narrative context
for beat in script["beats"]:
    key = beat["key"]
    header_text = beat.get("header")
    if not header_text:
        continue
    nar_dur = durations.get(key)
    if not nar_dur:
        continue
    png_name = f"{key}__header.png"
    render_at_y(header_text, size=64, color="0xFFFFFF", y_pos=140).save(OUT / png_name)
    headers_manifest[key] = {
        "png": str((OUT / png_name).resolve()),
        "fade_in_start": 0.8,
        "fade_in_dur": 1.0,
        "fade_out_start": round(nar_dur - 2.5, 2),
        "fade_out_dur": 1.5,
    }

for beat in script["beats"]:
    key = beat["key"]
    bullets = beat.get("bullets") or []
    if not bullets:
        continue
    nar_dur = durations.get(key)
    if not nar_dur:
        continue
    items = []
    n = len(bullets)
    for i, b in enumerate(bullets):
        text = b["text"]
        frac = float(b["t"])
        is_header = b.get("color", "white") not in ("white", "0xFFFFFF")
        color = b.get("color", "0xFFFFFF")
        size = 40 if is_header else 34
        y = 80 if is_header else (H - 180)
        png_name = f"{key}__b{i}.png"
        render_at_y(text, size=size, color=color, y_pos=y).save(OUT / png_name)
        start_t = nar_dur * frac
        if i + 1 < n:
            next_frac = float(bullets[i + 1]["t"])
            end_t = nar_dur * next_frac - 0.3
        else:
            end_t = nar_dur - 1.0
        items.append({
            "png": str((OUT / png_name).resolve()),
            "start_t": round(start_t, 2),
            "end_t": round(end_t, 2),
            "fade_in": 0.5,
            "fade_out": 0.4,
        })
    overlays_manifest[key] = items

(OUT / "overlays.json").write_text(json.dumps(overlays_manifest, indent=2))
(OUT / "headers.json").write_text(json.dumps(headers_manifest, indent=2))
print(f"wrote {len(overlays_manifest)} bullet manifests, "
      f"{len(headers_manifest)} header overlays + 3 title PNGs to {OUT}")
