"""Bakes day light and lamp light into two textures and exports the web model.
Run:  blender -b brandpulse-shop.blend -P 2_bake_and_export.py -- <out dir> <size> <samples> [shots.json of another page]
The .blend is not changed. The site multiplies the crisp vertex colours by these light textures.
"""
import bpy, sys, os, json
import numpy as np
out, SIZE, SAMP, *more = sys.argv[sys.argv.index('--') + 1:]; SIZE = int(SIZE); SAMP = int(SAMP); os.makedirs(out, exist_ok=True)
sc = bpy.context.scene; vl = bpy.context.view_layer
MI = {'Matte': 0, 'Wood': 1, 'Enamel': 2, 'Brass': 3}
groups, movers, ground = {}, [], None
for c in sc.collection.children:
    for o in list(c.objects):
        if o.type != 'MESH': continue
        if c.name == 'Ground': ground = o
        elif o.get('move'): movers.append(o)
        else: groups.setdefault(c.name, []).append(o)
        nl = len(o.data.loops); au = np.zeros(nl * 2, 'f')     # printed things: remember where they sit on the picture sheet
        if 'Atlas' in o.data.uv_layers: o.data.uv_layers['Atlas'].data.foreach_get('uv', au)
        au = au.reshape(-1, 2)
        if o.get('bubble'):                                   # shown later by the site, so they must not cast light or shadow
            for a in ('visible_diffuse', 'visible_glossy', 'visible_shadow', 'visible_transmission'): setattr(o, a, False)
        for u in list(o.data.uv_layers): o.data.uv_layers.remove(u)
        o.data.uv_layers.new(name='Light'); inf = o.data.uv_layers.new(name='Info')
        idx = [9 if m.name.startswith('Decal') else MI.get(m.name, 4) for m in o.data.materials]; mi = np.zeros(len(o.data.polygons), 'i'); o.data.polygons.foreach_get('material_index', mi)
        n = np.zeros(len(o.data.polygons), 'i'); o.data.polygons.foreach_get('loop_total', n)
        kd = np.repeat(np.array(idx)[mi], n); u = np.where(kd == 9, .5 + .5 * au[:, 0], (kd + .5) / 16); vv = np.where(kd == 9, au[:, 1], .5); inf.data.foreach_set('uv', np.stack([u, vv], 1).ravel().astype('f'))
        o.data.uv_layers.active_index = 0
def sel(L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    vl.objects.active = L[0]
static = []
for g, L in groups.items():
    sel(L); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); bpy.ops.object.join(); o = bpy.context.object; o.name = g; static.append(o)

# Faces no camera ever sees: keep them for shadows, but take them out of the texture and the web file.
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import bmesh, random
random.seed(1)
shots = json.load(open(more[0] if more else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../frontend/src/components/home3d/shots.json')))
order = [k for k in shots if k[0] != '_']; cams = []        # the camera visits them in this order
for a, b in zip(order, order[1:]):
    for k in range(8):
        q = Vector(shots[a]['pos']).lerp(Vector(shots[b]['pos']), k / 7)
        for s in (-1, 1): cams.append(q + Vector((s * .7, random.uniform(-.3, .3), random.uniform(-.35, .5))))
        cams.append(q)
V, F = [], []
for o in static:
    b0 = len(V); V += [v.co.copy() for v in o.data.vertices]; F += [[b0 + i for i in f.vertices] for f in o.data.polygons]
tree = BVHTree.FromPolygons(V, F); occl = []
C = np.array([tuple(c) for c in cams]); kept = tot = 0
for o in static:
    me = o.data; hide = []
    for f in me.polygons:
        c, n = f.center, f.normal; d = (C - np.array(c)) @ np.array(n); vis = False
        pts = [c] + [c.lerp(me.vertices[i].co, t) for i in f.vertices for t in (.85, .985)]    # .985 finds the thin rim of a frame behind a picture
        if f.area > .05: pts += [c.lerp(me.vertices[i].co, t) for i in f.vertices for t in (.3, .6)] + [me.vertices[f.vertices[i]].co.lerp(me.vertices[f.vertices[i - 1]].co, t).lerp(c, .08) for i in range(len(f.vertices)) for t in (.25, .5, .75)]
        for i in np.nonzero(d > 0)[0][::1]:
            for pt in pts:
                v = cams[i] - pt; L_ = v.length; v /= L_
                if tree.ray_cast(pt + n * .0015 + v * .0015, v, L_)[0] is None: vis = True; break
            if vis: break
        if not vis: hide.append(f.index)
    tot += len(me.polygons); kept += len(me.polygons) - len(hide)
    if hide:
        oc = o.copy(); oc.data = me.copy(); oc.name = 'Occluder_' + o.name; sc.collection.objects.link(oc); hs = set(hide)
        for ob, kill in ((o, lambda i: i in hs), (oc, lambda i: i not in hs)):
            bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[i] for i in range(len(bm.faces)) if kill(i)], context='FACES'); bm.to_mesh(ob.data); bm.free()
        occl.append(oc)
