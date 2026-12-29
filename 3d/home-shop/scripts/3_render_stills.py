"""Still images for the loading picture and for visitors with reduced motion or old devices.
Run:  blender -b brandpulse-shop.blend -P 3_render_stills.py -- <out dir> <samples>
"""
import bpy, sys, os, json, math
from mathutils import Vector
out, samp, *only = sys.argv[sys.argv.index('--') + 1:]; s = bpy.context.scene
shots = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../frontend/src/components/home3d/shots.json')))
p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
for d in p.devices: d.use = True
s.render.engine = 'CYCLES'; s.cycles.device = 'GPU'; s.cycles.samples = int(samp); s.cycles.use_denoising = True
s.view_settings.look = 'AgX - Medium High Contrast'; s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'
g = next(o for o in s.objects if o.name == 'Ground'); g.is_shadow_catcher = True
bg = next(n for n in s.world.node_tree.nodes if n.type == 'BACKGROUND'); E = {o.name: o.data.energy for o in s.objects if o.type == 'LIGHT'}; cam = s.camera
for name, v in shots.items():
    if name[0] == '_' or (only and name not in only): continue
    day = name == 'hero'
    for o in s.objects:
        if o.type == 'LIGHT': o.data.energy = E[o.name] * (day if o.name == 'Sun' else 1 - day)
    bg.inputs[0].default_value = (.9, .93, 1, 1) if day else (.35, .5, .7, 1); bg.inputs[1].default_value = .75 if day else .13
    for o in s.objects:                                  # one chat pair in the AI picture, none in the wide shots
        if o.name.startswith('Bubble_'): o.hide_render = not (name == 'ai' and o.name.endswith('0'))
        if o.name == 'ERP_B': o.hide_render = name != 'erp'
    s.render.resolution_x = s.render.resolution_y = 1200 if day else 900
    cam.location = v['pos']; cam.rotation_euler = (Vector(v['target']) - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.angle = math.radians(v['fov'])
    s.render.filepath = os.path.join(out, name + '.png'); bpy.ops.render.render(write_still=True)
