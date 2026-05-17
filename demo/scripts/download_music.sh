#!/usr/bin/env bash
#
# Download a CC-BY 3.0 cosmic-themed track from incompetech.com,
# trim/fade/loudness-normalise it into demo/audio/music/cosmic_bed.wav.
#
# Default pick: "Hidden Past" by Kevin MacLeod — slow, ambient, cinematic.
# Override with TRACK_URL=… for a different choice.
#
# Attribution requirement (CC-BY 3.0): keep CREDITS.md updated.

set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
DEMO="$ROOT/demo"
MUSIC_DIR="$DEMO/audio/music"
mkdir -p "$MUSIC_DIR"

TRACK_URL="${TRACK_URL:-https://incompetech.com/music/royalty-free/mp3-royaltyfree/Hidden%20Past.mp3}"
TRACK_FILE="$MUSIC_DIR/source.mp3"
OUT_WAV="$MUSIC_DIR/cosmic_bed.wav"

if [[ ! -f "$TRACK_FILE" ]]; then
    echo "[dl] $TRACK_URL"
    curl -fsSL "$TRACK_URL" -o "$TRACK_FILE"
fi

# 8s lead-in fade, 8s tail fade, loudness-normalised to a documentary bed level.
ffmpeg -y -hide_banner -loglevel error \
    -i "$TRACK_FILE" \
    -af "afade=t=in:st=0:d=8,afade=t=out:st=180:d=8,loudnorm=I=-22:TP=-2:LRA=8" \
    -ar 48000 -ac 2 \
    "$OUT_WAV"

echo "wrote $OUT_WAV"
echo "remember: add an attribution line in CREDITS.md if it isn't already there."