print('VISIBLE FACES', kept, 'of', tot)
allo = static + movers
sel(allo); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=1.2, island_margin=0, area_weight=0, correct_aspect=False, scale_to_bounds=False)
bpy.ops.object.mode_set(mode='OBJECT')
for o in allo:                                              # round things: one seamless patch for the front, one for the back
    me = o.data; at = me.attributes.get('ball')
    if not at: continue
    ids = np.zeros(len(me.polygons), 'i'); at.data.foreach_get('value', ids)
    co = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    if o.get('move'): co = co @ np.array(o.matrix_world.to_3x3()).T
    d = me.uv_layers['Light'].data; a = np.empty(len(d) * 2, 'f'); d.foreach_get('uv', a); a = a.reshape(-1, 2); grp = {}
    for f in np.nonzero(ids)[0]: grp.setdefault(ids[f], []).append(int(f))
    for fs in grp.values():
        c = np.mean([co[v] for f in fs for v in me.polygons[f].vertices], 0)
        for f in fs:
            p_ = me.polygons[f]; vs = list(p_.vertices); q = co[vs] - c; front = q.mean(0) @ np.array([.1, -.93, .36]) >= 0
            for l, w in zip(p_.loop_indices, q): a[l] = (w[0], w[2] * .93 + w[1] * .36 + (0 if front else 5))
    d.foreach_set('uv', a.ravel())
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale()
bpy.ops.object.mode_set(mode='OBJECT')
for o in allo:                                              # what people look at closely gets a finer share of the texture
    k = .25 if o.name.startswith(('Bubble', 'ERP_B')) and o.name != 'ERP_Bill' else 1.9 if o.get('move') else 1.45 if o.name.startswith('Zone') else 1
    d = o.data.uv_layers['Light'].data; a = np.empty(len(d) * 2, 'f'); d.foreach_get('uv', a); d.foreach_set('uv', a * k)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(shape_method='AABB', margin_method='FRACTION', margin=1.2 / SIZE, rotate=True)
bpy.ops.object.mode_set(mode='OBJECT')
sel([ground]); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.unwrap(); bpy.ops.object.mode_set(mode='OBJECT')
img = bpy.data.images.new('LightBake', SIZE, SIZE, float_buffer=True, is_data=True); gi = bpy.data.images.new('GroundBake', 512, 512, float_buffer=True, is_data=True)
gm = bpy.data.materials['Matte'].copy(); gm.name = 'GroundMat'; ground.data.materials[0] = gm
for m in bpy.data.materials:
    if not m.node_tree: continue
    t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = gi if m is gm else img; m.node_tree.nodes.active = t
    for b in m.node_tree.nodes:
        if b.type == 'BSDF_PRINCIPLED': b.inputs['Metallic'].default_value = 0; b.inputs['Emission Strength'].default_value *= .35
p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
for d in p.devices: d.use = True
sc.render.engine = 'CYCLES'; sc.cycles.device = 'GPU'; sc.cycles.samples = SAMP; sc.cycles.max_bounces = 5; sc.cycles.sample_clamp_indirect = 4
bk = sc.render.bake; bk.use_pass_direct = True; bk.use_pass_indirect = True; bk.use_pass_color = False; bk.margin = 0    # Blender pads object by object and paints over thin neighbours; 2b_clean_light.py fills the edges instead
bg = next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'); L = {o.name: o.data.energy for o in sc.objects if o.type == 'LIGHT'}
SCALE = {'day': 1.7, 'lamps': 3.0}
def save(im, name, scale):
    w, h = im.size; a = np.empty(w * h * 4, 'f'); im.pixels.foreach_get(a); a = a.reshape(-1, 4); print(name, 'max', a[:, :3].max(), 'p99', np.percentile(a[:, :3], 99))
    a[:, :3] = np.sqrt(np.clip(a[:, :3] / scale, 0, 1)); a[:, 3] = 1
    o = bpy.data.images.new(name, w, h, is_data=True); o.pixels.foreach_set(a.ravel()); o.filepath_raw = os.path.join(out, name + '.png'); o.file_format = 'PNG'; o.save()
for name, day in (('day', 1), ('lamps', 0)):
    for o in sc.objects:
        if o.type == 'LIGHT': o.data.energy = L[o.name] * (day if o.name == 'Sun' else 1 - day)
    bg.inputs[1].default_value = .75 * day
    sel(allo + [ground]); bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, use_clear=True)
    save(img, 'light-' + name, SCALE[name]); save(gi, 'ground-' + name, SCALE[name])
for m in bpy.data.materials:                      # no textures inside the GLB
    if m.node_tree:
        for n in [n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE']: m.node_tree.nodes.remove(n)
one = bpy.data.materials['Matte']
for o in allo + [ground]:
    o.data.materials.clear(); o.data.materials.append(one)
json.dump({o.name: list(o.location) for o in movers}, open(os.path.join(out, 'pivots.json'), 'w'))
sel(allo + [ground])
bpy.ops.export_scene.gltf(filepath=os.path.join(out, 'shop-raw.glb'), export_format='GLB', use_selection=True, export_apply=True, export_yup=True, export_cameras=False, export_lights=False, export_vertex_color='ACTIVE', export_animations=False)
print('DONE', len(allo) + 1, 'meshes')
