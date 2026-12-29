"""BrandPulse CRM page: a tiny front desk where one customer, Meera, is never forgotten.
Run:  blender -b --factory-startup -P 1_build_frontdesk.py -- <output.blend> <Fraunces.ttf>
One box for every message, Meera's card, the bell and the phone, and the board of customers.
Modelling tools come from ../../home-shop, the little people from ../../marketing-street. Front faces -Y, 1 unit = 1 metre.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
HOME = open(os.path.join(HERE, '../../home-shop/scripts/1_build_shop.py')).read(); STREET = open(os.path.join(HERE, '../../marketing-street/scripts/1_build_street.py')).read()
def part(a, b, src=HOME): return src[src.index(a):src.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET')); exec(part('def cup(', '# ================= GROUND', STREET)); exec(part('def person(', "SK = [", STREET))
flat = lambda x, y, z, rz=0: at(x, y, z, 0, 0, rz) @ at(0, 0, 0, -math.pi / 2)       # lay a plate or picture flat, readable from the front

# ================= FLOOR =================
use('Building')
box('Plinth', (6.5, 4.8, .26), (0, -.35, -.2), 'teakd', 'wood', .06, seg=3); box('PlinthTop', (6.42, 4.72, .1), (0, -.35, -.04), 'teak', 'wood', .03, seg=2)
tube('PlinthLine', [(-3.26, -2.76, -.2), (3.26, -2.76, -.2), (3.26, 2.06, -.2)], .014)
rplate('Floor', 6.1, 4.4, .03, .1, lin('#E3C9A2'), 'matte', flat(0, -.35, .045), .008, 6)
for i in range(10):                                  # a cream and terracotta checkerboard floor
    for j in range(7):
        if (i + j) % 2: box('Tile', (.6, .6, .003), (-2.745 + i * .61, -2.18 + j * .61, .0455), lin('#C77F5C'), 'matte', 0, vary=.04, nobottom=True)

# ================= ONE BOX: four channels, one inbox =================
use('Inbox'); IX, IY = -2.05, -.75
box('Box', (1.86, .62, .74), (IX, IY, .42), 'green', 'enamel', .035, seg=3); box('BoxTop', (1.94, .7, .06), (IX, IY, .81), 'teakl', 'wood', .015); box('BoxFoot', (1.8, .56, .05), (IX, IY, .065), 'deep', 'enamel', .01)
box('Slot', (1.7, .1, .006), (IX, IY, .841), 'ink', 'matte', 0, vary=0)
rplate('InScreenBack', .9, .44, .03, .04, 'ink', 'enamel', at(IX, IY - .335, .43), .006, 7); decal('In0', 'inb0', .85, .3825, at(IX, IY - .3365, .43), True, .03); later(join('Inbox', [decal('i', 'inb1', .85, .3825, at(IX, IY - .3395, .43), True, .03)], (IX, IY - .3395, .43), True))
for k in range(4):
    x = IX - .66 + k * .44
    for sg in (-1, 1): tube('Rail', [(x + sg * .185, IY + .03, .83), (x + sg * .185, IY + .03, 2.12)], .013)
    rplate('ChBack', .43, .165, .05, .03, 'cream', 'enamel', at(x, IY - .02, 2.2), .008, 6); decal('Channel', f'ch{k}', .4, .125, at(x, IY - .0215, 2.2), True, .02)
    z = (1.5, 1.24, 1.66, 1.12)[k]; L = at(x, IY, z)
    later(join(f'Msg_{k}', [rplate('m', .36, .251, .014, .014, 'paper', 'matte', L, .002), decal('d', f'msg{k}', .35, .244, L @ at(0, -.0015, 0), False, .01)], (x, IY, z), True))
tube('RailTop', [(IX - .86, IY + .03, 2.3), (IX + .86, IY + .03, 2.3)], .022)
for sg in (-1, 1): tube('RailSide', [(IX + sg * .86, IY + .03, .83), (IX + sg * .86, IY + .03, 2.3)], .022); ball('RailBall', .036, (IX + sg * .86, IY + .03, 2.32), 'brass', 'brass', 3)

# ================= MEERA'S CARD on an easel =================
use('Card'); KX, KY, CW = .1, -1.55, 1.0; CH = CW * 700 / 560; CM = at(KX, KY, .9, math.radians(-9))
rplate('CardBoard', CW + .12, CH + .12, .05, .05, 'teak', 'wood', CM @ at(0, .02, 0), .01, 8); rplate('CardPaper', CW, CH, .016, .03, 'cream', 'matte', CM, .003, 6); decal('Card', 'card', CW - .01, CH - .012, CM @ at(0, -.0015, 0), False, .025)
S_ = (CW - .01) / 560
for i in range(3): L = CM @ at(0, -.012, (350 - (446 + i * 74)) * S_); later(join(f'Line_{i}', [rplate('l', .885, .1, .008, .012, 'white', 'matte', L, 0), decal('d', f'line{i}', .88 * .8, .88 * .8 * .14, L @ at(-.06, -.0015, 0))], tuple(L.translation), True))
box('CardClip', (.26, .07, .07), tuple(CM @ Vector((0, -.005, CH / 2 + .05))), 'brass', 'brass', .015, rot=(math.radians(-9), 0, 0))
for sg in (-1, 1): tube('EaselLeg', [tuple(CM @ Vector((sg * .46, .08, -.85))), tuple(CM @ Vector((sg * .28, .08, CH / 2 + .13)))], .03, 'teakd', 'wood', 12)
tube('EaselBack', [(KX, KY + .55, .05), (KX, KY + .18, 1.55)], .03, 'teakd', 'wood', 12); box('EaselLip', (1.24, .24, .05), (KX, KY - .1, .215), 'teakd', 'wood', .012)

# ================= FOLLOW UP: the bell and the phone =================
use('Follow'); FX, FY = 2.15, -1.3
box('Stand', (1.36, .6, .42), (FX, FY + .06, .26), 'teakl', 'wood', .02, seg=2); box('StandTop', (1.46, .7, .05), (FX, FY + .06, .485), 'teak', 'wood', .015)
for k in range(2): box('StandDrawer', (.6, .02, .26), (FX - .33 + k * .66, FY - .25, .27), 'teak', 'wood', .01); ball('Knob', .024, (FX - .33 + k * .66, FY - .27, .27), 'brass', 'brass', 3)
PW = .62; PH_ = PW * 640 / 360; PZ = .51 + PH_ / 2 + .06; QM = at(FX + .3, FY - .02, PZ, math.radians(-5))
rplate('PhoneBody', PW + .07, PH_ + .07, .06, .08, 'ink', 'enamel', QM, .012, 10); decal('PhoneFace', 'chat', PW, PH_, QM @ at(0, -.0015, 0), True, .055, 10); box('PhoneFoot', (.46, .24, .05), (FX + .3, FY + .07, .53), 'brass', 'brass', .012)
u = PW / 360
for i, (k, x, y) in enumerate((('bub0', 18, 136), ('bub1', 52, 262), ('bub2', 18, 460))):
    w, h = RECT[k][2] * u, RECT[k][3] * u; L = QM @ at((x + RECT[k][2] / 2 - 180) * u, -.008, (320 - y - RECT[k][3] / 2) * u); later(join(f'Bubble_{i}', [decal('b', k, w, h, L, True, .03, 6)], tuple(L.translation), True))
bx, by, bz = FX - .42, FY + .02, 1.22                 # the bell on its brass arm
tube('BellPost', [(bx + .26, by + .12, .5), (bx + .26, by + .12, 1.36)] + [(bx + .13 + .13 * math.cos(a), by + .12 * math.cos(a) , 1.36 + .13 * math.sin(a)) for a in [math.pi / 2 * k / 6 for k in range(1, 7)]] + [(bx, by, 1.49), (bx, by, 1.44)], .02); cyl('BellFoot', .1, .03, (bx + .26, by + .12, .52), 'brass', 'brass', seg=32)
later(join('Bell', [lathe('b', [(.21, 0), (.205, .025), (.165, .07), (.14, .17), (.105, .25), (.04, .285), (.03, .31)], (bx, by, 1.12), 'brass', 'brass', 48), ball('clap', .045, (bx, by, 1.115), 'terra', 'enamel', 3, vary=0), ring('loop', (bx, by, 1.44), .03, .009)], (bx, by, 1.44), True))
later(join('Remind', [rplate('r', .78, .25, .02, .04, 'amber', 'glow_product', at(bx - .1, by - .14, .85), .004, 7), decal('d', 'remind', .74, .229, at(bx - .1, by - .1415, .85), True, .03)], (bx - .1, by - .14, .85), True))

# ================= THE BOARD of customers =================
use('Board'); OX, OY, OZ, OW = .55, 1.25, 1.72, 3.3; OH = OW * 560 / 1200; PX_ = OW / 1200
rplate('BoardFrame', OW + .18, OH + .18, .1, .07, 'teak', 'wood', at(OX, OY + .012, OZ), .015, 8); rplate('BoardIn', OW + .05, OH + .05, .03, .03, 'deep', 'enamel', at(OX, OY - .004, OZ), .004, 5); decal('Pipe', 'pipe', OW, OH, at(OX, OY - .0055, OZ), True, .02)
for sg in (-1, 1): tube('BoardLeg', [(OX + sg * 1.35, OY + .07, .95), (OX + sg * 1.35, OY + .07, .06)], .05, 'teakd', 'wood', 16); box('BoardFoot', (.3, .56, .05), (OX + sg * 1.35, OY + .08, .07), 'teakl', 'wood', .012)
rplate('SignBack', 1.42, .33, .05, .04, 'brass', 'brass', at(OX, OY, OZ + OH / 2 + .3), .008); decal('SignName', 'sign', 1.36, .272, at(OX, OY - .0015, OZ + OH / 2 + .3), False, .03)
for sg in (-1, 1): tube('SignPin', [(OX + sg * .5, OY + .04, OZ + OH / 2 + .16), (OX + sg * .5, OY + .04, OZ + OH / 2 + .06)], .018)
COLW = 295.5 * PX_; col = lambda c, r_: (OX + (16 + 140.75 + c * 295.5 - 600) * PX_, OZ + (280 - (232 + r_ * 158)) * PX_)      # centre of a card in column c, row r_
def deal(key, x, z, d=.0): M = at(x, OY - .03 - d, z); return [rplate('c', 254 * PX_, 142 * PX_, .022, .02, 'paper', 'glow_product', M, .002, 5), decal('d', key, 250 * PX_, 250 * PX_ * 150 / 270, M @ at(0, -.0015, 0), True, .016)]
for key, c, r_ in (('deal1', 0, 1), ('deal2', 1, 1), ('deal3', 2, 1), ('deal4', 3, 1)): x, z = col(c, r_); join('Deal' + key, deal(key, x, z))
x, z = col(3, 0); later(join('Deal', deal('deal0', x, z, .03), (x, OY - .06, z), True)); later(join('DealWon', [decal('d', 'deal0won', 250 * PX_, 250 * PX_ * 150 / 270, at(x, OY - .0645, z), True, .016)], (x, OY - .0645, z), True))

# ================= AROUND =================
use('Around')
lathe('PlantPot', [(.15, 0), (.2, .3), (.215, .3), (.215, .36), (.19, .36), (.18, .3)], (-2.75, 1.35, .05), 'blue', 'enamel', 40)
for q in range(11): a = q * 2.4; r_ = .05 + .014 * q; ball('PlantLeaf', .15, (-2.75 + math.cos(a) * r_, 1.35 + math.sin(a) * r_, .52 + (10 - q) * .05), ['leaf', 'leafd'][q % 2], 'matte', 3, (.6, .6, 1.3))
box('Bench', (1.0, .4, .07), (-1.95, 1.25, .42), 'teakl', 'wood', .015)
for a in (-.4, .4): box('BenchLeg', (.07, .34, .34), (-1.95 + a, 1.25, .22), 'teakd', 'wood', .01)
box('Cushion', (.42, .34, .09), (-2.15, 1.24, .5), 'rose', 'matte', .035, seg=4)
cup(-1.62, 1.2, .455, 'blue', 1.3)
box('Parcel', (.42, .36, .3), (-.95, -2.15, .2), 'card', 'matte', .012, rot=(0, 0, .2)); box('ParcelTape', (.055, .364, .304), (-.95, -2.15, .2), 'cardd', 'matte', .001, rot=(0, 0, .2)); box('Bow', (.43, .05, .304), (-.95, -2.15, .2), 'terra', 'matte', .001, rot=(0, 0, .2))
for k, c in enumerate(('paper', 'mint', 'mari2')): box('Envelope', (.34, .23, .012), (1.15 + k * .03, -2.25 + k * .02, .055 + k * .013), c, 'matte', .003, rot=(0, 0, .2 - k * .17))

# ================= PEOPLE =================
use('People'); SK_ = [lin('#C68B5E'), lin('#A9683F'), lin('#8A5230')]
person('P_1', 1.12, -1.62, 'rose', 'ink', SK_[1], 'mari2'); person('P_0', -.82, -1.12, 'amber', 'ink', SK_[0]); person('P_2', 1.95, .35, 'blue', 'ink', SK_[2])      # P_1 is Meera
person('Owner', .1, .35, 'cream', 'steel', SK_[0], move=False, face=.3); person('Guest', -1.55, .75, 'mint', 'ink', SK_[2], move=False, face=.3); person('Helper', -2.85, -1.65, 'terral', 'mari2', SK_[1], move=False, face=-.6)

# ---------- camera, light, ground ----------
exec(part("use('Lights_and_camera')", 'LAMPS = {'))
LAMPS = {'inbox': [(-2.1, -1.8, 2.3, 34), (-1.5, -1.5, 2.3, 10)], 'card': [(.1, -2.5, 2.1, 34)], 'follow': [(2.0, -2.3, 2.1, 28)], 'board': [(-.3, .1, 2.7, 26), (1.5, .1, 2.7, 26)]}
exec(part('for z, L in LAMPS.items()', 'g = bmesh.new(); bmesh.ops.create_grid'))
g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=9.5); use('Ground'); finish('Ground', g, lin('#F7F5F0'), 'matte', (0, -.35, -.33), vary=0)
exec(HOME[HOME.index('bpy.context.view_layer.update()\ntris'):])
