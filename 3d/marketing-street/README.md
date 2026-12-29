# Digital Marketing page: three roads to one shop

Posts, Search and Ads each have a little road to the same shop. One customer walks in from Search, and the board shows which road worked.

| Folder | What is inside |
|---|---|
| `blender/` | `marketing-street.blend`, the model |
| `decals/` | The photos, phone screens, signs and boards. Edit the words in `make_atlas.py`. |
| `renders/` | Still pictures of each moment, and the three "What we can build" objects |
| `scripts/` | The steps below |

All names, prices and results are made-up samples. Colours, tools and fonts come from `../home-shop`.

## Rebuild (from this folder)

```bash
BL=/Applications/Blender.app/Contents/MacOS/Blender; HOME3D=../home-shop; SHOTS="$PWD/../../frontend/src/components/marketing3d/shots.json"
python3 decals/make_atlas.py && node decals/render_atlas.mjs "$PWD/decals/atlas.html" "$PWD/decals/atlas.png"
$BL -b --factory-startup -P scripts/1_build_street.py -- "$PWD/blender/marketing-street.blend" "$PWD/$HOME3D/fonts/Fraunces.ttf"
$BL -b blender/marketing-street.blend -P $HOME3D/scripts/2_bake_and_export.py -- /tmp/mk-bake 2048 130 "$SHOTS"
$BL -b --factory-startup -P $HOME3D/scripts/2b_clean_light.py -- /tmp/mk-bake
$BL -b blender/marketing-street.blend -P scripts/3_render_stills.py -- "$PWD/renders" 80
$BL -b --factory-startup -P scripts/5_objects.py -- "$PWD/renders" "$PWD/$HOME3D/fonts/Fraunces.ttf" 40
scripts/4_package_for_web.sh /tmp/mk-bake renders
```

The bake takes 10 to 20 minutes. Step 1 replaces the `.blend`, so save your own edits under another name.
The movement is in `frontend/src/components/marketing3d/streetScene.ts`, the words are in `story.ts`.
