"""BrandPulse Digital Marketing page: three little roads that lead to one shop.
Run:  blender -b --factory-startup -P 1_build_street.py -- <output.blend> <Fraunces.ttf>
Posts, Search and Ads each have a road. The board on the right shows which road brought people.
Modelling tools and colours come from ../../home-shop/scripts/1_build_shop.py. Front faces -Y, 1 unit = 1 metre.
"""
import os
HOME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../home-shop/scripts/1_build_shop.py')).read()
def part(a, b): return HOME[HOME.index(a):HOME.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET')); exec(part('def plant(', 'plant(-3.72')); exec(part('def lamppost(', 'lamppost(-3.75'))
def cup(x, y, z, c, s=1): lathe('Cup', [(.03 * s, 0), (.043 * s, .01 * s), (.05 * s, .05 * s), (.05 * s, .1 * s), (.044 * s, .1 * s), (.04 * s, .03 * s)], (x, y, z), c, 'enamel', 24); tube('CupEar', arc((x + .05 * s, y, z + .055 * s), .028 * s, -80, 80, 8), .008 * s, c, 'enamel', 8)
def later(o): o['bubble'] = 1; return o          # moved or shown by the site, so it leaves no shadow in the baked light

# ================= GROUND =================
use('Building')
box('Plinth', (6.5, 4.8, .26), (0, -.35, -.2), 'teakd', 'wood', .06, seg=3); box('PlinthTop', (6.38, 4.68, .08), (0, -.35, -.05), 'teak', 'wood', .02); box('Lawn', (6.26, 4.56, .05), (0, -.35, .005), lin('#7FA978'), 'matte', .015, seg=2, vary=0)
tube('PlinthLine', [(-3.26, -2.76, -.2), (3.26, -2.76, -.2), (3.26, 2.06, -.2)], .014)
DOOR = (1.35, .02)
ROADS = [[(-3.1, -.5), (-2.1, -.55), (-1.0, -.7), (.2, -.75), (1.1, -.45), DOOR], [(-1.5, -2.55), (-1.15, -1.95), (-.4, -1.55), (.6, -1.25), (1.2, -.75), DOOR], [(2.0, -2.55), (1.85, -1.95), (1.6, -1.4), (1.4, -.7), DOOR]]
def smooth(P, n=14):
    P = [Vector((*p, 0)) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        for k in range(n): t = k / n; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [P[-2]]
def along(L, step, start=0):                      # evenly spaced points with their direction
    d = start; s = 0; out = []
    for a, b in zip(L, L[1:]):
        l = (b - a).length
        while d <= s + l: out.append((a.lerp(b, (d - s) / l), (b - a).normalized())); d += step
        s += l
    return out
PLAZA = Vector((1.35, -.33, 0)); cyl('Plaza', .72, .05, (PLAZA.x, PLAZA.y, .04), 'cream', 'matte', seg=48); cyl('PlazaRing', .58, .052, (PLAZA.x, PLAZA.y, .041), 'terral', 'matte', seg=48); cyl('PlazaIn', .5, .054, (PLAZA.x, PLAZA.y, .042), 'cream', 'matte', seg=48)
for r, road in enumerate(ROADS):
    L = smooth(road); segs = [[] for _ in range(4)]
    for p, t in along(L, .215, .1):
        if (p - PLAZA).length > .78:
            box('Slab', (.2, .5, .04), (p.x, p.y, .042), random.choice(['cream', 'plaster', 'stone']), 'matte', .012, rot=(0, 0, math.atan2(t.y, t.x)), vary=.06)
    pts = [(p, t) for p, t in along(L, .3, .14) if (p - PLAZA).length > .85]
    for i, (p, t) in enumerate(pts):
        for sg in (-1, 1):
            q = p + Vector((-t.y, t.x, 0)) * sg * .32; cyl('Stud', .034, .07, (q.x, q.y, .06), 'brass', 'brass', seg=14)
            segs[min(3, i * 4 // len(pts))].append(ball('b', .042, (q.x, q.y, .11), lin('#FFC55E'), 'glow_marketing', 2, vary=0))
    for s, B in enumerate(segs): later(join(f'Way_{r}_{s}', B, tuple(sum((b.location for b in B), Vector()) / len(B)), True))
# road signs
for i, (x, y) in enumerate([(-2.95, -.98), (-.82, -2.5), (1.42, -2.5)]):
    tube('SignPost', [(x, y, .02), (x, y, .92)], .028, 'teakd', 'wood', 12); ball('SignTop', .045, (x, y, .95), 'brass', 'brass', 2); M = at(x + .02, y - .045, .72, 0, 0, .12)
    rplate('SignPlate', .62, .22, .03, .04, ['amber', 'green', 'terra'][i], 'enamel', M, .005); decal('SignFace', f'sign{i}', .57, .19, M @ at(0, -.0015, 0), True, .03)

# ================= THE SHOP =================
use('Shop'); SX, SW, FY = .65, 2.7, .25; X0, X1 = SX - SW / 2, SX + SW / 2
box('Walls', (SW, 1.4, 2.05), (SX, FY + .72, 1.04), 'plaster', 'matte', .015, vary=0); box('Skirt', (SW + .04, 1.44, .22), (SX, FY + .72, .13), 'terral', 'matte', .015)
box('Roof', (SW + .2, 1.6, .1), (SX, FY + .7, 2.1), 'teakd', 'wood', .02); box('Parapet', (SW + .1, .1, .34), (SX, FY - .02, 2.3), 'green', 'enamel', .02); box('ParapetCap', (SW + .2, .16, .05), (SX, FY - .02, 2.49), 'brass', 'brass', .012)
rplate('NameEdge', 1.5, .33, .012, .04, 'brass', 'brass', at(SX, FY - .083, 2.3), .003); decal('ShopName', 'name', 1.45, .286, at(SX, FY - .0845, 2.3), True, .03)
# door
dx = DOOR[0]; box('DoorFrame', (.78, .08, 1.5), (dx, FY - .02, .8), 'teakd', 'wood', .015); box('DoorGlow', (.62, .03, 1.38), (dx, FY - .055, .76), lin('#FFD58C'), 'glow_marketing', .004, vary=0)
for x in (dx - .3, dx, dx + .3): box('DoorBar', (.045, .035, 1.38), (x, FY - .07, .76), 'teak', 'wood', .006)
for z in (.1, .62, 1.42): box('DoorRail', (.64, .035, .06), (dx, FY - .072, z), 'teak', 'wood', .006)
box('DoorPanel', (.6, .025, .48), (dx, FY - .062, .36), 'teakl', 'wood', .01); ball('DoorKnob', .026, (dx + .06, FY - .1, .72), 'brass', 'brass', 2); box('Step', (.86, .3, .09), (dx, FY - .18, .08), 'stone', 'matte', .015)
# window with the shop's page in it
wx = .0; box('WinFrame', (1.22, .1, 1.02), (wx, FY - .02, 1.1), 'teakd', 'wood', .015); box('WinGlow', (1.1, .02, .9), (wx, FY - .072, 1.1), lin('#FFE3AE'), 'glow_marketing', .003, vary=0); box('WinSill', (1.34, .26, .06), (wx, FY - .14, .58), 'teak', 'wood', .012)
decal('Page', 'page', .86, .699, at(wx, FY - .088, 1.19), True, .02); rplate('PageEdge', .89, .73, .004, .025, 'deep', 'enamel', at(wx, FY - .0845, 1.19), 0)
for x, c in ((-.47, 'blue'), (-.33, 'blue'), (.3, 'terral'), (.44, 'blue')): cup(wx + x, FY - .18, .61, c, 1.35)
# awning
N = 12; aw = (SW + .1) / N
for i in range(N):
    x0 = X0 - .05 + i * aw; c = 'green' if i % 2 == 0 else 'cream'; bm = bmesh.new(); prof = [(FY - .06, 2.02), (FY - .3, 1.92), (FY - .52, 1.76)]
    g_ = [[bm.verts.new((x0 + aw * u, y, z)) for u in (0, 1)] for y, z in prof]; g_ += [[bm.verts.new((x0 + aw * u, y, z - .02)) for u in (0, 1)] for y, z in prof[::-1]]
    for k in range(len(g_)): q = g_[(k + 1) % len(g_)]; bm.faces.new((g_[k][0], g_[k][1], q[1], q[0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); finish('Awning', bm, c, 'matte', vary=.02)
    prism('Scallop', [(x0, 1.76), (x0 + aw, 1.76)] + [(x0 + aw / 2 + aw / 2 * math.cos(a), 1.69 - .08 * math.sin(a)) for a in [math.pi * k / 10 for k in range(11)]], FY - .535, FY - .52, c)
tube('AwningBar', [(X0 - .05, FY - .52, 1.76), (X1 + .05, FY - .52, 1.76)], .013)
for x in (X0 + .1, X1 - .1): tube('AwningArm', [(x, FY, 1.5), (x, FY - .5, 1.75)], .01)
plant(X0 + .1, FY - .3, .72, 'blue', .03); plant(X1 - .12, FY - .22, .7, 'terra', .03)
# rooftop: water tank, chai chairs, little lights
cyl('Tank', .26, .42, (1.55, 1.25, 2.38), 'ink', 'enamel', seg=32); cyl('TankLid', .13, .06, (1.55, 1.25, 2.62), 'ink', 'enamel', seg=24)
# the big pin that says "here"
PX, PY, PZ = SX, .75, 2.62; prof = [(.004, 0), (.05, .1), (.13, .25), (.2, .42), (.225, .54), (.205, .66), (.14, .75), (.06, .79), (.01, .8)]
later(join('Pin', [lathe('pb', [(r * 1.25, z * 1.25) for r, z in prof], (PX, PY, PZ), 'terra', 'enamel', 48), cyl('pd', .13, .1, (PX, PY - .245, PZ + .69), 'cream', 'matte', seg=36, rot=(math.pi / 2, 0, 0), vary=0)], (PX, PY, PZ), True))
o = later(join('Enquiry', [rplate('eb', .78, .41, .02, .045, lin('#2A8A6C'), 'glow_marketing', at(1.42, -.42, 1.6), .004, 7), decal('ed', 'enquiry', .74, .378, at(1.42, -.4215, 1.6), True, .035)], (1.42, -.42, 1.4), True))

# ================= POSTS: camera and week board =================
use('Posts'); BX, BY = -2.02, .82; BM = at(BX, BY, 1.0, math.radians(-7))
rplate('BoardBack', 1.36, 1.1, .04, .03, 'teak', 'wood', BM @ at(0, .004, 0), .008); decal('Week', 'week', 1.28, 1.024, BM)
for sg in (-1, 1): tube('BoardLeg', [(BX + sg * .5, BY + .14, 1.5), (BX + sg * .58, BY + .1, .03)], .026, 'teakd', 'wood', 12)
tube('BoardLeg', [(BX, BY + .1, 1.4), (BX, BY + .5, .03)], .026, 'teakd', 'wood', 12)
for i in range(6):
    cx = 45 + (i % 3) * 285 + 120; cy = (22 + 80 + 8) + (i // 3) * 290 + 40 + 120
    L = BM @ at((cx / 900 - .5) * 1.28, -.008, (.5 - cy / 720) * 1.024, 0, random.uniform(-.05, .05), 0)
    later(join(f'Photo_{i}', [rplate('pf', .345, .345, .006, .008, 'white', 'matte', L, 0), decal('ph', f'photo{i}', .32, .32, L @ at(0, -.0015, 0), True), ball('pin', .016, tuple(L @ Vector((0, -.012, .15))), 'terra', 'enamel', 2, vary=0)], tuple(L.translation), True))
# the little photo table
tx, ty = -2.55, .12; cyl('TableTop', .22, .04, (tx, ty, .5), 'teakl', 'wood', seg=40); cyl('TableLeg', .03, .46, (tx, ty, .26), 'teakd', 'wood', seg=16); cyl('TableFoot', .14, .03, (tx, ty, .045), 'teakd', 'wood', seg=32); cup(tx, ty, .52, 'blue', 1.9)
tube('Sweep', [(tx - .2, ty + .13, .53), (tx - .2, ty + .13, .92)], .008); tube('Sweep', [(tx + .2, ty + .13, .53), (tx + .2, ty + .13, .92)], .008); box('SweepCloth', (.42, .01, .38), (tx, ty + .13, .73), 'rose', 'matte', .002, vary=0)
kx, ky, kz = -2.02, -.12, .82;
A = Vector((tx - kx, ty - ky, 0)).normalized(); rz = math.atan2(A.y, A.x) + math.pi / 2; KM = at(kx, ky, kz, 0, 0, rz)
rplate('CamBody', .3, .2, .13, .03, 'ink', 'enamel', KM @ at(0, 0, 0), .01, 6); rplate('CamTop', .12, .05, .08, .012, 'ink', 'enamel', KM @ at(0, .02, .12), .006); rplate('CamBand', .302, .07, .1, .012, 'terra', 'matte', KM @ at(0, .012, -.02), .002)
o = cyl('Lens', .075, .12, (0, 0, 0), 'ink', 'enamel', seg=32); o.matrix_world = KM @ at(0, -.05, 0, math.pi / 2); o = cyl('LensRing', .08, .02, (0, 0, 0), 'brass', 'brass', seg=32); o.matrix_world = KM @ at(0, -.1, 0, math.pi / 2); o = cyl('Glass', .056, .012, (0, 0, 0), 'blue', 'enamel', seg=32); o.matrix_world = KM @ at(0, -.114, 0, math.pi / 2)
for a in (0, 2.1, 4.2): tube('Tripod', [(kx, ky, kz - .1), (kx + .2 * math.cos(a + .4), ky + .2 * math.sin(a + .4), .03)], .014, 'teakl', 'wood', 10)
f = KM @ Vector((0, -.02, .19)); later(join('Flash', [ball('fl', .09, tuple(f), lin('#FFFFFF'), 'glow_marketing', 3, vary=0)] + [tube('ray', [tuple(f + Vector((math.cos(a) * .13, -.02, math.sin(a) * .13))), tuple(f + Vector((math.cos(a) * .22, -.02, math.sin(a) * .22)))], .012, lin('#FFE9B0'), 'glow_marketing') for a in [k * math.pi / 4 for k in range(8)]], tuple(f), True))

# ================= SEARCH: a phone as tall as a person =================
use('Search'); FX, FY2 = -2.45, -1.72; PM = at(FX, FY2, .88, math.radians(-6), 0, .1)
rplate('PhoneBody', .8, 1.5, .07, .1, 'ink', 'enamel', PM, .014, 10); cyl('PhoneFoot', .34, .06, (FX, FY2 + .06, .06), 'brass', 'brass', seg=48); cyl('PhoneFoot2', .4, .04, (FX, FY2 + .06, .04), 'teakd', 'wood', seg=48)
for k in range(2): later(join(f'Screen_{k}', [decal('s', f'screen{k}', .74, 1.446, PM @ at(0, -.002 - k * .0012, 0), True, .075, 10)], tuple(PM.translation), True))
q = PM @ Vector(((310 / 440 - .5) * .74, -.03, (.5 - (120 + 238) / 860) * 1.446)); prof = [(.002, 0), (.02, .05), (.05, .11), (.058, .15), (.045, .19), (.012, .212)]
later(join('MapPin', [lathe('mp', prof, tuple(q), 'terra', 'enamel', 28), cyl('md', .024, .03, tuple(q + Vector((0, -.052, .145))), 'cream', 'matte', seg=20, rot=(math.pi / 2, 0, 0), vary=0)], tuple(q), True))

# ================= ADS: a megaphone on its sign =================
use('Ads'); ax, ay = 1.42, -2.5; H = at(ax - .05, ay, 1.08, math.radians(78), 0, math.radians(60)) @ Matrix.Scale(.8, 4)
lathe('Horn', [(.05, -.1), (.055, .02), (.09, .16), (.2, .32), (.215, .33), (.185, .315), (.08, .16), (.03, .04)], (0, 0, 0), 'terra', 'enamel', 36, H); lathe('HornBack', [(.03, -.17), (.065, -.16), (.065, -.09), (.03, -.09)], (0, 0, 0), 'cream', 'enamel', 28, H)

# ================= RESULT BOARD AND BUDGET =================
use('Results'); RX, RY = 2.6, -.72; W3 = .36
box('ResBoard', (1.16, .05, 1.12), (RX, RY + .03, 1.03), 'deep', 'enamel', .015, vary=0); box('ResFrame', (1.24, .04, 1.2), (RX, RY + .05, 1.03), 'teak', 'wood', .012)
for sg in (-1, 1): tube('ResLeg', [(RX + sg * .5, RY + .06, .5), (RX + sg * .52, RY + .08, .03)], .03, 'teakd', 'wood', 12)
decal('Tally', 'tally', 1.1, .2895, at(RX, RY + .0035, 1.42)); box('Ledge', (1.16, .16, .04), (RX, RY - .06, .67), 'teak', 'wood', .008); decal('Labels', 'labels', 1.1, .1303, at(RX, RY + .003, .56))
for i, (h, c) in enumerate([(.3, 'amber'), (.5, 'mint'), (.14, 'terral')]): later(join(f'Bar_{i}', [box('b', (.2, .09, h), (RX + (i - 1) * W3, RY - .06, .69 + h / 2), c, 'enamel', .012, seg=2, vary=0)], (RX + (i - 1) * W3, RY - .06, .69), True))
TY = RY - .48; box('MoneyTop', (1.2, .36, .05), (RX, TY, .4), 'teakl', 'wood', .012); decal('Money', 'money', .76, .08, at(RX, TY - .182, .325)); box('MoneyFront', (1.1, .03, .11), (RX, TY - .165, .325), 'teak', 'wood', .008)
for sx in (-1, 1):
    for sy in (-1, 1): cyl('MoneyLeg', .024, .36, (RX + sx * .53, TY + sy * .12, .2), 'teakd', 'wood', seg=14)
def coin(x, y, z): return [cyl('Coin', .085, .03, (x, y, z), 'brass', 'brass', seg=32), cyl('CoinIn', .062, .034, (x, y, z), 'mari2', 'brass', seg=32, bev=.002)]
for i, n in enumerate((3, 3, 1)):
    for k in range(n): coin(RX + (i - 1) * W3 + random.uniform(-.006, .006), TY - .03, .441 + k * .034)
for k in range(3): later(join(f'Coin_{k}', coin(RX + W3, TY - .03, .441 + (k + 1) * .034), (RX + W3, TY - .03, .441 + (k + 1) * .034), True))

# ================= NEIGHBOURS =================
use('Neighbours')
for x, w, h, c, rc in ((-2.62, 1.0, 1.35, 'rose', 'terrad'), (-1.62, .9, 1.75, 'mint', 'teakd'), (-1.02, .22, 1.0, 'stone', 'stoned')):
    box('House', (w, .62, h), (x, 1.55, h / 2 + .02), c, 'matte', .012); 
    if w > .5:
        prism('HouseRoof', [(x - w / 2 - .06, h), (x + w / 2 + .06, h), (x, h + .34)], 1.2, 1.9, rc)
        for k in (-1, 1): box('HWinF', (.24, .03, .32), (x + k * w * .23, 1.235, h - .28), 'cream', 'matte', .006); box('HWin', (.18, .03, .26), (x + k * w * .23, 1.228, h - .28), lin('#FFD58C'), 'glow_marketing', .003, vary=0)
def tree(x, y, s=1):
    cyl('Trunk', .045 * s, .6 * s, (x, y, .32 * s), 'teakd', 'wood', .035 * s, 12)
    for (a, b, c_, r) in ((0, 0, .85, .3), (.17, .05, .72, .2), (-.16, -.04, .74, .21), (.03, -.12, .68, .19)): ball('Crown', r * s, (x + a * s, y + b * s, c_ * s), random.choice(['leaf', 'leafd']), 'matte', 3, vary=.1)
tree(2.55, .75, 1.45); tree(2.98, -.05, .9); tree(-.98, .62, .95); tree(-.3, -2.42, .62)
for x, y, r in ((2.2, 1.2, .2), (2.9, .4, .16), (.55, -2.3, .17), (.85, -2.42, .13), (-1.0, -.15, .14), (-.72, -.02, .1), (3.0, -1.75, .13)): ball('Bush', r, (x, y, r * .7), random.choice(['leaf', 'leafd']), 'matte', 3, (1, 1, .85), .1)
for _ in range(26):
    x, y = random.uniform(-.6, 1.3), random.uniform(-2.5, -1.95); ball('Flower', .028, (x, y, .06), random.choice(['mari2', 'rose', 'cream', 'marigold']), 'matte', 2)
lamppost(-.72, -.18)
# a bench for whoever is waiting
bx, by = .25, -1.98; [box('BenchSeat', (.7, .07, .025), (bx, by + k * .085, .27), 'teakl', 'wood', .006) for k in (-1, 0, 1)]; [box('BenchBack', (.7, .02, .07), (bx, by + .14, .4 + k * .1), 'teakl', 'wood', .006) for k in (0, 1)]
for sg in (-1, 1): box('BenchLeg', (.03, .26, .24), (bx + sg * .3, by, .14), 'deep', 'enamel', .006); box('BenchUp', (.03, .025, .4), (bx + sg * .3, by + .155, .36), 'deep', 'enamel', .006)

# ================= PEOPLE (little turned-wood figures) =================
use('People')
def person(name, x, y, body, hair, skin, bag=None, move=True, face=0):
    B = [lathe('body', [(.1, 0), (.125, .03), (.13, .12), (.105, .27), (.075, .38), (.05, .42), (.03, .43)], (x, y, .07), body, 'enamel', 36), cyl('neck', .035, .06, (x, y, .5), skin, 'matte', seg=20, vary=0), ball('head', .1, (x, y, .6), skin, 'matte', 3, vary=0), ball('hair', .108, (x, y + .026, .634), hair, 'matte', 3, (1, 1, .95), vary=0), *[ball('eye', .0125, (x - math.sin(face + sg * .37) * .099, y - math.cos(face + sg * .37) * .099, .6), 'ink', 'enamel', 2, vary=0) for sg in (-1, 1)], cyl('foot', .125, .02, (x, y, .075), 'teakd', 'wood', seg=36, vary=0)]
    if hair != 'ink2': B.append(ring('collar', (x, y, .475), .062, .016, 'cream', 'matte', 'xy', 24))
    for sg in (-1, 1): B.append(tube('arm', [(x + sg * .07, y, .43), (x + sg * .13, y - .02, .34), (x + sg * .135, y - .05, .25)], .026, body, 'enamel', 10)); B.append(ball('hand', .03, (x + sg * .135, y - .055, .235), skin, 'matte', 2, vary=0))
    if name in ('P_1', 'P_3'): B.append(ball('bun', .055, (x, y + .09, .7), hair, 'matte', 3, vary=0))      # different people, different hair
    if name == 'P_1': B += [ball('side', .04, (x + sg * .095, y + .02, .56), hair, 'matte', 2, (1, 1, 1.7), vary=0) for sg in (-1, 1)]
    if bag: B += [box('bag', (.09, .06, .11), (x + .15, y - .055, .16), bag, 'matte', .01, vary=0)]
    o = join(name, B, (x, y, .07), move); return later(o) if move else o
SK = [lin('#C68B5E'), lin('#A9683F'), lin('#8A5230')]
person('P_0', -1.72, -2.02, 'amber', 'ink', SK[0], 'terra'); person('P_1', -1.35, -.66, 'rose', 'ink', SK[1], 'cream'); person('P_2', 1.78, -1.75, 'blue', 'ink', SK[2]); person('P_3', -.1, -1.44, 'green', 'ink', SK[1], 'mari2'); person('P_4', .4, -.74, 'cream', 'steel', SK[0])
person('Owner', dx + .62, FY - .42, 'green', 'ink', SK[1], move=False); person('Photographer', kx + .3, ky - .02, 'terral', 'ink', SK[2], move=False, face=.9)

# ---------- camera, light, ground ----------
exec(part("use('Lights_and_camera')", 'LAMPS = {'))
LAMPS = {'street': [(-2.0, -.5, 2.1, 38), (-1.7, -2.5, 1.7, 20), (-.39, -.18, 1.93, 14)], 'shop': [(.0, -.45, 1.62, 13), (1.35, -.16, 1.64, 13), (1.0, -1.9, 1.9, 12), (.65, -.6, 2.7, 6)], 'board': [(2.5, -1.45, 1.75, 22)]}
exec(part('for z, L in LAMPS.items()', 'g = bmesh.new(); bmesh.ops.create_grid'))
g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=9.5); use('Ground'); finish('Ground', g, lin('#F7F5F0'), 'matte', (0, -.35, -.33), vary=0)
exec(HOME[HOME.index('bpy.context.view_layer.update()\ntris'):])
