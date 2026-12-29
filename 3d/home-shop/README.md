# Home page shop (3D)

One miniature Pune shop. Each room stands for one BrandPulse service.

| Folder | What is inside |
|---|---|
| `blender/brandpulse-shop.blend` | The model. Open this in Blender 5.3 or newer. |
| `scripts/` | The steps that build the model and prepare it for the site |
| `decals/` | Everything printed: screens, chat bubbles, customer cards, floor plan. Edit the words in `make_atlas.py`. |
| `fonts/` | Fraunces and Inter, used on the sign and the screens |
| `renders/` | Finished pictures of every camera shot (transparent background) |

## Collections in the .blend

`Zone_Marketing` street sign, lamp, light paths · `Zone_AI` counter, robot shopkeeper, chat bubbles · `Zone_ERP` stockroom · `Zone_CRM` customer cards · `Zone_Product` desk and laptop · `Zone_Consulting` drawing table · `Building`, `Street`, `Ground`, `Lights_and_camera`

Objects with the custom property `move` stay separate, because the website animates them.

## Rebuild

Run from this folder. **Step 1 replaces the .blend**, so skip it if you changed the model by hand.

```bash
BL=/Applications/Blender.app/Contents/MacOS/Blender
$BL -b --factory-startup -P scripts/1_build_shop.py -- "$PWD/blender/brandpulse-shop.blend" "$PWD/fonts/Fraunces.ttf"
$BL -b blender/brandpulse-shop.blend -P scripts/2_bake_and_export.py -- /tmp/shop-bake 2048 200
$BL -b --factory-startup -P scripts/2b_clean_light.py -- /tmp/shop-bake
$BL -b blender/brandpulse-shop.blend -P scripts/3_render_stills.py -- "$PWD/renders" 128
scripts/4_package_for_web.sh /tmp/shop-bake "$PWD/renders"
```

Camera shots are shared with the website: `frontend/src/components/home3d/shots.json`. After changing a camera, run steps 2 to 4 again, because step 2 removes faces no camera can see.

To change any wording on a screen, card or bubble, edit `decals/make_atlas.py`, then run it and `render_atlas.mjs` (needs Google Chrome and `npm i puppeteer-core`) before step 1:

```bash
python3 decals/make_atlas.py && node decals/render_atlas.mjs "$PWD/decals/atlas.html" "$PWD/decals/atlas.png"
```

All names, prices and messages on the screens and cards are made-up samples.

Fraunces and Inter are both free to use under the SIL Open Font License.
