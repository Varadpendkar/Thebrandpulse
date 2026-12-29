"""BrandPulse home page: one small Pune shop, built entirely from code.
Run:  blender -b --factory-startup -P 1_build_shop.py -- <output.blend> <Fraunces.ttf>
Front of the shop faces -Y. 1 unit = 1 metre. Collections match the areas of the website.
"""
import bpy, bmesh, json, math, os, random, sys
from mathutils import Vector, Matrix, Euler

OUT, FONT = sys.argv[sys.argv.index('--') + 1:][:2]
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------- palette ----------
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)
C = {k: lin(v) for k, v in dict(
    cream='#F3EBDC', plaster='#EFE4D0', green='#1F5C4A', deep='#163F33', mint='#A9C9BA', teak='#9A5F36', teakd='#6E4023',
    teakl='#BD8250', terra='#B9573A', terral='#CC7450', terrad='#97432C', brass='#D9A441', stone='#CFC3B0', stoned='#A99C89',
    road='#7F766B', card='#C99C66', cardd='#B08350', paper='#FBF5E8', amber='#F0A83A', ink='#23282B', rose='#C8624F',
    marigold='#F08A1D', mari2='#F6B32C', leaf='#4E8A4F', leafd='#33693F', blue='#33707A', white='#FFFFFF', steel='#B9BEC0').items()}

# ---------- materials (colour lives in the vertex colours, so few materials are needed) ----------
def material(name, rough, metal=0, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; a.location = (-300, 0)
    nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit:
        nt.links.new(a.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m
MATS = {'matte': material('Matte', .86), 'wood': material('Wood', .52), 'enamel': material('Enamel', .26), 'brass': material('Brass', .27, 1)}
ZONES = ['ai', 'marketing', 'product', 'erp', 'crm', 'consulting']
for z in ZONES: MATS['glow_' + z] = material('Glow_' + z, .5, 0, 2.2)

# printed things (screens, cards, drawings): one picture sheet, see ../decals
DEC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../decals'); RECT = json.load(open(os.path.join(DEC, 'rects.json')))
ATLAS = bpy.data.images.load(os.path.abspath(os.path.join(DEC, 'atlas.png'))); ATLAS.pack()
def decal_mat(name, emit):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    u = nt.nodes.new('ShaderNodeUVMap'); u.uv_map = 'Atlas'; t = nt.nodes.new('ShaderNodeTexImage'); t.image = ATLAS; nt.links.new(u.outputs[0], t.inputs[0]); nt.links.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .7
    if emit: nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m
MATS['paper'] = decal_mat('Decal', 0); MATS['screen'] = decal_mat('DecalGlow', 1.0)

# ---------- helpers ----------
_col = {}
def coll(name):
    if name not in _col:
        _col[name] = bpy.data.collections.new(name); scene.collection.children.link(_col[name])
    return _col[name]
GROUP = 'Building'
def use(g):
    global GROUP; GROUP = g
def finish(name, bm, col, mat, loc=(0, 0, 0), rot=(0, 0, 0), vary=.05):
    me = bpy.data.meshes.new(name); bm.normal_update(); bm.to_mesh(me); bm.free()
    me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(42))
    k = 1 + random.uniform(-vary, vary); c = C[col] if isinstance(col, str) else col
    at = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER')
    for d in at.data: d.color = (*[min(1, x * k) for x in c], 1)
    me.materials.append(MATS[mat])
    o = bpy.data.objects.new(name, me); o.location = loc; o.rotation_euler = rot
    coll(GROUP).objects.link(o); return o
def box(name, size, loc, col, mat='matte', bev=.012, rot=(0, 0, 0), seg=1, vary=.05, nobottom=False):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    b = min(bev, min(size) * .35)
    if b > .0015: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=seg, affect='EDGES', profile=.6)
    if nobottom:
        bm.normal_update(); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -.9], context='FACES')
    return finish(name, bm, col, mat, loc, rot, vary)
def cyl(name, r, h, loc, col, mat='matte', r2=None, seg=16, rot=(0, 0, 0), bev=.006, vary=.05):
    bm = bmesh.new(); r2 = r if r2 is None else r2
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=max(r2, .0004), depth=h)
    if bev and min(r, r2, h) > bev * 2.5:
        e = [e for e in bm.edges if len(e.link_faces) == 2 and any(len(f.verts) > 4 for f in e.link_faces)]
        bmesh.ops.bevel(bm, geom=e, offset=bev, segments=1, affect='EDGES')
    return finish(name, bm, col, mat, loc, rot, vary)
BALL = 0
def ball(name, r, loc, col, mat='matte', sub=1, scale=(1, 1, 1), vary=.08):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r); bmesh.ops.scale(bm, vec=scale, verts=bm.verts)
    o = finish(name, bm, col, mat, loc, (0, 0, random.random() * 6), vary); o.data.set_sharp_from_angle(angle=3.1)
    global BALL; BALL += 1; a = o.data.attributes.new('ball', 'INT', 'FACE'); a.data.foreach_set('value', [BALL] * len(o.data.polygons)); return o
def tube(name, pts, r, col='brass', mat='brass', seg=8, closed=False):
    pts = [Vector(p) for p in pts]; bm = bmesh.new(); rings = []; n = len(pts); up = None
    for i, p in enumerate(pts):
        a = pts[(i - 1) % n] if closed or i else p; b = pts[(i + 1) % n] if closed or i < n - 1 else p
        t = (b - a).normalized()
        if up is None: up = t.orthogonal().normalized()
        up = (up - t * up.dot(t)).normalized(); s = t.cross(up)
        rings.append([bm.verts.new(p + (up * math.cos(q) + s * math.sin(q)) * r) for q in [2 * math.pi * j / seg for j in range(seg)]])
    for i in range(n if closed else n - 1):
        A, B = rings[i], rings[(i + 1) % n]
        for j in range(seg): bm.faces.new((A[j], A[(j + 1) % seg], B[(j + 1) % seg], B[j]))
    if not closed: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return finish(name, bm, col, mat)
def arc(c, r, a0, a1, n, plane='xz'):
    out = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n); u, v = r * math.cos(a), r * math.sin(a)
        out.append((c[0] + u, c[1], c[2] + v) if plane == 'xz' else (c[0], c[1] + u, c[2] + v) if plane == 'yz' else (c[0] + u, c[1] + v, c[2]))
    return out
def ring(name, c, R, r, col='brass', mat='brass', plane='xz', n=24, seg=6):
    return tube(name, arc(c, R, 0, 360 - 360 / n, n - 1, plane), r, col, mat, seg, True)
