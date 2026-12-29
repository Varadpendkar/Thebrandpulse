# Strategic Consulting page: a tiny planning room where a big question becomes a small, clear plan

In a small planning room, a signpost spins with too many choices, until a card asks "What are you trying to fix?". On a board, one order form replaces three steps of an order. A brass scale shows that a simple website is the right size for now. Then three steps rise, Now, Next and Later, and the written plan is yours to keep.

| Folder | What is inside |
|---|---|
| `blender/` | `consulting-planroom.blend`, the model |
| `decals/` | The signpost arrows, order board, tags, step signs, comparison and written plan. Edit the words in `make_atlas.py`. |
| `renders/` | Still pictures of each moment, and the three "What we can build" objects |
| `scripts/` | The steps below |

The shop, its order, the comparison and the plan are made-up samples. Colours, tools and fonts come from `../home-shop`. The little people come from `../marketing-street/scripts/1_build_street.py`, so keep that file.

## Rebuild (from this folder)

```bash
BL=/Applications/Blender.app/Contents/MacOS/Blender; HOME3D=../home-shop; SHOTS="$PWD/../../frontend/src/components/consulting3d/shots.json"
python3 decals/make_atlas.py && node decals/render_atlas.mjs "$PWD/decals/atlas.html" "$PWD/decals/atlas.png"
$BL -b --factory-startup -P scripts/1_build_planroom.py -- "$PWD/blender/consulting-planroom.blend" "$PWD/$HOME3D/fonts/Fraunces.ttf"
$BL -b blender/consulting-planroom.blend -P $HOME3D/scripts/2_bake_and_export.py -- /tmp/consulting-bake 2048 130 "$SHOTS"
$BL -b --factory-startup -P $HOME3D/scripts/2b_clean_light.py -- /tmp/consulting-bake
$BL -b blender/consulting-planroom.blend -P scripts/3_render_stills.py -- "$PWD/renders" 80
$BL -b --factory-startup -P scripts/5_objects.py -- "$PWD/renders" "$PWD/$HOME3D/fonts/Fraunces.ttf" 40
scripts/4_package_for_web.sh /tmp/consulting-bake renders
```

The bake can take 10 to 20 minutes. Step 1 replaces the `.blend`, so save your own edits under another name.
The camera positions are in `frontend/src/components/consulting3d/shots.json`, the movement is in `planroomScene.ts` and the words are in `story.ts`, in the same folder.
