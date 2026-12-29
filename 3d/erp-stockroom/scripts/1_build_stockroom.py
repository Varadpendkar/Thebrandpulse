"""BrandPulse ERP page: one order travels through a tiny stockroom, and every number updates by itself.
Run:  blender -b --factory-startup -P 1_build_stockroom.py -- <output.blend> <Fraunces.ttf>
Old registers, the shelf with live counts, the packing belt, the bill printer and the owner's board.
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
rplate('Floor', 6.1, 4.4, .03, .1, lin('#3B6C78'), 'matte', flat(0, -.35, .045), .008, 6)
for i in range(1, 10): box('Joint', (.012, 4.36, .003), (-3.05 + i * .61, -.35, .0455), lin('#5F919C'), 'matte', 0, vary=0, nobottom=True)
for j in range(1, 7): box('Joint', (6.06, .012, .003), (0, -2.55 + j * .6286, .0455), lin('#5F919C'), 'matte', 0, vary=0, nobottom=True)

def carton(n, w, d, h, x, y, z, rz=0, c='card'):
    return [box(n, (w, d, h), (x, y, z + h / 2), c, 'matte', .012, rot=(0, 0, rz), vary=.06), box(n + 'Tape', (.055, d + .004, h + .004), (x, y, z + h / 2), 'cardd', 'matte', .001, rot=(0, 0, rz))]

# ================= OLD WAY: a desk of registers, sheets and notes, and the tablet that takes them all =================
use('Desk'); DX, DY, DT = -2.2, -1.0, .56
box('DeskTop', (1.62, 1.14, .06), (DX, DY, DT - .03), 'teakl', 'wood', .015)
for a in (-.72, .72):
    for b in (-.48, .48): box('DeskLeg', (.08, .08, .46), (DX + a, DY + b, .275), 'teakd', 'wood', .01)
box('DeskRail', (1.4, .04, .12), (DX, DY - .47, .44), 'teak', 'wood', .008)
TM = at(DX, DY + .34, DT + .37, math.radians(-14)); TW, TH = .98, .7
rplate('TabletBody', TW + .09, TH + .09, .05, .06, 'ink', 'enamel', TM, .012, 10); box('TabletFoot', (.6, .26, .04), (DX, DY + .4, DT + .02), 'brass', 'brass', .012); tube('TabletArm', [(DX, DY + .47, DT + .03), (DX, DY + .45, DT + .36)], .03)
decal('TabletEmpty', 'tab0', TW, TH, TM @ at(0, -.0015, 0), True, .03, 6); later(join('Tab', [decal('t', 'tab1', TW, TH, TM @ at(0, -.0035, 0), True, .03, 6)], tuple(TM.translation), True))
PAPERS = [('reg', .5, .646, -2.62, -1.2, .03, .1), ('sheet', .56, .4, -1.99, -1.33, .012, -.16), ('sheet2', .52, .371, -1.7, -.94, .02, .12), ('chit0', .3, .3, -2.16, -.96, .045, -.1), ('chit1', .3, .3, -1.6, -1.37, .055, .16)]
for i, (k, w, h, x, y, dz, rz) in enumerate(PAPERS):
    L = flat(x, y, DT + dz, rz); later(join(f'Paper_{i}', [rplate('p', w, h, .022 if k == 'reg' else .006, .008, 'terra' if k == 'reg' else 'paper', 'matte', L, 0), decal('d', k, w - .012, h - .012, L @ at(0, -.0015, 0))], (x, y, DT + dz), True))
use('Around')                                       # filing cabinet with the old registers on top
box('Cabinet', (.86, .6, 1.12), (-2.55, 1.15, .62), 'green', 'enamel', .025, seg=3)
for k in range(3): box('Drawer', (.76, .02, .3), (-2.55, .845, .27 + k * .345), 'green', 'enamel', .012, vary=.02); tube('Pull', [(-2.66, .835, .3 + k * .345), (-2.66, .8, .3 + k * .345), (-2.44, .8, .3 + k * .345), (-2.44, .835, .3 + k * .345)], .012)
for k, (c, w) in enumerate((('terra', .72), ('blue', .66), ('mari2', .7), ('rose', .62))): box('Ledger', (w, .46, .1), (-2.55 + (.02, -.03, .03, 0)[k], 1.13, 1.23 + k * .108), c, 'matte', .015, rot=(0, 0, (.04, -.07, .05, -.03)[k])); box('LedgerPages', (w - .02, .44, .066), (-2.55 + (.02, -.03, .03, 0)[k], 1.12, 1.23 + k * .108), 'paper', 'matte', .003, rot=(0, 0, (.04, -.07, .05, -.03)[k]))
rplate('CoverTag', .5, .136, .008, .02, 'terra', 'matte', at(-2.55, .84, 1.09), 0); decal('Cover', 'cover', .49, .132, at(-2.55, .8385, 1.09))

# ================= THE SHELF with live counts =================
use('Shelf'); RX, RY, BAY = -.42, 1.15, .94; Z = (.3, 1.06, 1.82)
for sx in (-1, 1):
    for sy in (-1, 1): box('Post', (.07, .07, 2.42), (RX + sx * 1.47, RY + sy * .29, 1.255), 'teakd', 'wood', .01)
    tube('Brace', [(RX + sx * 1.47, RY - .29, .34), (RX + sx * 1.47, RY + .29, 1.04)], .014, 'brass', 'brass', 8); tube('Brace', [(RX + sx * 1.47, RY + .29, 1.1), (RX + sx * 1.47, RY - .29, 1.8)], .014, 'brass', 'brass', 8)
for z in Z: box('Shelf', (3.0, .7, .05), (RX, RY, z), 'teak', 'wood', .01); box('ShelfLip', (2.9, .03, .07), (RX, RY - .355, z), 'teakd', 'wood', .008)
rplate('SignBack', 1.36, .33, .05, .04, 'brass', 'brass', at(RX, RY - .33, 2.58), .008); decal('SignName', 'sign', 1.3, .295, at(RX, RY - .3315, 2.58), False, .03)
for sx in (-1, 1): tube('SignPost', [(RX + sx * .5, RY - .28, 2.42), (RX + sx * .5, RY - .28, 2.34)], .02); tube('SignRail', [(RX - 1.47, RY - .29, 2.4), (RX + 1.47, RY - .29, 2.4)], .018)
bx = [RX + (k - 1) * BAY for k in range(3)]; z = Z[1] + .025        # the eye-level shelf: exactly 12 cups, 3 bowls, 8 planters
n = 0
for r_ in range(3):
    for c_ in range(4):
        x, y = bx[0] - .345 + c_ * .22, RY - .2 + r_ * .19; mark = r_ == 0 and c_ > 1
        a = set(bpy.data.objects); cup(x, y, z, 'blue', 1.72)
        if mark: later(join(f'Cup_{n}', list(set(bpy.data.objects) - a), (x, y, z), True)); n += 1      # the two cups that are sold
for k in range(3): lathe('Bowl', [(.05, 0), (.09, .02), (.13, .09), (.14, .13), (.128, .13), (.11, .06), (.02, .03)], (bx[1] - .29 + k * .29, RY - .12, z), 'terra', 'enamel', 40)
for r_ in range(2):
    for c_ in range(4):
        x, y = bx[2] - .33 + c_ * .22, RY - .15 + r_ * .26; lathe('Pot', [(.055, 0), (.085, .13), (.09, .13), (.09, .16), (.075, .16), (.07, .12)], (x, y, z), 'terral', 'matte', 28)
        for q in range(5): ball('Leaf', .05, (x + math.cos(q * 1.257) * .04, y + math.sin(q * 1.257) * .04, z + .2 + (q % 2) * .03), ['leaf', 'leafd'][q % 2], 'matte', 2, (.75, .75, 1.25))
for k, key in enumerate(('cnt12', 'cntbowl', 'cntpot')):
    L = at(bx[k], RY - .405, Z[1] - .13); rplate('CountBack', .62, .31, .04, .035, 'ink', 'enamel', L, .006, 7); decal('Count', key, .59, .284, L @ at(0, -.0015, 0), True, .025)
later(join('Count10', [decal('c', 'cnt10', .59, .284, at(bx[0], RY - .4085, Z[1] - .13), True, .025)], (bx[0], RY - .4085, Z[1] - .13), True))
later(join('Low', [rplate('l', .62, .2, .02, .04, 'amber', 'glow_product', at(bx[1], RY - .43, Z[1] + .33), .004, 7), decal('d', 'low', .59, .177, at(bx[1], RY - .4315, Z[1] + .33), True, .03)], (bx[1], RY - .43, Z[1] + .22), True))
random.seed(11)
for zi, items in ((0, ((-1.12, .42, .38), (-.62, .46, .3), (-.1, .4, .42), (.4, .46, .32), (.98, .5, .4))), (2, ((-1.1, .46, .34), (-.55, .42, .42), (.02, .5, .3), (.62, .44, .38), (1.12, .4, .3)))):
    for dx, w, h in items: carton('Stock', w, .46, h, RX + dx, RY + .02, Z[zi] + .025, random.uniform(-.04, .04), random.choice(['card', 'card', 'cardd'])); rplate('StockTag', .15, .11, .004, .01, random.choice(['paper', 'mint', 'mari2']), 'matte', at(RX + dx + w * .22, RY - .225, Z[zi] + .025 + h * .62), 0)

# ================= THE BELT: every order is scanned here =================
use('Belt'); BX0, BX1, BY, BT = -1.0, 2.5, -.62, .52
box('BeltSkirt', (BX1 - BX0, .5, .16), ((BX0 + BX1) / 2, BY, BT - .1), 'green', 'enamel', .02, seg=2)
rplate('BeltLoop', BX1 - BX0 + .12, .15, .46, .074, 'ink', 'matte', at((BX0 + BX1) / 2, BY - .23, BT - .075), .004, 10)
for sy in (-1, 1): box('BeltRail', (BX1 - BX0 + .06, .045, .09), ((BX0 + BX1) / 2, BY + sy * .275, BT - .02), 'brass' if sy < 0 else 'green', 'brass' if sy < 0 else 'enamel', .012)
for x in (BX0 + .22, (BX0 + BX1) / 2, BX1 - .22):
    for sy in (-1, 1): box('BeltLeg', (.07, .07, .36), (x, BY + sy * .2, .23), 'deep', 'enamel', .01); box('BeltPad', (.13, .13, .03), (x, BY + sy * .2, .06), 'ink', 'matte', .008)
GX = .12                                             # scanning gate
for sy in (-1, 1): box('GatePost', (.13, .08, .96), (GX, BY + sy * .36, .53), 'cream', 'enamel', .02, seg=3)
box('GateTop', (.17, .82, .16), (GX, BY, 1.06), 'cream', 'enamel', .03, seg=3); box('GateEye', (.05, .3, .02), (GX, BY, .975), lin('#7CF0B4'), 'glow_product', .004, vary=0)
rplate('GateScreen', .54, .23, .035, .04, 'ink', 'enamel', at(GX, BY - .42, 1.18), .006, 7); later(join('Scan', [decal('s', 'scan', .51, .185, at(GX, BY - .4215, 1.18), True, .03)], (GX, BY - .4215, 1.18), True))
later(join('Beam', [box('b', (.012, .46, .012), (GX, BY, BT + .2), lin('#7CF0B4'), 'glow_product', .002, vary=0)], (GX, BY, BT + .2), True))
for i, (x, key) in enumerate(((-.62, 'plabel2'), (1.25, 'plabel'))):   # Parcel_1 is order 104, the order in the story
    B = carton('p', .44, .38, .34, x, BY, BT + .004); B += [decal('l', key, .3, .209, at(x, BY - .1925, BT + .18))]; later(join(f'Parcel_{i}', B, (x, BY, BT), True))
use('Around'); box('Pallet', (.62, .7, .05), (2.72, .02, .1), 'teakl', 'wood', .01)
for k in (-1, 1): box('PalletFoot', (.1, .66, .05), (2.72 + k * .24, .02, .065), 'teak', 'wood', .006)
carton('Out', .46, .42, .36, 2.72, .02, .125, .1); carton('Out', .36, .34, .28, 2.7, .03, .487, -.12, 'cardd')

# ================= THE BILL =================
use('Bill'); PX, PY, PT = 1.5, -1.78, .56
box('Counter', (.98, .56, PT - .1), (PX, PY, .05 + (PT - .1) / 2), 'green', 'enamel', .02, seg=2); box('CounterTop', (1.08, .66, .055), (PX, PY, PT - .03), 'teakl', 'wood', .015)
for k in range(5): box('Slat', (.012, .01, PT - .16), (PX - .36 + k * .18, PY - .283, .27), 'deep', 'enamel', .002, vary=0)
box('Printer', (.6, .44, .28), (PX, PY + .02, PT + .14), 'cream', 'enamel', .05, seg=4); box('PrinterSlot', (.47, .05, .012), (PX, PY + .05, PT + .281), 'ink', 'matte', .003, vary=0); box('PrinterBand', (.605, .445, .05), (PX, PY + .02, PT + .07), 'green', 'enamel', .012, vary=0); ball('PrinterLight', .018, (PX + .23, PY - .2, PT + .19), lin('#7CF0B4'), 'glow_product', 2, vary=0)
BM = at(PX, PY + .05, PT + .28, math.radians(-7)); later(join('Bill', [rplate('b', .4, .71, .005, .008, 'paper', 'matte', BM @ at(0, 0, .345), 0), decal('d', 'bill', .39, .693, BM @ at(0, -.0015, .345))], tuple(BM.translation), True))

# ================= THE OWNER'S BOARD =================
use('Board'); OX, OY, OZ, OW = 2.12, 1.02, 1.62, 1.74; OH = OW * 478 / 900
rplate('BoardFrame', OW + .16, OH + .16, .1, .07, 'teak', 'wood', at(OX, OY + .012, OZ), .015, 8); rplate('BoardIn', OW + .05, OH + .05, .03, .03, 'deep', 'enamel', at(OX, OY - .004, OZ), .004, 5)
for sg in (-1, 1): tube('BoardLeg', [(OX + sg * .68, OY + .07, 1.0), (OX + sg * .68, OY + .07, .06)], .045, 'teakd', 'wood', 16); box('BoardFoot', (.26, .52, .05), (OX + sg * .68, OY + .08, .07), 'teakl', 'wood', .012)
tube('BoardLampArm', [(OX, OY + .06, OZ + OH / 2 + .06), (OX, OY + .06, OZ + OH / 2 + .3), (OX, OY - .16, OZ + OH / 2 + .36)], .016); lathe('BoardLamp', [(.03, .08), (.05, .075), (.15, -.02), (.14, -.02), (.04, .06)], (OX, OY - .18, OZ + OH / 2 + .3), 'green', 'enamel', 40); ball('BoardBulb', .045, (OX, OY - .18, OZ + OH / 2 + .31), lin('#FFDFA0'), 'glow_product', 3, vary=0)
decal('Board0', 'board0', OW, OH, at(OX, OY - .0055, OZ), True, .02); later(join('Board', [decal('b', 'board1', OW, OH, at(OX, OY - .0085, OZ), True, .02)], (OX, OY - .0085, OZ), True))

# ================= THINGS ON THE FLOOR =================
use('Around')
lathe('PlantPot', [(.15, 0), (.2, .3), (.215, .3), (.215, .36), (.19, .36), (.18, .3)], (-2.85, -2.2, .05), 'terra', 'matte', 40)
for q in range(9): a = q * 2.4; r_ = .06 + .012 * q; ball('PlantLeaf', .13, (-2.85 + math.cos(a) * r_, -2.2 + math.sin(a) * r_, .52 + (8 - q) * .035), ['leaf', 'leafd'][q % 2], 'matte', 3, (.62, .62, 1.25))
carton('Loose', .44, .38, .34, -1.0, -2.2, .05, .22); carton('Loose', .3, .28, .24, -.96, -2.18, .392, -.15, 'cardd')
for k, (x, y) in enumerate(((2.78, -1.72), (2.6, -2.05))): lathe('Sack', [(.17, 0), (.2, .06), (.19, .3), (.09, .4), (.07, .43), (.11, .5)], (x, y, .05), 'cream', 'matte', 28); ring('SackTie', (x, y, .47), .085, .014, 'terra', 'matte', 'xy', 20)
lathe('TapeRoll', [(.1, 0), (.17, 0), (.17, .1), (.1, .1)], (.1, -2.15, .05), 'amber', 'enamel', 40); cyl('TapeHole', .1, .102, (.1, -2.15, .1), 'cream', 'matte', seg=36, vary=0)

# ================= PEOPLE =================
use('People'); SK_ = [lin('#C68B5E'), lin('#A9683F'), lin('#8A5230')]
person('P_0', -1.12, -1.32, 'amber', 'ink', SK_[1]); person('P_1', .78, .04, 'terral', 'ink', SK_[0]); person('P_2', .62, -1.72, 'rose', 'ink', SK_[2])
person('Owner', 1.62, .12, 'cream', 'steel', SK_[0], move=False, face=-.4); person('Packer', -1.35, .22, 'mint', 'mari2', SK_[2], move=False, face=.4)

# ---------- camera, light, ground ----------
exec(part("use('Lights_and_camera')", 'LAMPS = {'))
LAMPS = {'desk': [(-2.2, -1.75, 2.1, 34), (-1.5, -.4, 2.2, 12)], 'shelf': [(-1.1, -.15, 2.3, 24), (.2, -.2, 2.3, 24), (.5, -1.6, 1.7, 14)], 'bill': [(1.7, -2.5, 1.75, 20)], 'board': [(2.1, -.05, 2.5, 30)]}
exec(part('for z, L in LAMPS.items()', 'g = bmesh.new(); bmesh.ops.create_grid'))
g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=9.5); use('Ground'); finish('Ground', g, lin('#F7F5F0'), 'matte', (0, -.35, -.33), vary=0)
exec(HOME[HOME.index('bpy.context.view_layer.update()\ntris'):])
