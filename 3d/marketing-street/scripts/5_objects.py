"""Three small objects for "What we can build": a social feed, search and ads, and a landing page.
Run:  blender -b --factory-startup -P 5_objects.py -- <out dir> <Fraunces.ttf> <samples> [social|search|page ...]
"""
import os, sys
HOME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../home-shop/scripts/1_build_shop.py')).read()
def part(a, b): return HOME[HOME.index(a):HOME.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET'))
ARGS = sys.argv[sys.argv.index('--') + 1:]; DIR = ARGS[0]; SAMP = int(ARGS[2]); ONLY = ARGS[3:] or ['social', 'search', 'page']
def plinth(w=2.3, d=1.1): box('Base', (w, d, .12), (0, 0, .06), 'teak', 'wood', .035, seg=4); box('BaseTop', (w - .1, d - .1, .02), (0, 0, .13), 'teakl', 'wood', .008); return .14
def cup(x, y, z, c, s=1): lathe('Cup', [(.03 * s, 0), (.043 * s, .01 * s), (.05 * s, .05 * s), (.05 * s, .1 * s), (.044 * s, .1 * s), (.04 * s, .03 * s)], (x, y, z), c, 'enamel', 40); tube('CupEar', arc((x + .05 * s, y, z + .055 * s), .028 * s, -80, 80, 12), .008 * s, c, 'enamel', 12)
def social():
    z = plinth(); M = at(-.5, .1, z + .56, math.radians(-10), 0, math.radians(8))
    rplate('Body', .66, 1.0, .05, .08, 'ink', 'enamel', M, .012, 10); decal('Screen', 'feed', .61, .915, M @ at(0, -.002, 0), True, .055, 10); cyl('Foot', .2, .03, (-.5, .18, z + .015), 'brass', 'brass', seg=48)
    for k, (x, y, r_) in enumerate(((.12, .06, .1), (.42, .16, -.06), (.72, .06, -.14))):
        L = at(x + .06, y, z + .25 + (.1 if k == 1 else 0), math.radians(-12), 0, r_); rplate('Card', .34, .4, .012, .015, 'white', 'matte', L, .003); decal('Pic', f'photo{[1, 2, 3][k]}', .29, .29, L @ at(0, -.0015, .03), True)
        if k == 1: box('CardFoot', (.26, .14, .1), (x + .06, y + .06, z + .05), 'teakl', 'wood', .01)
    cup(.3, -.3, z, 'blue', 2.0)
def search():
    z = plinth(); prof = [(.004, 0), (.05, .1), (.13, .25), (.2, .42), (.225, .54), (.205, .66), (.14, .75), (.06, .79), (.01, .8)]
    M = at(-.52, .1, z + .21, math.radians(-68), 0, .12); rplate('Map', .95, .8, .03, .04, 'paper', 'matte', M @ at(0, 0, -.1)); 
    for (a, b_, w, h) in ((-.3, .1, .22, .16), (.02, .14, .26, .12), (.32, .1, .2, .2), (-.3, -.25, .22, .26), (.04, -.22, .22, .2), (.33, -.28, .18, .22)): rplate('Block', w, h, .03, .015, random.choice(['mint', 'mint', 'plaster']), 'matte', M @ at(a, -.03, b_ - .1), .004)
    lathe('Pin', prof, (-.42, .06, z + .15), 'terra', 'enamel', 56); o = cyl('PinDot', .1, .09, (-.42, -.13, z + .69), 'cream', 'matte', seg=40, rot=(math.pi / 2, 0, 0), vary=0)
    ring('Lens', (.42, -.05, z + .5), .27, .04, plane='xz', n=64, seg=16); o = cyl('Glass', .25, .012, (.42, -.05, z + .5), 'mint', 'enamel', seg=48, rot=(math.pi / 2, 0, 0)); tube('Handle', [(.62, -.05, z + .3), (.86, -.05, z + .06)], .05, 'teakd', 'wood', 16)
    for k in range(4): cyl('Coin', .11, .035, (.12, -.36, z + .018 + k * .037), 'brass', 'brass', seg=40)
def page():
    z = plinth(); M = at(-.28, .12, z + .52, math.radians(-10), 0, math.radians(6)); rplate('Win', 1.16, .95, .05, .05, 'deep', 'enamel', M, .01, 8); decal('Pg', 'page', 1.1, .894, M @ at(0, -.002, 0), True, .035, 8); box('Stand', (.6, .24, .03), (-.28, .2, z + .015), 'brass', 'brass', .01)
    for k, (x, y, r_) in enumerate(((.62, .1, -.25), (.74, -.2, -.12))): L = at(x, y, z + .2, math.radians(-14), 0, r_); rplate('Env', .5, .335, .03, .015, 'paper', 'matte', L, .005); decal('EnvF', 'mail', .49, .3267, L @ at(0, -.002, 0), True)
FN = {'social': social, 'search': search, 'page': page}
for n in ONLY:
    for o in list(scene.objects): bpy.data.objects.remove(o)
    use(n); FN[n](); use('L_' + n)
    sun = bpy.data.lights.new('Sun', 'SUN'); sun.energy = 3.4; sun.angle = math.radians(9); sun.color = (1, .92, .8); so = bpy.data.objects.new('Sun', sun); coll(GROUP).objects.link(so); so.rotation_euler = Vector((.6, 1, -.95)).to_track_quat('-Z', 'Y').to_euler()
    g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=8); go = finish('Ground', g, 'cream', 'matte'); go.is_shadow_catcher = True
    w = bpy.data.worlds.get('Sky') or bpy.data.worlds.new('Sky'); scene.world = w; w.use_nodes = True; b = next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND'); b.inputs[0].default_value = (.93, .95, 1, 1); b.inputs[1].default_value = .8
    cam = bpy.data.cameras.new('Cam'); cam.lens_unit = 'FOV'; cam.angle = math.radians(24); co = bpy.data.objects.new('Cam', cam); coll(GROUP).objects.link(co); scene.camera = co; co.location = (1.5, -6.6, 2.5); co.rotation_euler = (Vector((0, 0, .58)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.engine = 'CYCLES'; scene.cycles.device = 'CPU'; scene.cycles.samples = SAMP; scene.cycles.use_denoising = True; scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Medium High Contrast'; scene.render.film_transparent = True; scene.render.image_settings.file_format = 'PNG'; scene.render.image_settings.color_mode = 'RGBA'; scene.render.resolution_x, scene.render.resolution_y = 1000, 750
    scene.render.filepath = os.path.join(DIR, 'build-' + n + '.png'); bpy.ops.render.render(write_still=True)
