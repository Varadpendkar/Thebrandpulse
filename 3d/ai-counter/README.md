# AI Solutions page: the shop counter

Messages travel along a brass wire. Easy ones go to the robot and back, tricky ones go on to the owner's desk.

| Folder | What is inside |
|---|---|
| `blender/` | `ai-counter.blend`, the model |
| `decals/` | The phone chat, messages, price list and cards. Edit the words in `make_atlas.py`. |
| `renders/` | Still pictures of each moment, and the three "What we can build" objects |
| `scripts/` | The steps below |

All names, prices and messages are made-up samples. Colours, tools, fonts and the robot come from `../home-shop`.

## Rebuild (from this folder)

```bash
BL=/Applications/Blender.app/Contents/MacOS/Blender; HOME3D=../home-shop; SHOTS="$PWD/../../frontend/src/components/ai3d/shots.json"
python3 decals/make_atlas.py && node decals/render_atlas.mjs "$PWD/decals/atlas.html" "$PWD/decals/atlas.png"
$BL -b --factory-startup -P scripts/1_build_counter.py -- "$PWD/blender/ai-counter.blend" "$PWD/$HOME3D/fonts/Fraunces.ttf"
$BL -b blender/ai-counter.blend -P $HOME3D/scripts/2_bake_and_export.py -- /tmp/ai-bake 2048 130 "$SHOTS"
$BL -b --factory-startup -P $HOME3D/scripts/2b_clean_light.py -- /tmp/ai-bake
$BL -b blender/ai-counter.blend -P scripts/3_render_stills.py -- "$PWD/renders" 80
$BL -b --factory-startup -P scripts/5_objects.py -- "$PWD/renders" "$PWD/$HOME3D/fonts/Fraunces.ttf" 40
scripts/4_package_for_web.sh /tmp/ai-bake renders
```

The bake takes 10 to 20 minutes. Step 1 replaces the `.blend`, so save your own edits under another name.
The movement is in `frontend/src/components/ai3d/counterScene.ts`, the words are in `story.ts`.
