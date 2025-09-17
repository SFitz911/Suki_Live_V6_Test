#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

TEXT="${1:-Hi, I am Suki. This is a test render.}"
PORTRAIT="${2:-suki_portrait.png}"

mkdir -p tmp results

# 1) TTS → WAV
WAV="tmp/suki_$(date +%s).wav"
espeak-ng -v en-us -s 165 -w "$WAV" "$TEXT"
cp -f "$WAV" suki-response.wav  # some scripts expect this exact name

# 2) Render (error will stop the script)
python simple_talking_head.py \
  --source_image "$PORTRAIT" \
  --driven_audio "$WAV" \
  --result_dir results

# 3) Normalize output name/location
TS="$(date +%F_%H-%M-%S)"
OUT="results/${TS}_suki.mp4"
[ -f suki_talking.mp4 ] && mv -f suki_talking.mp4 "$OUT"
[ -f results/suki_talking.mp4 ] && mv -f results/suki_talking.mp4 "$OUT"

if [ ! -f "$OUT" ]; then
  echo "Render finished but no MP4 found. Check the terminal for errors." >&2
  exit 1
fi

echo "✅ Done → $OUT"
ls -lh "$OUT"
