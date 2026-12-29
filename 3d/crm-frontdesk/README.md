# CRM Systems page: a tiny front desk that never forgets a customer

At a pottery shop's front desk, messages from four places land in one box. A card fills in with everything Meera, a café owner, has said. Then a bell rings, her quote goes out, she says yes, and her card moves across the board to Won.

| Folder | What is inside |
|---|---|
| `blender/` | `crm-frontdesk.blend`, the model |
| `decals/` | The messages, box counter, Meera's card, phone chat, reminder and customer board. Edit the words in `make_atlas.py`. |
| `renders/` | Still pictures of each moment, and the three "What we can build" objects |
| `scripts/` | The steps below |

The shop, Meera, the other customers, the messages and the prices are made-up samples. Colours, tools and fonts come from `../home-shop`. The little people come from `../marketing-street/scripts/1_build_street.py`, so keep that file.

## Rebuild (from this folder)

```bash
BL=/Applications/Blender.app/Contents/MacOS/Blender; HOME3D=../home-shop; SHOTS="$PWD/../../frontend/src/components/crm3d/shots.json"
python3 decals/make_atlas.py && node decals/render_atlas.mjs "$PWD/decals/atlas.html" "$PWD/decals/atlas.png"
$BL -b --factory-startup -P scripts/1_build_frontdesk.py -- "$PWD/blender/crm-frontdesk.blend" "$PWD/$HOME3D/fonts/Fraunces.ttf"
$BL -b blender/crm-frontdesk.blend -P $HOME3D/scripts/2_bake_and_export.py -- /tmp/crm-bake 2048 130 "$SHOTS"
$BL -b --factory-startup -P $HOME3D/scripts/2b_clean_light.py -- /tmp/crm-bake
$BL -b blender/crm-frontdesk.blend -P scripts/3_render_stills.py -- "$PWD/renders" 80
$BL -b --factory-startup -P scripts/5_objects.py -- "$PWD/renders" "$PWD/$HOME3D/fonts/Fraunces.ttf" 40
scripts/4_package_for_web.sh /tmp/crm-bake renders
```

The bake can take 10 to 20 minutes. Step 1 replaces the `.blend`, so save your own edits under another name.
The camera positions are in `frontend/src/components/crm3d/shots.json`, the movement is in `frontdeskScene.ts` and the words are in `story.ts`, in the same folder.
