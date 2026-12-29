# Clay name stamps (home page, team cards)

`scripts/1_build_stamps.py` builds and renders all three (about 20 seconds):

    blender -b --factory-startup -P scripts/1_build_stamps.py -- renders ../home-shop/fonts/Fraunces.ttf 64

Then crop to the middle 510 px, scale to 360 px and save as `frontend/public/images/team/<name>.webp`.
To use a portrait instead, replace that file with a square picture of the same name.
