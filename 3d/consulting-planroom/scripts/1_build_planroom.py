"""BrandPulse Consulting page: a tiny planning room where a big question becomes a small, clear plan.
Run:  blender -b --factory-startup -P 1_build_planroom.py -- <output.blend> <Fraunces.ttf>
The signpost of choices, the board of how work moves, the brass scale, the three steps and the written plan.
Modelling tools come from ../../home-shop, the little people from ../../marketing-street. Front faces -Y, 1 unit = 1 metre.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
HOME = open(os.path.join(HERE, '../../home-shop/scripts/1_build_shop.py')).read(); STREET = open(os.path.join(HERE, '../../marketing-street/scripts/1_build_street.py')).read()
def part(a, b, src=HOME): return src[src.index(a):src.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET')); exec(part('def cup(', '# ================= GROUND', STREET)); exec(part('def person(', "SK = [", STREET))
flat = lambda x, y, z, rz=0: at(x, y, z, 0, 0, rz) @ at(0, 0, 0, -math.pi / 2)       # lay a plate or picture flat, readable from the front

# ================= BLUEPRINT FLOOR =================
use('Building')
box('Plinth', (6.5, 4.8, .26), (0, -.35, -.2), 'teakd', 'wood', .06, seg=3); box('PlinthTop', (6.42, 4.72, .1), (0, -.35, -.04), 'teak', 'wood', .03, seg=2)
tube('PlinthLine', [(-3.26, -2.76, -.2), (3.26, -2.76, -.2), (3.26, 2.06, -.2)], .014)
NAVY, LN = lin('#2F4C6E'), lin('#8FAAC6'); rplate('Floor', 6.1, 4.4, .03, .1, NAVY, 'matte', flat(0, -.35, .045), .008, 6)
def line(x, y, w, d): box('Line', (w, d, .003), (x, y, .0455), LN, 'matte', 0, vary=0, nobottom=True)
for y in (-2.4, 1.7): line(0, y, 5.8, .02)
for x in (-2.9, 2.9): line(x, -.35, .02, 4.12)
for i in range(1, 12): line(-2.9 + i * .4833, -.35, .006, 4.08)
for j in range(1, 9): line(0, -2.4 + j * .4556, 5.78, .006)

# ================= TOO MANY CHOICES: the signpost =================
use('Signpost'); SX, SY = -2.2, -1.55
cyl('PostFoot', .26, .06, (SX, SY, .08), 'stone', 'matte', seg=48); tube('Post', [(SX, SY, .08), (SX, SY, 2.36)], .045, 'teakd', 'wood', 20); ball('PostBall', .085, (SX, SY, 2.42), 'brass', 'brass', 3)
for i, (z, sg, c) in enumerate(((2.16, 1, 'terra'), (1.9, -1, lin('#2A8A6C')), (1.64, 1, 'amber'), (1.38, -1, 'blue'), (1.12, 1, 'cream'))):
    h = .105; pts = [(sg * -.12, z - h), (sg * .72, z - h), (sg * .86, z), (sg * .72, z + h), (sg * -.12, z + h)]; pts = [(SX + a, b) for a, b in pts]
    P_ = [prism('a', pts, SY - .075, SY - .035, c, 'enamel'), decal('f', f'ar{i}', .72, .18, at(SX + sg * .33, SY - .0765, z), False, .01), decal('b', f'ar{i}', .72, .18, at(SX + sg * .33, SY - .0335, z, 0, 0, math.pi), False, .01), ring('band', (SX, SY, z), .056, .016, 'brass', 'brass', 'xy', 28)]
    later(join(f'Arrow_{i}', P_, (SX, SY, z), True))
later(join('Goal', [rplate('g', 1.12, .52, .03, .05, 'amber', 'glow_product', at(SX + .3, SY - .28, .66), .005, 7), decal('d', 'goal', 1.08, .4777, at(SX + .3, SY - .2815, .66), True, .035)], (SX + .3, SY - .28, .42), True))

# ================= HOW WORK MOVES: the board =================
use('Board'); OX, OY, OZ, OW = -1.62, 1.3, 1.62, 2.4; OH = OW * 480 / 1150; U = OW / 1150
rplate('BoardFrame', OW + .17, OH + .17, .1, .07, 'teak', 'wood', at(OX, OY + .012, OZ), .015, 8); rplate('BoardIn', OW + .05, OH + .05, .03, .03, 'deep', 'enamel', at(OX, OY - .004, OZ), .004, 5); decal('Flow', 'flow', OW, OH, at(OX, OY - .0055, OZ), True, .02)
for sg in (-1, 1): tube('BoardLeg', [(OX + sg * .95, OY + .07, 1.0), (OX + sg * .95, OY + .07, .06)], .05, 'teakd', 'wood', 16); box('BoardFoot', (.3, .56, .05), (OX + sg * .95, OY + .08, .07), 'teakl', 'wood', .012)
rplate('SignBack', 1.5, .33, .05, .04, 'brass', 'brass', at(OX, OY, OZ + OH / 2 + .3), .008); decal('SignName', 'sign', 1.44, .257, at(OX, OY - .0015, OZ + OH / 2 + .3), False, .03)
for sg in (-1, 1): tube('SignPin', [(OX + sg * .5, OY + .04, OZ + OH / 2 + .16), (OX + sg * .5, OY + .04, OZ + OH / 2 + .06)], .018)
later(join('Title', [decal('t', 'flow2', OW, 92 * U, at(OX, OY - .0085, OZ + (240 - 46) * U), True, .02)], (OX, OY - .0085, OZ + 194 * U), True))
stx = lambda i: OX + (129 + i * 223 - 575) * U; stz = OZ + (240 - 286) * U
def card(key, w, h, x, z): M = at(x, OY - .032, z); return [rplate('c', (w + 4) * U, (h + 4) * U, .024, .022, 'paper', 'glow_product', M, .002, 5), decal('d', key, w * U, h * U, M @ at(0, -.0015, 0), True, .018)]
for i in range(5):
    o = join(f'Step_{i}', card(f'st{i}', 206, 240, stx(i), stz), (stx(i), OY - .032, stz), i in (1, 2, 3))
    if i in (1, 2, 3): later(o)
later(join('Form', card('form', 640, 240, stx(2), stz), (stx(2), OY - .032, stz), True))
later(join('Stuck', [rplate('s', .82, .25, .02, .04, 'terra', 'glow_product', at(stx(2.5), OY - .09, stz - .37), .004, 7), decal('d', 'stuck', .78, .2258, at(stx(2.5), OY - .0915, stz - .37), True, .03)], (stx(2.5), OY - .09, stz - .27), True))

# ================= WHAT FITS: the brass scale =================
use('Scale'); QX, QY, QZ, ARM = .55, -1.5, 1.82, .82
box('ScaleBase', (.9, .52, .1), (QX, QY, .1), 'teak', 'wood', .025, seg=3); box('ScaleBase2', (.66, .38, .06), (QX, QY, .175), 'teakl', 'wood', .015)
lathe('Pillar', [(.13, .2), (.12, .23), (.06, .29), (.045, .5), (.04, 1.6), (.06, 1.66), (.05, 1.72), (.035, 1.76)], (QX, QY + .06, 0), 'brass', 'brass', 40); ball('PillarTop', .06, (QX, QY + .06, QZ + .1), 'brass', 'brass', 3)
later(join('Beam', [tube('b', [(QX - ARM, QY, QZ - .03), (QX - ARM * .5, QY, QZ + .025), (QX, QY, QZ + .045), (QX + ARM * .5, QY, QZ + .025), (QX + ARM, QY, QZ - .03)], .028, seg=14), cyl('hub', .075, .05, (QX, QY, QZ), 'brass', 'brass', seg=40, rot=(math.pi / 2, 0, 0)), *[ball('e', .042, (QX + sg * ARM, QY, QZ - .03), 'brass', 'brass', 3) for sg in (-1, 1)], prism('needle', [(QX - .02, QZ - .05), (QX + .02, QZ - .05), (QX, QZ - .34)], QY - .012, QY + .002, 'terra', 'enamel')], (QX, QY, QZ), True))
def pan(name, sg, key, things):
    x, z = QX + sg * ARM, QZ - .03; B = [tube('c', [(x, QY, z - .03), (x + math.cos(a) * .29, QY + math.sin(a) * .29, z - .78)], .007, seg=8) for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6)]
    B += [lathe('p', [(.1, -.86), (.24, -.835), (.315, -.775), (.325, -.775), (.325, -.76), (.3, -.77), (.05, -.82)], (x, QY, z), 'brass', 'brass', 48)]
    B += things(x, z - .785); B += [rplate('l', .56, .18, .018, .025, 'cream', 'enamel', at(x, QY - .345, z - .9), .003, 5), decal('ld', key, .54, .162, at(x, QY - .3465, z - .9), False, .02), tube('lh', [(x, QY - .31, z - .8), (x, QY - .337, z - .82)], .012)]
    later(join(name, B, (x, QY, z), True))
def coins(x, y, z, n): return [cyl('coin', .075, .026, (x + math.sin(k * 2.1) * .006, y, z + .013 + k * .027), 'brass', 'brass', seg=32) for k in range(n)]
def bigapp(x, z): return [box('app', (.24, .2, .36), (x + .03, QY + .08, z + .19), 'terra', 'enamel', .03, seg=3), rplate('scr', .18, .28, .008, .02, 'cream', 'enamel', at(x + .03, QY - .026, z + .2), .002), *[box('ic', (.045, .006, .045), (x - .025 + (k % 3) * .055, QY - .036, z + .29 - (k // 3) * .06), ['green', 'amber', 'blue', 'rose', 'mint', 'green'][k], 'enamel', .003, vary=0) for k in range(6)]] + coins(x - .17, QY - .06, z, 8) + coins(x + .2, QY - .06, z, 6) + coins(x - .02, QY - .16, z, 5)
def small(x, z): return [rplate('lap', .3, .2, .014, .015, 'deep', 'enamel', at(x + .04, QY + .02, z + .125, math.radians(-10)), .003), rplate('scr', .27, .17, .004, .008, 'cream', 'enamel', at(x + .04, QY + .017, z + .127, math.radians(-10)), 0), box('bar', (.27, .004, .035), (x + .04, QY + .001, z + .195), lin('#2A8A6C'), 'enamel', 0, rot=(math.radians(-10), 0, 0), vary=0), box('btn', (.1, .004, .035), (x - .03, QY + .02, z + .09), 'amber', 'enamel', 0, rot=(math.radians(-10), 0, 0), vary=0), box('kb', (.3, .15, .014), (x + .04, QY - .07, z + .018), 'cream', 'enamel', .004)] + coins(x - .19, QY - .04, z, 2)
pan('PanL', -1, 'lblA', bigapp); pan('PanR', 1, 'lblB', small)
later(join('Fits', [rplate('f', .84, .22, .02, .04, lin('#2A8A6C'), 'glow_product', at(QX + ARM, QY - .3, 1.52), .004, 7), decal('d', 'fits', .8, .1913, at(QX + ARM, QY - .3015, 1.52), True, .03)], (QX + ARM, QY - .3, 1.42), True))

# ================= NOW, NEXT, LATER: three steps =================
use('Steps'); PX = (.62, 1.56, 2.5); PY, PH3 = 1.0, (.3, .62, .94)
for i in range(3):
    box('StepBlock', (.93, 1.0, PH3[i]), (PX[i], PY, .05 + PH3[i] / 2), 'stone', 'matte', .02, seg=2, vary=.02); box('StepTop', (.94, 1.02, .045), (PX[i], PY, .05 + PH3[i] + .015), ['green', 'amber', 'blue'][i], 'enamel', .012, vary=0)
    z = PH3[i] + .09; tube('FlagPole', [(PX[i], PY + .3, z - .02), (PX[i], PY + .3, z + 1.2)], .022); ball('FlagBall', .04, (PX[i], PY + .3, z + 1.22), 'brass', 'brass', 3)
    L = at(PX[i], PY + .25, z + .86); later(join(f'Flag_{i}', [rplate('f', .84, .64, .025, .045, 'paper', 'glow_product', L, .004, 7), decal('d', f'sg{i}', .81, .6075, L @ at(0, -.0015, 0), True, .035)], (PX[i], PY + .25, z + .54), True))

# ================= THE WRITTEN PLAN =================
use('Plan'); KX, KY, CW = 2.42, -1.45, .92; CH = CW * 700 / 560; CM = at(KX, KY, .84, math.radians(-9))
rplate('PlanBoard', CW + .12, CH + .12, .05, .05, 'teak', 'wood', CM @ at(0, .02, 0), .01, 8); rplate('PlanPaper', CW, CH, .016, .03, 'cream', 'matte', CM, .003, 6); decal('PlanFace', 'plan', CW - .01, CH - .012, CM @ at(0, -.0015, 0), False, .025); box('PlanClip', (.26, .07, .07), tuple(CM @ Vector((0, -.005, CH / 2 + .05))), 'brass', 'brass', .015, rot=(math.radians(-9), 0, 0))
for sg in (-1, 1): tube('EaselLeg', [tuple(CM @ Vector((sg * .42, .08, -.79))), tuple(CM @ Vector((sg * .26, .08, CH / 2 + .12)))], .03, 'teakd', 'wood', 12)
tube('EaselBack', [(KX, KY + .5, .05), (KX, KY + .17, 1.45)], .03, 'teakd', 'wood', 12); box('EaselLip', (1.14, .24, .05), (KX, KY - .1, .205), 'teakd', 'wood', .012)
later(join('Keep', [rplate('k', .74, .25, .02, .04, 'amber', 'glow_product', at(KX - .08, KY - .3, .24), .004, 7), decal('d', 'keep', .7, .2265, at(KX - .08, KY - .3015, .24), True, .03)], (KX - .08, KY - .3, .24), True))

# ================= AROUND =================
use('Around')
cyl('Bin', .15, .34, (-.2, .55, .22), 'terral', 'matte', .175, 32)
for k in range(5): cyl('Roll', .036, .62, (-.2 + .07 * math.cos(k * 1.3), .55 + .07 * math.sin(k * 1.3), .5), ['paper', 'mint', 'paper', 'mari2', 'paper'][k], 'matte', seg=20, rot=(.14 * math.cos(k), .14 * math.sin(k), 0))
for sg in (-1, 1): tube('Compass', [(-.72, -2.0, .09), (-.72 + sg * .2, -2.0 + .3, .075)], .016)
ball('CompassJoint', .035, (-.72, -2.02, .09), 'brass', 'brass', 3); box('Ruler', (1.15, .11, .018), (-.95, -2.32, .058), 'mari2', 'enamel', .004, rot=(0, 0, .04), vary=0)
lathe('PlantPot', [(.13, 0), (.17, .26), (.185, .26), (.185, .31), (.165, .31), (.155, .26)], (-2.92, .35, .05), 'terra', 'matte', 40)
for q in range(9): a = q * 2.4; r_ = .045 + .012 * q; ball('PlantLeaf', .12, (-2.92 + math.cos(a) * r_, .35 + math.sin(a) * r_, .45 + (8 - q) * .035), ['leaf', 'leafd'][q % 2], 'matte', 3, (.62, .62, 1.25))

# ================= PEOPLE =================
use('People'); SK_ = [lin('#C68B5E'), lin('#A9683F'), lin('#8A5230')]
person('P_0', -1.1, -1.8, 'amber', 'ink', SK_[1]); person('P_1', -2.35, .55, 'green', 'ink', SK_[0]); person('P_2', PX[0] + .02, PY - .28, 'rose', 'ink', SK_[2]); P2 = bpy.data.objects['P_2']; P2.location.z += PH3[0] + .025
person('Advisor', -.72, -.5, 'mint', 'steel', SK_[0], move=False, face=-.4); person('Client', 1.62, -1.95, 'terral', 'ink', SK_[2], 'mari2', move=False, face=-.5)

# ---------- camera, light, ground ----------
exec(part("use('Lights_and_camera')", 'LAMPS = {'))
LAMPS = {'sign': [(-2.0, -2.6, 2.5, 34)], 'board': [(-2.2, .3, 2.5, 20), (-1.0, .3, 2.5, 20)], 'scale': [(.5, -2.6, 2.3, 32), (2.3, -2.4, 1.9, 14)], 'steps': [(.9, -.1, 2.7, 26), (2.3, -.1, 2.9, 26)]}
exec(part('for z, L in LAMPS.items()', 'g = bmesh.new(); bmesh.ops.create_grid'))
g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=9.5); use('Ground'); finish('Ground', g, lin('#F7F5F0'), 'matte', (0, -.35, -.33), vary=0)
exec(HOME[HOME.index('bpy.context.view_layer.update()\ntris'):])
