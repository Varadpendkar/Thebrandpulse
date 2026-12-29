"""Cleans the baked light: fills texels that sit inside other objects (thin black edges) and removes noise.
Run:  blender -b --factory-startup -P 2b_clean_light.py -- <bake dir>      Writes *-clean.png next to the originals.
"""
import bpy, sys, os
import numpy as np
D = sys.argv[sys.argv.index('--') + 1]
def read(n):
    im = bpy.data.images.load(os.path.join(D, n + '.png')); im.colorspace_settings.name = 'Non-Color'; w, h = im.size
    a = np.empty(w * h * 4, 'f'); im.pixels.foreach_get(a); return a.reshape(h, w, 4)[:, :, :3].copy()
def write(a, n):
    h, w = a.shape[:2]; im = bpy.data.images.new(n, w, h, is_data=True); o = np.ones((h, w, 4), 'f'); o[:, :, :3] = np.clip(a, 0, 1)
    im.pixels.foreach_set(o.ravel()); im.filepath_raw = os.path.join(D, n + '.png'); im.file_format = 'PNG'; im.save()
def shift(a, y, x): return np.roll(np.roll(a, y, 0), x, 1)
N8 = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
day, lamps = read('light-day'), read('light-lamps')
def surfaces(size):
    """Which connected surface owns each texel (-1 = the gap between them), so light is never borrowed from another object."""
    bpy.ops.import_scene.gltf(filepath=os.path.join(D, 'shop-raw.glb')); T_ = []
    for o in bpy.data.objects:
        if o.type != 'MESH' or not o.data.uv_layers or o.name.startswith('Ground'): continue    # the ground has its own texture
        me = o.data; me.calc_loop_triangles(); uv = np.empty(len(me.loops) * 2, 'f'); me.uv_layers[0].data.foreach_get('uv', uv)
        t = np.empty(len(me.loop_triangles) * 3, 'i'); me.loop_triangles.foreach_get('loops', t); T_.append(uv.reshape(-1, 2)[t].reshape(-1, 3, 2))
    tri = np.concatenate(T_) * size
    _, key = np.unique(np.round(tri.reshape(-1, 2) * 16).astype('i8') @ np.array([1 << 24, 1]), return_inverse=True); key = key.reshape(-1, 3)
    lab = np.arange(key.max() + 1)                         # join triangles that share a corner
    while True:
        m = lab[key].min(1); new = lab.copy(); np.minimum.at(new, key.ravel(), np.repeat(m, 3)); new = new[new]
        if (new == lab).all(): break
        lab = new
    own = np.full((size, size), -1, 'i4'); near = own.copy()
    for t, k in zip(tri, lab[key[:, 0]]):
        lo = np.maximum(np.floor(t.min(0) - 1), 0).astype(int); hi = np.minimum(np.ceil(t.max(0) + 1), size).astype(int)
        e = np.roll(t, -1, 0) - t; ln = np.hypot(e[:, 0], e[:, 1]); ar = e[0, 0] * e[1, 1] - e[0, 1] * e[1, 0]
        if ln.min() < 1e-6 or (hi <= lo).any(): continue
        x = np.arange(lo[0], hi[0]) + .5; y = (np.arange(lo[1], hi[1]) + .5)[:, None]; g = 1 if ar > 0 else -1
        d = np.min([g * (e[q, 0] * (y - t[q, 1]) - e[q, 1] * (x - t[q, 0])) / ln[q] for q in range(3)], 0)
        w = (slice(lo[1], hi[1]), slice(lo[0], hi[0])); own[w][d >= 0] = k; near[w][d >= -.75] = k
    return np.where(own >= 0, own, near)
own = surfaces(day.shape[0])
hole = (day.max(2) < .07) & (lamps.max(2) < .07)            # no light from anywhere: inside another object, or simply dark
hole = hole | np.any([shift(hole, *s) & (shift(own, *s) == own) for s in N8[:4]], 0)    # and the half-covered texel next to it
def fill(a):
    a = a.copy(); ok = ~hole & (own >= 0)
    def grow(rounds, same):
        nonlocal ok
        for _ in range(rounds):
            s = np.zeros_like(a); n = np.zeros(ok.shape, 'f')
            for k in N8:
                g = shift(ok, *k)
                if same: g = g & (shift(own, *k) == own)
                s += shift(a, *k) * g[..., None]; n += g
            new = ~ok & (n > 0)
            if same: new &= own >= 0
            a[new] = s[new] / n[new][:, None]; ok = ok | new
    grow(10, True)                                       # from the same surface
    bare = (own >= 0) & ~ok & (day.max(2) + lamps.max(2) == 0)
    ok = ok | ((own >= 0) & ~bare)                       # a surface that is dark all over stays dark
    grow(4, False)                                       # then the gaps, so edges do not pick up black
    a[bare] = np.minimum(a[bare], .45)                   # slivers too thin to bake: borrow from next door, but never a bright lamp
    return a
def despeckle(a):                                        # replace lone bright or dark specks with their neighbourhood's median
    out = a.copy(); h = a.shape[0]; step = 256
    for y in range(0, h, step):
        rows = np.arange(y - 2, min(h, y + step) + 2) % h; b = a[rows]
        med = np.median(np.stack([np.roll(np.roll(b, dy, 0), dx, 1) for dy in range(-2, 3) for dx in range(-2, 3)]), 0)[2:-2]
        cur = a[y:y + step]; bad = np.abs(cur - med).max(2) > .035 + .1 * med.max(2); bad &= cur.max(2) > med.max(2)
        out[y:y + step][bad] = med[bad]
    return out
def denoise(a):                                          # small edge-aware filter in light space
    for r, sig in ((1, .07), (2, .05), (1, .04)):
        acc = a.copy(); wt = np.ones(a.shape[:2] + (1,), 'f')
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                if dy == dx == 0: continue
                b = shift(a, dy * r, dx * r); w = np.exp(-((b - a) ** 2).sum(2, keepdims=True) / (2 * sig * sig) - (dy * dy + dx * dx) / 6); acc += b * w; wt += w
        a = acc / wt
    return a
for n, a in (('light-day', day), ('light-lamps', lamps)): write(denoise(despeckle(fill(a))), n + '-clean')
for n in ('ground-day', 'ground-lamps'):
    a = read(n)
    for _ in range(14): a = (a + sum(np.roll(a, s, ax) for s in (-1, 1) for ax in (0, 1))) / 5
    write(a, n + '-clean')
print('CLEANED holes %.1f%%' % (hole.mean() * 100))
