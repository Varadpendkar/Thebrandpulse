#!/bin/bash
# Compresses the bake output and stills, and copies them into the website.
# Usage: 4_package_for_web.sh <bake dir> <stills dir>     Needs: cwebp, npx
set -e
WEB="$(cd "$(dirname "$0")/../../../frontend" && pwd)"; BAKE="$1"; STILLS="$2"
mkdir -p "$WEB/public/models" "$WEB/public/images/home"
npx -y @gltf-transform/cli@4 meshopt "$BAKE/shop-raw.glb" "$WEB/public/models/shop.glb" --level high
for f in light-day light-lamps; do cwebp -quiet -q 88 -m 6 -sharp_yuv "$BAKE/$f-clean.png" -o "$WEB/public/models/$f.webp"; done
for f in ground-day ground-lamps; do cwebp -quiet -q 95 -m 6 "$BAKE/$f-clean.png" -o "$WEB/public/models/$f.webp"; done
cwebp -quiet -q 90 -m 6 -sharp_yuv "$(dirname "$0")/../decals/atlas.png" -o "$WEB/public/models/pictures.webp"
cp "$BAKE/pivots.json" "$WEB/src/components/home3d/pivots.json"
if [ -n "$STILLS" ]; then
  for f in "$STILLS"/*.png; do cwebp -quiet -q 82 -m 6 "$f" -o "$WEB/public/images/home/$(basename "${f%.png}").webp"; done
  cwebp -quiet -q 80 -m 6 -resize 640 640 "$STILLS/hero.png" -o "$WEB/public/images/home/hero-640.webp"
fi
du -sh "$WEB/public/models"/* "$WEB/public/images/home"/*
