"""Clay name stamps for the home page's team cards: one tile per founder with the initial pressed in.
Run:  blender -b --factory-startup -P 1_build_stamps.py -- <out dir> <Fraunces.ttf> [samples] [varad|abhijeet|atharva ...]
Each tile is one lump: the shape, the pressed letter and the border marks are cut, then the whole thing is softened like wet clay.
"""
import bpy, math, sys, os
from mathutils import Vector, noise
A = sys.argv[sys.argv.index('--') + 1:]; OUT, FONT = A[0], A[1]; SAMP = int(A[2]) if len(A) > 2 else 64; ONLY = A[3:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def lin(h): return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]) + (1,)
def act(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
def solid(pts, z0, z1):
    n = len(pts); me = bpy.data.meshes.new('s'); me.from_pydata([(x, y, z0) for x, y in pts] + [(x, y, z1) for x, y in pts], [], [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
    o = bpy.data.objects.new('s', me); sc.collection.objects.link(o); return o
def cut(o, tools):
    act(tools[0]); [t.select_set(True) for t in tools]
    if len(tools) > 1: bpy.ops.object.join()
    t = bpy.context.object; m = o.modifiers.new('c', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = t; m.solver = 'EXACT'; m.use_self = True; act(o); bpy.ops.object.modifier_apply(modifier='c'); bpy.data.objects.remove(t)
circle = lambda r, n=128, x=0, y=0: [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n)) for k in range(n)]
rounded = lambda r, p, n=160: [(r * math.copysign(abs(math.cos(a)) ** (2 / p), math.cos(a)), r * math.copysign(abs(math.sin(a)) ** (2 / p), math.sin(a))) for a in [2 * math.pi * k / n for k in range(n)]]
petals = lambda r, k_, d, n=240: [((r + d * math.cos(k_ * a)) * math.cos(a), (r + d * math.cos(k_ * a)) * math.sin(a)) for a in [2 * math.pi * k / n for k in range(n)]]
def spin(pts, a, r): return [((x + r) * math.cos(a) - y * math.sin(a), (x + r) * math.sin(a) + y * math.cos(a)) for x, y in pts]
T, D = .2, .075          # tile thickness, how deep the marks go
def letter(ch, size=1.62):
    c = bpy.data.curves.new('L', 'FONT'); c.body = ch; c.font = bpy.data.fonts.load(FONT); c.size = size; c.extrude = .2; c.offset = .012; c.align_x = 'CENTER'
    o = bpy.data.objects.new('L', c); sc.collection.objects.link(o); act(o); bpy.ops.object.convert(target='MESH'); o = bpy.context.object
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .007; bpy.ops.object.modifier_apply(modifier='r')      # one clean lump: the font's strokes overlap
    xs, ys = [v.co.x for v in o.data.vertices], [v.co.y for v in o.data.vertices]; o.location = (-(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2, T - D + .2); return o
def stamp(name, ch, shape, marks, col, x):
    o = solid(shape, 0, T); cut(o, [letter(ch)] + [solid(m, T - .045, T + .2) for m in marks]); o.name = name
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .0085; m2 = o.modifiers.new('s', 'SMOOTH'); m2.factor = .5; m2.iterations = 9; act(o); bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s')
    for v in o.data.vertices:                                    # thumb marks and a little wobble, so it looks handmade
        p = v.co; e = noise.noise(Vector((p.x * 2.1 + x * 9, p.y * 2.1, 3))) * .02 + noise.noise(Vector((p.x * 9 + x * 5, p.y * 9, p.z * 9))) * .004
        p.z += e; r = math.hypot(p.x, p.y); k = 1 + noise.noise(Vector((p.x * 1.6 + x * 3, p.y * 1.6, 7))) * .025 * r; p.x *= k; p.y *= k
    o.data.shade_smooth(); mt = bpy.data.materials.new(name); mt.use_nodes = True; nt = mt.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .78
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 5; n.inputs['Detail'].default_value = 6; mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; c = lin(col)
    mx.inputs[6].default_value = tuple(q * .86 for q in c[:3]) + (1,); mx.inputs[7].default_value = tuple(min(1, q * 1.14) for q in c[:3]) + (1,); nt.links.new(n.outputs[0], mx.inputs[0]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    g = nt.nodes.new('ShaderNodeTexNoise'); g.inputs['Scale'].default_value = 90; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .12; bp.inputs['Distance'].default_value = .01; nt.links.new(g.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    o.data.materials.clear(); o.data.materials.append(mt); o.location = (x, 0, 0); return o
tau = 2 * math.pi
S = {'varad': stamp('varad', 'V', circle(.94), [spin(circle(.036, 20), tau * k / 26, .8) for k in range(26)], '#2B7A5E', 0),                                     # round, ring of dots
     'abhijeet': stamp('abhijeet', 'A', rounded(.86, 5), [spin([(-.012, -.018), (.1, -.018), (.1, .018), (-.012, .018)], tau * k / 4 + d, r) for k in range(4) for d, r in [(math.atan2(q, .72), math.hypot(q, .72) - .05) for q in (-.56, -.42, -.28, -.14, 0, .14, .28, .42, .56)]], '#C4623F', 4),      # rounded square, short lines
     'atharva': stamp('atharva', 'A', petals(.9, 12, .045), [spin([(-.05, 0), (0, -.045), (.075, 0), (0, .045)], tau * k / 12, .765) for k in range(12)], '#35818A', 8)}          # scalloped, leaf marks
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, .97, .93, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
def area(e, size, loc, col):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = size; l.color = col; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o['off'] = loc; return o
L = [area(120, .8, (-2.6, 2.2, 1.9), (1, .93, .84)), area(25, 3, (3, -1.5, 3), (.85, .93, 1))]          # low light from the top left, so the marks read
c = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(c); c.data.lens = 85; sc.camera = c
sc.render.engine = 'CYCLES'; sc.cycles.samples = SAMP; sc.cycles.use_denoising = True; sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = 560; sc.view_settings.view_transform = 'Standard'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, '../blender/team-stamps.blend'), compress=True)
for n, o in S.items():
    if ONLY and n not in ONLY: continue
    t = Vector((o.location.x, 0, .1)); c.location = t + Vector((0, -1.5, 5.1)); c.rotation_euler = (t - c.location).to_track_quat('-Z', 'Y').to_euler()
    for l in L: l.location = Vector(l['off']) + Vector((o.location.x, 0, 0)); l.rotation_euler = (t - l.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(OUT, f'{n}.png'); bpy.ops.render.render(write_still=True)
