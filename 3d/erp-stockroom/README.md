# ERP Systems page: one order travels through a tiny stockroom

In a pottery shop's stockroom, a messy desk of registers and sheets becomes one tablet. Then an order for two blue cups is packed and scanned, its bill prints, and the owner's board updates by itself.

| Folder | What is inside |
|---|---|
| `blender/` | `erp-stockroom.blend`, the model |
| `decals/` | The papers, tablet, stock counts, bill, labels and owner's board. Edit the words in `make_atlas.py`. |
| `renders/` | Still pictures of each moment, and the three "What we can build" objects |
| `scripts/` | The steps below |

The shop, its stock, its prices and its orders are made-up samples. Colours, tools and fonts come from `../home-shop`. The little people come from `../marketing-street/scripts/1_build_street.py`, so keep that file.

## Rebuild (from this folder)

```bash
BL=/Applications/Blender.app/Contents/MacOS/Blender; HOME3D=../home-shop; SHOTS="$PWD/../../frontend/src/components/erp3d/shots.json"
python3 decals/make_atlas.py && node decals/render_atlas.mjs "$PWD/decals/atlas.html" "$PWD/decals/atlas.png"
$BL -b --factory-startup -P scripts/1_build_stockroom.py -- "$PWD/blender/erp-stockroom.blend" "$PWD/$HOME3D/fonts/Fraunces.ttf"
$BL -b blender/erp-stockroom.blend -P $HOME3D/scripts/2_bake_and_export.py -- /tmp/erp-bake 2048 130 "$SHOTS"
$BL -b --factory-startup -P $HOME3D/scripts/2b_clean_light.py -- /tmp/erp-bake
$BL -b blender/erp-stockroom.blend -P scripts/3_render_stills.py -- "$PWD/renders" 80
$BL -b --factory-startup -P scripts/5_objects.py -- "$PWD/renders" "$PWD/$HOME3D/fonts/Fraunces.ttf" 40
scripts/4_package_for_web.sh /tmp/erp-bake renders
```

The bake can take 10 to 20 minutes. Step 1 replaces the `.blend`, so save your own edits under another name.
The camera positions are in `frontend/src/components/erp3d/shots.json`, the movement is in `stockroomScene.ts` and the words are in `story.ts`, in the same folder.
