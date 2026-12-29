"""Three small objects for "What we can build": the system, stock and orders, and billing.
Run:  blender -b --factory-startup -P 5_objects.py -- <out dir> <Fraunces.ttf> <samples> [system|stock|billing ...]
"""
import os, sys
HOME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../home-shop/scripts/1_build_shop.py')).read()
def part(a, b): return HOME[HOME.index(a):HOME.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET'))
ARGS = sys.argv[sys.argv.index('--') + 1:]; DIR = ARGS[0]; SAMP = int(ARGS[2]); ONLY = ARGS[3:] or ['system', 'stock', 'billing']
def plinth(w=2.3, d=1.1): box('Base', (w, d, .12), (0, 0, .06), 'teak', 'wood', .035, seg=4); box('BaseTop', (w - .1, d - .1, .02), (0, 0, .13), 'teakl', 'wood', .008); return .14
rad = math.radians
def put(o, M): o.matrix_world = M; return o                                        # place something modelled around the origin
def lean(x, y, z, h, d, tilt, rz): return at(x, y, z + d * math.sin(rad(tilt)), -rad(tilt), 0, rad(rz)) @ at(0, 0, h / 2)      # plate leaning back, bottom edge resting at height z
def system():
    z = plinth(); F = at(-.4, .05, z, 0, 0, rad(8)); S = F @ at(0, 0, .28, -rad(6)) @ at(0, 0, .36)
    rplate('Monitor', 1.28, .72, .05, .06, 'deep', 'enamel', S, .012, 8); decal('Board', 'board1', 1.2, 1.2 * 478 / 900, S @ at(0, -.002, 0), True, .035, 8)
    put(cyl('Foot', .26, .03, (0, 0, 0), 'brass', 'brass', seg=64), F @ at(0, .15, .015)); put(cyl('Neck', .035, .59, (0, 0, 0), 'brass', 'brass', seg=32), F @ at(0, .17, .325)); put(box('Mount', (.22, .08, .16), (0, 0, 0), 'brass', 'brass', .01), S @ at(0, .088, -.06))
    # the same stock on a phone, leaning on its own little brass stand
    F = at(.75, -.05, z, 0, 0, rad(10)); P = lean(.75, -.05, z + .03, .8, .05, 10, 10)
    put(cyl('PhoneFoot', .18, .03, (0, 0, 0), 'brass', 'brass', seg=48), F @ at(0, .09, .015)); put(tube('Prop', [(0, .21, .025), (0, .115, .38)], .014, seg=14), F)
    rplate('Phone', .45, .8, .05, .07, 'ink', 'enamel', P, .012, 10); decal('Mobile', 'mobile', .407, .74, P @ at(0, -.002, 0), True, .05, 10)
def carton(w, d, h, M, c='card'):                                                  # stands on M; the tape is .002 proud of the front and top
    put(box('Carton', (w, d, h), (0, 0, 0), c, 'matte', .014, seg=2, vary=.03), M @ at(0, 0, h / 2)); put(box('Tape', (.08, d + .004, h + .002), (0, 0, 0), 'cardd' if c == 'card' else 'teakl', 'matte', .001, vary=0), M @ at(0, 0, h / 2 + .001))
def stock():
    z = plinth(); A = at(-.55, .05, z, 0, 0, rad(8)); B = at(-.56, .06, z + .46, 0, 0, -rad(4))
    carton(.8, .58, .46, A); carton(.62, .48, .38, B, 'cardd')
    L = A @ at(0, -.297, .23); rplate('Label', .52, .3685, .007, .012, 'paper', 'matte', L, 0); decal('Order', 'plabel', .5, .5 * 230 / 330, L @ at(0, -.002, 0), False, .008)
    for sg in (-1, 1): put(prism('Up', [(-.018, 0), (.018, 0), (.018, .08), (.048, .08), (0, .145), (-.048, .08), (-.018, .08)], -.003, .003, 'terra', 'matte'), B @ at(sg * .19, -.24, .12))
    # barcode scanner: the handle stands in a cream cup, the nose dips towards the cartons and the camera
    x, y = .42, -.12; G = at(x, y, z, 0, 0, rad(32)); H = G @ at(-.07, 0, .5, 0, -rad(12))
    cyl('ScanFoot', .17, .035, (x, y, z + .0175), 'brass', 'brass', seg=48); lathe('ScanCup', [(.095, .034), (.1, .15), (.084, .15), (.08, .06)], (x, y, z), 'cream', 'enamel', 48)
    rplate('Handle', .13, .4, .11, .04, 'green', 'enamel', G @ at(0, -.055, .26), .015, 8); rplate('Head', .44, .18, .16, .07, 'green', 'enamel', H @ at(0, -.08, 0), .02, 8)
    rplate('Bumper', .07, .21, .19, .025, 'deep', 'enamel', H @ at(-.2, -.095, 0), .012, 6); put(box('Window', (.012, .14, .13), (0, 0, 0), 'ink', 'enamel', .003, vary=0), H @ at(-.237, 0, 0)); put(box('Laser', (.006, .11, .016), (0, 0, 0), lin('#FF6A4D'), 'glow_product', .001, vary=0), H @ at(-.2445, 0, 0))
    put(box('Trigger', (.04, .06, .1), (0, 0, 0), 'amber', 'enamel', .012, seg=3, vary=0), G @ at(-.075, 0, .345)); rplate('Badge', .19, .055, .01, .025, 'cream', 'enamel', H @ at(.05, -.084, 0), .002, 6); ball('Light', .013, tuple(H @ Vector((-.1, -.081, 0))), lin('#7CF0B4'), 'glow_product', 3, vary=0)
    for k in range(3): put(box('Grip', (.08, .008, .013), (0, 0, 0), 'deep', 'enamel', .002, vary=0), G @ at(0, -.056, .2 + k * .04))
    # live stock count on a brass post
    N = at(.78, .25, z, 0, 0, rad(8)); K = N @ at(0, 0, .8); rplate('Count', .54, .28, .04, .035, 'ink', 'enamel', K, .008, 8); decal('Count10', 'cnt10', .5, .5 * 130 / 270, K @ at(0, -.002, 0), True, .025, 6)
    put(cyl('CountFoot', .14, .03, (0, 0, 0), 'brass', 'brass', seg=48), N @ at(0, .054, .015)); put(cyl('CountPost', .018, .82, (0, 0, 0), 'brass', 'brass', seg=24), N @ at(0, .054, .435))
def billing():
    z = plinth(); F = at(-.32, 0, z, 0, 0, rad(8)); B = F @ at(0, 0, .285, -rad(7)) @ at(0, 0, .395)
    put(box('Printer', (.78, .56, .3), (0, 0, 0), 'cream', 'enamel', .05, seg=5, vary=0), F @ at(0, 0, .15)); put(box('Band', (.786, .566, .05), (0, 0, 0), 'green', 'enamel', .02, seg=3, vary=0), F @ at(0, 0, .08)); put(box('Slot', (.5, .05, .012), (0, 0, 0), 'ink', 'matte', .003, vary=0), F @ at(0, .005, .297))
    rplate('Bill', .44, .79, .005, .006, 'paper', 'matte', B, 0); decal('BillFace', 'bill', .43, .43 * 640 / 360, B @ at(0, -.002, 0))
    for k in range(6): put(box('Vent', (.014, .008, .07), (0, 0, 0), 'deep', 'matte', .003, vary=0), F @ at(-.3 + k * .036, -.28, .185))
    for bx, c in ((.13, 'amber'), (.22, 'terra')): put(cyl('Button', .03, .024, (0, 0, 0), c, 'enamel', seg=32, vary=0), F @ at(bx, -.286, .185, math.pi / 2))
    ball('Light', .015, tuple(F @ Vector((.3, -.281, .185))), lin('#7CF0B4'), 'glow_product', 3, vary=0)
    # coins: a tall pile, a short pile, and one coin leaning back on the short pile to show its face
    R, H = .14, .036; J = (0, .006, -.004, .005, -.006, .003, -.003, .004); K = at(.72, -.2, z, 0, 0, rad(8))
    for k in range(8): cyl('Coin', R, H, (.34 + J[k], J[-k - 1], z + (k + .5) * H), 'brass', 'brass', seg=56, bev=.005)
    for k in range(4): put(cyl('Coin', R, H, (0, 0, 0), 'brass', 'brass', seg=56, bev=.005), K @ at(0 if k == 3 else J[k], .208, (k + .5) * H))
    Q = K @ lean(0, 0, 0, 2 * R, .03, 15, 0); put(cyl('CoinFace', R, .03, (0, 0, 0), 'brass', 'brass', seg=56, bev=.005), Q @ at(0, .015, 0, math.pi / 2)); put(ring('CoinRim', (0, 0, 0), .115, .005, n=56, seg=10), Q)
    for p in ([(-.046, 0, .066), (.046, 0, .066)], [(-.046, 0, .03), (.046, 0, .03)], [(-.046, 0, .066)] + arc((-.012, 0, .03), .036, 90, -90, 14) + [(-.046, 0, -.006), (.03, 0, -.076)]): put(tube('Rupee', p, .007, 'teakd', 'matte', 10), Q)
FN = {'system': system, 'stock': stock, 'billing': billing}
for n in ONLY:
    for o in list(scene.objects): bpy.data.objects.remove(o)
    use(n); FN[n](); use('L_' + n)
    sun = bpy.data.lights.new('Sun', 'SUN'); sun.energy = 3.4; sun.angle = math.radians(9); sun.color = (1, .92, .8); so = bpy.data.objects.new('Sun', sun); coll(GROUP).objects.link(so); so.rotation_euler = Vector((.6, 1, -.95)).to_track_quat('-Z', 'Y').to_euler()
    g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=8); go = finish('Ground', g, 'cream', 'matte'); go.is_shadow_catcher = True
    w = bpy.data.worlds.get('Sky') or bpy.data.worlds.new('Sky'); scene.world = w; w.use_nodes = True; b = next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND'); b.inputs[0].default_value = (.93, .95, 1, 1); b.inputs[1].default_value = .8
    cam = bpy.data.cameras.new('Cam'); cam.lens_unit = 'FOV'; cam.angle = math.radians(24); co = bpy.data.objects.new('Cam', cam); coll(GROUP).objects.link(co); scene.camera = co; co.location = (1.5, -6.6, 2.5); co.rotation_euler = (Vector((0, 0, .58)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.engine = 'CYCLES'; scene.cycles.device = 'CPU'; scene.cycles.samples = SAMP; scene.cycles.use_denoising = True; scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Medium High Contrast'; scene.render.film_transparent = True; scene.render.image_settings.file_format = 'PNG'; scene.render.image_settings.color_mode = 'RGBA'; scene.render.resolution_x, scene.render.resolution_y = 1000, 750
    scene.render.filepath = os.path.join(DIR, 'build-' + n + '.png'); bpy.ops.render.render(write_still=True)
