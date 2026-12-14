#!/usr/bin/env bash
# Render every film folder ending in _prerender, one at a time. The suffix stays until the film passes its check.
# usage: render.sh [videos_dir]
videos="${1:-$(cd "$(dirname "$0")/../../.." && pwd)/films}"
skill="${PAPERCUT_SKILL:-$(cd "$(dirname "$0")/../papercut" && pwd)}"
shopt -s nullglob
found=0; failed=0
for dir in "$videos"/*_prerender/; do
  dir="${dir%/}"; found=$((found+1))
  # already rendered since the last story change: only needs checking
  if [ -n "$(find "$dir" -maxdepth 1 -name '*.mp4' -newer "$dir/story.json" -size +0 2>/dev/null)" ]; then
    echo "RENDERED $dir (waiting for check)"; continue
  fi
  start=$(date +%s)
  echo "rendering $dir"
  if (cd "$dir" && touch .render-start \
      && "$skill/.venv/bin/python" "$skill/engine/papercut.py" make story.json --render > render.log 2>&1 \
      && [ -n "$(find . -maxdepth 1 -name '*.mp4' -newer .render-start -size +0)" ]); then
    rm -f "$dir/.render-start"
    echo "RENDERED $dir ($(( ($(date +%s)-start)/60 )) min)"
  else
    echo "FAILED $dir (see $dir/render.log)"; tail -5 "$dir/render.log"; failed=$((failed+1))
  fi
done
echo "$found found, $failed failed"
[ "$failed" -eq 0 ]
