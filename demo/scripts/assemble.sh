#!/usr/bin/env bash
#
# Final assembly with title scene, Manim math foundations, multi-variant
# B-roll concat, lower-third bullet overlays (PNG-based, no freetype),
# fade transitions and -16 LUFS mastering for Facebook.
#
# Prereqs: $PYTHON demo/scripts/gen_overlays.py  (PNGs)
#
# Environment:
#   PYTHON  — Python interpreter with Pillow installed (default: `python`).

set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

PYTHON_BIN="${PYTHON:-python}"

DEMO="$ROOT/demo"
BROLL="$DEMO/assets/broll/video"
AUDIO="$DEMO/audio"
BUILD="$DEMO/build"
OVERLAYS="$BUILD/overlays"
MANIM="$ROOT/media/videos/math_foundations/1080p30"
DURATIONS="$AUDIO/durations.json"
MUSIC="$AUDIO/music/cosmic_bed.wav"

W=1920
H=1080
FPS=30

mkdir -p "$BUILD/beats"

# Regenerate the overlay PNGs every run (cheap; keeps them in sync).
"$PYTHON_BIN" "$DEMO/scripts/gen_overlays.py" >/dev/null

get_sources() {
    local key="$1"
    case "$key" in
        06_four_assumptions) echo "$MANIM/FourAssumptions.mp4" ;;
        07_funnel)           echo "$MANIM/FunnelToVeneziano.mp4" ;;
        08_strings_emerge)   echo "$MANIM/ReggeAndStrings.mp4" ;;
        *)
            # Use ALL primary keys (from broll string OR array), then append _b
            # and _c variants of each. Each variant file is included only if
            # it exists.
            local primaries
            primaries=$(jq -r --arg k "$key" \
                '.beats[] | select(.key==$k) | (.broll | if type=="array" then .[] else . end)' \
                "$DEMO/script.json")
            local out=""
            # Order: primary_a, primary_b, primary_c (per primary key)
            while IFS= read -r prim; do
                [[ -z "$prim" ]] && continue
                for suffix in "" "_b" "_c"; do
                    [[ -f "$BROLL/${prim}${suffix}.mp4" ]] && out+="$BROLL/${prim}${suffix}.mp4|"
                done
            done <<< "$primaries"
            echo "${out%|}" | tr '|' '\n'
            ;;
    esac
}

# ---------------------------------------------------------------- TITLE ----
TITLE_DUR=9.0
TITLE_OUT="$BUILD/beats/00_title.mp4"
TITLE_BROLL="$BROLL/br_title.mp4"
[[ -f "$TITLE_BROLL" ]] || { echo "missing title b-roll: $TITLE_BROLL"; exit 1; }
TITLE_BROLL_DUR=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$TITLE_BROLL")
TITLE_PTS=$(awk -v a="$TITLE_DUR" -v b="$TITLE_BROLL_DUR" 'BEGIN { printf "%.4f", a / b }')
TITLE_FADE_OUT_START=$(awk -v d="$TITLE_DUR" 'BEGIN { printf "%.2f", d - 1.0 }')

# Three overlay PNGs, each fades in at its own time, holds till end.
ffmpeg -y -hide_banner -loglevel error \
    -i "$TITLE_BROLL" \
    -loop 1 -t "$TITLE_DUR" -i "$OVERLAYS/title_line1.png" \
    -loop 1 -t "$TITLE_DUR" -i "$OVERLAYS/title_line2.png" \
    -loop 1 -t "$TITLE_DUR" -i "$OVERLAYS/title_line3.png" \
    -filter_complex "\
        [0:v]setpts=${TITLE_PTS}*PTS,scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=${FPS},setsar=1[bg]; \
        [1:v]format=rgba,fade=t=in:st=0.5:d=0.7:alpha=1,fade=t=out:st=${TITLE_FADE_OUT_START}:d=1.0:alpha=1[t1]; \
        [2:v]format=rgba,fade=t=in:st=1.2:d=0.6:alpha=1,fade=t=out:st=${TITLE_FADE_OUT_START}:d=1.0:alpha=1[t2]; \
        [3:v]format=rgba,fade=t=in:st=1.9:d=0.6:alpha=1,fade=t=out:st=${TITLE_FADE_OUT_START}:d=1.0:alpha=1[t3]; \
        [bg][t1]overlay=0:0:format=auto[v1]; \
        [v1][t2]overlay=0:0:format=auto[v2]; \
        [v2][t3]overlay=0:0:format=auto,fade=t=in:st=0:d=1.0,fade=t=out:st=${TITLE_FADE_OUT_START}:d=1.0[v]; \
        anullsrc=channel_layout=mono:sample_rate=48000[a]" \
    -map "[v]" -map "[a]" \
    -t "$TITLE_DUR" \
    -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
    -c:a aac -b:a 192k -ar 48000 \
    "$TITLE_OUT"
echo "[title] ${TITLE_DUR}s"

# ---------------------------------------------------------------- BEATS ----
concat_list="$BUILD/beats/concat.txt"
: > "$concat_list"
echo "file '$(basename "$TITLE_OUT")'" >> "$concat_list"

