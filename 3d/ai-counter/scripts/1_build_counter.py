"""BrandPulse AI Solutions page: the shop counter, where messages travel along a brass wire.
Run:  blender -b --factory-startup -P 1_build_counter.py -- <output.blend> <Fraunces.ttf>
Easy questions go to the robot and straight back. Tricky ones slide on to the owner's desk.
Modelling tools, colours and the robot come from ../../home-shop/scripts/1_build_shop.py. Front faces -Y, 1 unit = 1 metre.
"""
import os
HOME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../home-shop/scripts/1_build_shop.py')).read()
def part(a, b): return HOME[HOME.index(a):HOME.index(b)]
exec(part('import bpy', '# ================= BASE AND STREET'))
exec(part('def plant(', 'plant(-3.72'))

# ================= FLOOR, WALL, FRAME =================
use('Building')
box('Plinth', (5.9, 4.0, .26), (0, -.3, -.2), 'teakd', 'wood', .06, seg=3); box('PlinthTop', (5.78, 3.88, .08), (0, -.3, -.05), 'teak', 'wood', .02)
tube('PlinthLine', [(-2.96, -2.31, -.2), (2.96, -2.31, -.2), (2.96, 1.71, -.2)], .014)
for i in range(13):
    for j in range(8): box('Tile', (.415, .415, .05), (-2.52 + i * .42, -1.77 + j * .42, .015), 'cream' if (i + j) % 2 else 'terral', 'enamel', .008, vary=.07, nobottom=True)
WY = 1.42
box('Wall', (5.5, .12, 2.95), (0, WY + .06, 1.5), 'plaster', 'matte', .01); box('Dado', (5.46, .03, 1.0), (0, WY - .01, .54), 'mint', 'matte', .004); box('DadoRail', (5.5, .05, .05), (0, WY - .02, 1.06), 'teak', 'wood', .01); box('WallCap', (5.62, .24, .1), (0, WY + .04, 3.0), 'teakd', 'wood', .02)
FY = -.62
for x in (-2.68, 2.68):
    box('Post', (.13, .13, 2.92), (x, FY, 1.48), 'teak', 'wood', .018); box('PostFoot', (.22, .22, .14), (x, FY, .1), 'stone', 'matte', .02)
    box('SideBeam', (.12, 2.1, .13), (x, .4, 2.99), 'teak', 'wood', .015)
    tube('Brace', arc((x - (.42 if x > 0 else -.42), FY, 2.5), .4, 0 if x > 0 else 180, 90, 8), .03, 'teakd', 'wood')
