"""Three small objects for "What we can build": a chat assistant, an automation line and a data board.
Run:  blender -b --factory-startup -P 5_objects.py -- <out dir> <Fraunces.ttf> <samples> [chat|flow|data ...]
"""
import os, sys
HOME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../home-shop/scripts/1_build_shop.py')).read()
def part(a, b): return HOME[HOME.index(a):HOME.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET'))
ARGS = sys.argv[sys.argv.index('--') + 1:]; DIR = ARGS[0]; SAMP = int(ARGS[2]); ONLY = ARGS[3:] or ['chat', 'flow', 'data']
def plinth(w=2.3, d=1.1): box('Base', (w, d, .12), (0, 0, .06), 'teak', 'wood', .035, seg=4); box('BaseTop', (w - .1, d - .1, .02), (0, 0, .13), 'teakl', 'wood', .008); return .14
def chat():
    z = plinth(); M = at(-.45, .05, z + .62, math.radians(-10), 0, math.radians(8))
    rplate('Body', .6, 1.16, .05, .08, 'ink', 'enamel', M, .012, 10); decal('Screen', 'phone1', .555, 1.11, M @ at(0, -.002, 0), True, .06, 10); cyl('Foot', .2, .03, (-.45, .14, z + .015), 'brass', 'brass', seg=48); tube('Arm', [(-.45, .22, z + .02), (-.45, .26, z + .3), (-.45, .16, z + .5)], .02)
    bx, by, bz = .5, .1, z + .42
    box('Head', (.62, .42, .44), (bx, by, bz), 'cream', 'enamel', .13, seg=6, vary=0); rplate('Visor', .5, .32, .03, .1, 'deep', 'enamel', at(bx, by - .232, bz), .008, 8); decal('Face', 'face', .45, .275, at(bx, by - .2335, bz), True, .08, 8)
    for sg in (-1, 1): cyl('Ear', .1, .05, (bx + sg * .325, by, bz), 'green', 'enamel', seg=32, rot=(0, math.pi / 2, 0)); cyl('EarB', .055, .05, (bx + sg * .35, by, bz), 'brass', 'brass', seg=24, rot=(0, math.pi / 2, 0))
    tube('Ant', [(bx, by, bz + .2), (bx, by, bz + .34)], .012); ball('AntB', .045, (bx, by, bz + .37), lin('#FFC55E'), 'glow_ai', 3, vary=0); cyl('Neck', .13, .2, (bx, by, z + .1), 'brass', 'brass', .1, seg=32)
def flow():
    z = plinth(); 
    for k, c in enumerate(['cream', 'mint', 'mari2']):
        x = -.74 + k * .74; box('Block', (.5, .3, .56), (x, .02, z + .28), c, 'enamel', .05, seg=4, vary=0); decal('Icon', f'ic{k}', .36, .36, at(x, .02 - .1512, z + .3), False, .03); cyl('Lamp', .035, .03, (x, .02, z + .575), 'brass', 'brass', seg=24); ball('LampB', .04, (x, .02, z + .61), lin('#8FF0C8'), 'glow_ai', 3, vary=0)
        if k < 2: tube('Pipe', [(x + .24, .02, z + .3), (x + .5, .02, z + .3)], .035, seg=16); ring('Collar', (x + .37, .02, z + .3), .045, .014, plane='yz', n=28)
    tube('Rail', [(-1.0, -.34, z + .015), (1.0, -.34, z + .015)], .012)
def data():
    z = plinth(); H_ = [.2, .3, .25, .42, .37, .62]
    for k, h in enumerate(H_): box('Bar', (.17, .17, h), (-.92 + k * .22, -.2, z + h / 2), 'amber' if k == 5 else 'green', 'enamel', .025, seg=3, vary=0)
    M = at(.62, .18, z + .43, math.radians(-14), 0, math.radians(-14)); rplate('Tab', .88, .6, .04, .05, 'ink', 'enamel', M, .01, 8); decal('Dash', 'dash', .83, .533, M @ at(0, -.002, 0), True, .03, 8); box('Stand', (.4, .22, .03), (.64, .27, z + .015), 'brass', 'brass', .01)
    ring('Lens', (-.62, -.34, z + .2), .15, .022, plane='xz', n=48, seg=12).rotation_euler = (0, 0, 0)
    tube('LensArm', [(-.51, -.34, z + .09), (-.4, -.36, z + .02)], .024, 'teakd', 'wood', 12)
FN = {'chat': chat, 'flow': flow, 'data': data}
for n in ONLY:
    for o in list(scene.objects): bpy.data.objects.remove(o)
    use(n); FN[n](); use('L_' + n)
    sun = bpy.data.lights.new('Sun', 'SUN'); sun.energy = 3.4; sun.angle = math.radians(9); sun.color = (1, .92, .8); so = bpy.data.objects.new('Sun', sun); coll(GROUP).objects.link(so); so.rotation_euler = Vector((.6, 1, -.95)).to_track_quat('-Z', 'Y').to_euler()
    g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=8); go = finish('Ground', g, 'cream', 'matte'); go.is_shadow_catcher = True
    w = bpy.data.worlds.get('Sky') or bpy.data.worlds.new('Sky'); scene.world = w; w.use_nodes = True; b = next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND'); b.inputs[0].default_value = (.93, .95, 1, 1); b.inputs[1].default_value = .8
    cam = bpy.data.cameras.new('Cam'); cam.lens_unit = 'FOV'; cam.angle = math.radians(24); co = bpy.data.objects.new('Cam', cam); coll(GROUP).objects.link(co); scene.camera = co; co.location = (1.5, -6.6, 2.5); co.rotation_euler = (Vector((0, 0, .58)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.engine = 'CYCLES'; scene.cycles.device = 'CPU'; scene.cycles.samples = SAMP; scene.cycles.use_denoising = True; scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Medium High Contrast'; scene.render.film_transparent = True; scene.render.image_settings.file_format = 'PNG'; scene.render.image_settings.color_mode = 'RGBA'; scene.render.resolution_x, scene.render.resolution_y = 1000, 750
    scene.render.filepath = os.path.join(DIR, 'build-' + n + '.png'); bpy.ops.render.render(write_still=True)
