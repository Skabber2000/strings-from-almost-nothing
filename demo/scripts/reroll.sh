#!/usr/bin/env bash
#
# Targeted re-renders for narration and B-roll.
#
#   demo/scripts/reroll.sh narration 01_forces 02_two_theories 03_breakdown
#   demo/scripts/reroll.sh broll br_four_forces_montage
#
# The first arg selects the leg ('narration' or 'broll').
# Remaining args are beat/clip keys to redo. Existing files for those keys
# are deleted before re-rendering, so the gen_broll/synthesize cache misses
# them and produces fresh output.
#
# Environment:
#   PYTHON   — Python interpreter with project deps installed.
#              (default: `python` from PATH)
#   F5_TTS_PYTHON  — Python interpreter with f5-tts installed.
#              (default: same as $PYTHON)
#   API key env vars (XAI_API_KEY, ANTHROPIC_API_KEY) must already be
#   exported in your shell — see README.

set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

PYTHON_BIN="${PYTHON:-python}"
F5_TTS_PYTHON_BIN="${F5_TTS_PYTHON:-$PYTHON_BIN}"

[[ $# -ge 2 ]] || { echo "usage: $0 {narration|broll} <key1> [<key2> ...]"; exit 2; }
LEG="$1"; shift

case "$LEG" in
  narration)
    for key in "$@"; do
        rm -f "demo/audio/${key}.wav" "demo/audio/${key}_48k.wav"
        echo "[rm] demo/audio/${key}*.wav"
    done
    SFN_REDO="$(IFS=,; echo "$*")" "$F5_TTS_PYTHON_BIN" demo/synthesize.py
    ;;
  broll)
    for key in "$@"; do
        rm -f "demo/assets/broll/video/${key}.mp4" "demo/assets/broll/${key}.png"
        echo "[rm] demo/assets/broll/{video/${key}.mp4,${key}.png}"
    done
    "$PYTHON_BIN" demo/gen_broll.py "$@"
    ;;
  *)
    echo "unknown leg: $LEG (use 'narration' or 'broll')"; exit 2
    ;;
esac
