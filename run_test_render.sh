#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

# Args
TEXT="${1:-}"
if [ -z "$TEXT" ]; then
  TEXT="Hi, I am Suki. This is a test render."
fi
PORTRAIT="${2:-suki_portrait.png}"

# Folders
mkdir -p tmp results

# 1) TTS → WAV
WAV="tmp/suki_$(date +%s).wav"
espeak-ng -v en-us -s 165 -w "$WAV" "$TEXT"

# Some SadTalker variants hardcode 'suki-response.wav' — provide it, too.
cp -f "$WAV" "suki-response.wav"

# 2) Render (some builds ignore --result_dir, so we normalize after)
python simple_talking_head.py \
  --source_image "$PORTRAIT" \
  --driven_audio "$WAV" \
  --result_dir results || true

# Normalize: move output into results with a timestamped name
TS="$(date +%F_%H-%M-%S)"
OUT="results/${TS}_suki.mp4"
[ -f suki_talking.mp4 ] && mv -f suki_talking.mp4 "$OUT"
[ -f results/suki_talking.mp4 ] && mv -f results/suki_talking.mp4 "$OUT"

echo "✅ Done → $OUT"
ls -lh "$OUT"