box('FrontBeam', (5.7, .15, .18), (0, FY, 3.02), 'teak', 'wood', .02)
for x in (-1.35, .25, 1.75): box('Joist', (.09, 2.0, .1), (x, .4, 3.0), 'teakd', 'wood', .012)
# striped awning on the front beam
N = 14; aw = 5.5 / N
for i in range(N):
    x0 = -2.75 + i * aw; c = 'green' if i % 2 == 0 else 'cream'; bm = bmesh.new()
    prof = [(FY - .07, 3.07), (FY - .34, 2.98), (FY - .6, 2.8)]
    g_ = [[bm.verts.new((x0 + aw * u, y, z)) for u in (0, 1)] for y, z in prof]; g_ += [[bm.verts.new((x0 + aw * u, y, z - .02)) for u in (0, 1)] for y, z in prof[::-1]]
    for k in range(len(g_)): q = g_[(k + 1) % len(g_)]; bm.faces.new((g_[k][0], g_[k][1], q[1], q[0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); finish('Awning', bm, c, 'matte', vary=.02)
    prism('Scallop', [(x0, 2.8), (x0 + aw, 2.8)] + [(x0 + aw / 2 + aw / 2 * math.cos(a), 2.72 - .09 * math.sin(a)) for a in [math.pi * k / 10 for k in range(11)]], FY - .615, FY - .6, c)
tube('AwningBar', [(-2.75, FY - .6, 2.8), (2.75, FY - .6, 2.8)], .014)

# ================= SHELVES =================
use('Shelves'); SY = 1.24
for x in (-2.5, -.62, 1.12): box('ShelfSide', (.05, .3, 2.45), (x, SY, 1.26), 'teakd', 'wood', .01)
GOODS = ['rose', 'mari2', 'blue', 'green', 'cream', 'terral', 'mint', 'amber', 'terra']
def cup(x, y, z, c, s=1): lathe('Cup', [(.03 * s, 0), (.043 * s, .01 * s), (.05 * s, .05 * s), (.05 * s, .1 * s), (.044 * s, .1 * s), (.04 * s, .03 * s)], (x, y, z), c, 'enamel', 24); tube('CupEar', arc((x + .05 * s, y, z + .055 * s), .028 * s, -80, 80, 8), .008 * s, c, 'enamel', 8)
for k in range(6):
    z = .2 + k * .44; box('Shelf', (3.62, .3, .035), (-.69, SY, z), 'teak', 'wood', .008)
    if k == 5: continue
    x = -2.4
    while x < .95:
        w = random.uniform(.12, .2)
        if abs(x + w / 2 + .62) < .13: x += .1; continue
        h = random.uniform(.17, .3); c = random.choice(GOODS); q = random.random(); cx = x + w / 2
        if k in (2, 3) and q < .45: cup(cx - .01, SY - .05, z + .018, random.choice(['blue', 'cream', 'terral', 'mari2']), 1.35)
        elif q < .75: cyl('Tin', w * .45, h, (cx, SY - .04, z + .018 + h / 2), c, 'enamel', seg=24); cyl('TinLid', w * .4, .025, (cx, SY - .04, z + .03 + h), 'brass', 'brass', seg=24); box('TinLabel', (w * .42, .012, h * .35), (cx, SY - .04 - w * .447, z + .02 + h * .5), 'paper', 'matte', .002)
        else: box('Pack', (w * .88, .15, h), (cx, SY - .04, z + .018 + h / 2), c, 'matte', .008); box('PackLabel', (w * .6, .01, h * .35), (cx, SY - .12, z + .018 + h * .55), 'paper', 'matte', .002)
        x += w + .03

# ================= COUNTER =================
use('Counter'); CX, CY, TOP = -.62, -.62, 1.025
box('CounterBody', (3.25, .56, .84), (CX, CY, .54), 'teak', 'wood', .015); box('CounterTop', (3.45, .8, .07), (CX, CY - .02, .99), 'teakd', 'wood', .02, seg=3); box('CounterFoot', (3.29, .6, .1), (CX, CY, .12), 'teakd', 'wood')
for i in range(6): px = CX - 1.35 + i * .54; box('Panel', (.45, .03, .58), (px, CY - .285, .56), 'teakl', 'wood', .02); box('PanelIn', (.32, .02, .44), (px, CY - .303, .56), 'green', 'enamel', .012)
exec(part('# the assistant: a robot', '# chat bubbles').replace('bx, by, bz = -1.22, -.17, .55', 'bx, by, bz = -.55, .05, .55').replace("'glow_ai'", "'glow_ai'"))
# the customer's phone, on a brass stand, with four moments of the chat
PH = at(-1.98, -.74, TOP + .44, math.radians(-12), 0, math.radians(-10))
rplate('PhoneBody', .4, .78, .035, .055, 'ink', 'enamel', PH, .008, 8); cyl('PhoneFoot', .13, .02, (-1.98, -.66, TOP + .01), 'brass', 'brass', seg=36); tube('PhoneArm', [(-1.98, -.62, TOP + .02), (-1.97, -.6, TOP + .2), (-1.97, -.68, TOP + .32)], .016)
for k in range(4): o = join(f'Phone_{k}', [decal('p', f'phone{k}', .37, .74, PH @ at(0, -.002 - k * .0012, 0), True, .042, 8)], tuple(PH.translation), True); o['bubble'] = 1
# the shop's own records: an open ledger, tilted towards us
BK = at(-1.22, -.8, TOP + .075, math.radians(-68)); cv = lambda x, z, y=0: BK @ at(x, y, z)
box('LedgerCover', (.86, .02, .56), (0, 0, 0), 'terra', 'matte', .008, vary=0).matrix_world = cv(0, 0, .035)
for sg, k in ((-1, 'ledgerL'), (1, 'ledgerR')):
    box('Pages', (.4, .028, .52), (0, 0, 0), 'paper', 'matte', .006, vary=0).matrix_world = cv(sg * .204, 0, .012); decal('Page', k, .395, .51, cv(sg * .204, 0, -.0035))
box('LedgerProp', (.7, .1, .06), (-1.22, -.62, TOP + .03), 'teakl', 'wood', .01)
o = join('Row_Hi', [decal('r', 'row_hi', .395, .0545, cv(-.204, .51 * (.5 - (114 + 66 * 1.5) / 620 - .021), -.006), True)], tuple(cv(-.204, .05, 0).translation), True); o['bubble'] = 1
# stock cards in a wooden drawer, one lifts out
DX, DY = .33, -.7
for y in (-.17, .17): box('DrawerSide', (.46, .025, .2), (DX, DY + y, TOP + .1), 'teakl', 'wood', .006)
for x in (-.22, .22): box('DrawerEnd', (.025, .34, .2), (DX + x, DY, TOP + .1), 'teakl', 'wood', .006)
rplate('DrawerRim', .3, .1, .008, .01, 'brass', 'brass', at(DX, DY - .187, TOP + .11), .002); decal('DrawerTab', 'tab', .27, .081, at(DX, DY - .1885, TOP + .11)); ball('DrawerKnob', .018, (DX, DY - .2, TOP + .035), 'brass', 'brass', 2)
for k in range(9): rplate('IndexCard', .4, .2, .006, .012, random.choice(['paper', 'cream', 'mint']), 'matte', at(DX, DY - .13 + k * .031, TOP + .125 + random.uniform(-.008, .01), math.radians(-7)), 0)
KP = at(DX, DY - .02, TOP + .16, math.radians(-7)); o = join('Pick', [rplate('pb', .4, .275, .008, .014, 'cream', 'matte', KP, .001), decal('pd', 'pick', .396, .271, KP @ at(0, -.0015, 0), True, .012)], tuple(KP.translation), True); o['bubble'] = 1
# small things on the counter
lathe('Bell', [(.075, 0), (.075, .012), (.066, .03), (.045, .058), (.012, .07)], (-.42, -.86, TOP + .012), 'brass', 'brass'); ball('BellKnob', .012, (-.42, -.86, TOP + .09), 'brass', 'brass', 2); cyl('BellBase', .085, .014, (-.42, -.86, TOP + .007), 'teakl', 'wood', seg=32)
cup(.86, -.78, TOP, 'blue', 1.5); cup(.72, -.66, TOP, 'blue', 1.5); cup(.94, -.6, TOP, 'cream', 1.5)

# ================= THE WIRE =================
use('Wire'); RZ = 2.42; RY = -.66
tube('Wire', [(-2.62, RY, RZ), (2.62, RY, RZ)], .013, seg=10)
for x in (-2.62, 2.62): ball('WireEnd', .035, (x, RY, RZ), 'brass', 'brass', 3)
for x in (-1.6, .1, 1.3): tube('WireHang', [(x, FY, 2.94), (x, RY, RZ + .06)], .007); ring('WireRing', (x, RY, RZ), .04, .006, plane='yz', n=20)
def slip(name, key, col, x):
    M = at(x, RY - .035, RZ - .24); P_ = [rplate('b', .6, .31, .018, .035, lin(col), 'glow_ai', M, .004, 6), decal('d', key, .57, .285, M @ at(0, -.0015, 0), True, .025)]
    for dx in (-.17, .17):
        P_ += [box('clip', (.05, .034, .04), (x + dx, RY - .028, RZ - .085), 'brass', 'brass', .004, vary=0), tube('hook', [(x + dx, RY - .028, RZ - .07)] + arc((x + dx, RY, RZ + .012), .026, 230, -40, 10, 'yz'), .005), cyl('wheel', .02, .012, (x + dx, RY, RZ + .026), 'brass', 'brass', seg=18, rot=(math.pi / 2, 0, 0))]
    o = join(name, P_, (x, RY, RZ), True); o['bubble'] = 1
for name, key, col, x in (('Slip_Q0', 'q0', '#FBF5E8', -1.3), ('Slip_A0', 'a0', '#2A8A6C', -1.3), ('Slip_Q1', 'q1', '#F0A83A', 1.75), ('Slip_A1', 'a1', '#2A8A6C', 1.75)): slip(name, key, col, x)

# ================= OWNER'S DESK =================
use('Owner'); OX, OY, OT = 1.83, -.5, .8
box('Desk', (1.2, .62, .05), (OX, OY, OT - .025), 'teakl', 'wood', .015, seg=2); box('DeskApron', (1.08, .5, .1), (OX, OY, OT - .1), 'teak', 'wood', .01)
for sx in (-1, 1):
    for sy in (-1, 1): cyl('DeskLeg', .026, .68, (OX + sx * .5, OY + sy * .22, .38), 'teakd', 'wood', .036, 16)
for sg in (-1, 1): box('DeskDrawer', (.46, .02, .075), (OX + sg * .26, OY - .255, OT - .1), 'teakl', 'wood', .008); ball('Knob', .013, (OX + sg * .26, OY - .272, OT - .1), 'brass', 'brass', 2)
prism('Name', [(-.055, 0), (.055, 0), (.012, .1), (-.012, .1)], OX - .36, OX - .02, 'deep', 'enamel', 'x').location = (0, OY - .19, OT)
decal('NamePlate', 'owner', .3, .09, at(OX - .19, OY - .2255, OT + .049, math.radians(-23)))
bl = [lathe('ob', [(.1, 0), (.1, .014), (.088, .04), (.06, .078), (.016, .094)], (OX + .26, OY - .08, OT + .02), 'brass', 'brass', 36), ball('ok', .016, (OX + .26, OY - .08, OT + .122), 'brass', 'brass', 2)]; join('Owner_Bell', bl, (OX + .26, OY - .08, OT + .02), True); cyl('OwnerBellBase', .115, .02, (OX + .26, OY - .08, OT + .01), 'teakd', 'wood', seg=36)
cup(OX + .48, OY - .16, OT, 'terral', 1.4); decal('Note', 'note', .15, .15, at(OX + .05, OY - .02, OT + .002, -math.pi / 2, 0, .2)); 
for k in range(3): box('Folder', (.3, .22, .022), (OX - .4 + k * .008, OY + .12, OT + .012 + k * .023), ['green', 'cream', 'terral'][k], 'matte', .004, rot=(0, 0, .05 * k))
# chair, pulled back, waiting for its owner
hx, hy = OX + .02, .3
box('Seat', (.5, .46, .05), (hx, hy, .5), 'teak', 'wood', .02, seg=2); box('Cushion', (.44, .4, .06), (hx, hy, .55), 'green', 'matte', .028, seg=3)
for sx in (-1, 1):
    tube('ChairBack', [(hx + sx * .22, hy + .2, .05), (hx + sx * .22, hy + .2, .5), (hx + sx * .215, hy + .27, 1.2)], .022, 'teakd', 'wood', 10); tube('ChairLeg', [(hx + sx * .22, hy - .19, .05), (hx + sx * .22, hy - .19, .5)], .022, 'teakd', 'wood', 10)
for z in (.78, .95, 1.12): box('Slat', (.42, .022, .085), (hx, hy + .2 + (z - .5) * .1, z), 'teak', 'wood', .01, rot=(-.1, 0, 0))
# wall behind the desk
box('Frame', (.5, .035, .62), (1.5, WY - .03, 1.72), 'teakd', 'wood', .01); decal('Print', 'print', .43, .53, at(1.5, WY - .05, 1.72))
cyl('Clock', .17, .05, (2.26, WY - .035, 2.08), 'brass', 'brass', seg=40, rot=(math.pi / 2, 0, 0)); cyl('ClockFace', .145, .054, (2.26, WY - .038, 2.08), 'cream', 'matte', seg=40, rot=(math.pi / 2, 0, 0))
for a, l in ((2.2, .075), (.5, .11)): tube('Hand', [(2.26, WY - .07, 2.08), (2.26 + l * math.cos(a), WY - .07, 2.08 + l * math.sin(a))], .006, 'ink', 'matte')
box('Cabinet', (.95, .34, .7), (1.92, 1.2, .4), 'teak', 'wood', .015); box('CabTop', (1.0, .38, .04), (1.92, 1.2, .77), 'teakd', 'wood', .01)
for sg in (-1, 1): box('CabDoor', (.42, .02, .56), (1.92 + sg * .225, 1.02, .4), 'teakl', 'wood', .015); ball('Knob', .014, (1.92 + sg * .05, 1.0, .42), 'brass', 'brass', 2)
for k, c in enumerate(['green', 'rose', 'mari2', 'cream', 'blue']): box('Book', (.045, .2, .24 + .02 * (k % 3)), (1.6 + k * .05, 1.2, .91 + .01 * (k % 3)), c, 'matte', .005)
plant(2.22, 1.18, .62, 'terra', .79)

# ================= AROUND =================
use('Around')
plant(-2.55, -1.55, 1.05); plant(-2.2, -1.85, .66, 'blue'); plant(2.6, -1.6, 1.0, 'cream')
cyl('Stool', .17, .05, (.45, -1.42, .6), 'teakl', 'wood', seg=36)
for a in range(4): q = a * math.pi / 2 + .8; tube('StoolLeg', [(.45 + .1 * math.cos(q), -1.42 + .1 * math.sin(q), .58), (.45 + .17 * math.cos(q), -1.42 + .17 * math.sin(q), .05)], .016, 'teakd', 'wood', 10)
for (x, y, z, w) in ((-1.55, -1.42, .04, .42), (-1.17, -1.5, .04, .32), (-1.5, -1.42, .36, .28)): box('Parcel', (w, w * .85, w * .75), (x, y, z + w * .375), 'card', 'matte', .008, rot=(0, 0, .1)); box('Tape', (w * .16, w * .86, w * .756), (x, y, z + w * .375), 'cardd', 'matte', .008, rot=(0, 0, .1))
pendant('ai', -1.35, -.05, 2.96, 2.5, .2); pendant('ai', .25, -.05, 2.96, 2.5, .2); pendant('consulting', 1.75, -.12, 2.96, 2.42, .2)

# ---------- camera, light, ground ----------
exec(part("use('Lights_and_camera')", 'LAMPS = {'))
LAMPS = {'ai': [(-1.35, -.05, 2.43, 30), (.25, -.05, 2.43, 30), (-.5, -1.35, 1.75, 6)], 'consulting': [(1.75, -.12, 2.35, 30), (2.0, -1.1, 1.5, 4)]}
exec(part('for z, L in LAMPS.items()', 'g = bmesh.new(); bmesh.ops.create_grid'))
g = bmesh.new(); bmesh.ops.create_grid(g, x_segments=1, y_segments=1, size=9); use('Ground'); finish('Ground', g, lin('#F7F5F0'), 'matte', (0, -.3, -.33), vary=0)
exec(HOME[HOME.index('bpy.context.view_layer.update()\ntris'):])
