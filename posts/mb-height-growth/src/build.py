import json, base64, os, subprocess, sys
from playwright.sync_api import sync_playwright
S = os.path.dirname(os.path.abspath(__file__)); os.chdir(S)
NF = os.path.abspath('../n/node_modules/@fontsource/noto-sans-devanagari/files/')
OUTF = '/home/claude/marketingguru-reels/mb-kit/Outfit.ttf'
TR = sys.argv[1]
CUT = 75.35; END = 3.6
B64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
PLUM = '#6D1B4F'; GOLD = '#F2A33A'; BLUSH = '#FBF4F1'
ff = ''.join(f"@font-face{{font-family:D;src:url(file://{NF}/noto-sans-devanagari-{s}-{w}-normal.woff2);font-weight:{w}}}" for s in ('devanagari', 'latin') for w in (500, 700, 800))
CSS = ff + f"@font-face{{font-family:O;src:url({B64(OUTF,'font/ttf')});font-weight:100 900}}html,body{{margin:0;background:transparent}}*{{box-sizing:border-box}}"
page = lambda inner: f'<html lang="hi"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id=w style="width:1080px;height:1920px;position:relative;font-family:D,O">{inner}</div></body></html>'
MARK = lambda body, dot=GOLD, s=56: f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M77.98 41 A30 30 0 1 1 34.79 31.42" fill="none" stroke="{body}" stroke-width="12" stroke-linecap="round"/><circle cx="36" cy="17" r="11" fill="{body}"/><circle cx="52" cy="58" r="11" fill="{dot}"/></svg>'
os.makedirs('ov', exist_ok=True)
jobs = []
def job(name, inner): jobs.append((f'ov/{name}.png', page(inner)))

# ---- header (covers source logo + letterbox bar)
job('header', f'''<div style="position:absolute;left:0;top:0;width:1080px;height:300px;background:linear-gradient(180deg,#4A0F35,{PLUM});border-radius:0 0 56px 56px;box-shadow:0 10px 30px rgba(0,0,0,.35)">
<div style="position:absolute;left:56px;top:46px">
<div style="font-size:52px;font-weight:700;color:#fff;line-height:1.15">बच्चे की हाइट के लिए</div>
<div style="font-size:84px;font-weight:800;color:{GOLD};line-height:1.15">3 ज़रूरी चीज़ें</div></div>
<div style="position:absolute;right:40px;top:40px;width:220px;height:220px;border-radius:999px;background:{BLUSH};border:7px solid {GOLD};display:flex;flex-direction:column;align-items:center;justify-content:center">{MARK(PLUM,GOLD,108)}<div style="font-family:O;font-size:28px;font-weight:600;color:{PLUM};margin-top:2px">mera bachcha</div></div></div>''')

# ---- captions from word timings
FIX = {'चीजों': 'चीज़ों', 'चीजें': 'चीज़ें', 'जिंक': 'ज़िंक', 'जिंक।': 'ज़िंक।', 'जरूर': 'ज़रूर', 'प्यूरीज़': 'प्यूरी', 'एब्जॉर्प्शन': 'एब्ज़ॉर्प्शन', 'नीड': 'ज़रूरत'}
W = [w for w in json.load(open(TR))['words'] if w['start_ms'] / 1000 < CUT]
words = [dict(t=FIX.get(w['text'], w['text']), s=w['start_ms'] / 1000, e=w['end_ms'] / 1000) for w in W]
words[0]['s'] = 0.0
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    if len(cur) == 3 or w['t'][-1] in '।,' or (i + 1 < len(words) and words[i + 1]['s'] - w['e'] > 0.6):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
def cap(chunk, hi):
    sp = ''.join(f'<span style="display:inline-block;margin:0 8px;padding:2px 16px 6px;border-radius:18px;{"background:"+GOLD+";color:"+PLUM if j==hi else "color:#fff;text-shadow:0 3px 0 #000,0 0 14px rgba(0,0,0,.9)"}">{words[j]["t"].rstrip("।,")}</span>' for j in chunk)
    return f'<div style="position:absolute;left:40px;right:40px;top:1250px;text-align:center;font-size:66px;font-weight:800;line-height:1.3">{sp}</div>'
seg = []  # (file, start, end)
for ci, ch in enumerate(chunks):
    nxt = words[chunks[ci + 1][0]]['s'] if ci + 1 < len(chunks) else CUT
    for k, j in enumerate(ch):
        a = words[j]['s']; b = words[ch[k + 1]]['s'] if k + 1 < len(ch) else min(nxt, words[j]['e'] + 0.7)
        name = f'c{ci:03d}_{k}'; job(name, cap(ch, j)); seg.append((f'ov/{name}.png', a, b))