for key in $(jq -r '.beats[].key' "$DEMO/script.json"); do
    nar_wav="$AUDIO/${key}_48k.wav"
    nar_dur=$(jq -r --arg k "$key" '.[$k]' "$DURATIONS")
    sources=$(get_sources "$key")
    [[ -z "$sources" ]] && { echo "no source for $key"; exit 1; }

    # Step A — concat sources into a raw beat clip (no audio)
    raw="$BUILD/beats/${key}_raw.mp4"
    n_src=$(echo "$sources" | wc -l | tr -d ' ')
    if [[ "$n_src" -gt 1 ]]; then
        filter_inputs=""
        filter_concat=""
        i=0
        ffmpeg_inputs=""
        while IFS= read -r src; do
            [[ -z "$src" ]] && continue
            ffmpeg_inputs+=" -i $src"
            filter_concat+="[${i}:v:0]scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=${FPS},setsar=1[v${i}];"
            filter_inputs+="[v${i}]"
            i=$((i+1))
        done <<< "$sources"
        ffmpeg -y -hide_banner -loglevel error $ffmpeg_inputs \
            -filter_complex "${filter_concat}${filter_inputs}concat=n=${i}:v=1:a=0[v]" \
            -map "[v]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
            -an "$raw"
    else
        src="$sources"
        ffmpeg -y -hide_banner -loglevel error -i "$src" \
            -filter_complex "[0:v]scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=${FPS},setsar=1[v]" \
            -map "[v]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
            -an "$raw"
    fi

    # Step B — NO STRETCHING. Play raw b-roll at native speed. If it is
    # shorter than narration, append a cosmic-placeholder tail from the title
    # b-roll (a slow drifting starfield) until we reach the narration length.
    # If it is longer, trim. The visible "transition" into the placeholder is
    # a quick 0.4 s crossfade.
    raw_dur=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$raw")
    fitted="$BUILD/beats/${key}_fitted.mp4"

    if awk -v n="$nar_dur" -v r="$raw_dur" 'BEGIN { exit !(r >= n) }'; then
        # b-roll is long enough — just trim
        ffmpeg -y -hide_banner -loglevel error -i "$raw" \
            -filter_complex "[0:v]trim=duration=${nar_dur},setpts=PTS-STARTPTS,fps=${FPS}[v]" \
            -map "[v]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
            -an "$fitted"
    else
        # Short — pad tail with cosmic placeholder (looped title b-roll)
        gap=$(awk -v n="$nar_dur" -v r="$raw_dur" 'BEGIN { printf "%.2f", n - r + 0.6 }')
        xfade_at=$(awk -v r="$raw_dur" 'BEGIN { printf "%.2f", r - 0.4 }')
        ffmpeg -y -hide_banner -loglevel error \
            -i "$raw" \
            -stream_loop -1 -t "$gap" -i "$TITLE_BROLL" \
            -filter_complex "\
                [0:v]fps=${FPS},setsar=1[a]; \
                [1:v]scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=${FPS},setsar=1[b]; \
                [a][b]xfade=transition=fade:duration=0.4:offset=${xfade_at}[v]" \
            -map "[v]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
            -an "$fitted"
    fi
    pts_factor=$(awk -v n="$nar_dur" -v r="$raw_dur" 'BEGIN { p=n/r; printf "%.3f", p }')

    # Step C — final beat with bullets overlaid + narration audio
    out_clip="$BUILD/beats/${key}.mp4"
    fade_out_start=$(awk -v d="$nar_dur" 'BEGIN { printf "%.2f", d - 0.5 }')

    # Build overlay chain: optional big header (idx 2) + N bullets
    bullet_pngs=$(jq -c --arg k "$key" '.[$k] // []' "$OVERLAYS/overlays.json")
    header_obj=$(jq -c --arg k "$key" '.[$k] // null' "$OVERLAYS/headers.json")
    n_bullets=$(echo "$bullet_pngs" | jq 'length')
    has_header=0
    [[ "$header_obj" != "null" ]] && has_header=1

    ffmpeg_args=( -y -hide_banner -loglevel error
                  -i "$fitted"
                  -i "$nar_wav" )
    fc_overlay=""
    next_stream_idx=2
    prev="0:v"

    if [[ $has_header -eq 1 ]]; then
        h_png=$(echo "$header_obj" | jq -r '.png')
        h_fi_st=$(echo "$header_obj" | jq -r '.fade_in_start')
        h_fi_d=$(echo "$header_obj" | jq -r '.fade_in_dur')
        h_fo_st=$(echo "$header_obj" | jq -r '.fade_out_start')
        h_fo_d=$(echo "$header_obj" | jq -r '.fade_out_dur')
        ffmpeg_args+=( -loop 1 -t "$nar_dur" -i "$h_png" )
        fc_overlay+="[${next_stream_idx}:v]format=rgba,fade=t=in:st=${h_fi_st}:d=${h_fi_d}:alpha=1,fade=t=out:st=${h_fo_st}:d=${h_fo_d}:alpha=1[head];"
        fc_overlay+="[${prev}][head]overlay=0:0:format=auto[afterhead];"
        prev="afterhead"
        next_stream_idx=$((next_stream_idx + 1))
    fi

    if [[ "$n_bullets" -gt 0 ]]; then
        for ((i=0; i<n_bullets; i++)); do
            png=$(echo "$bullet_pngs" | jq -r ".[$i].png")
            start_t=$(echo "$bullet_pngs" | jq -r ".[$i].start_t")
            end_t=$(echo "$bullet_pngs" | jq -r ".[$i].end_t")
            fi_d=$(echo "$bullet_pngs" | jq -r ".[$i].fade_in")
            fo_d=$(echo "$bullet_pngs" | jq -r ".[$i].fade_out")
            ffmpeg_args+=( -loop 1 -t "$nar_dur" -i "$png" )
            fo_start=$(awk -v e="$end_t" -v d="$fo_d" 'BEGIN { printf "%.2f", e - d }')
            fc_overlay+="[${next_stream_idx}:v]format=rgba,fade=t=in:st=${start_t}:d=${fi_d}:alpha=1,fade=t=out:st=${fo_start}:d=${fo_d}:alpha=1[ov${i}];"
            fc_overlay+="[${prev}][ov${i}]overlay=0:0:format=auto[mid${i}];"
            prev="mid${i}"
            next_stream_idx=$((next_stream_idx + 1))
        done
    fi

    if [[ $has_header -eq 1 || "$n_bullets" -gt 0 ]]; then
        fc_overlay+="[${prev}]trim=duration=${nar_dur},setpts=PTS-STARTPTS,fade=t=out:st=${fade_out_start}:d=0.5[v];"
        fc_overlay+="[1:a]aresample=48000[a]"
    else
        fc_overlay="[0:v]trim=duration=${nar_dur},setpts=PTS-STARTPTS,fade=t=out:st=${fade_out_start}:d=0.5[v];[1:a]aresample=48000[a]"
    fi

    ffmpeg_args+=( -filter_complex "$fc_overlay"
                   -map "[v]" -map "[a]"
                   -t "$nar_dur"
                   -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p
                   -c:a aac -b:a 192k -ar 48000
                   "$out_clip" )
    ffmpeg "${ffmpeg_args[@]}"

    rm -f "$raw" "$fitted"
    echo "file '$(basename "$out_clip")'" >> "$concat_list"
    raw_status=$(awk -v n="$nar_dur" -v r="$raw_dur" 'BEGIN { if (r>=n) printf "trimmed"; else printf "padded(+%.1fs)", n-r }')
    echo "[beat] $key  nar=${nar_dur}s  broll=${raw_dur}s  ${raw_status}  bullets=${n_bullets}"
