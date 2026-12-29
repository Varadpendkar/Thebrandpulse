"""Three small objects for "What we can build": the sales pipeline, one inbox, and follow-ups.
Run:  blender -b --factory-startup -P 5_objects.py -- <out dir> <Fraunces.ttf> <samples> [pipeline|inbox|followup ...]
"""
import os, sys
HOME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../home-shop/scripts/1_build_shop.py')).read()
def part(a, b): return HOME[HOME.index(a):HOME.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET'))
ARGS = sys.argv[sys.argv.index('--') + 1:]; DIR = ARGS[0]; SAMP = int(ARGS[2]); ONLY = ARGS[3:] or ['pipeline', 'inbox', 'followup']
def plinth(w=2.3, d=1.1): box('Base', (w, d, .12), (0, 0, .06), 'teak', 'wood', .035, seg=4); box('BaseTop', (w - .1, d - .1, .02), (0, 0, .13), 'teakl', 'wood', .008); return .14
rad = math.radians
def put(o, M): o.matrix_world = M; return o                                        # place something modelled around the origin
def lean(x, y, z, h, d, tilt, rz): return at(x, y, z + d * math.sin(rad(tilt)), -rad(tilt), 0, rad(rz)) @ at(0, 0, h / 2)      # plate leaning back, bottom edge resting at height z
def stand(F, w, d, h, y, lip, c='brass', m='brass'):                                 # foot bar with a small lip in front that stops the plate sliding off
    put(box('Foot', (w, d, h), (0, 0, 0), c, m, .01, seg=3), F @ at(0, y, h / 2)); put(box('Lip', (lip, .02, h + .025), (0, 0, 0), 'brass', 'brass', .006, seg=2), F @ at(0, -.028, (h + .025) / 2))
def prop(F, x, y0, h, d, t, tilt=8, r=.014):                                       # rod from the foot (top at h) to the back of a plate d thick, t up its back
    a = rad(tilt); put(tube('Prop', [(x, y0, h - .005), (x, d * math.cos(a) + t * math.sin(a) + r - .001, h + t * math.cos(a))], r, seg=14), F)
def pipeline():
    z = plinth(); F = at(0, -.06, z, 0, 0, rad(6)); W = 1.8; H = W * 560 / 1200; px = W / 1200; B = F @ lean(0, 0, .07, H + .1, .06, 4, 0)
    for sg in (-1, 1):
        G = F @ at(sg * .62, 0, 0); put(box('BoardFoot', (.13, .46, .07), (0, 0, 0), 'teakl', 'wood', .014, seg=3), G @ at(0, .08, .035)); prop(G, 0, .26, .07, .06, .5, 4, .016)
        put(box('BoardStop', (.09, .022, .032), (0, 0, 0), 'brass', 'brass', .006, seg=2), G @ at(0, -.016, .085))
    rplate('BoardFrame', W + .1, H + .1, .06, .045, 'teak', 'wood', B, .012, 8); rplate('BoardIn', W + .03, H + .03, .02, .02, 'deep', 'enamel', B @ at(0, -.008, 0), .003, 5); decal('Pipe', 'pipe', W, H, B @ at(0, -.01, 0), True, .012)
    for c, (key, pin) in enumerate((('deal1', 'terra'), ('deal2', 'amber'), ('deal3', 'blue'), ('deal0won', 'brass'))):      # first row of each column, card thickness .018
        L = B @ at((16 + 140.75 + c * 295.5 - 600) * px, -.03, (280 - 232) * px)
        rplate('Deal', 254 * px, 142 * px, .018, .011, 'paper', 'enamel', L, .002, 5); decal('DealFace', key, 250 * px, 250 * px * 150 / 270, L @ at(0, -.002, 0), True, .009)
        put(cyl('Magnet', .017, .014, (0, 0, 0), pin, 'brass' if pin == 'brass' else 'enamel', seg=32, bev=.003, vary=0), L @ at(102 * px, -.0085, 48 * px, math.pi / 2))
def inbox():
    z = plinth(); F = at(-.42, .04, z, 0, 0, rad(8)); T = F @ lean(0, 0, .03, .92, .05, 8, 0)      # tablet: one customer, every channel
    rplate('Tablet', 1.2, .92, .05, .06, 'deep', 'enamel', T, .012, 8); decal('Timeline', 'tline', 1.12, 1.12 * 390 / 520, T @ at(0, -.002, 0), True, .03, 8)
    stand(F, .72, .3, .03, .11, .5)
    for sg in (-1, 1): prop(F, sg * .25, .23, .03, .05, .42)
    F = at(.66, -.06, z, 0, 0, rad(10)); P = F @ lean(0, 0, .03, .87, .05, 8, 0); pw = .46; u = pw / 360       # phone: the chat itself
    rplate('Phone', .51, .87, .05, .07, 'ink', 'enamel', P, .012, 10); decal('Chat', 'chat', pw, pw * 640 / 360, P @ at(0, -.002, 0), True, .045, 10)
    for k, x, y, c in (('bub0', 18, 136, 'white'), ('bub1', 52, 262, 'green'), ('bub2', 18, 460, 'white')):
        w, h = RECT[k][2] * u, RECT[k][3] * u; L = P @ at(x * u + w / 2 - pw / 2, -.01, (320 - y) * u - h / 2)
        rplate('Bubble', w, h, .006, .022, c, 'enamel', L, 0, 6); decal('BubbleFace', k, w, h, L @ at(0, -.002, 0), True, .022, 6)
    stand(F, .34, .3, .03, .11, .22); prop(F, 0, .23, .03, .05, .4)
def followup():
    z = plinth(); F = at(-.74, 0, z, 0, 0, rad(8)); R = .262                              # brass bell hanging in a brass arch on a teak foot
    put(box('BellFoot', (.64, .26, .05), (0, 0, 0), 'teak', 'wood', .014, seg=3), F @ at(0, 0, .025)); put(tube('Arch', [(R, 0, .045)] + arc((0, 0, .44), R, 0, 180, 28) + [(-R, 0, .045)], .018, seg=16), F)
    for sg in (-1, 1): put(cyl('Collar', .034, .024, (0, 0, 0), 'brass', 'brass', seg=32), F @ at(sg * R, 0, .062))
    put(tube('Stem', [(0, 0, .702), (0, 0, .62)], .011, seg=14), F); lathe('Bell', [(.21, 0), (.205, .025), (.165, .07), (.14, .17), (.105, .25), (.04, .285), (.03, .31)], (0, 0, 0), 'brass', 'brass', 64, F @ at(0, 0, .32))
    ball('Clapper', .045, tuple(F @ Vector((0, 0, .315))), 'terra', 'enamel', 3, vary=0); put(tube('Cord', [(0, 0, .28), (0, 0, .16)], .006, 'terra', 'matte', 10), F); ball('Pull', .028, tuple(F @ Vector((0, 0, .15))), 'amber', 'enamel', 3, vary=0)
    # today's calendar page, clipped to a teak board
    F = at(0, .08, z, 0, 0, rad(8)); B = F @ lean(0, 0, .04, .8, .03, 8, 0); stand(F, .5, .34, .04, .12, .36); prop(F, 0, .25, .04, .03, .42)
    rplate('CalBoard', .68, .8, .03, .05, 'teak', 'wood', B, .006, 8); rplate('CalPages', .62, .705, .01, .012, 'paper', 'matte', B @ at(0, -.012, -.03), .002); decal('Cal', 'cal', .6, .6 * 320 / 280, B @ at(0, -.014, -.03), False, .01)
    put(box('CalClip', (.22, .05, .065), (0, 0, 0), 'brass', 'brass', .014, seg=3), B @ at(0, -.014, .35))
    # open envelope; the note is longer than its picture, so all the words stay above the pocket
    F = at(.74, -.12, z, 0, 0, rad(8)); E = F @ lean(0, 0, .04, .34, .035, 8, 0); stand(F, .4, .26, .04, .08, .28, 'teakl', 'wood'); prop(F, 0, .18, .04, .035, .25)
    rplate('EnvBack', .62, .34, .015, .012, 'deep', 'matte', E @ at(0, .02, 0), .002); put(prism('EnvFlap', [(-.305, .16), (.305, .16), (.29, .23), (.05, .43), (-.05, .43), (-.29, .23)], .022, .032, 'deep'), E)
    put(prism('EnvPocket', [(-.31, -.17), (.31, -.17), (.31, .17), (0, .03), (-.31, .17)], -.008, 0, 'green'), E); put(box('EnvBase', (.61, .036, .012), (0, 0, 0), 'green', 'matte', .001, vary=0), E @ at(0, .0135, -.162))
    for sg in (-1, 1): put(box('EnvSide', (.01, .036, .32), (0, 0, 0), 'green', 'matte', .001, vary=0), E @ at(sg * .302, .0135, 0)); put(tube('EnvSeam', [(sg * .3, -.008, -.16), (0, -.008, .0)], .003, 'deep', 'matte', 8), E)
    put(cyl('Seal', .04, .012, (0, 0, 0), 'amber', 'enamel', seg=40, bev=.003, vary=0), E @ at(0, -.013, 0, math.pi / 2))
    rplate('Note', .54, .675, .008, .012, 'paper', 'matte', E @ at(0, .008, .1975), .001); decal('NoteFace', 'letter', .52, .52 * 220 / 330, E @ at(0, .006, .3535), False, .01)
FN = {'pipeline': pipeline, 'inbox': inbox, 'followup': followup}
for n in ONLY:
    for o in list(scene.objects): bpy.data.objects.remove(o)
    use(n); FN[n](); use('L_' + n)
    sun = bpy.data.lights.new('Sun', 'SUN'); sun.energy = 3.4; sun.angle = math.radians(9); sun.color = (1, .92, .8); so = bpy.data.objects.new('Sun', sun); coll(GROUP).objects.link(so); so.rotation_euler = Vector((.6, 1, -.95)).to_track_quat('-Z', 'Y').to_euler()
    g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=8); go = finish('Ground', g, 'cream', 'matte'); go.is_shadow_catcher = True
    w = bpy.data.worlds.get('Sky') or bpy.data.worlds.new('Sky'); scene.world = w; w.use_nodes = True; b = next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND'); b.inputs[0].default_value = (.93, .95, 1, 1); b.inputs[1].default_value = .8
    cam = bpy.data.cameras.new('Cam'); cam.lens_unit = 'FOV'; cam.angle = math.radians(24); co = bpy.data.objects.new('Cam', cam); coll(GROUP).objects.link(co); scene.camera = co; co.location = (1.5, -6.6, 2.5); co.rotation_euler = (Vector((0, 0, .58)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.engine = 'CYCLES'; scene.cycles.device = 'CPU'; scene.cycles.samples = SAMP; scene.cycles.use_denoising = True; scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Medium High Contrast'; scene.render.film_transparent = True; scene.render.image_settings.file_format = 'PNG'; scene.render.image_settings.color_mode = 'RGBA'; scene.render.resolution_x, scene.render.resolution_y = 1000, 750
    scene.render.filepath = os.path.join(DIR, 'build-' + n + '.png'); bpy.ops.render.render(write_still=True)
