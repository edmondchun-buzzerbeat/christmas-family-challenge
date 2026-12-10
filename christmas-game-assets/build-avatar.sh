#!/usr/bin/env bash
# build-avatar.sh <input-image> <output-basename-without-extension>
# 1) 去白底 -> 透明  2) 統一邊界 -> 1664x2496 透明畫布  3) 輸出 PNG + WebP
set -euo pipefail
IN="$1"; OUT="$2"
W=$(identify -format "%w" "$IN")
H=$(identify -format "%h" "$IN")
TMP="$(mktemp -d)"
convert "$IN" -alpha set -fuzz 12% -fill none \
  -floodfill +0+0 white \
  -floodfill +$((W-1))+0 white \
  -floodfill +0+$((H-1)) white \
  -floodfill +$((W-1))+$((H-1)) white \
  "$TMP/cut.png"
convert "$TMP/cut.png" -trim +repage -resize 1500x2300 -background none -gravity center -extent 1664x2496 "$OUT.png"
ffmpeg -y -loglevel error -i "$OUT.png" -c:v libwebp -quality 90 "$OUT.webp"
rm -rf "$TMP"
echo "built: $OUT.png / $OUT.webp"
