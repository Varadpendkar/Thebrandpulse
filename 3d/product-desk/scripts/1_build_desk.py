"""BrandPulse Product Building page: a tiny crew builds a shop's website on a craftsman's desk.
Run:  blender -b --factory-startup -P 1_build_desk.py -- <output.blend> <Fraunces.ttf>
Sketch, cardboard prototype, the crane that builds the real site, and the keys for the owner.
Modelling tools come from ../../home-shop, the little people from ../../marketing-street. Front faces -Y, 1 unit = 1 metre.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
HOME = open(os.path.join(HERE, '../../home-shop/scripts/1_build_shop.py')).read(); STREET = open(os.path.join(HERE, '../../marketing-street/scripts/1_build_street.py')).read()
def part(a, b, src=HOME): return src[src.index(a):src.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET')); exec(part('def cup(', '# ================= GROUND', STREET)); exec(part('def person(', "SK = [", STREET))
flat = lambda x, y, z, rz=0: at(x, y, z, 0, 0, rz) @ at(0, 0, 0, -math.pi / 2)       # lay a plate or picture on the desk

# ================= DESK AND CUTTING MAT =================
use('Building')
box('Plinth', (6.5, 4.8, .26), (0, -.35, -.2), 'teakd', 'wood', .06, seg=3); box('PlinthTop', (6.42, 4.72, .1), (0, -.35, -.04), 'teak', 'wood', .03, seg=2)
tube('PlinthLine', [(-3.26, -2.76, -.2), (3.26, -2.76, -.2), (3.26, 2.06, -.2)], .014)
MATC, LINE = lin('#2F7560'), lin('#7DB7A2'); rplate('Mat', 6.02, 4.3, .03, .14, MATC, 'matte', flat(0, -.35, .045), .008, 8)
def line(x, y, w, d): box('MatLine', (w, d, .004), (x, y, .0465), LINE, 'matte', 0, vary=0, nobottom=True)
for y in (-2.36, 1.66): line(0, y, 5.7, .022)
for x in (-2.85, 2.85): line(x, -.35, .022, 4.04)
for i in range(1, 12): line(-2.85 + i * .475, -.35, .008, 4.0)
for j in range(1, 9): line(0, -2.36 + j * .4467, 5.68, .008)

# ================= THE WEBSITE AND ITS CRANE =================
use('Site'); SX, SF, SZ, SW = .85, .7, 1.42, 2.5; SH = SW * .716
rplate('SiteFrame', SW + .2, SH + .2, .12, .07, 'teak', 'wood', at(SX, SF + .012, SZ), .015, 8); rplate('SiteIn', SW + .06, SH + .06, .03, .03, 'deep', 'enamel', at(SX, SF - .004, SZ), .004, 5); decal('Wire', 'wire', SW, SH, at(SX, SF - .0055, SZ), True)
for sg in (-1, 1):
    tube('SiteLeg', [(SX + sg * 1.05, SF + .1, .6), (SX + sg * 1.05, SF + .1, .06)], .05, 'teakd', 'wood', 16); tube('SiteProp', [(SX + sg * 1.05, SF + .12, 1.5), (SX + sg * 1.05, SF + .75, .06)], .035, 'teakd', 'wood', 12); box('SiteFoot', (.3, .5, .05), (SX + sg * 1.05, SF + .12, .07), 'teakl', 'wood', .012)
for i, k in enumerate(['nav', 'img', 'head', 'text', 'c0', 'c1', 'c2', 'cta']):
    x, y, w, h = RECT['b_' + k]; X, Z = SX + ((x + w / 2) / 1000 - .5) * SW, SZ + (.5 - (y + h / 2) / 716) * SH; w, h = w / 1000 * SW, h / 1000 * SW; L = at(X, SF - .055, Z)
    later(join(f'Block_{i}', [rplate('b', w, h, .045, .016, lin('#2A8A6C') if k == 'cta' else lin('#FFFDF8') if k != 'nav' else 'deep', 'glow_product', L, .004, 3), decal('d', 'b_' + k, w - .008, h - .008, L @ at(0, -.0012, 0), True, .013, 3)], (X, SF - .055, Z), True))
CX, CY, JZ = -.92, .42, 3.02
box('CraneBase', (.62, .62, .12), (CX, CY, .1), 'stone', 'matte', .02); box('CraneBase2', (.44, .44, .1), (CX, CY, .2), 'ink', 'enamel', .015)
c4 = [(-.13, -.13), (.13, -.13), (.13, .13), (-.13, .13)]
for a, b in c4: tube('Mast', [(CX + a, CY + b, .2), (CX + a, CY + b, JZ + .02)], .02, 'mari2', 'enamel', 10)
for k in range(8):
    z0, z1 = .25 + k * .34, .59 + k * .34
    for q in range(4): a, b = c4[q], c4[(q + 1) % 4]; a, b = (a, b) if k % 2 else (b, a); tube('Lattice', [(CX + a[0], CY + a[1], z0), (CX + b[0], CY + b[1], z1)], .01, 'mari2', 'enamel', 8)
for dy, dz in ((-.1, 0), (.1, 0), (0, .2)): tube('Jib', [(CX - .75, CY + dy, JZ + dz), (2.75, CY + dy, JZ + dz)], .017, 'mari2', 'enamel', 10)
for k in range(14):
    x = CX - .62 + k * .25
    for dy in (-.1, .1): tube('JibLace', [(x, CY + dy, JZ), (x + .125, CY, JZ + .2), (x + .25, CY + dy, JZ)], .008, 'mari2', 'enamel', 8)
tube('Peak', [(CX, CY, JZ + .1), (CX, CY, JZ + .58)], .025, 'mari2', 'enamel', 10); tube('Stay', [(CX - .7, CY, JZ + .2), (CX, CY, JZ + .57), (1.6, CY, JZ + .2)], .009, 'ink', 'matte'); box('Counter', (.34, .3, .3), (CX - .66, CY, JZ - .1), 'terra', 'enamel', .02)
box('Cab', (.3, .3, .34), (CX + .01, CY - .3, JZ - .22), 'terra', 'enamel', .03, seg=3); box('CabGlass', (.22, .02, .17), (CX + .01, CY - .452, JZ - .17), 'mint', 'enamel', .008, vary=0); ball('PeakLamp', .04, (CX, CY, JZ + .61), lin('#FFC55E'), 'glow_product', 3, vary=0)
bx, bz = SX + ((150) / 1000 - .5) * SW, SZ + (.5 - 418 / 716) * SH + .1
later(join('Trolley', [box('t', (.2, .26, .07), (bx, CY, JZ - .045), 'ink', 'enamel', .012, vary=0)], (bx, CY, JZ - .045), True))
later(join('Cable', [cyl('c', .009, 1, (bx, CY, JZ - .58), 'ink', 'matte', seg=10, bev=0)], (bx, CY, JZ - .08), True))
later(join('Hook', [box('bar', (.3, .035, .035), (bx, CY, bz + .13), 'brass', 'brass', .008, vary=0), cyl('blk', .05, .1, (bx, CY, bz + .2), 'terra', 'enamel', seg=20, vary=0)] + [tube('s', [(bx + sg * .13, CY, bz + .13), (bx + sg * .13, CY, bz)], .007) for sg in (-1, 1)], (bx, CY, bz), True))
# pallet with spare blocks, where the crane picks up
for k in (-1, 0, 1): box('Pallet', (.62, .13, .04), (2.62, .38 + k * .18, .1), 'teakl', 'wood', .008); box('PalletFoot', (.1, .5, .05), (2.62 + k * .25, .38, .065), 'teak', 'wood', .006)
for k, (w, c) in enumerate(((.52, 'cream'), (.46, 'mint'), (.5, 'mari2'), (.4, 'cream'))): box('Spare', (w, .36, .05), (2.62 + .01 * k, .38, .15 + k * .054), c, 'enamel', .012, rot=(0, 0, (-.08, .06, -.03, .1)[k]))

# ================= SKETCH: an open notebook and a pencil =================
use('Sketch'); NX, NY = -2.05, .72; NM = at(NX, NY, .72, math.radians(-32))
rplate('Cover', 1.62, 1.18, .05, .04, 'terra', 'matte', NM @ at(0, .035, 0), .008); rplate('Pages', 1.55, 1.11, .04, .02, 'paper', 'matte', NM @ at(0, 0, 0), .004)
PW, PH_ = 1.4, .98
for i, k in enumerate(['nav', 'left', 'img', 'cards']):
    x, y, w, h = RECT['s_' + k]; y -= 1250; later(join(f'Sketch_{i}', [decal('s', 's_' + k, w / 1000 * PW, h / 1000 * PW, NM @ at(((x + w / 2) / 1000 - .5) * PW, -.003, (.5 - (y + h / 2) / 700) * PH_))], tuple(NM @ Vector((((x + w / 2) / 1000 - .5) * PW, -.003, (.5 - (y + h / 2) / 700) * PH_))), True))
for k in range(9): ring('Spiral', tuple(NM @ Vector((-.7 + k * .175, .02, .56))), .045, .009, 'brass', 'brass', 'yz', 20)
prism('Easel', [(NY - .28, .06), (NY + .5, .06), (NY + .34, 1.1), (NY + .28, 1.1)], NX - .5, NX - .42, 'teakl', 'wood', 'x'); prism('Easel', [(NY - .28, .06), (NY + .5, .06), (NY + .34, 1.1), (NY + .28, 1.1)], NX + .42, NX + .5, 'teakl', 'wood', 'x'); box('EaselLip', (1.5, .12, .05), (NX, NY - .37, .235), 'teak', 'wood', .012)
def pencil(name, tip, d, L, r=.055):               # tip position, direction from tip to end
    d = Vector(d).normalized(); M_ = Matrix.Translation(tip) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); f = lambda n, p, c, m, k=6: lathe(n, p, (0, 0, 0), c, m, k, M_)
    return [f('lead', [(.002, 0), (r * .25, r * .9)], 'ink', 'matte', 12), f('wood', [(r * .25, r * .9), (r * .98, r * 3.2)], lin('#E8C48F'), 'wood', 24), f('body', [(r, r * 3.2), (r, L * .86)], 'amber', 'enamel'), f('band', [(r * 1.04, L * .86), (r * 1.04, L * .93)], 'brass', 'brass', 24), f('rub', [(r * .95, L * .93), (r * .95, L * .99), (r * .7, L)], 'rose', 'matte', 24)]
tip = NM @ Vector((.05, -.01, -.1)); later(join('Pencil', pencil('p', tip, (.55, -.35, .9), 1.15), tuple(tip), True))

# ================= PROTOTYPE: a phone made of cardboard =================
use('Prototype'); FX, FY = -1.95, -1.42; PM = at(FX, FY, .84, math.radians(-6), 0, .08)
rplate('Card', .82, 1.36, .07, .06, 'card', 'matte', PM, .008, 6); rplate('CardEdge', .78, 1.32, .003, .04, 'cardd', 'matte', PM @ at(0, -.0015, 0), 0); prism('CardStand', [(FY + .03, .06), (FY + .55, .06), (FY + .1, 1.1)], FX - .04, FX + .02, 'cardd', 'matte', 'x')
box('CardFoot', (.7, .34, .07), (FX, FY + .06, .09), 'card', 'matte', .01)
for k in range(2): later(join(f'Proto_{k}', [decal('p', f'proto{k}', .7, 1.213, PM @ at(0, -.004 - k * .001, 0), True, .02)], tuple(PM.translation), True))
for sg in (-1, 1): box('Tape', (.2, .004, .07), (0, 0, 0), 'mari2', 'matte', .001, vary=0).matrix_world = PM @ at(sg * .36, -.006, .62, 0, sg * .75)
for i, (x, z, r_) in enumerate(((.3, .36, .1), (.33, -.06, -.08))): L = PM @ at(x + .22, -.03, z, 0, r_, 0); later(join(f'Note_{i}', [rplate('n', .36, .36, .006, .006, lin('#FFD98A') if i == 0 else lin('#F6B7A2'), 'matte', L, 0), decal('nd', f'note{i}', .356, .356, L @ at(0, -.0012, 0), True), ball('np', .018, tuple(L @ Vector((0, -.012, .14))), 'terra', 'enamel', 2, vary=0)], tuple(L.translation), True))

# ================= THE SAME SITE ON A PHONE =================
use('Phone'); QM = at(.35, -.95, .6, math.radians(-10), 0, math.radians(-7)); rplate('PhoneBody', .54, .98, .05, .075, 'ink', 'enamel', QM, .01, 10); decal('PhoneFace', 'mobile', .49, .931, QM @ at(0, -.0015, 0), True, .055, 10); cyl('PhoneFoot', .24, .05, (.35, -.88, .075), 'brass', 'brass', seg=48)
later(join('Order', [rplate('eb', .72, .36, .02, .04, lin('#2A8A6C'), 'glow_product', at(.98, -1.0, 1.24), .004, 7), decal('ed', 'order', .68, .333, at(.98, -1.0015, 1.24), True, .03)], (.98, -1.0, 1.1), True))

# ================= KEYS FOR THE OWNER =================
use('Keys'); KX, KY = 2.38, -1.35
for sg in (-1, 1): tube('RackPost', [(KX + sg * .66, KY, .06), (KX + sg * .66, KY, 1.36)], .035, 'teakd', 'wood', 14); ball('RackTop', .055, (KX + sg * .66, KY, 1.39), 'brass', 'brass', 3); box('RackFoot', (.12, .42, .05), (KX + sg * .66, KY, .07), 'teakd', 'wood', .012)
box('RackBar', (1.3, .07, .1), (KX, KY, 1.02), 'teak', 'wood', .015); rplate('RackSign', .92, .24, .04, .04, 'brass', 'brass', at(KX, KY - .03, 1.24), .006); decal('RackName', 'yours', .87, .199, at(KX, KY - .0315, 1.24), True, .025)
for i in range(3):
    x = KX + (i - 1) * .4; tube('RackHook', [(x, KY - .03, 1.02), (x, KY - .1, 1.0), (x, KY - .11, 1.04)], .012); y = KY - .09; z = .985
    K = [ring('bow', (x, y, z - .1), .095, .026, n=36, seg=12), tube('shank', [(x, y, z - .19), (x, y, z - .5)], .024, seg=14), box('bit', (.09, .03, .045), (x + .05, y, z - .46), 'brass', 'brass', .006, vary=0), box('bit', (.065, .03, .04), (x + .04, y, z - .385), 'brass', 'brass', .006, vary=0), rplate('tagb', .36, .135, .012, .03, 'cream', 'matte', at(x - .01, y - .035, z - .27, 0, (-.05, .04, -.03)[i]), .002), decal('tagd', f'tag{i}', .345, .126, at(x - .01, y - .0362, z - .27, 0, (-.05, .04, -.03)[i]), True, .025)]
    later(join(f'Key_{i}', K, (x, y, z), True))

# ================= THINGS ON THE DESK =================
use('Around')
pencil('q', (-.62, -2.3, .115), (1, .1, .012), 1.9, .068)
box('Ruler', (2.4, .2, .035), (0, 0, 0), 'mari2', 'enamel', .006, vary=0).matrix_world = at(1.35, 1.44, .068, 0, 0, .02); decal('RulerFace', 'ruler', 2.38, .19, flat(1.35, 1.44, .0865, .02))
lathe('Mug', [(.3, 0), (.34, .03), (.36, .1), (.36, .74), (.35, .76), (.32, .74), (.31, .2)], (2.78, 1.3, .05), 'blue', 'enamel', 56); tube('MugEar', arc((3.12, 1.3, .44), .19, -85, 85, 14), .045, 'blue', 'enamel', 14); cyl('Coffee', .32, .02, (2.78, 1.3, .66), lin('#5A3520'), 'enamel', seg=48, vary=0)
lathe('TapeRoll', [(.13, 0), (.24, 0), (.24, .13), (.13, .13)], (1.5, -1.98, .05), 'terral', 'matte', 48); cyl('TapeHole', .13, .135, (1.5, -1.98, .118), 'cream', 'matte', seg=40, vary=0)
box('Eraser', (.42, .22, .13), (-.5, -1.72, .115), 'rose', 'matte', .03, seg=3, rot=(0, 0, .35)); box('EraserBand', (.24, .226, .134), (-.44, -1.698, .115), 'cream', 'matte', .02, seg=2, rot=(0, 0, .35))
decal('Plan', 'plan', .5, .5, flat(-.12, -.02, .049, -.12)); 
for k, c in enumerate(['green', 'amber', 'terra', 'mint', 'blue']): box('Swatch', (.16, .42, .008), (2.45 + math.sin(.35 * (k - 2)) * .3, -2.08 + math.cos(.35 * (k - 2)) * .12, .052 + k * .008), c, 'enamel', .003, rot=(0, 0, -.35 * (k - 2)), vary=0)
for k in range(4): cyl('Clip', .05, .02, (-2.8 + .12 * k, -.45 + .05 * (k % 2), .06), ['brass', 'terral', 'brass', 'green'][k], 'brass' if k % 2 == 0 else 'enamel', seg=20)
# a ladder on the site, for the crew
for sg in (-1, 1): tube('LadderRail', [(-.63 + sg * .11, .1, .05), (-.63 + sg * .11, .62, 1.72)], .018, 'teakl', 'wood', 10)
for k in range(8): t = (k + .6) / 8.4; tube('LadderRung', [(-.74, .1 + .52 * t, .05 + 1.67 * t), (-.52, .1 + .52 * t, .05 + 1.67 * t)], .012, 'teakl', 'wood', 8)
# the desk lamp that lights it all
tube('LampPole', [(-2.95, 1.62, .05), (-2.98, 1.66, 1.9)] + [(-2.98 + .5 * (1 - math.cos(a)), 1.66 - .75 * (1 - math.cos(a)), 1.9 + .75 * math.sin(a)) for a in [math.pi / 2 * k / 10 for k in range(1, 11)]], .032, 'deep', 'enamel', 14); cyl('LampBase', .28, .06, (-2.93, 1.6, .08), 'deep', 'enamel', seg=48); LX, LY, LZ = -2.42, .86, 2.5
LM = at(LX, LY, LZ, math.radians(-12), math.radians(10)); lathe('LampShade', [(.05, .2), (.09, .19), (.2, .06), (.32, -.12), (.305, -.12), (.19, .04), (.06, .15)], (0, 0, 0), 'green', 'enamel', 48, LM); ball('LampBulb', .09, tuple(LM @ Vector((0, 0, -.04))), lin('#FFDFA0'), 'glow_product', 3, vary=0)

# ================= THE CREW =================
use('People'); SK_ = [lin('#C68B5E'), lin('#A9683F'), lin('#8A5230')]
person('P_0', -1.22, -1.62, 'amber', 'ink', SK_[0], 'terra'); person('P_1', 1.42, -.3, 'blue', 'mari2', SK_[2]); person('P_2', -.28, -.62, 'terral', 'mari2', SK_[1])
person('Designer', -1.05, .02 + .02, 'rose', 'ink', SK_[1], move=False, face=.7); person('Foreman', .98, -.12, 'green', 'mari2', SK_[1], move=False); person('Owner', 1.42, -1.42, 'cream', 'steel', SK_[0], move=False, face=-.5); person('Visitor', .92, -1.72, 'rose', 'ink', SK_[2], 'mari2', move=False, face=.5)

# ---------- camera, light, ground ----------
exec(part("use('Lights_and_camera')", 'LAMPS = {'))
LAMPS = {'desk': [(-2.25, -.15, 2.25, 42), (-1.5, -2.5, 1.7, 18)], 'site': [(.2, -.9, 2.5, 26), (1.7, -.8, 2.5, 26), (.6, -1.9, 1.5, 9)], 'keys': [(2.25, -2.2, 1.75, 24)]}
exec(part('for z, L in LAMPS.items()', 'g = bmesh.new(); bmesh.ops.create_grid'))
g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=9.5); use('Ground'); finish('Ground', g, lin('#F7F5F0'), 'matte', (0, -.35, -.33), vary=0)
exec(HOME[HOME.index('bpy.context.view_layer.update()\ntris'):])