done

# ---------------------------------------------------------------- CONCAT ---
ffmpeg -y -hide_banner -loglevel error \
    -f concat -safe 0 -i "$concat_list" \
    -c:v copy -c:a copy \
    "$BUILD/main_novoiceduck.mp4"

# ---------------------------------------------------------------- MASTER ---
TOTAL_DUR=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$BUILD/main_novoiceduck.mp4")
FADE_OUT_START=$(awk -v d="$TOTAL_DUR" 'BEGIN { printf "%.2f", d - 1.5 }')

if [[ -f "$MUSIC" ]]; then
    ffmpeg -y -hide_banner -loglevel error \
        -i "$BUILD/main_novoiceduck.mp4" -i "$MUSIC" \
        -filter_complex "\
            [0:v]fade=t=in:st=0:d=1.0,fade=t=out:st=${FADE_OUT_START}:d=1.5[v]; \
            [0:a]volume=1.1[nar]; \
            [1:a]aloop=loop=-1:size=2e9,volume=0.20,afade=t=in:st=0:d=2.0,afade=t=out:st=${FADE_OUT_START}:d=2.0[bed_raw]; \
            [bed_raw][nar]sidechaincompress=threshold=0.05:ratio=10:attack=6:release=400[bed_ducked]; \
            [nar][bed_ducked]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[mix]" \
        -map "[v]" -map "[mix]" \
        -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
        -c:a aac -b:a 192k -ar 48000 \
        -movflags +faststart -shortest \
        "$BUILD/strings_from_almost_nothing.mp4"
    echo "wrote $BUILD/strings_from_almost_nothing.mp4 (music + fades + -16 LUFS master)"
else
    ffmpeg -y -hide_banner -loglevel error \
        -i "$BUILD/main_novoiceduck.mp4" \
        -filter_complex "[0:v]fade=t=in:st=0:d=1.0,fade=t=out:st=${FADE_OUT_START}:d=1.5[v]; [0:a]loudnorm=I=-16:TP=-1.5:LRA=11[a]" \
        -map "[v]" -map "[a]" \
        -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
        -c:a aac -b:a 192k -ar 48000 \
        -movflags +faststart \
        "$BUILD/strings_from_almost_nothing.mp4"
fi

cp "$DEMO/transcripts/"strings_from_almost_nothing.*.srt "$BUILD/" 2>/dev/null || true
echo "[done] $(ls -1 $BUILD/*.srt 2>/dev/null | wc -l) SRT(s) in build/"
