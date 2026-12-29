"""Writes atlas.html (every photo, screen and sign on one 2048 px sheet) and rects.json (where each one is).
Everything above y = 1232 glows, everything below is paper. All names, prices and bars are made-up samples."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); R = {}; H = []
def add(k, x, y, w, h, html, style=''):
    R[k] = [x, y, w, h]; H.append(f'<div class="d" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{html}</div>')
DP, MINT, CREAM, AMB, TER, INK, GL, BLUE = '#163F33', '#CFE3D9', '#FBF5E8', '#F0A83A', '#B9573A', '#23282B', '#2A8A6C', '#33707A'
def cup(c, x=0, y=0, s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M22 28h46v34c0 14-8 20-23 20S22 76 22 62z" fill="{c}"/><path d="M68 36c18-4 18 26 0 24" fill="none" stroke="{c}" stroke-width="7"/><ellipse cx="45" cy="28" rx="23" ry="5" fill="#0003"/></g>'
svg = lambda s, vb='0 0 100 100': f'<svg viewBox="{vb}" width="100%" height="100%" style="display:block">{s}</svg>'
PH = [(cup(BLUE, 2, -4), '#F3C27A'), (cup(TER, -6, 14, .62) + cup(CREAM, 24, 4, .62) + cup(AMB, 44, 26, .62), '#2F6F5E'), ('<path d="M20 56q30 34 60 0z" fill="#B9573A"/><path d="M50 22q14 18 0 32q-14-14 0-32" fill="#FFC55E"/><path d="M50 34q6 9 0 18q-6-8 0-18" fill="#fff"/>', '#33404A'),
      ('<rect x="22" y="44" width="56" height="40" fill="#FBF5E8"/><path d="M16 28h68l-6 20H22z" fill="#1F5C4A"/><path d="M33 28h11l-2 20h-10zM56 28h11l1 20h-10z" fill="#FBF5E8"/><rect x="44" y="58" width="14" height="26" fill="#B9573A"/>', '#CFE3D9'),
      ('<path d="M34 60h32l-5 26H39z" fill="#CC7450"/><path d="M50 60C30 52 28 34 34 22c14 6 18 22 16 38c-2-16 4-26 18-30c4 14-4 26-18 30" fill="#4E8A4F"/><circle cx="50" cy="50" r="17" fill="#fffd"/><path d="M45 41l14 9l-14 9z" fill="#163F33"/>', '#F6D9B8'),
      ('<text x="50" y="46" text-anchor="middle" font-family="Fraunces" font-weight="600" font-size="19" fill="#fff">Open on</text><text x="50" y="68" text-anchor="middle" font-family="Fraunces" font-weight="600" font-size="19" fill="#fff">Sunday</text>', '#B9573A')]
for i, (s, bg) in enumerate(PH): add(f'photo{i}', i * 260, 0, 250, 250, svg(s), f'background:{bg}')
# ---- the searching phone
bar = lambda t: f'<div class="bar"><svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#1F5C4A" stroke-width="3" stroke-linecap="round"><circle cx="10" cy="10" r="6"/><path d="M15 15l6 6"/></svg>{t}</div>'
add('screen0', 0, 260, 440, 860, bar('blue cup near me|') + '<div class="keys">' + ''.join('<div>' + ''.join('<i></i>' for _ in range(n)) + '</div>' for n in (9, 8, 7)) + '</div>', 'background:#F1ECE1')
MAP = '<rect width="440" height="560" fill="#DDE8D8"/><path d="M-10 120H450M-10 330H450M120-10V570M310-10V570M-10 520L450 420" stroke="#fff" stroke-width="26"/><path d="M190 180h70v90h-70z" fill="#A9C9BA"/><g fill="#EFE0C6"><path d="M20 160h70v60H20zM20 250h70v50H20zM340 160h80v70h-80zM150 20h130v70H150zM340 20h80v70h-80zM150 380h130v50H150z"/></g><path d="M120 520V330H310V240" stroke="#2A8A6C" stroke-width="12" fill="none" stroke-dasharray="4 20" stroke-linecap="round"/>'
add('screen1', 450, 260, 440, 860, bar('blue cup near me') + f'<div style="position:absolute;top:120px;left:0;width:440px;height:560px"><svg viewBox="0 0 440 560" width="440" height="560">{MAP}</svg></div><div class="res"><b>Mitti &amp; Co.</b><span>Pottery shop, 400 m away</span><em>Open now</em></div>', 'background:#F1ECE1')
# ---- the page in the shop window, the enquiry, road signs
add('page', 900, 260, 640, 520, f'<div class="tb"><i></i><i></i><i></i></div><div style="position:absolute;right:8px;top:120px;width:270px;height:270px">{svg(cup(BLUE))}</div><div style="padding:34px 34px"><div style="font:600 64px/66px Fraunces">Blue cups,<br>made in<br>Pune.</div><div style="font:600 34px Inter;margin:20px 0 22px">₹240 each</div><span class="btn">Ask about it</span></div>', f'background:{CREAM};color:{INK}')
add('enquiry', 1550, 260, 490, 250, '<div class="s"><small>New enquiry</small>Can I pick up<br>two today?</div>', f'background:{GL};color:#fff')
for i, (t, bg, fg) in enumerate([('Posts', AMB, INK), ('Search', GL, '#fff'), ('Ads', TER, '#fff')]): add(f'sign{i}', 1550, 520 + i * 120, 330, 110, f'<div style="font:600 60px/106px Fraunces;text-align:center">{t}</div>', f'background:{bg};color:{fg}')
add('name', 900, 790, 640, 130, '<div style="font:600 84px/122px Fraunces;text-align:center;color:#FFF0CF">Mitti &amp; Co.</div>', f'background:{DP}')
add('feed', 900, 930, 200, 300, f'<div style="background:#1F5C4A;color:#fff;font:600 21px/40px Fraunces;padding:0 12px">Your shop</div><div style="height:176px;background:#F3C27A">{svg(cup(BLUE, 2, -4))}</div><div style="display:flex;gap:8px;padding:10px 12px"><svg viewBox="0 0 24 24" width="26" height="26" fill="{TER}"><path d="M12 21C4 15 2 11 2 7.500a5 5 0 0 1 10-1.500a5 5 0 0 1 10 1.500c0 3.500-2 7.500-10 13.500"/></svg><span style="font:600 17px/26px Inter">New blue cups</span></div>', 'background:#fff')
add('mail', 1110, 930, 300, 200, '<svg viewBox="0 0 300 200" width="300" height="200"><path d="M0 0L150 112L300 0" fill="#EBD9B4" stroke="#C99C66" stroke-width="5"/><circle cx="150" cy="112" r="26" fill="#B9573A"/><path d="M140 112l8 9l14-18" stroke="#fff" stroke-width="6" fill="none"/></svg>', f'background:{CREAM}')
# ================= paper =================
days = ''.join(f'<div class="day"><b>{d}</b><u></u></div>' for d in ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'))
add('week', 0, 1250, 900, 720, f'<div style="font:600 62px Fraunces;padding:22px 40px 8px">This week’s posts</div><div class="days">{days}</div>', f'background:{CREAM}')
add('tally', 910, 1250, 760, 200, '<div style="font:600 53px/64px Fraunces;padding:34px 30px 0;white-space:nowrap;color:#FBF5E8">Which road brought them?</div><div style="font:500 30px Inter;padding:10px 32px;color:#CFE3D9">Enquiries this month (sample)</div>', f'background:{DP}')
add('labels', 910, 1460, 760, 90, '<div class="lb"><span>Posts</span><span>Search</span><span>Ads</span></div>', f'background:{CREAM};color:{INK}')
add('money', 910, 1560, 760, 80, '<div style="font:600 42px/74px Fraunces;text-align:center">Your budget</div>', f'background:{CREAM};color:{INK}')
CSS = '''@font-face{font-family:Fraunces;src:url(../../home-shop/fonts/Fraunces.ttf);font-weight:100 900}@font-face{font-family:Inter;src:url(../../home-shop/fonts/Inter.ttf);font-weight:100 900}
*{box-sizing:border-box}body{margin:0;width:2048px;height:2048px;background:#8a8a80;position:relative;overflow:hidden;font-family:Inter;color:#23282B}.d{position:absolute;overflow:hidden}
.bar{position:absolute;left:20px;right:20px;top:24px;height:78px;border-radius:40px;background:#fff;display:flex;align-items:center;gap:14px;padding:0 24px;font:600 33px Inter}
.keys{position:absolute;left:0;right:0;bottom:0;padding:26px 14px 40px;background:#D9D2C3;display:grid;gap:16px}.keys div{display:flex;justify-content:center;gap:9px}.keys i{width:37px;height:62px;border-radius:9px;background:#fff}
.res{position:absolute;left:20px;right:20px;bottom:24px;height:170px;border-radius:26px;background:#fff;padding:20px 26px;display:grid;font:500 26px Inter}.res b{font:600 40px Fraunces}.res em{font:600 27px Inter;color:#2A8A6C}
.tb{height:50px;background:#1F5C4A;display:flex;gap:12px;align-items:center;padding-left:24px}.tb i{width:16px;height:16px;border-radius:9px;background:#CFE3D9}.btn{display:inline-block;background:#1F5C4A;color:#fff;border-radius:12px;font:600 32px/68px Inter;padding:0 28px}
.s{height:100%;display:flex;flex-direction:column;justify-content:center;padding:0 34px;font:600 49px/56px Inter;letter-spacing:-.02em}.s small{font:600 27px/38px Inter;letter-spacing:0;opacity:.85}
.days{display:grid;grid-template-columns:repeat(3,240px);gap:10px 45px;padding:0 45px}.day b{font:600 30px/40px Inter}.day u{display:block;width:240px;height:240px;border:4px dashed #cdbf9f}
.lb{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;font:600 44px/84px Inter}'''
open(os.path.join(D, 'atlas.html'), 'w').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{"".join(H)}'); json.dump(R, open(os.path.join(D, 'rects.json'), 'w'), indent=1)