def prism(name, pts, y0, y1, col, mat='matte', axis='y'):
    bm = bmesh.new(); f = lambda p, y: (p[0], y, p[1]) if axis == 'y' else (y, p[0], p[1])
    A = [bm.verts.new(f(p, y0)) for p in pts]; B = [bm.verts.new(f(p, y1)) for p in pts]; n = len(pts)
    bm.faces.new(A); bm.faces.new(B[::-1])
    for i in range(n): bm.faces.new((A[i], B[i], B[(i + 1) % n], A[(i + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return finish(name, bm, col, mat)
def join(name, objs, origin=None, move=False):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.join(); o = bpy.context.object; o.name = name
    if origin: scene.cursor.location = origin; bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); scene.cursor.location = (0, 0, 0)
    if move: o['move'] = 1
    return o
ID = Matrix.Identity(4)
def at(x, y, z, rx=0, ry=0, rz=0): return Matrix.Translation((x, y, z)) @ Euler((rx, ry, rz)).to_matrix().to_4x4()
def rplate(name, w, h, d, r, col, mat='matte', M=ID, bev=.003, n=5, vary=0):
    '''Rounded plate standing in local XZ, front face at y = 0, thickness d going back.'''
    pts = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for k in range(n + 1): a = math.radians(a0 + 90 * k / n); pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    bm = bmesh.new(); A = [bm.verts.new((x, 0, z)) for x, z in pts]; B = [bm.verts.new((x, d, z)) for x, z in pts]; k = len(pts)
    f0 = bm.faces.new(A[::-1]); f1 = bm.faces.new(B)
    for i in range(k): bm.faces.new((A[i], B[i], B[(i + 1) % k], A[(i + 1) % k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bev: bmesh.ops.bevel(bm, geom=list(set(f0.edges) | set(f1.edges)), offset=bev, segments=2, affect='EDGES')
    o = finish(name, bm, col, mat, vary=vary); o.matrix_world = M; return o
def decal(name, key, w, h, M=ID, glow=False, r=0, n=5):
    '''Printed picture facing local -Y, centred, cut to rounded corners.'''
    R = RECT[key]; pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    if r: pts = [(cx + r * math.cos(math.radians(a0 + 90 * k / n)), cz + r * math.sin(math.radians(a0 + 90 * k / n))) for cx, cz, a0 in ((-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90)) for k in range(n + 1)]
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('Atlas'); f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts])
    for l, (x, z) in zip(f.loops, pts): l[uv].uv = ((R[0] + 1 + (x / w + .5) * (R[2] - 2)) / 2048, 1 - (R[1] + 1 + (.5 - z / h) * (R[3] - 2)) / 2048)
    o = finish(name, bm, 'white', 'screen' if glow else 'paper', vary=0); o.matrix_world = M; return o
def lathe(name, prof, loc, col, mat='enamel', n=28, M=None):
    bm = bmesh.new(); R = [[bm.verts.new((a * math.cos(2 * math.pi * j / n), a * math.sin(2 * math.pi * j / n), b)) for j in range(n)] for a, b in prof]
    for i in range(len(R) - 1):
        for j in range(n): bm.faces.new((R[i][j], R[i][(j + 1) % n], R[i + 1][(j + 1) % n], R[i + 1][j]))
    bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = finish(name, bm, col, mat, loc, vary=0)
    if M: o.matrix_world = M
    return o
def pendant(zone, x, y, top, z, r=.2, col='green'):
    tube(f'{zone}_cord', [(x, y, top), (x, y, z + .16)], .008, 'ink', 'matte', 6)
    cyl(f'{zone}_cap', .035, .06, (x, y, z + .17), 'brass', 'brass', seg=12)
    bm = bmesh.new(); prof = [(.03, .15), (.07, .13), (r * .75, .05), (r, -.02), (r - .012, -.02), (r * .7, .04), (.05, .12)]; n = 36
    R = [[bm.verts.new((a * math.cos(2 * math.pi * j / n), a * math.sin(2 * math.pi * j / n), b)) for j in range(n)] for a, b in prof]
    for i in range(len(R) - 1):
        for j in range(n): bm.faces.new((R[i][j], R[i + 1][j], R[i + 1][(j + 1) % n], R[i][(j + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); finish(f'{zone}_shade', bm, col, 'enamel', (x, y, z))
    ball(f'{zone}_bulb', .055, (x, y, z + .02), lin('#FFDFA0'), 'glow_' + zone, 3, vary=0)

# ================= BASE AND STREET =================
use('Street')
box('Plinth', (8.5, 6.7, .3), (0, -.75, -.27), 'teakd', 'wood', .06, seg=3)
box('PlinthTop', (8.36, 6.56, .1), (0, -.75, -.08), 'teak', 'wood', .02)
tube('PlinthLine', [(-4.26, -4.11, -.27), (4.26, -4.11, -.27), (4.26, 2.61, -.27)], .016)
for i in range(16):
    for j in range(4): box('Road', (.505, .32, .06), (-3.9 + i * .52 + (.0 if j % 2 else .0), -3.78 + j * .335, -.02), 'road', 'matte', .014, vary=.13, nobottom=True)
for i in range(13): box('Kerb', (.62, .13, .15), (-3.84 + i * .64, -2.45, .035), 'stone', 'matte', .02, vary=.06, nobottom=True)
for i in range(16):
    for j in range(2): box('Paving', (.5, .36, .1), (-3.9 + i * .52, -2.19 + j * .375, .02), 'stone', 'matte', .014, vary=.08, nobottom=True)
box('YardL', (.75, 3.5, .06), (-3.78, .1, .0), 'stoned', 'matte', .02); box('YardR', (.75, 3.5, .06), (3.78, .1, .0), 'stoned', 'matte', .02)
box('YardB', (8.3, .7, .06), (0, 2.15, 0), 'stoned', 'matte', .02)
# plants
def plant(x, y, s=1, pot='terra', z=.07):
    cyl('Pot', .13 * s, .26 * s, (x, y, z + .13 * s), pot, 'matte', .17 * s, 16); cyl('PotRim', .185 * s, .04 * s, (x, y, z + .27 * s), pot, 'matte', seg=16)
    for i in range(11):
        a = i * 2.4; h = random.uniform(.16, .5) * s; r = random.uniform(.03, .17) * s
        ball('Leaf', .1 * s, (x + r * math.cos(a), y + r * math.sin(a), z + .28 * s + h), random.choice(['leaf', 'leafd']), 'matte', 1, (1, 1, .8), .15)
plant(-3.72, -1.75, 1.15); plant(-3.8, -1.2, .8, 'blue'); plant(3.78, -1.5, 1.2, 'cream'); plant(3.85, .4, .9)
# tulsi planter
box('Tulsi1', (.5, .5, .1), (3.75, -.65, .08), 'terra', 'matte', .02); box('Tulsi2', (.36, .36, .42), (3.75, -.65, .34), 'terral', 'matte', .02); box('Tulsi3', (.46, .46, .08), (3.75, -.65, .59), 'terra', 'matte', .02)
box('TulsiNiche', (.12, .02, .16), (3.75, -.84, .34), 'cream', 'matte', .01)
for i in range(12): ball('TulsiLeaf', .085, (3.75 + random.uniform(-.13, .13), -.65 + random.uniform(-.13, .13), .72 + random.uniform(0, .36)), random.choice(['leaf', 'leafd']), 'matte', 1, vary=.15)
# bicycle
def bicycle(x, y, z):
    W = .29; a, b = (x - .46, y, z + W), (x + .46, y, z + W)
    for c in (a, b):
        ring('Tyre', c, W, .022, 'ink', 'matte', n=28); ring('Rim', c, W - .03, .008, 'steel', 'brass', n=24, seg=5)
        for k in range(8):
            q = math.pi * k / 8; tube('Spoke', [(c[0] - W * .9 * math.cos(q), y, c[2] - W * .9 * math.sin(q)), (c[0] + W * .9 * math.cos(q), y, c[2] + W * .9 * math.sin(q))], .003, 'steel', 'brass', 4)
    s, h, p = (x - .17, y, z + .72), (x + .32, y, z + .76), (x - .04, y, z + .27)
    for q in [(s, p), (p, h), (s, h), (p, a), (s, a), (h, b)]: tube('Frame', q, .017, 'green', 'enamel', 8)
    tube('Bars', [(h[0] - .1, y - .22, h[2] + .12), (h[0] - .02, y - .17, h[2] + .12), (h[0], y - .1, h[2] + .1), (h[0], y + .1, h[2] + .1), (h[0] - .02, y + .17, h[2] + .12), (h[0] - .1, y + .22, h[2] + .12)], .012, 'steel', 'brass'); tube('Stem', [h, (h[0], y, h[2] + .1)], .015, 'steel', 'brass')
    box('Seat', (.24, .13, .05), (s[0], y, s[2] + .06), 'teakd', 'wood', .02); tube('SeatPost', [s, (s[0], y, s[2] + .05)], .014, 'steel', 'brass')
    box('Basket', (.22, .26, .18), (h[0] + .2, y, h[2] + .04), 'teakl', 'wood', .015); ring('Crank', p, .06, .01, 'steel', 'brass', n=14)
bicycle(2.75, -2.12, .07)
# produce crates in front of the counter
for k, (x, c) in enumerate([(-2.75, 'marigold'), (-2.2, 'leaf'), (-1.65, 'rose')]):
    box('Crate', (.48, .36, .2), (x, -1.72, .27), 'teakl', 'wood', .012, rot=(math.radians(14), 0, 0)); box('CrateLeg', (.42, .28, .14), (x, -1.68, .12), 'teakd', 'wood')
    for i in range(12): ball('Fruit', .062, (x - .17 + (i % 4) * .113, -1.83 + (i // 4) * .1, .385 + (i // 4) * .025), c, 'enamel', 2, vary=.16)

# ================= MARKETING (street sign, lamps, paths) =================
use('Zone_Marketing')
def lamppost(x, y):
    cyl('PostBase', .1, .16, (x, y, .13), 'deep', 'enamel', .07, 12); tube('Post', [(x, y, .1), (x, y, 2.05)], .03, 'deep', 'enamel', 10)
    tube('PostArm', [(x, y, 2.05)] + arc((x + .17, y, 2.05), .17, 180, 20, 8), .02, 'deep', 'enamel'); cyl('PostHood', .13, .09, (x + .33, y, 2.08), 'deep', 'enamel', .04, 16); ball('PostBulb', .07, (x + .33, y, 2.01), lin('#FFDFA0'), 'glow_marketing', 2, vary=0)
lamppost(-3.75, -2.62)
# signboard
box('SignFrame', (3.5, .09, .72), (-1.15, -1.46, 2.86), 'brass', 'brass', .02); box('SignBoard', (3.4, .1, .62), (-1.15, -1.475, 2.86), 'green', 'enamel', .015, vary=0)
cu = bpy.data.curves.new('SignText', 'FONT'); cu.body = 'Your Business'; cu.font = bpy.data.fonts.load(FONT); cu.size = .47; cu.extrude = .014; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.resolution_u = 3
to = bpy.data.objects.new('SignText', cu); scene.collection.objects.link(to); bpy.context.view_layer.update()
me = bpy.data.meshes.new_from_object(to.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(to)
bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces); finish('SignLetters', bm, lin('#FFF0CF'), 'glow_marketing', (-1.15, -1.535, 2.86), (math.pi / 2, 0, 0), 0)
for x in (-2.4, -1.15, .1):
    tube('SignLampArm', [(x, -1.45, 3.2)] + arc((x, -1.62, 3.2), .17, 0, 150, 8, 'yz'), .012); cyl('SignLampHood', .085, .1, (x, -1.79, 3.24), 'brass', 'brass', .03, 28, rot=(math.radians(-25), 0, 0)); ball('SignLampBulb', .035, (x, -1.775, 3.19), lin('#FFDFA0'), 'glow_marketing', 2, vary=0)
# three glowing paths that lead to the shop
for path in ([(-3.9, -3.55), (-2.9, -3.45), (-1.9, -3.1), (-1.25, -2.6), (-1.1, -2.1)], [(-.3, -3.85), (-.55, -3.3), (-.8, -2.8), (-1.0, -2.3)], [(3.9, -3.3), (2.6, -3.4), (1.2, -3.2), (.1, -2.75), (-.8, -2.15)]):
    P = [Vector((*p, 0)) for p in path]; L = [(P[i + 1] - P[i]).length for i in range(len(P) - 1)]; n = int(sum(L) / .27)
    for k in range(n):
        d = sum(L) * k / n; i = 0
        while d > L[i]: d -= L[i]; i += 1
        q = P[i].lerp(P[i + 1], d / L[i]); cyl('PathDot', .045, .02, (q.x, q.y, .115 if q.y > -2.55 else .022), lin('#FFC55E'), 'glow_marketing', seg=12, bev=0, vary=0)

# ================= BUILDING =================
use('Building')
F1, F2 = .1, 2.62          # floor heights
box('Foundation', (6.7, 3.5, .12), (0, .1, .03), 'stoned', 'matte', .015)
for i in range(16):
    for j in range(8): box('Tile', (.405, .405, .03), (-3.09 + i * .412, -1.4 + j * .412, .1), 'cream' if (i + j) % 2 else 'terral', 'enamel' if 0 else 'matte', .006, vary=.05, nobottom=True)
def wall(n, s, l, c='plaster'): return box(n, s, l, c, 'matte', .01, vary=.0)
H = 2.38
wall('Back1', (6.7, .12, H), (0, 1.79, .1 + H / 2)); wall('Left1', (.12, 2.0, H), (-3.29, .8, .1 + H / 2)); wall('Right1', (.12, .55, H), (3.29, 1.52, .1 + H / 2)); wall('Part1', (.1, 1.35, H), (.93, 1.08, .1 + H / 2))
for n, s, l in [('DadoB', (6.46, .02, .95), (0, 1.725, .58)), ('DadoL', (.02, 1.98, .95), (-3.225, .8, .58)), ('DadoP1', (.02, 1.33, .95), (.87, 1.08, .58)), ('DadoP2', (.02, 1.33, .95), (.99, 1.08, .58)), ('DadoPF', (.13, .02, .95), (.93, .4, .58))]: box(n, s, l, 'green', 'enamel', .004, vary=0)
box('DadoRailB', (6.46, .035, .035), (0, 1.715, 1.07), 'teak', 'wood', .008); box('DadoRailL', (.035, 1.98, .035), (-3.215, .8, 1.07), 'teak', 'wood', .008)
# slab, beams, columns
box('Slab', (6.86, 3.3, .1), (0, .21, F2 - .07), 'cream', 'matte', .01); box('BeamF', (6.86, .12, .2), (0, -1.4, F2 - .11), 'teak', 'wood', .02); box('BeamR', (.12, 3.2, .2), (3.37, .2, F2 - .11), 'teak', 'wood', .02); box('BeamL', (.12, 3.2, .2), (-3.37, .2, F2 - .11), 'teak', 'wood', .02)
for x in (-3.22, .93, 3.22):
    box('Column', (.15, .15, 2.36), (x, -1.38, 1.3), 'teak', 'wood', .025, seg=2); box('ColBase', (.25, .25, .16), (x, -1.38, .2), 'stone', 'matte', .03); box('ColCap', (.24, .24, .09), (x, -1.38, 2.37), 'teakd', 'wood', .02)
    for s in (-1, 1):
        if abs(x + s * .3) < 3.3: tube('Bracket', arc((x + s * .36, -1.38, 2.08), .3, 90 if s > 0 else 90, 180 if s > 0 else 0, 7), .025, 'teakd', 'wood')
for i in range(22): box('Plank', (.302, 3.0, .035), (-3.2 + i * .305, .17, F2), 'teakl', 'wood', .006, vary=.12, nobottom=True)
H2 = 2.2
wall('Back2', (6.7, .12, H2), (0, 1.79, F2 + H2 / 2)); wall('Left2', (.12, 2.0, H2), (-3.29, .8, F2 + H2 / 2)); wall('Right2', (.12, .55, H2), (3.29, 1.52, F2 + H2 / 2))
box('Dado2B', (6.46, .02, .75), (0, 1.725, F2 + .39), 'mint', 'matte', .004, vary=0); box('Dado2L', (.02, 1.98, .75), (-3.225, .8, F2 + .39), 'mint', 'matte', .004, vary=0); box('Dado2Rail', (6.46, .035, .03), (0, 1.715, F2 + .78), 'teak', 'wood', .008); box('Dado2RailL', (.035, 1.98, .03), (-3.215, .8, F2 + .78), 'teak', 'wood', .008)
for x in (-3.22, 3.22): box('Column2', (.13, .13, 2.15), (x, -1.25, F2 + 1.08), 'teak', 'wood', .022, seg=2)
box('Eave', (6.9, .13, .15), (0, -1.25, F2 + 2.2), 'teak', 'wood', .02)
# balcony rail
tube('Rail', [(-3.15, -1.27, F2 + .5), (3.15, -1.27, F2 + .5)], .02); tube('Rail2', [(-3.15, -1.27, F2 + .1), (3.15, -1.27, F2 + .1)], .011)
for i in range(29): tube('Baluster', [(-3.08 + i * .22, -1.27, F2 + .02), (-3.08 + i * .22, -1.27, F2 + .5)], .008, seg=6)
# windows
for x in (-.1, 2.15):
    box('WinPane', (.8, .02, .95), (x, 1.715, F2 + 1.35), lin('#BFD9DC'), 'enamel', .004, vary=0); 
    for s, l in [((.94, .07, .07), (x, 1.7, F2 + 1.86)), ((1.0, .12, .06), (x, 1.68, F2 + .85)), ((.07, .07, 1.0), (x - .43, 1.7, F2 + 1.35)), ((.07, .07, 1.0), (x + .43, 1.7, F2 + 1.35)), ((.035, .04, .95), (x, 1.7, F2 + 1.35)), ((.8, .04, .035), (x, 1.7, F2 + 1.45))]: box('WinFrame', s, l, 'teak', 'wood', .01)
    for s in (-1, 1):
        box('Shutter', (.36, .035, 1.0), (x + s * .66, 1.69, F2 + 1.35), 'green', 'enamel', .008)
        for k in range(7): box('Louvre', (.28, .03, .03), (x + s * .66, 1.668, F2 + .97 + k * .127), 'green', 'enamel', .006)
# roof: tiled on the left, open rafters on the right
ry0, rz0, ry1, rz1 = -1.72, F2 + 2.12, .25, F2 + 3.08; sl = math.atan2(rz1 - rz0, ry1 - ry0); ln = math.hypot(ry1 - ry0, rz1 - rz0)
prism('Gable', [(-1.2, F2 + 2.2), (1.85, F2 + 2.2), (1.85, F2 + 2.32), (.25, F2 + 3.02)], -3.35, -3.23, 'plaster', axis='x')
for i in range(12): box('Rafter', (.08, ln, .1), (-3.3 + i * .6, (ry0 + ry1) / 2, (rz0 + rz1) / 2 - .06), 'teak', 'wood', .012, rot=(sl, 0, 0))
for i in range(12): box('RafterB', (.08, 1.95, .1), (-3.3 + i * .6, 1.15, (rz1 + F2 + 2.2) / 2 - .02), 'teak', 'wood', .012, rot=(-math.atan2(.88, 1.7), 0, 0))
for k in range(5): box('Batten', (7.1, .05, .035), (0, ry0 + (ry1 - ry0) * (k + .5) / 5, rz0 + (rz1 - rz0) * (k + .5) / 5 + .005), 'teakl', 'wood', .006, rot=(sl, 0, 0))
box('Ridge', (7.1, .1, .14), (0, .25, rz1 - .02), 'teakd', 'wood', .015)
def tile(x, t):
    bm = bmesh.new(); n = 6; R0, R1, L, th = .118, .1, .29, .022
    def rg(y, R): return [bm.verts.new((R * math.cos(math.pi * j / n), y, R * .8 * math.sin(math.pi * j / n))) for j in range(n + 1)]
    A, B, D = rg(-L / 2, R0), rg(L / 2, R1), rg(-L / 2, R0 - th)
    for j in range(n): bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])); bm.faces.new((D[j + 1], D[j], A[j], A[j + 1])) if 0 else bm.faces.new((A[j + 1], A[j], D[j], D[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    y = ry0 + (ry1 - ry0) * t; z = rz0 + (rz1 - rz0) * t
    finish('RoofTile', bm, random.choice(['terra', 'terra', 'terral', 'terrad']), 'matte', (x, y, z + .055), (sl + .05, 0, random.uniform(-.02, .02)), .1)
bm_ = box('RoofBoard', (7.0, ln - .06, .03), (0, (ry0 + ry1) / 2, (rz0 + rz1) / 2 + .03), 'terrad', 'matte', .004, rot=(sl, 0, 0))
for i in range(34):
    for k in range(9): tile(-3.5 + i * .212, (k + .35) / 9)
for i in range(26): cyl('RidgeCap', .1, .3, (-3.42 + i * .2735, .25, rz1 + .1), random.choice(['terra', 'terral']), 'matte', .088, 14, rot=(0, math.pi / 2, 0), bev=0)
for x in (-3.6, 3.6):                                        # barge boards and finials at both ends
    box('Barge', (.05, ln + .1, .17), (x, (ry0 + ry1) / 2, (rz0 + rz1) / 2 + .02), 'teakd', 'wood', .012, rot=(sl, 0, 0)); box('BargeB', (.05, 1.98, .17), (x, 1.15, (rz1 + F2 + 2.2) / 2 + .02), 'teakd', 'wood', .012, rot=(-math.atan2(.88, 1.7), 0, 0))
    cyl('Finial', .045, .1, (x, .25, rz1 + .14), 'brass', 'brass', seg=16); ball('FinialBall', .06, (x, .25, rz1 + .24), 'brass', 'brass', 2)
prism('GableR', [(-1.2, F2 + 2.2), (1.85, F2 + 2.2), (1.85, F2 + 2.32), (.25, F2 + 3.02)], 3.23, 3.35, 'plaster', axis='x')
tube('Gutter', [(-3.6, ry0 - .06, rz0 - .02), (3.6, ry0 - .06, rz0 - .02)], .035, 'deep', 'enamel')
box('RoofBack', (7.1, 2.0, .05), (0, 1.17, (rz1 + F2 + 2.2) / 2 + .05), 'terra', 'matte', .006, rot=(-math.atan2(.88, 1.7), 0, 0))
# awning over the counter
for i in range(13):
    x = -3.02 + i * .298; c = 'green' if i % 2 == 0 else 'paper'
    prism('Awning', [(-1.47, 2.48), (-1.8, 2.37), (-1.8, 2.345), (-1.47, 2.455)], x - .149, x + .149, c, 'matte', axis='x')
    prism('Scallop', [(x - .149, 2.36)] + [(x + .149 * math.cos(math.radians(a)), 2.29 - .07 * math.sin(math.radians(a))) for a in range(180, -1, -30)] + [(x + .149, 2.36)], -1.805, -1.79, c, 'matte')
for x in (-3.1, .62): tube('AwningRod', [(x, -1.45, 2.2), (x, -1.78, 2.35)], .012)
# marigold garland between the columns
for (x0, x1, z) in [(.98, 3.17, 2.32)]:
    for s in range(3):
        a, b = x0 + (x1 - x0) * s / 3, x0 + (x1 - x0) * (s + 1) / 3
        for k in range(13): t = k / 12; ball('Marigold', .038, (a + (b - a) * t, -1.47, z - .17 * 4 * t * (1 - t)), 'marigold' if k % 3 else 'mari2', 'matte', 2, vary=.12)
        for k in range(4): ball('MarigoldDrop', .034, (b if s < 2 else a, -1.47, z - .05 - k * .065), 'mari2' if k % 2 else 'marigold', 'matte', 1, vary=.12)
# brass line that joins all six areas
tube('BrassLine', [(.93, -1.5, 2.3), (.93, -1.5, F2 + .06), (-3.1, -1.34, F2 + .06)], .014, seg=8); tube('BrassLine2', [(.93, -1.5, F2 + .06), (3.1, -1.34, F2 + .06)], .014)

# ================= AI SOLUTIONS (counter) =================
use('Zone_AI')
box('CounterBody', (2.9, .52, .84), (-1.25, -.72, .54), 'teak', 'wood', .015); box('CounterTop', (3.08, .68, .07), (-1.25, -.72, .99), 'teakd', 'wood', .02, seg=2); box('CounterFoot', (2.94, .56, .1), (-1.25, -.72, .17), 'teakd', 'wood')
for i in range(5): box('Panel', (.47, .03, .56), (-2.39 + i * .57, -.985, .57), 'teakl', 'wood', .02); box('PanelIn', (.33, .02, .42), (-2.39 + i * .57, -1.003, .57), 'green', 'enamel', .012)
# the assistant: a robot shopkeeper
bx, by, bz = -1.22, -.17, .55
box('BotHip', (.34, .24, .3), (bx, by, bz + .1), 'deep', 'enamel', .05, seg=3)
box('BotBody', (.56, .36, .52), (bx, by, bz + .52), 'green', 'enamel', .11, seg=5, vary=0); ring('BotCollar', (bx, by, bz + .785), .13, .022, plane='xy', n=32, seg=8)
box('BotApron', (.4, .02, .3), (bx, by - .185, bz + .47), 'cream', 'matte', .008, vary=0)
rplate('BadgeRim', .25, .175, .03, .035, 'brass', 'brass', at(bx, by - .215, bz + .6)); decal('Badge', 'badge', .225, .15, at(bx, by - .217, bz + .6), True, .026)
head = [box('BotHead', (.62, .42, .44), (bx, by, bz + 1.06), 'cream', 'enamel', .13, seg=6, vary=0), cyl('neck', .085, .1, (bx, by, bz + .82), 'brass', 'brass', seg=24), rplate('visor', .5, .32, .03, .1, 'deep', 'enamel', at(bx, by - .232, bz + 1.06), .008, 8), decal('face', 'face', .45, .275, at(bx, by - .2335, bz + 1.06), True, .08, 8)]
for sg in (-1, 1): head += [cyl('ear', .1, .05, (bx + sg * .325, by, bz + 1.06), 'green', 'enamel', seg=28, rot=(0, math.pi / 2, 0)), cyl('earb', .055, .05, (bx + sg * .35, by, bz + 1.06), 'brass', 'brass', seg=24, rot=(0, math.pi / 2, 0))]
head += [tube('ant', [(bx, by, bz + 1.27), (bx, by, bz + 1.4)], .012), ball('antb', .045, (bx, by, bz + 1.43), lin('#FFC55E'), 'glow_ai', 3, vary=0)]
join('Bot_Head', head, (bx, by, bz + .8), True)
def arm(name, sg, elbow, hand):
    sh = (bx + sg * .31, by - .02, bz + .68); P = [ball('sh', .085, sh, 'brass', 'brass', 3), tube('up', [sh, elbow], .05, 'cream', 'enamel', 14), ball('el', .062, elbow, 'brass', 'brass', 2), tube('lo', [elbow, hand], .045, 'cream', 'enamel', 14), ball('ha', .075, hand, 'green', 'enamel', 3)]
    f = Vector(hand); d = (f - Vector(elbow)).normalized()
    for k in (-1, 0, 1): P.append(tube('fi', [f + d * .04 + Vector((k * .035, 0, 0)), f + d * .115 + Vector((k * .05, 0, 0))], .018, 'green', 'enamel', 8))
    join(name, P, sh, True)
arm('Bot_ArmL', -1, (bx - .5, by - .14, bz + .52), (bx - .4, by - .4, bz + .49)); arm('Bot_ArmR', 1, (bx + .5, by - .12, bz + .55), (bx + .58, by - .28, bz + .8))
# chat bubbles: questions from customers on the left, answers on the right
def bubble(name, key, w, h, x, y, z, col, side):
    M = at(x, y, z); b = rplate('b', w, h, .035, .06, lin(col), 'glow_ai', M, .006, 6)
    t = prism('t', [(side * (w / 2 - .06), -h / 2 + .06), (side * (w / 2 - .2), -h / 2 + .01), (side * (w / 2 - .04), -h / 2 - .1)], .004, .03, lin(col), 'glow_ai'); t.matrix_world = M
    o = join(name, [b, t, decal('d', key, w - .05, h - .04, M @ at(0, -.0015, 0), True, .045)], (x + side * w * .4, y, z - h / 2), True); o['bubble'] = 1
for k in range(3): bubble(f'Bubble_Q{k}', f'q{k}', .8, .3, -2.12, -.95, 1.7, '#FBF5E8', -1); bubble(f'Bubble_A{k}', f'a{k}', .86, .3, -.3, -.95, 1.72, '#F0A83A' if k == 2 else '#2A8A6C', -1)
mx, my, mz = -1.2, -.72, 1.025
rplate('TabletBody', .4, .27, .02, .02, 'ink', 'enamel', at(mx - .55, my - .1, mz + .15, math.radians(-18), 0, .15)); decal('TabletFace', 'pipe', .365, .232, at(mx - .5496, my - .1025, mz + .15, math.radians(-18), 0, .15), True); box('TabletFoot', (.14, .1, .02), (mx - .56, my - .02, mz + .012), 'brass', 'brass', .006)
lathe('ServiceBell', [(.075, 0), (.075, .012), (.066, .03), (.045, .058), (.012, .07)], (mx + .52, my - .14, mz + .012), 'brass', 'brass'); ball('ServiceBellKnob', .012, (mx + .52, my - .14, mz + .09), 'brass', 'brass', 2); cyl('ServiceBellBase', .08, .014, (mx + .52, my - .14, mz + .007), 'teakd', 'wood', seg=28)
box('PersonTray', (.34, .28, .05), (mx + 1.1, my, mz + .025), 'teakl', 'wood', .012); box('PersonCard', (.22, .16, .012), (mx + 1.1, my, mz + .06), 'amber', 'matte', .003, rot=(0, 0, .15))
for k in range(4): box('Paper', (.24, .17, .008), (mx + .8 + random.uniform(-.01, .01), my + .1, mz + .006 + k * .009), 'paper', 'matte', .002, rot=(0, 0, random.uniform(-.12, .12)))
for i, c in enumerate(['rose', 'mari2', 'leaf']):
    x = -2.52 + i * .2; cyl('Jar', .08, .2, (x, -.62, 1.13), c, 'enamel', .085, 28); cyl('JarLid', .06, .04, (x, -.62, 1.25), 'brass', 'brass', seg=16)
# shelves behind the counter
for x in (-3.05, -1.2, .7): box('ShelfSide', (.05, .3, 2.05), (x, 1.55, 1.13), 'teakd', 'wood', .01)
GOODS = ['rose', 'mari2', 'blue', 'green', 'cream', 'terral', 'mint', 'card', 'amber']
for k in range(5):
    z = .2 + k * .43; box('Shelf', (3.8, .32, .035), (-1.18, 1.54, z), 'teak', 'wood', .008); x = -2.93
    while x < .55 and k < 5:
        w = random.uniform(.11, .2)
        if abs(x + w / 2 + 1.2) < .08: x += .1; continue
        h = random.uniform(.16, .3); c = random.choice(GOODS)
        if random.random() < .5: cyl('Tin', w * .45, h, (x + w / 2, 1.5, z + .018 + h / 2), c, 'enamel', seg=12); cyl('TinLid', w * .4, .025, (x + w / 2, 1.5, z + .03 + h), random.choice(['brass', 'brass', 'brass']), 'brass', seg=12)
        else: box('Pack', (w * .88, .15, h), (x + w / 2, 1.5, z + .018 + h / 2), c, 'matte', .008); box('PackLabel', (w * .6, .01, h * .35), (x + w / 2, 1.42, z + .018 + h * .55), 'paper', 'matte', .002)
        x += w + .02
cyl('Stool', .17, .05, (-.05, -1.2, .62), 'teakl', 'wood', seg=20)
for a in range(4): q = a * math.pi / 2 + .8; tube('StoolLeg', [(-.05 + .1 * math.cos(q), -1.2 + .1 * math.sin(q), .6), (-.05 + .17 * math.cos(q), -1.2 + .17 * math.sin(q), .12)], .016, 'teakd', 'wood')
pendant('ai', -1.95, -.5, F2 - .12, 1.98, .19); pendant('ai', -.45, -.5, F2 - .12, 1.98, .19)

# ================= ERP (stockroom) =================
use('Zone_ERP')
for x in (1.13, 2.15, 3.13): box('RackPost', (.05, .42, 2.1), (x, 1.47, 1.15), 'teakd', 'wood', .01)
for k in range(4):
    z = .22 + k * .53; box('RackShelf', (2.06, .44, .04), (2.13, 1.47, z), 'teak', 'wood', .008); x = 1.19
    while x < 3.0:
        w = random.uniform(.24, .4); h = random.uniform(.22, .4)
        if x < 2.15 < x + w: x = 2.19; continue
        if x + w > 3.1: break
        box('Carton', (w, .34, h), (x + w / 2, 1.44, z + .02 + h / 2), random.choice(['card', 'card', 'cardd']), 'matte', .008, vary=.09); box('Tape', (.04, .345, h + .004), (x + w / 2, 1.44, z + .02 + h / 2), 'cardd', 'matte', .001); box('Label', (.1, .01, .07), (x + w * .72, 1.267, z + .02 + h * .6), random.choice(['paper', 'paper', 'mint', 'amber']), 'matte', .001); x += w + .03
box('Table', (1.15, .55, .05), (2.2, -.45, .86), 'teakl', 'wood', .012)
for a in (-.5, .5):
    for b in (-.2, .2): box('TableLeg', (.055, .055, .76), (2.2 + a, -.45 + b, .47), 'teakd', 'wood', .008)
box('TableShelf', (1.02, .44, .03), (2.2, -.45, .36), 'teak', 'wood', .008)
box('ScanBox', (.36, .3, .26), (1.98, -.47, 1.015), 'card', 'matte', .01, vary=0); decal('ScanLabel', 'label', .24, .156, at(1.98, -.6215, 1.035))
b_ = box('ScanBeam', (.27, .006, .01), (1.98, -.627, 1.035), lin('#7CF0B4'), 'glow_erp', .001, vary=0); b_['move'] = 1
box('Scanner', (.08, .15, .08), (2.3, -.6, 1.05), 'green', 'enamel', .02, rot=(0, 0, 1.0)); box('ScannerGrip', (.05, .06, .14), (2.32, -.57, .96), 'ink', 'matte', .015)
box('ScreenFoot', (.2, .14, .02), (2.5, -.38, .895), 'ink', 'enamel', .006); box('ScreenPole', (.03, .03, .22), (2.5, -.36, 1.0), 'ink', 'enamel', .006); rplate('Screen', .56, .37, .03, .018, 'ink', 'enamel', at(2.5, -.415, 1.255)); decal('ERP_A', 'erp_a', .525, .33, at(2.5, -.4165, 1.257), True)
b_ = decal('ERP_B', 'erp_b', .525, .33, at(2.5, -.4185, 1.257), True); b_['move'] = 1; b_['bubble'] = 1
box('Printer', (.2, .2, .13), (2.69, -.6, .952), 'cream', 'enamel', .025, seg=3); box('PrinterSlot', (.15, .03, .012), (2.69, -.64, 1.018), 'ink', 'matte', .002)
b_ = decal('ERP_Bill', 'bill', .11, .2, at(2.69, -.645, 1.105, math.radians(-12))); b_['move'] = 1
for (x, y, z, s) in [(1.35, -.15, .115, .42), (1.4, -.12, .535, .3), (1.36, .4, .115, .4), (3.0, .75, .115, .4)]: box('FloorCarton', (s, s * .85, s), (x, y, z + s / 2), 'card', 'matte', .012, rot=(0, 0, random.uniform(-.2, .2))); box('FloorTape', (.05, s * .86, s + .004), (x, y, z + s / 2), 'cardd', 'matte', .001)
for (x, y) in [(2.95, .1), (2.75, .35)]: cyl('Sack', .19, .42, (x, y, .32), 'cream', 'matte', .15, 14, bev=.05); cyl('SackTie', .06, .08, (x, y, .56), 'cream', 'matte', .1, 10)
for k in range(3): box('Bill', (.2, .14, .006), (2.16 + k * .012, -.3, .892 + k * .007), 'paper', 'matte', .001, rot=(0, 0, .2 + k * .1))
pendant('erp', 2.15, -.35, F2 - .12, 1.98, .2)

# ================= PRODUCT BUILDING (desk and laptop) =================
use('Zone_Product'); f = F2 + .018
box('Desk', (1.5, .66, .05), (-2.32, -.1, f + .74), 'teak', 'wood', .012)
for a in (-.68, .68):
    for b in (-.27, .27): box('DeskLeg', (.055, .055, .72), (-2.32 + a, -.1 + b, f + .36), 'teakd', 'wood', .008)
box('Drawers', (.36, .52, .5), (-1.8, -.08, f + .48), 'teakl', 'wood', .012)
for k in range(3): box('DrawerFace', (.31, .02, .14), (-1.8, -.35, f + .31 + k * .16), 'teak', 'wood', .008); ball('Knob', .016, (-1.8, -.37, f + .31 + k * .16), 'brass', 'brass', 2)
lx, ly, lz = -2.4, -.12, f + .765
flat = lambda x, y, z, rz=0: at(x, y, z, math.pi / 2 * -1, 0, 0) if not rz else at(x, y, z, 0, 0, rz) @ at(0, 0, 0, -math.pi / 2)
rplate('LaptopBase', .82, .54, .022, .035, 'steel', 'enamel', flat(lx, ly, lz + .026), .005, 7); rplate('KeyWell', .7, .245, .003, .012, lin('#8E9496'), 'matte', flat(lx, ly + .075, lz + .0275), 0)
for row in range(5):
    n = 14; x0 = lx - .335
    for k in range(n): box('Key', (.0425, .038, .008), (x0 + .0258 + k * .0476, ly + .165 - row * .0455, lz + .031), 'ink', 'matte', .003, vary=0, nobottom=True) if not (row == 4 and 4 <= k <= 8) else None
box('Space', (.228, .038, .008), (x0 + .0258 + 6 * .0476, ly + .165 - 4 * .0455, lz + .031), 'ink', 'matte', .003, vary=0)
rplate('PadRim', .25, .155, .002, .012, lin('#8E9496'), 'enamel', flat(lx, ly - .15, lz + .027), 0); rplate('Pad', .243, .148, .002, .01, 'steel', 'enamel', flat(lx, ly - .15, lz + .028), 0)
cyl('Hinge', .012, .6, (lx, ly + .262, lz + .026), 'ink', 'enamel', seg=14, rot=(0, math.pi / 2, 0))
tl = math.radians(-13); lid = Matrix.Translation((lx, ly + .262, lz + .034)) @ Matrix.Rotation(tl, 4, 'X')
rplate('LaptopLid', .82, .55, .014, .035, 'steel', 'enamel', lid @ at(0, 0, .275), .004, 7); rplate('Bezel', .805, .535, .004, .03, 'ink', 'enamel', lid @ at(0, -.003, .275), .001, 7); cyl('Webcam', .005, .004, (0, 0, 0), lin('#3A5A70'), 'enamel', seg=12).matrix_world = lid @ at(0, -.004, .53, math.pi / 2)
sw, sh = .77, .77 * 658 / 1024; so_ = lid @ at(0, -.0045, .272); decal('LaptopWire', 'wire', sw, sh, so_, True)
for i, k in enumerate(['ui_nav', 'ui_head', 'ui_text', 'ui_cta', 'ui_img', 'ui_c0', 'ui_c1', 'ui_c2']):
    X, Y, W, Hh = RECT[k]; c = so_ @ at(((X + W / 2) / 1024 - .5) * sw, -.0025 - .0002 * i, (.5 - (Y + Hh / 2) / 658) * sh); w, h = W / 1024 * sw, Hh / 1024 * sw
    join(f'UI_{i}', [rplate('u', w, h, .0018, .004, lin('#FFFDF8'), 'glow_product', c, 0, 2), decal('d', k, w, h, c @ at(0, -.0004, 0), True, .004, 2)], tuple(c.translation), True)
# phone with the same site, mouse, notebook, pencil, mug
ph = at(-1.8, -.2, f + .87, math.radians(-14), 0, math.radians(-12)); rplate('Phone', .115, .222, .012, .018, 'ink', 'enamel', ph, .003, 6); decal('PhoneFace', 'mobile', .101, .2, ph @ at(0, -.0008, 0), True, .01); box('PhoneStand', (.09, .09, .015), (-1.79, -.17, f + .772), 'brass', 'brass', .005)
ball('Mouse', .05, (-1.93, -.28, f + .775), 'cream', 'enamel', 3, (.75, 1.15, .5), 0)
box('Notebook', (.3, .225, .016), (-2.83, -.29, f + .773), 'teakd', 'wood', .004, rot=(0, 0, .16)); decal('Sketch', 'sketch', .28, .205, at(-2.83, -.29, f + .7825, 0, 0, .16) @ at(0, 0, 0, -math.pi / 2)); cyl('Pencil', .007, .2, (-2.76, -.33, f + .792), 'amber', 'enamel', seg=8, rot=(math.pi / 2, 0, .7), bev=0)
lathe('Mug', [(.036, 0), (.044, .006), (.047, .1), (.04, .1), (.037, .02)], (-2.96, .06, f + .766), 'terral'); ring('MugEar', (-2.9, .06, f + .816), .027, .007, 'terral', 'enamel', n=16)
box('Pinboard', (1.0, .04, .66), (-2.3, 1.7, f + 1.32), 'teakd', 'wood', .012); box('Cork', (.92, .02, .58), (-2.3, 1.675, f + 1.32), 'teakl', 'matte', .004)
for i, (dx, dz) in enumerate([(-.29, .13), (0, .14), (.29, .12), (-.28, -.14), (.01, -.13), (.29, -.14)]): decal('Pinned', f'note{i}', .24, .218, at(-2.3 + dx, 1.66, f + 1.32 + dz, 0, random.uniform(-.07, .07))); ball('Pin', .012, (-2.3 + dx, 1.652, f + 1.41 + dz), 'brass', 'brass', 2)
cyl('ChairSeat', .2, .06, (-2.42, -.72, f + .44), 'green', 'enamel', seg=20); tube('ChairPole', [(-2.42, -.72, f + .06), (-2.42, -.72, f + .42)], .022)
for a in range(5): q = a * 2 * math.pi / 5; tube('ChairLeg', [(-2.42, -.72, f + .08), (-2.42 + .2 * math.cos(q), -.72 + .2 * math.sin(q), f + .025)], .013)
pendant('product', -2.35, -.35, F2 + 2.2, f + 1.72, .19, 'terra')

# ================= CRM (rail of customer cards) =================
use('Zone_CRM')
rx0, rx1, ry, rz = -1.15, 1.0, -.25, f + 1.36
for x in (rx0, rx1): tube('RailPost', [(x, ry, f), (x, ry, rz - .1)] + arc((x + (.1 if x < 0 else -.1), ry, rz - .1), .1, 180 if x < 0 else 0, 90, 5), .02); cyl('RailFoot', .13, .035, (x, ry, f + .018), 'brass', 'brass', seg=20)
tube('RailBar', [(rx0 + .1, ry, rz), (rx1 - .1, ry, rz)], .02)
step = (rx1 - rx0 - .42) / 6; cx_ = [rx0 + .21 + i * step for i in range(7)]
for i in range(7):
    x = cx_[i]; q = at(x, ry - .006, rz - .285)
    join(f'Card_{i}', [rplate('c', .27, .356, .01, .018, 'paper', 'matte', q, .002, 5), decal('d', f'card{i}', .262, .346, q @ at(0, -.0008, 0), False, .014), ring('h', (x, ry, rz), .034, .006, n=20), tube('s', [(x, ry, rz - .033), (x, ry, rz - .1)], .005, seg=6), box('clip', (.07, .024, .034), (x, ry, rz - .112), 'brass', 'brass', .005)], (x, ry, rz), True)
for i, (a, b) in enumerate([(0, 1), (2, 3), (4, 5), (6, 6)]):   # stage signs standing on the rail
    x = (cx_[a] + cx_[b]) / 2; w = .4 if a != b else .27; q = at(x, ry - .012, rz + .115)
    rplate('StageRim', w + .024, .13, .02, .02, 'brass', 'brass', q @ at(0, .002, 0)); decal('Stage', f'stage{i}', w, w * 58 / 220, q, False, .012); rplate('StageBack', w, .106, .004, .012, 'deep', 'enamel', q @ at(0, .0012, 0), 0)
    for d in ((-w * .3, w * .3)): tube('StagePin', [(x + d, ry, rz), (x + d, ry, rz + .06)], .007)
    if a != b: tube('StageLine', [(cx_[a] - .1, ry - .02, rz - .0), (cx_[b] + .1, ry - .02, rz - .0)], .006, 'green', 'enamel')
box('Console', (1.15, .36, .05), (-.05, .95, f + .72), 'teak', 'wood', .012); box('ConsoleBody', (1.05, .3, .3), (-.05, .96, f + .55), 'teakl', 'wood', .01)
for a in (-.5, .4): 
    for b in (-.12, .12): box('ConsoleLeg', (.04, .04, .42), (-.0 + a, .95 + b, f + .21), 'teakd', 'wood')
for k in range(3): box('ConsoleDrawer', (.31, .015, .22), (-.39 + k * .34, .805, f + .55), 'teak', 'wood', .008); ball('Knob', .016, (-.39 + k * .34, .79, f + .55), 'brass', 'brass', 2)
box('PhoneBase', (.24, .2, .09), (-.35, .93, f + .79), 'green', 'enamel', .035, seg=3); cyl('Dial', .06, .02, (-.35, .85, f + .83), 'brass', 'brass', seg=20, rot=(math.radians(60), 0, 0)); tube('Handset', arc((-.35, .93, f + .83), .13, 25, 155, 8), .02, 'deep', 'enamel'); ball('Ear', .04, (-.235, .93, f + .885), 'deep', 'enamel', 2); ball('Ear', .04, (-.465, .93, f + .885), 'deep', 'enamel', 2)
for k in range(3): box('Envelope', (.22, .15, .01), (.05 + k * .01, .93, f + .755 + k * .012), ['paper', 'mint', 'paper'][k], 'matte', .002, rot=(0, 0, .1 * k))
rplate('Tab2', .36, .24, .016, .018, 'ink', 'enamel', at(.36, .9, f + .885, math.radians(-14))); decal('Tab2Face', 'pipe', .33, .209, at(.36, .898, f + .885, math.radians(-14)), True); box('Tab2Foot', (.12, .1, .016), (.36, .95, f + .755), 'brass', 'brass', .005)
tube('BellArm', [(rx1, ry, f + 1.0), (rx1 + .2, ry, f + 1.0)], .012); join('Bell', [lathe('b', [(.1, 0), (.098, .012), (.075, .035), (.06, .09), (.045, .12), (.015, .135)], (rx1 + .18, ry, f + .815), 'brass', 'brass'), ball('bb', .022, (rx1 + .18, ry, f + .81), 'brass', 'brass', 1)], (rx1 + .18, ry, f + 1.0), True)
pendant('crm', -.08, -.35, F2 + 2.2, f + 1.82, .21, 'cream')

# ================= CONSULTING (drafting table) =================
use('Zone_Consulting')
tx, ty, tz = 2.25, -.1, f + .86; ta = math.radians(9); TT = Matrix.Translation((tx, ty, tz)) @ Matrix.Rotation(ta, 4, 'X')
def ont(o, p): o.matrix_world = TT @ Matrix.Translation(p) @ o.matrix_world.to_3x3().to_4x4(); bpy.context.view_layer.update(); return o
ont(box('DraftTop', (1.5, .96, .045), (0, 0, 0), 'teakl', 'wood', .012), (0, 0, 0)); ont(box('DraftLip', (1.5, .03, .05), (0, 0, 0), 'teakd', 'wood', .008), (0, -.485, .015))
FL = lambda x, y, z, rz=0: TT @ at(x, y, z, 0, 0, rz) @ at(0, 0, 0, -math.pi / 2)
box('PlanSheet', (1.3, .81, .003), (0, 0, 0), 'paper', 'matte', 0, vary=0).matrix_world = TT @ at(0, .02, .0245); decal('Plan', 'plan', 1.27, 1.27 * 552 / 900, FL(0, .02, .0268))
for a in (-.62, .62):
    for b in (-.36, .4): ont(cyl('PlanPin', .013, .012, (0, 0, 0), 'brass', 'brass', seg=16), (a, b, .03))
# architect's model: base, ground floor, upper floor and roof are separate, so the site can assemble it
MX, MY, K = -.235, .03, 1.0
def mb(n, s, p, c, m='matte', b=.002): return ont(box(n, s, (0, 0, 0), c, m, b, vary=.02), (MX + p[0], MY + p[1], .028 + p[2]))
def part(name, L): join(name, L, tuple(TT @ Vector((MX, MY, .028))), True)
B = [mb('b', (.66, .46, .016), (0, 0, .008), 'teak', 'wood', .004), mb('b', (.63, .43, .006), (0, 0, .018), 'cream'), mb('b', (.2, .1, .004), (-.03, -.165, .022), 'stone')]
for (x, y) in [(-.27, -.16), (-.28, -.02), (.27, -.15), (.28, .1), (-.27, .15)]: B += [ont(cyl('t', .005, .05, (0, 0, 0), 'teakd', 'wood', seg=8, bev=0), (MX + x, MY + y, .07)), ont(ball('t', .035, (0, 0, 0), 'leaf', 'matte', 2, (1, 1, 1.25), .1), (MX + x, MY + y, .118))]
part('Model_0', B)
def floor(z, w, d, h, wins, door):
    L = [mb('w', (w, d, h), (0, .02, z + h / 2), 'paper')]; yf = .02 - d / 2
    for x in wins: L += [mb('g', (.052, .006, .062), (x, yf - .001, z + h * .55), 'blue', 'enamel', .001)] + [mb('f', q, (x + dx, yf - .004, z + h * .55 + dz), 'teak', 'wood', .001) for q, dx, dz in [((.064, .008, .007), 0, .034), ((.07, .014, .007), 0, -.034), ((.007, .008, .07), -.029, 0), ((.007, .008, .07), .029, 0), ((.004, .007, .064), 0, 0)]]
    for y in (-.05, .08):
        for sx in (-1, 1): L.append(mb('g', (.006, .05, .06), (sx * (w / 2 + .001), y, z + h * .55), 'blue', 'enamel', .001))
    if door: L += [mb('d', (.062, .008, .1), (door - 1, yf - .002, z + .052), 'green', 'enamel', .002), mb('d', (.078, .012, .01), (door - 1, yf - .004, z + .106), 'teak', 'wood', .001), ont(ball('k', .004, (0, 0, 0), 'brass', 'brass', 1), (MX + door - .982, MY + yf - .009, .028 + z + .05))]
    return L
G1 = [mb('p', (.46, .34, .016), (0, .0, .029), 'stone')] + floor(.037, .42, .24, .135, (-.155, -.065, .155), 1.05) + [mb('st', (.1, .024, .008), (.05, -.176 - k * .02, .033 - k * .006), 'stone') for k in range(2)]
G1 += [mb('c', (.014, .014, .135), (x, -.155, .037 + .0675), 'teak', 'wood') for x in (-.21, -.07, .07, .21)] + [mb('s', (.48, .36, .014), (0, .0, .179), 'teakl', 'wood')]
part('Model_1', G1)
G2 = floor(.186, .4, .22, .12, (-.14, .14), 1.0) + [mb('r', (.46, .006, .006), (0, -.168, .236), 'brass', 'brass', .001)] + [mb('r', (.004, .004, .05), (-.225 + k * .03, -.168, .211), 'brass', 'brass', 0) for k in range(16)]
G2 += [mb('c', (.012, .012, .12), (x, -.155, .246), 'teak', 'wood') for x in (-.21, .21)] + [mb('s', (.46, .345, .01), (0, .0, .311), 'teakl', 'wood')]
part('Model_2', G2)
R3 = []; an = .52; L_ = .245
for sg in (-1, 1):
    Q = TT @ at(MX, MY - .0 + sg * .104, .028 + .37) @ Matrix.Rotation(-sg * an, 4, 'X'); o = box('rf', (.53, L_, .012), (0, 0, 0), 'terra', 'matte', .003, vary=0); o.matrix_world = Q; R3.append(o)
    for k in range(18): o = box('ri', (.011, L_ + .004, .01), (0, 0, 0), 'terral', 'matte', .002, vary=.12); o.matrix_world = Q @ at(-.25 + k * .0294, 0, .009); R3.append(o)
R3 += [mb('rd', (.54, .024, .02), (0, 0, .438), 'terrad', 'matte', .006), mb('ch', (.045, .045, .1), (.15, .07, .42), 'paper'), mb('ch', (.055, .055, .01), (.15, .07, .473), 'terrad')]
for sg in (-1, 1): o = prism('ga', [(-.16, 0), (.16, 0), (0, .098)], sg * .19 - .005, sg * .19 + .005, 'paper', axis='x'); o.matrix_world = TT @ at(MX, MY, .028 + .316); R3.append(o)
part('Model_3', R3)
# drawing tools and a brass desk lamp
ont(box('Ruler', (.5, .045, .006), (0, 0, 0), 'brass', 'brass', .002), (.02, -.44, .032))
a_, b_, c_ = [TT @ Vector(v) for v in ((.68, .4, .03), (.74, .42, .42), (.5, .3, .66))]
ont(cyl('LampFoot', .06, .02, (0, 0, 0), 'deep', 'enamel', seg=28), (.68, .4, .032)); tube('LampArm', [a_, b_], .011); tube('LampArm', [b_, c_], .011); ball('LampJoint', .02, b_, 'brass', 'brass', 2)
lathe('LampShade', [(.095, -.06), (.09, -.05), (.05, .02), (.022, .045)], c_, 'green', 'enamel', 32, Matrix.Translation(c_) @ Euler((.35, .5, 0)).to_matrix().to_4x4()); ball('LampBulb', .034, c_ + Vector((-.02, -.01, -.045)), lin('#FFDFA0'), 'glow_consulting', 3, vary=0)
for s in (-1, 1):
    for b in (-.3, .3): tube('DraftLeg', [(tx + s * .56, ty + b, f), (tx + s * .56, ty - b * .7, tz + (-.12 if b > 0 else -.03))], .02, 'teakd', 'wood')
    tube('DraftBar', [(tx - .56, ty, f + .42), (tx + .56, ty, f + .42)], .012)
cyl('Bin', .13, .38, (3.02, .75, f + .19), 'terral', 'matte', .15, 16)
for k in range(5): cyl('Roll', .028, .62, (3.02 + .06 * math.cos(k * 1.3), .75 + .06 * math.sin(k * 1.3), f + .5), ['paper', 'mint', 'paper', 'green', 'paper'][k], 'matte', seg=10, rot=(.12 * math.cos(k), .12 * math.sin(k), 0))
cyl('TallStool', .17, .05, (1.72, -.78, f + .6), 'terra', 'enamel', seg=20)
for a in range(4): q = a * math.pi / 2 + .8; tube('TallLeg', [(1.72 + .1 * math.cos(q), -.78 + .1 * math.sin(q), f + .58), (1.72 + .17 * math.cos(q), -.78 + .17 * math.sin(q), f)], .014)
pendant('consulting', 2.2, -.4, F2 + 2.2, f + 1.74, .19)

# ================= CEILING FAN (turns on the site) =================
use('Building')
def fan(n, x, y, z, top):
    tube(n + '_rod', [(x, y, z), (x, y, top)], .013); P = [cyl('hub', .075, .07, (x, y, z), 'brass', 'brass', seg=20)]
    for k in range(3):
        a = k * 2 * math.pi / 3; b = box('blade', (.52, .12, .012), (x + .34 * math.cos(a), y + .34 * math.sin(a), z), 'cream', 'enamel', .004, rot=(.12, 0, a), vary=0); P.append(b)
    join(n, P, (x, y, z), True)
fan('Fan_ground', -1.2, .45, 2.2, F2 - .12)

# ---------- camera, day light ----------
use('Lights_and_camera'); LC = coll('Lights_and_camera')
cam = bpy.data.cameras.new('Camera'); cam.lens_unit = 'FOV'; cam.angle = math.radians(28); co = bpy.data.objects.new('Camera', cam); LC.objects.link(co); scene.camera = co
tgt = Vector((0, -.6, 2.35)); co.location = tgt + Vector((6.6, -17.2, 4.9)); co.rotation_euler = (tgt - co.location).to_track_quat('-Z', 'Y').to_euler()
sun = bpy.data.lights.new('Sun', 'SUN'); sun.energy = 3.6; sun.angle = math.radians(5); sun.color = (1, .9, .76); so = bpy.data.objects.new('Sun', sun); LC.objects.link(so); so.rotation_euler = Vector((.62, 1, -.72)).to_track_quat('-Z', 'Y').to_euler()
w = bpy.data.worlds.new('Sky'); scene.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.9, .93, 1, 1); bg.inputs[1].default_value = .75
LAMPS = {'ai': [(-1.95, -.5, 1.93, 26), (-.45, -.5, 1.93, 26), (-1.1, -1.2, 1.5, 7)], 'marketing': [(-2.4, -1.9, 3.15, 9), (-1.15, -1.9, 3.15, 9), (.1, -1.9, 3.15, 9), (-3.42, -2.62, 1.9, 24), (-1.0, -2.7, .5, 9), (1.6, -3.0, .5, 7)], 'product': [(-2.35, -.35, f + 1.65, 30), (-2.42, -.6, f + 1.05, 5)], 'erp': [(2.15, -.35, 1.92, 34), (2.45, -.75, 1.2, 3)], 'crm': [(-.08, -.35, f + 1.75, 36)], 'consulting': [(2.2, -.4, f + 1.66, 23), (2.68, .16, f + 1.42, 4)]}
for z, L in LAMPS.items():
    for k, (x, y, h, e) in enumerate(L):
        l = bpy.data.lights.new(f'Lamp_{z}_{k}', 'POINT'); l.energy = e; l.color = (1, .72, .4); l.shadow_soft_size = .07; o = bpy.data.objects.new(f'Lamp_{z}_{k}', l); o.location = (x, y, h); LC.objects.link(o)
g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=11); use('Ground'); go = finish('Ground', g, lin('#F7F5F0'), 'matte', (0, -.75, -.42), vary=0)

bpy.context.view_layer.update()
tris = 0
for o in scene.objects:
    if o.type == 'MESH': o.data.calc_loop_triangles(); tris += len(o.data.loop_triangles)
print('OBJECTS', len(scene.objects), 'TRIS', tris)
scene.render.engine = 'CYCLES'; scene.view_settings.view_transform = 'AgX'
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
