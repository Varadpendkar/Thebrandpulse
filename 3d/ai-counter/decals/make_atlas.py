"""Writes atlas.html (every screen, message and printed page on one 2048 px sheet) and rects.json (where each one is).
Everything above y = 1232 glows, everything below is paper. All names, prices and messages are made-up samples."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); R = {}; H = []
def add(k, x, y, w, h, html, style=''):
    R[k] = [x, y, w, h]; H.append(f'<div class="d" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{html}</div>')
G, DP, MINT, CREAM, AMB, TER, INK, GL = '#1F5C4A', '#163F33', '#CFE3D9', '#FBF5E8', '#F0A83A', '#B9573A', '#23282B', '#2A8A6C'
# ---- the customer's phone, four moments of one chat
msgs = [(0, 'Do you have the blue cup?'), (1, 'Yes, 4 left. ₹240 each.'), (0, 'Price for 200 pieces?'), (1, 'Let me ask the owner.'), (1, 'The owner says ₹190 each for 200.')]
for i, n in enumerate([1, 2, 4, 5]):
    b = ''.join(f'<div class="m {"r" if s else "l"}">{t}</div>' for s, t in msgs[:n])
    add(f'phone{i}', i * 370, 0, 360, 720, f'<div class="ph"><b>Your shop</b><span>Sample chat</span></div><div class="ms">{b}</div>', 'background:#F1ECE1')
# ---- messages that travel on the wire
slip = lambda t, s: f'<div class="s"><small>{s}</small>{t}</div>'
for k, x, y, t, s, bg, fg in [('q0', 1490, 0, 'Do you have<br>the blue cup?', 'Customer', CREAM, INK), ('a0', 1490, 250, 'Yes, 4 left.<br>₹240 each.', 'Answer', GL, '#fff'),
                              ('q1', 1490, 500, 'Price for<br>200 pieces?', 'Not sure, ask', AMB, INK), ('a1', 1490, 750, '₹190 each<br>is fine.', 'Owner', GL, '#fff')]:
    add(k, x, y, 480, 240, slip(t, s), f'background:{bg};color:{fg}')
add('face', 0, 740, 280, 180, '<svg viewBox="0 0 280 180"><g fill="#8FF0C8"><rect x="62" y="48" width="40" height="58" rx="20"/><rect x="178" y="48" width="40" height="58" rx="20"/></g><path d="M112 122q28 22 56 0" stroke="#8FF0C8" stroke-width="10" fill="none" stroke-linecap="round"/></svg>', f'background:{DP}')
add('badge', 290, 740, 180, 120, '<div style="font:700 78px Inter;letter-spacing:2px;text-align:center;line-height:120px">AI</div>', f'background:{AMB};color:{DP}')
cup = lambda c: f'<svg viewBox="0 0 100 100" width="100%" height="100%"><path d="M22 28h46v34c0 14-8 20-23 20S22 76 22 62z" fill="{c}"/><path d="M68 36c18-4 18 26 0 24" fill="none" stroke="{c}" stroke-width="7"/><ellipse cx="45" cy="28" rx="23" ry="5" fill="#0003"/></svg>'
add('pick', 480, 740, 380, 260, f'<div style="position:absolute;left:14px;top:44px;width:150px;height:150px">{cup("#33707A")}</div><div style="position:absolute;left:176px;top:44px;font:600 40px Fraunces">Blue cup</div><div style="position:absolute;left:176px;top:104px;font:600 30px/42px Inter">4 in stock<br>₹240</div>', f'background:{CREAM};color:{INK};border-top:16px solid {GL}')
rows = [('White cup', '12', '₹220'), ('Blue cup', '4', '₹240'), ('Rice bowl', '9', '₹420'), ('Planter', '6', '₹560'), ('Oil lamp', '15', '₹90'), ('Water jug', '3', '₹780')]
row = lambda r, hi: f'<div class="row" style="{"background:#FFD98A;font-weight:700" if hi else ""}"><span>{r[0]}</span><span>{r[1]}</span><span>{r[2]}</span></div>'
add('row_hi', 870, 740, 480, 66, row(rows[1], 1), f'background:{CREAM}')
# ---- data dashboard, small icons for the automation line
bars = ''.join(f'<rect x="{24+i*62}" y="{190-h}" width="38" height="{h}" rx="5" fill="{AMB if i==5 else "#5FB893"}"/>' for i, h in enumerate([64, 92, 78, 120, 108, 164]))
add('dash', 0, 1010, 330, 212, f'<div style="font:600 24px Fraunces;color:#fff;padding:12px 16px 0">What sells on Fridays?</div><svg viewBox="0 0 420 200" width="330" height="157">{bars}</svg>', 'background:#12362C')
ic = lambda s, t, bg: (f'<svg viewBox="0 0 200 140" width="200" height="140" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">{s}</svg><div style="font:600 30px Inter;text-align:center;margin-top:-4px">{t}</div>', f'background:{bg};color:{INK}')
for i, (s, t, bg) in enumerate([('<path d="M55 28H145V128H55zM72 52H128M72 74H128M72 96H104"/>', 'Form', CREAM), ('<path d="M40 34H160V124H40zM40 64H160M40 94H160M80 34V124M120 34V124"/>', 'Sheet', MINT), ('<path d="M40 40H160V120H40zM40 42L100 88L160 42"/>', 'Email', '#FFD98A')]):
    add(f'ic{i}', 340 + i * 210, 1010, 200, 200, *ic(s, t, bg))
# ================= paper =================
add('ledgerL', 0, 1250, 480, 620, '<div class="lt">Price list</div><div class="row hd"><span>Item</span><span>Stock</span><span>Price</span></div>' + ''.join(row(r, 0) for r in rows), f'background:{CREAM}')
add('ledgerR', 490, 1250, 480, 620, '<div class="lt">Shop answers</div>' + ''.join(f'<div class="qa"><b>{q}</b>{a}</div>' for q, a in [('Open on Sunday?', '10 am to 6 pm'), ('Delivery?', 'In Pune, 2 days'), ('Returns?', 'Within 7 days'), ('Bulk orders?', 'Ask the owner')]), f'background:{CREAM}')
add('owner', 980, 1250, 300, 90, '<div style="font:600 46px/86px Fraunces;text-align:center">Owner</div>', f'background:{DP};color:#F6E3B4')
add('tab', 980, 1350, 300, 90, '<div style="font:600 34px/86px Inter;text-align:center">Stock cards</div>', f'background:{CREAM};color:{INK}')
add('note', 980, 1450, 260, 260, '<div style="font:600 30px/42px Fraunces;padding:28px 22px">Call the potter<br>Order boxes<br>Diwali lamps</div>', 'background:#FFD98A')
add('print', 1290, 1250, 420, 520, f'<div style="position:absolute;inset:26px;background:#F3C27A"></div><div style="position:absolute;left:90px;top:120px;width:250px;height:250px">{cup(TER)}</div><div style="position:absolute;left:0;right:0;bottom:44px;text-align:center;font:600 34px Fraunces">Mitti &amp; Co.</div>', f'background:{CREAM};color:{INK}')
CSS = '''@font-face{font-family:Fraunces;src:url(../../home-shop/fonts/Fraunces.ttf);font-weight:100 900}@font-face{font-family:Inter;src:url(../../home-shop/fonts/Inter.ttf);font-weight:100 900}
*{box-sizing:border-box}body{margin:0;width:2048px;height:2048px;background:#8a8a80;position:relative;overflow:hidden;font-family:Inter;color:#23282B}.d{position:absolute;overflow:hidden}
.ph{height:104px;background:#1F5C4A;color:#fff;padding:30px 24px 0;display:flex;justify-content:space-between;align-items:center;padding-bottom:12px}.ph b{font:600 30px Fraunces}.ph span{font-size:19px;opacity:.85}
.ms{padding:22px 18px;display:flex;flex-direction:column;gap:16px}.m{max-width:84%;padding:14px 18px;border-radius:20px;font:500 27px/34px Inter}.l{background:#fff;align-self:flex-start;border-bottom-left-radius:4px}.r{background:#1F7A5E;color:#fff;align-self:flex-end;border-bottom-right-radius:4px}
.s{height:100%;display:flex;flex-direction:column;justify-content:center;padding:0 34px;font:600 47px/54px Inter;letter-spacing:-.02em}.s small{font:600 25px/34px Inter;letter-spacing:0;opacity:.8}
.lt{font:600 44px Fraunces;padding:26px 30px 14px}.row{display:grid;grid-template-columns:1fr 90px 100px;height:66px;align-items:center;padding:0 30px;font:500 29px Inter;border-bottom:2px solid #d9cfb8}.hd{font-size:22px;color:#6b6f6c;height:50px}.row span+span{text-align:right}
.qa{padding:13px 30px;font:400 27px/36px Inter;border-bottom:2px solid #d9cfb8;height:112px}.qa b{display:block;font-weight:700}'''
open(os.path.join(D, 'atlas.html'), 'w').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{"".join(H)}'); json.dump(R, open(os.path.join(D, 'rects.json'), 'w'), indent=1)
