"""Three small objects for "What we can build": the idea workshop, tool advice, and a better process.
Run:  blender -b --factory-startup -P 5_objects.py -- <out dir> <Fraunces.ttf> <samples> [workshop|advice|process ...]
"""
import os, sys
HOME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../home-shop/scripts/1_build_shop.py')).read()
def part(a, b): return HOME[HOME.index(a):HOME.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET'))
DESK = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../product-desk/scripts/1_build_desk.py')).read(); exec(DESK[DESK.index('def pencil('):DESK.index('tip = NM')])
ARGS = sys.argv[sys.argv.index('--') + 1:]; DIR = ARGS[0]; SAMP = int(ARGS[2]); ONLY = ARGS[3:] or ['workshop', 'advice', 'process']
def plinth(w=2.3, d=1.1): box('Base', (w, d, .12), (0, 0, .06), 'teak', 'wood', .035, seg=4); box('BaseTop', (w - .1, d - .1, .02), (0, 0, .13), 'teakl', 'wood', .008); return .14
rad = math.radians
def put(o, M): o.matrix_world = M; return o                                        # place something modelled around the origin
def lean(x, y, z, h, d, tilt, rz): return at(x, y, z + d * math.sin(rad(tilt)), -rad(tilt), 0, rad(rz)) @ at(0, 0, h / 2)      # plate leaning back, bottom edge resting at height z
def stand(F, w, d, h, y, lip, c='brass', m='brass'):                                 # foot bar with a small lip in front that stops the plate sliding off
    put(box('Foot', (w, d, h), (0, 0, 0), c, m, .01, seg=3), F @ at(0, y, h / 2)); put(box('Lip', (lip, .02, h + .025), (0, 0, 0), 'brass', 'brass', .006, seg=2), F @ at(0, -.028, (h + .025) / 2))
def prop(F, x, y0, h, d, t, tilt=8, r=.014):                                       # rod from the foot (top at h) to the back of a plate d thick, t up its back
    a = rad(tilt); put(tube('Prop', [(x, y0, h - .005), (x, d * math.cos(a) + t * math.sin(a) + r - .001, h + t * math.cos(a))], r, seg=14), F)
def workshop():
    z = plinth(); W = 1.1; H = W * 380 / 500; F = at(-.44, .04, z, 0, 0, rad(8)); B = F @ lean(0, 0, .03, H + .1, .05, 8, 0)      # the idea, drawn on paper and pinned to a teak board
    rplate('IdeaBoard', W + .1, H + .1, .05, .05, 'teak', 'wood', B, .012, 8); rplate('IdeaPaper', W + .012, H + .012, .008, .008, 'paper', 'matte', B @ at(0, -.01, 0), .001); decal('Idea', 'wf', W, H, B @ at(0, -.012, 0), False, .006)
    for sg, c in ((-1, 'terra'), (1, 'amber')): put(cyl('Pin', .015, .016, (0, 0, 0), c, 'enamel', seg=32, bev=.003, vary=0), B @ at(sg * (W / 2 - .022), -.018, H / 2 - .022, math.pi / 2))
    stand(F, .72, .3, .03, .11, .5)
    for sg in (-1, 1): prop(F, sg * .25, .23, .03, .05, .42)
    # what must be there and what can wait, on a card of their own
    F = at(.5, .06, z, 0, 0, rad(10)); P = F @ lean(0, 0, .03, .76, .05, 8, 0); rplate('NoteCard', .42, .76, .05, .045, 'deep', 'enamel', P, .012, 8); stand(F, .3, .3, .03, .11, .18); prop(F, 0, .23, .03, .05, .4)
    for k, (h, r_, c) in enumerate(((.175, .025, '#FFD98A'), (-.165, -.025, '#F6B7A2'))):
        L = P @ at(0, -.008, h, 0, r_, 0); rplate('Note', .32, .32, .006, .006, lin(c), 'matte', L, 0); decal('NoteFace', f'note{k}', .316, .316, L @ at(0, -.002, 0), False, .005)
        put(cyl('NotePin', .014, .016, (0, 0, 0), ('terra', 'green')[k], 'enamel', seg=32, bev=.003, vary=0), L @ at(0, -.008, .138, math.pi / 2))
    # pencil in a terracotta cup: its end stands on the cup's floor and its side rests on the rim
    x, y, a, L = .9, -.14, rad(14), .6; lathe('Cup', [(.076, 0), (.095, .24), (.083, .24), (.066, .02)], (x, y, z), 'terra', 'enamel', 48); ring('CupBand', (x, y, z + .12), .0855, .007, 'brass', 'brass', 'xy', 56, 10)
    d = Vector((math.sin(a), 0, math.cos(a))); pencil('Pencil', Vector((x - .0085, y, z + .0265)) + d * L, -d, L, .036)
def advice():
    z = plinth(); W = 1.06; H = W * 340 / 640; F = at(-.5, .04, z, 0, 0, rad(8)); T = F @ lean(0, 0, .06, H + .08, .05, 8, 0)      # tablet: the choices side by side
    rplate('Tablet', W + .08, H + .08, .05, .055, 'deep', 'enamel', T, .012, 8); decal('Compare', 'cmp', W, H, T @ at(0, -.002, 0), True, .03, 8); stand(F, .72, .32, .06, .12, .5, 'teakl', 'wood')
    for sg in (-1, 1): prop(F, sg * .25, .24, .06, .05, .34)
    # brass scale: S is the middle of its foot, the beam turns about a pin at height P
    S = at(.62, -.02, z, 0, 0, rad(8)); P, A, D, q = .8, .28, .46, rad(16); B = S @ at(0, 0, P, 0, -q)
    put(box('ScaleBase', (.36, .3, .05), (0, 0, 0), 'teak', 'wood', .016, seg=3), S @ at(0, .05, .025)); put(box('ScaleStep', (.24, .2, .03), (0, 0, 0), 'teakl', 'wood', .008, seg=2), S @ at(0, .05, .065))
    lathe('Pillar', [(.07, .079), (.065, .095), (.03, .125), (.024, .2), (.02, .74), (.028, .77), (.026, .84), (.018, .86)], (0, 0, 0), 'brass', 'brass', 40, S @ at(0, .05, 0)); ball('PillarTop', .03, tuple(S @ Vector((0, .05, .88))), 'brass', 'brass', 3)
    put(tube('Beam', [(-A, 0, 0), (-A / 2, 0, .015), (0, 0, .025), (A / 2, 0, .015), (A, 0, 0)], .014, seg=14), B); put(cyl('Hub', .038, .06, (0, 0, 0), 'brass', 'brass', seg=40), B @ at(0, .012, 0, math.pi / 2)); put(prism('Needle', [(-.013, -.02), (.013, -.02), (0, -.17)], -.024, -.015, 'terra', 'enamel'), B)
    for sg, s, h, c in ((-1, .16, .2, 'terra'), (1, .085, .085, 'green')):            # the left side hangs lower; the block stands on the flat floor of its pan, between the three cords
        N = S @ at(sg * A * math.cos(q), 0, P + sg * A * math.sin(q)); K = N @ at(0, 0, -D); put(ball('BeamEnd', .022, (0, 0, 0), 'brass', 'brass', 3), N)
        for t in (90, 210, 330): put(tube('Cord', [(0, 0, -.012), (.165 * math.cos(rad(t)), .165 * math.sin(rad(t)), .006 - D)], .005, seg=10), N)
        lathe('Pan', [(.05, -.03), (.12, -.025), (.16, 0), (.17, 0), (.17, .008), (.158, .008), (.118, -.015)], (0, 0, 0), 'brass', 'brass', 56, K); put(box('Block', (s, s, h), (0, 0, 0), c, 'enamel', .022, seg=4, vary=0), K @ at(0, 0, h / 2 - .015))
def gear(name, N, p, M, hub):                                                        # N teeth about a circle of radius p, standing in local XZ
    s = 2 * math.pi / N; o = put(prism(name, [(r * math.cos((k + f) * s), r * math.sin((k + f) * s)) for k in range(N) for r, f in ((p - .021, -.3), (p + .018, -.13), (p + .018, .13), (p - .021, .3))], -.035, .035, 'brass', 'brass'), M)
    b = o.modifiers.new('Soft', 'BEVEL'); b.width = .004; b.segments = 2; b.limit_method = 'ANGLE'
    put(ring('GearRing', (0, -.035, 0), p * .66, .005, n=56, seg=10), M); put(cyl('GearHub', p * .3, .09, (0, 0, 0), hub, 'enamel', seg=40, vary=0), M @ at(0, 0, 0, math.pi / 2))
def process():
    z = plinth(); F = at(0, .1, z, 0, 0, rad(6)); W = 1.8; U = W / 1150; H = 480 * U; B = F @ lean(0, 0, .1, H + .1, .06, 4, 0)
    for sg in (-1, 1):
        G = F @ at(sg * .62, 0, 0); put(box('BoardFoot', (.13, .46, .1), (0, 0, 0), 'teakl', 'wood', .014, seg=3), G @ at(0, .08, .05)); prop(G, 0, .26, .1, .06, .5, 4, .016)
        put(box('BoardStop', (.09, .022, .032), (0, 0, 0), 'brass', 'brass', .006, seg=2), G @ at(0, -.016, .115))
    rplate('BoardFrame', W + .1, H + .1, .06, .045, 'teak', 'wood', B, .012, 8); rplate('BoardIn', W + .03, H + .03, .02, .02, 'deep', 'enamel', B @ at(0, -.008, 0), .003, 5); decal('Flow', 'flow', W, H, B @ at(0, -.01, 0), True, .012); decal('Title', 'flow2', W, 92 * U, B @ at(0, -.012, 194 * U), True, .012)
    for key, w, i in (('st0', 206, 0), ('form', 640, 2), ('st4', 206, 4)):
        L = B @ at((129 + i * 223 - 575) * U, -.03, (240 - 286) * U); rplate('Step', (w + 4) * U, 244 * U, .018, .016, 'paper', 'enamel', L, .002, 5); decal('StepFace', key, w * U, 240 * U, L @ at(0, -.002, 0), True, .0135)
    # two gears in mesh, each standing on its lowest tooth; the angles and heights were solved together, so change them together
    gear('GearBig', 12, .132, F @ at(.6, -.3, .15), 'green'); gear('GearSmall', 8, .088, F @ at(.6 + .2177, -.3, .1063, 0, -rad(39.15)), 'terra')
FN = {'workshop': workshop, 'advice': advice, 'process': process}
for n in ONLY:
    for o in list(scene.objects): bpy.data.objects.remove(o)
    use(n); FN[n](); use('L_' + n)
    sun = bpy.data.lights.new('Sun', 'SUN'); sun.energy = 3.4; sun.angle = math.radians(9); sun.color = (1, .92, .8); so = bpy.data.objects.new('Sun', sun); coll(GROUP).objects.link(so); so.rotation_euler = Vector((.6, 1, -.95)).to_track_quat('-Z', 'Y').to_euler()
    g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=8); go = finish('Ground', g, 'cream', 'matte'); go.is_shadow_catcher = True
    w = bpy.data.worlds.get('Sky') or bpy.data.worlds.new('Sky'); scene.world = w; w.use_nodes = True; b = next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND'); b.inputs[0].default_value = (.93, .95, 1, 1); b.inputs[1].default_value = .8
    cam = bpy.data.cameras.new('Cam'); cam.lens_unit = 'FOV'; cam.angle = math.radians(24); co = bpy.data.objects.new('Cam', cam); coll(GROUP).objects.link(co); scene.camera = co; co.location = (1.5, -6.6, 2.5); co.rotation_euler = (Vector((0, 0, .58)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    scene.render.engine = 'CYCLES'; scene.cycles.device = 'CPU'; scene.cycles.samples = SAMP; scene.cycles.use_denoising = True; scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Medium High Contrast'; scene.render.film_transparent = True; scene.render.image_settings.file_format = 'PNG'; scene.render.image_settings.color_mode = 'RGBA'; scene.render.resolution_x, scene.render.resolution_y = 1000, 750
    scene.render.filepath = os.path.join(DIR, 'build-' + n + '.png'); bpy.ops.render.render(write_still=True)
