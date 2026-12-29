"""Three small objects for "What we can build": websites, web applications, and first versions (MVPs).
Run:  blender -b --factory-startup -P 5_objects.py -- <out dir> <Fraunces.ttf> <samples> [site|app|mvp ...]
"""
import os, sys
HOME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../home-shop/scripts/1_build_shop.py')).read()
def part(a, b): return HOME[HOME.index(a):HOME.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET'))
ARGS = sys.argv[sys.argv.index('--') + 1:]; DIR = ARGS[0]; SAMP = int(ARGS[2]); ONLY = ARGS[3:] or ['site', 'app', 'mvp']
def plinth(w=2.3, d=1.1): box('Base', (w, d, .12), (0, 0, .06), 'teak', 'wood', .035, seg=4); box('BaseTop', (w - .1, d - .1, .02), (0, 0, .13), 'teakl', 'wood', .008); return .14
rad = math.radians
def put(o, M): o.matrix_world = M; return o                                        # place something modelled around the origin
def lean(x, y, z, h, d, tilt, rz): return at(x, y, z + d * math.sin(rad(tilt)), -rad(tilt), 0, rad(rz)) @ at(0, 0, h / 2)      # plate leaning back, bottom edge resting at height z
def site():
    z = plinth(); L = at(-.38, -.09, z, 0, 0, rad(8)); flat = lambda x, y, h: L @ at(x, y, h, -math.pi / 2)
    rplate('Deck', 1.27, .6, .045, .06, 'cream', 'enamel', flat(0, 0, .045), .01, 8); rplate('KeyBed', 1.12, .3, .003, .02, 'deep', 'enamel', flat(0, .085, .048), 0); rplate('Pad', .36, .15, .003, .02, 'plaster', 'matte', flat(0, -.18, .048), 0)
    for r_ in range(3):
        for k in range(12): put(box('Key', (.076, .066, .008), (0, 0, 0), 'terra' if (r_, k) == (1, 11) else 'paper', 'matte', .005, vary=.02), L @ at((k - 5.5) * .09, .195 - r_ * .083, .052))
    put(box('Space', (.44, .05, .008), (0, 0, 0), 'paper', 'matte', .005, vary=0), L @ at(0, -.037, .052))
    S = L @ at(0, .27, .06, -rad(10)) @ at(0, 0, .465)
    rplate('Lid', 1.27, .93, .03, .055, 'deep', 'enamel', S, .009, 8); decal('Site', 'site', 1.2, .8592, S @ at(0, -.002, 0), True, .03, 8)
    for sg in (-1, 1): put(cyl('Hinge', .022, .2, (0, 0, 0), 'brass', 'brass', seg=32), L @ at(sg * .4, .285, .067, 0, math.pi / 2))
    F = at(.75, -.05, z, 0, 0, rad(10)); P = lean(.75, -.05, z + .03, .8, .05, 10, 10)
    put(cyl('Foot', .18, .03, (0, 0, 0), 'brass', 'brass', seg=48), F @ at(0, .09, .015)); put(tube('Prop', [(0, .21, .025), (0, .115, .38)], .014, seg=14), F)
    rplate('Phone', .44, .8, .05, .07, 'ink', 'enamel', P, .012, 10); decal('Mobile', 'mobile', .4, .76, P @ at(0, -.002, 0), True, .055, 10)
def app():
    z = plinth(); F = at(-.4, .05, z, 0, 0, rad(8)); S = F @ at(0, 0, .28, -rad(6)) @ at(0, 0, .34)
    rplate('Monitor', 1.28, .68, .05, .06, 'deep', 'enamel', S, .012, 8); decal('App', 'app', 1.2, .6, S @ at(0, -.002, 0), True, .035, 8)
    put(cyl('Foot', .26, .03, (0, 0, 0), 'brass', 'brass', seg=64), F @ at(0, .15, .015)); put(cyl('Neck', .035, .59, (0, 0, 0), 'brass', 'brass', seg=32), F @ at(0, .17, .325)); put(box('Mount', (.22, .05, .16), (0, 0, 0), 'brass', 'brass', .01), S @ at(0, .073, -.06))
    # login: a padlock, with its key leaning on the lock's right shoulder (everything 1.25 x)
    L = at(.56, -.15, z, 0, 0, rad(6)) @ Matrix.Scale(1.25, 4)
    put(tube('Shackle', [(-.09, .08, .27)] + arc((0, .08, .38), .09, 180, 0, 20) + [(.09, .08, .27)], .022, 'steel', 'brass', 16), L); rplate('Lock', .36, .3, .16, .05, 'brass', 'brass', L @ at(0, 0, .15), .014, 8)
    put(cyl('Hole', .034, .012, (0, 0, 0), 'ink', 'matte', seg=32, vary=0), L @ at(0, -.002, .175, math.pi / 2)); put(box('Slot', (.028, .012, .09), (0, 0, 0), 'ink', 'matte', .003, vary=0), L @ at(0, -.002, .125))
    K = L @ at(.261, .045, .095, 0, -rad(20)); put(ring('Bow', (0, 0, 0), .075, .02, n=48, seg=14), K); put(tube('Shank', [(0, 0, .07), (0, 0, .36)], .019, seg=16), K)
    for s, w in ((.275, .06), (.33, .075)): put(box('Bit', (w, .026, .034), (0, 0, 0), 'brass', 'brass', .005, vary=0), K @ at(.01 + w / 2, 0, s))
def mvp():
    z = plinth(); X, Y, T = -.46, -.05, 8; F = at(X, Y, z, 0, 0, rad(T)); P = lean(X, Y, z, .95, .06, 8, T)
    rplate('Card', .58, .95, .06, .05, 'card', 'matte', P, .008, 6); decal('Proto', 'proto1', .5, .8667, P @ at(0, -.002, 0), True, .02)
    put(prism('CardStand', [(.06, 0), (.4, 0), (.157, .69)], -.03, .03, 'cardd', 'matte', 'x'), F)
    for sg in (-1, 1): put(box('Tape', (.16, .004, .05), (0, 0, 0), 'mari2', 'matte', .001, vary=0), P @ at(sg * .21, -.0045, .395, 0, sg * .75))
    N = P @ at(.38, -.01, .1, 0, .06); rplate('Note', .3, .3, .007, .006, lin('#F6B7A2'), 'matte', N, 0); decal('NoteFace', 'note1', .296, .296, N @ at(0, -.002, 0), True); ball('Pin', .016, tuple(N @ Vector((-.122, -.012, .12))), 'terra', 'enamel', 3, vary=0)
    # the rocket stands on three fins, one of them behind, so the window faces the camera
    x, y = .56, .02; lathe('Rocket', [(.1, .14), (.15, .22), (.178, .34), (.18, .44), (.168, .55), (.145, .64)], (x, y, z), 'cream', 'enamel', 64); lathe('Nose', [(.145, .64), (.112, .73), (.068, .81), (.025, .862), (.004, .872)], (x, y, z), 'terra', 'enamel', 64); lathe('Nozzle', [(.1, .05), (.075, .15)], (x, y, z), 'brass', 'brass', 48); ring('Band', (x, y, z + .64), .146, .012, plane='xy', n=64, seg=12)
    for a in (98, -22, -142): put(prism('Fin', [(.14, .3), (.25, .2), (.29, 0), (.22, 0), (.16, .1), (.09, .15)], -.02, .02, 'green', 'enamel'), at(x, y, z, 0, 0, rad(a)))
    W = at(x, y, z + .45, 0, 0, rad(8)); put(cyl('Window', .065, .03, (0, 0, 0), 'blue', 'enamel', seg=48, vary=0), W @ at(0, -.175, 0, math.pi / 2)); put(ring('Porthole', (0, 0, 0), .066, .015, n=48, seg=14), W @ at(0, -.18, 0))
FN = {'site': site, 'app': app, 'mvp': mvp}
for n in ONLY:
    for o in list(scene.objects): bpy.data.objects.remove(o)
    use(n); FN[n](); use('L_' + n)
    sun = bpy.data.lights.new('Sun', 'SUN'); sun.energy = 3.4; sun.angle = math.radians(9); sun.color = (1, .92, .8); so = bpy.data.objects.new('Sun', sun); coll(GROUP).objects.link(so); so.rotation_euler = Vector((.6, 1, -.95)).to_track_quat('-Z', 'Y').to_euler()
    g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=8); go = finish('Ground', g, 'cream', 'matte'); go.is_shadow_catcher = True
    w = bpy.data.worlds.get('Sky') or bpy.data.worlds.new('Sky'); scene.world = w; w.use_nodes = True; b = next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND'); b.inputs[0].default_value = (.93, .95, 1, 1); b.inputs[1].default_value = .8
    cam = bpy.data.cameras.new('Cam'); cam.lens_unit = 'FOV'; cam.angle = math.radians(24); co = bpy.data.objects.new('Cam', cam); coll(GROUP).objects.link(co); scene.camera = co; co.location = (1.5, -6.6, 2.5); co.rotation_euler = (Vector((0, 0, .58)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.engine = 'CYCLES'; scene.cycles.device = 'CPU'; scene.cycles.samples = SAMP; scene.cycles.use_denoising = True; scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Medium High Contrast'; scene.render.film_transparent = True; scene.render.image_settings.file_format = 'PNG'; scene.render.image_settings.color_mode = 'RGBA'; scene.render.resolution_x, scene.render.resolution_y = 1000, 750
    scene.render.filepath = os.path.join(DIR, 'build-' + n + '.png'); bpy.ops.render.render(write_still=True)
