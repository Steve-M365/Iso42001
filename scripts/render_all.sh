#!/bin/bash
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
for f in "$ROOT"/lessons/module-*.md; do
  base=$(basename "$f" .md)
  mp3="$ROOT/output/$base-narration.mp3"; mp4="$ROOT/output/$base.mp4"
  title=$(head -1 "$f" | sed 's/^# //')
  if [ ! -f "$mp3" ]; then
    script=$(awk '/^## Script/{flag=1;next}/^## /{flag=0}flag' "$f" | tr '\n' ' ')
    echo "$script" | /opt/hatch/bin/tts speak --output "$mp3" --text-stdin || { echo "TTS FAIL $base"; continue; }
  fi
  if [ ! -f "$mp4" ]; then
    python3 "$ROOT/scripts/build_lesson.py" "$title" "ISO/IEC 42001 Study Series" "$mp3" "$mp4" >/dev/null 2>&1 \
      && echo "OK $mp4" || echo "RENDER FAIL $base"
  fi
done
ls -lh "$ROOT"/output/*.mp4
