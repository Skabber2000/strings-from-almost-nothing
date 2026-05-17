"""Translate the English SRT into 8 additional Facebook-format SRTs.

Uses the Anthropic Claude API directly.

Languages (locale codes are the FB-required filename suffixes):
    uk_UA  Ukrainian      — enforces "дві тисячі ..." for years ≥ 2000
    pt_PT  Portuguese     — European
    es_ES  Spanish        — Iberian
    fr_FR  French         — Metropolitan
    zh_CN  Chinese        — Simplified
    ja_JP  Japanese
    ko_KR  Korean
    he_IL  Hebrew         — RTL; FB renders correctly with UTF-8

Output naming follows the Facebook convention:
    strings_from_almost_nothing.<locale>.srt

USAGE:

    export ANTHROPIC_API_KEY=sk-…
    python demo/translate_srt.py
    python demo/translate_srt.py uk_UA he_IL   # subset
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

import anthropic

ROOT = Path(__file__).resolve().parent
TRANSCRIPTS = ROOT / "transcripts"
SOURCE = TRANSCRIPTS / "strings_from_almost_nothing.en_US.srt"

LANGS = {
    "uk_UA": {
        "name": "Ukrainian",
        "note": (
            "Use natural documentary register. For any year ≥ 2000, expand to "
            "'дві тисячі ...' (e.g. 2024 → 'дві тисячі двадцять чотири'). "
            "Do NOT use 'двадцять двадцять чотири' style."
        ),
    },
    "pt_PT": {"name": "European Portuguese", "note": "Use Portugal (pt-PT) spelling and idiom, not Brazilian."},
    "es_ES": {"name": "Iberian Spanish", "note": "Use Spain (es-ES) spelling and grammar, not Latin American."},
    "fr_FR": {"name": "French (France)", "note": "Use Metropolitan French."},
    "zh_CN": {"name": "Simplified Chinese (Mainland)", "note": "Use 简体中文 (Mainland China)."},
    "ja_JP": {"name": "Japanese", "note": "Use natural documentary register; mix kanji/kana appropriately."},
    "ko_KR": {"name": "Korean", "note": "Use 표준어 documentary register; honorifics not required."},
    "he_IL": {
        "name": "Hebrew",
        "note": (
            "Output Hebrew text. Keep RTL direction natural. Do not insert "
            "Unicode bidi marks; FB handles direction from the script."
        ),
    },
}

SYSTEM = (
    "You are an expert documentary translator and subtitle editor. "
    "You will receive a complete SRT file in English. "
    "Translate ONLY the spoken lines into the target language. "
    "Preserve cue numbers and timing exactly as given — never modify them. "
    "Keep each cue's text at a comfortable reading length (do not merge or "
    "split cues). Output ONLY the SRT — no commentary, no fences."
)

CUE_RE = re.compile(
    r"^(\d+)\s*\n([\d:,]+\s*-->\s*[\d:,]+)\s*\n(.+?)(?=\n\d+\s*\n|\Z)",
    re.MULTILINE | re.DOTALL,
)


def translate_one(client: anthropic.Anthropic, src_srt: str,
                  locale: str, lang_meta: dict) -> str:
    prompt = (
        f"Target language: {lang_meta['name']} (locale {locale}).\n"
        f"Style notes: {lang_meta['note']}\n\n"
        "Source SRT:\n"
        "----- BEGIN -----\n"
        f"{src_srt}\n"
        "----- END -----\n"
    )
    resp = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=16000,
        system=SYSTEM,
        messages=[{"role": "user", "content": prompt}],
    )
    out = "".join(b.text for b in resp.content if b.type == "text")
    # Light hygiene: drop accidental code fences
    out = re.sub(r"^```[a-z]*\n|\n```$", "", out.strip(), flags=re.MULTILINE)
    return out.strip() + "\n"


def main(only: list[str] | None = None) -> int:
    if not SOURCE.exists():
        raise SystemExit(f"missing source SRT: {SOURCE}. Run build_srt.py first.")
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit(
            "ANTHROPIC_API_KEY not set. Export it in your shell environment first.\n"
            "Never commit keys to source or paste them into chat surfaces."
        )

    targets = LANGS if not only else {k: v for k, v in LANGS.items() if k in only}
    if only and not targets:
        print("no locale matched", only, file=sys.stderr)
        return 2

    client = anthropic.Anthropic()
    src = SOURCE.read_text(encoding="utf-8")
    for locale, meta in targets.items():
        out_path = TRANSCRIPTS / f"strings_from_almost_nothing.{locale}.srt"
        if out_path.exists() and not os.environ.get("FORCE_TRANSLATE"):
            print(f"[skip ] {locale} — {out_path.name} cached "
                  "(FORCE_TRANSLATE=1 to overwrite)")
            continue
        print(f"[tr ] {locale}  ({meta['name']})")
        translated = translate_one(client, src, locale, meta)
        out_path.write_text(translated, encoding="utf-8")
        print(f"        → {out_path}")

    print("done.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or None))
