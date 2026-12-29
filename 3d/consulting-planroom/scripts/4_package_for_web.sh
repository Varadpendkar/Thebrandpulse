#!/bin/bash
# Compresses the bake output and stills, and copies them into the website.
# Usage: 4_package_for_web.sh <bake dir> [stills dir]     Needs: cwebp, npx
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; WEB="$(cd "$HERE/../../../frontend" && pwd)"; BAKE="$1"; STILLS="$2"; M="$WEB/public/models/consulting"; I="$WEB/public/images/consulting"
mkdir -p "$M" "$I"
npx -y @gltf-transform/cli@4 meshopt "$BAKE/shop-raw.glb" "$M/planroom.glb" --level high
for f in light-day light-lamps; do cwebp -quiet -q 88 -m 6 -sharp_yuv "$BAKE/$f-clean.png" -o "$M/$f.webp"; done
for f in ground-day ground-lamps; do cwebp -quiet -q 95 -m 6 "$BAKE/$f-clean.png" -o "$M/$f.webp"; done
cwebp -quiet -q 90 -m 6 -sharp_yuv "$HERE/../decals/atlas.png" -o "$M/pictures.webp"
cp "$BAKE/pivots.json" "$WEB/src/components/consulting3d/pivots.json"
if [ -n "$STILLS" ]; then
  for f in "$STILLS"/*.png; do cwebp -quiet -q 82 -m 6 "$f" -o "$I/$(basename "${f%.png}").webp"; done
  [ -f "$STILLS/hero.png" ] && cwebp -quiet -q 80 -m 6 -resize 640 640 "$STILLS/hero.png" -o "$I/hero-640.webp"
fi
du -sh "$M"/* "$I"/* 2>/dev/null