# ---- callouts
def card(num, title, sub, tag=''):
    t = f'<div style="display:inline-block;margin-top:14px;background:{BLUSH};color:{PLUM};border-radius:999px;padding:4px 22px 8px;font-size:32px;font-weight:700">{tag}</div>' if tag else ''
    return f'''<div style="position:absolute;left:50px;top:1400px;max-width:800px;display:flex;gap:26px;align-items:center;background:rgba(109,27,79,.94);border:4px solid {GOLD};border-radius:36px;padding:24px 40px 26px 26px;box-shadow:0 12px 30px rgba(0,0,0,.35)">
<div style="flex:none;width:120px;height:120px;border-radius:999px;background:{GOLD};color:{PLUM};font-family:O;font-size:76px;font-weight:800;display:flex;align-items:center;justify-content:center">{num}</div>
<div><div style="font-size:66px;font-weight:800;color:#fff;line-height:1.15">{title}</div><div style="font-size:38px;font-weight:600;color:#F7E3C7;line-height:1.35;margin-top:4px">{sub}</div>{t}</div></div>'''
job('k_name', f'''<div style="position:absolute;left:50px;top:1410px;display:flex;align-items:center;gap:18px;background:#fff;border-radius:999px;padding:16px 40px 18px 18px;box-shadow:0 10px 26px rgba(0,0,0,.3)">
<div style="width:86px;height:86px;border-radius:999px;background:{PLUM};display:flex;align-items:center;justify-content:center">{MARK('#fff',GOLD,58)}</div>
<div><div style="font-family:O;font-size:44px;font-weight:700;color:{PLUM}">Dt. Prerna Sharma</div><div style="font-size:30px;font-weight:600;color:#6E5A63"><span style="font-family:O">@nutrieezen</span> · डाइटीशियन (MSc फ़ूड एंड न्यूट्रिशन)</div></div></div>''')
chip = lambda t: f'<div style="background:{BLUSH};color:{PLUM};border:4px solid {GOLD};border-radius:999px;padding:8px 34px 14px;font-size:52px;font-weight:800">{t}</div>'
job('k_nut', f'<div style="position:absolute;left:0;right:0;top:1410px;display:flex;justify-content:center;gap:22px">{chip("कैल्शियम")}{chip("विटामिन D")}{chip("ज़िंक")}</div>')
job('k_1', card(1, 'रागी', 'कैल्शियम, बाकी अनाज से ज़्यादा'))
job('k_1b', card(1, 'रागी', 'दलिया · डोसा · चीला · हलवा', '6 महीने के बाद, प्यूरी या दलिया'))
job('k_2', card(2, 'तिल', 'ज़िंक का अच्छा स्रोत'))
job('k_2b', card(2, 'तिल', 'भुना तिल रोटी-परांठे में · तिल के लड्डू'))
job('k_3', card(3, 'दूध + देसी घी', 'विटामिन D + विटामिन K2', '1 साल से बड़े बच्चों के लिए'))
job('k_3b', card(3, 'दूध + देसी घी', 'D: कैल्शियम सोखने में मदद<br>K2: कैल्शियम को सही जगह पहुँचाने में', '1 साल से बड़े बच्चों के लिए'))
job('k_3c', card(3, 'आधा चम्मच घी', 'एक गिलास दूध में', '1 साल से बड़े बच्चों के लिए'))
call = [('ov/k_name.png', 5.8, 10.0), ('ov/k_nut.png', 13.4, 19.9), ('ov/k_1.png', 20.3, 28.0), ('ov/k_1b.png', 28.0, 37.9),
        ('ov/k_2.png', 38.1, 43.4), ('ov/k_2b.png', 43.4, 50.9), ('ov/k_3.png', 51.2, 61.0), ('ov/k_3b.png', 61.0, 70.0), ('ov/k_3c.png', 70.0, CUT)]
# ---- end card
job('end', f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 36%,#8A2A66,{PLUM} 60%,#4A0F35);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 90px">
<div style="background:{BLUSH};border-radius:999px;width:220px;height:220px;display:flex;align-items:center;justify-content:center;border:8px solid {GOLD}">{MARK(PLUM,GOLD,150)}</div>
<div style="font-family:O;font-size:96px;font-weight:700;color:#fff;margin-top:28px">mera bachcha</div>
<div style="font-size:44px;font-weight:700;color:{GOLD};margin-top:4px">माँ की गोद से सपनों तक</div>
<div style="margin-top:60px;background:{BLUSH};border-radius:32px;padding:30px 44px;font-size:52px;font-weight:800;color:{PLUM};line-height:1.35">रागी · तिल · दूध + घी<br><span style="font-size:40px;font-weight:700;color:#6E5A63">सेव करें, और हर माँ को भेजिए</span></div>
<div style="margin-top:52px;background:{GOLD};border-radius:999px;padding:22px 50px;font-size:52px;font-weight:800;color:{PLUM}">फ़ॉलो करें <span style="font-family:O;font-weight:700">@merabachcha_india</span></div>
<div style="font-size:30px;font-weight:500;color:#F3DCE7;margin-top:44px;line-height:1.5">Dt. Prerna Sharma · @nutrieezen<br>1 साल से पहले गाय का दूध पीने के लिए नहीं, माँ का दूध जारी रखें।<br>अपने डॉक्टर से सलाह ज़रूर लें।</div></div>''')

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for out, html in jobs:
        if os.path.exists(out) and '--force' not in sys.argv: continue
        pg.set_content(html); pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(30)
        pg.screenshot(path=out, omit_background=True)
    b.close()
subprocess.run(['python3', '-c', "from PIL import Image;Image.new('RGBA',(1080,1920),(0,0,0,0)).save('ov/blank.png')"], check=True)

def track(segs, out):
    t = 0.0; lines = []
    for f, a, b in sorted(segs, key=lambda x: x[1]):
        a = max(a, t)
        if a - t > 0.001: lines += [f"file 'blank.png'", f'duration {a-t:.3f}']
        if b - a > 0.001: lines += [f"file '{os.path.basename(f)}'", f'duration {b-a:.3f}']; t = b
    if CUT - t > 0.001: lines += ["file 'blank.png'", f'duration {CUT-t:.3f}']
    lines += ["file 'blank.png'"]
    open(f'ov/{out}.txt', 'w').write('\n'.join(lines) + '\n')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', f'ov/{out}.txt', '-vf', 'fps=30,format=rgba', '-t', f'{CUT}', '-c:v', 'qtrle', f'{out}.mov'], check=True)
track(seg, 'caps'); track(call, 'calls')
print('ok', len(jobs), 'images')
