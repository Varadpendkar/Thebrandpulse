# Product Building page: a tiny crew builds a shop's website

On a craftsman's desk, a pottery shop's website goes from a pencil sketch to a cardboard phone, then a crane builds the real one. At the end, three keys wait for the owner.

| Folder | What is inside |
|---|---|
| `blender/` | `product-desk.blend`, the model |
| `decals/` | The sketch, website, phone screens, notes and key labels. Edit the words in `make_atlas.py`. |
| `renders/` | Still pictures of each moment, and the three "What we can build" objects |
| `scripts/` | The steps below |

The shop, its prices and its order are made-up samples. Colours, tools and fonts come from `../home-shop`. The little people come from `../marketing-street/scripts/1_build_street.py`, so keep that file.

## Rebuild (from this folder)

```bash
BL=/Applications/Blender.app/Contents/MacOS/Blender; HOME3D=../home-shop; SHOTS="$PWD/../../frontend/src/components/product3d/shots.json"
python3 decals/make_atlas.py && node decals/render_atlas.mjs "$PWD/decals/atlas.html" "$PWD/decals/atlas.png"
$BL -b --factory-startup -P scripts/1_build_desk.py -- "$PWD/blender/product-desk.blend" "$PWD/$HOME3D/fonts/Fraunces.ttf"
$BL -b blender/product-desk.blend -P $HOME3D/scripts/2_bake_and_export.py -- /tmp/pd-bake 2048 130 "$SHOTS"
$BL -b --factory-startup -P $HOME3D/scripts/2b_clean_light.py -- /tmp/pd-bake
$BL -b blender/product-desk.blend -P scripts/3_render_stills.py -- "$PWD/renders" 80
$BL -b --factory-startup -P scripts/5_objects.py -- "$PWD/renders" "$PWD/$HOME3D/fonts/Fraunces.ttf" 40
scripts/4_package_for_web.sh /tmp/pd-bake renders
```

The bake can take 10 to 20 minutes. Step 1 replaces the `.blend`, so save your own edits under another name.
The camera positions are in `frontend/src/components/product3d/shots.json`, the movement is in `productScene.ts` and the words are in `story.ts`, in the same folder.
