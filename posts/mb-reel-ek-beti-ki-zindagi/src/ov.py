import json,base64,sys
W=sys.argv[1]; N=sys.argv[2]+'/node_modules/@fontsource/noto-sans-devanagari/files/'
OUTF='/home/claude/marketingguru-reels/mb-kit/Outfit.ttf'
B64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
PLUM='#6D1B4F';GOLD='#F2A33A';BLUSH='#FBF4F1'
ff=''.join(f"@font-face{{font-family:D;src:url(file://{N}noto-sans-devanagari-{s}-{w}-normal.woff2);font-weight:{w}}}" for s in ('devanagari','latin') for w in (500,700,800))
CSS=ff+f"@font-face{{font-family:O;src:url({B64(OUTF,'font/ttf')});font-weight:100 900}}html,body{{margin:0;background:transparent}}*{{box-sizing:border-box}}"
page=lambda inner,w=1080:f'<html lang="hi"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id=w style="width:{w}px;display:inline-block;font-family:D,O">{inner}</div></body></html>'
MARK=lambda body,dot=GOLD,s=56:f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M77.98 41 A30 30 0 1 1 34.79 31.42" fill="none" stroke="{body}" stroke-width="12" stroke-linecap="round"/><circle cx="36" cy="17" r="11" fill="{body}"/><circle cx="52" cy="58" r="11" fill="{dot}"/></svg>'
items=[]
def add(n,inner,w=1080): items.append(dict(out=f'{W}/ov_{n}.png',html=page(inner,w)))
add('pill',f'''<div style="padding:6px"><div style="display:flex;align-items:center;gap:14px;background:rgba(109,27,79,.92);border-radius:999px;padding:10px 28px 10px 10px;box-shadow:0 8px 22px rgba(0,0,0,.3)">
<div style="background:{BLUSH};border-radius:999px;width:78px;height:78px;display:flex;align-items:center;justify-content:center">{MARK(PLUM,GOLD,56)}</div>
<div><div style="font-family:O;font-size:36px;font-weight:600;color:#fff;line-height:1.05">mera bachcha</div><div style="font-family:O;font-size:22px;font-weight:500;color:{GOLD};margin-top:3px">@merabachcha_india</div></div></div></div>''',440)
add('hook',f'''<div style="padding:10px 50px;text-align:center"><div style="display:inline-block;background:{PLUM};border-radius:36px;padding:26px 46px 32px;box-shadow:0 14px 40px rgba(0,0,0,.35)">
<div style="font-size:44px;font-weight:700;color:{GOLD}">एक दीवार पर</div>
<div style="font-size:84px;font-weight:800;color:#fff;line-height:1.2">हर बेटी की ज़िंदगी</div></div></div>''')
lines=[("1","वो आई, तो घर में","रौनक आई"),("2","पहले कदम,","पापा की उँगली पकड़कर"),("3","दौड़ती, गिरती,","फिर ख़ुद उठती"),
("4","अपने सपनों के","पीछे भागती"),("5","फिर एक नई धड़कन","उसके अंदर"),("6","और वो","माँ बन गई"),("7","माँ से नानी-दादी तक,","हर उम्र में सबको संभाला")]
for n,a,b in lines:
    add('s'+n,f'''<div style="padding:10px 50px;text-align:center"><div style="display:inline-block;background:{BLUSH};border-radius:34px;padding:24px 44px 30px;box-shadow:0 14px 40px rgba(0,0,0,.3);border-bottom:12px solid {GOLD}">
<div style="font-size:52px;font-weight:700;color:#6E5A63;line-height:1.3">{a}</div><div style="font-size:76px;font-weight:800;color:{PLUM};line-height:1.25">{b}</div></div></div>''')
add('end',f'''<div style="width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,#8A2A66,{PLUM} 60%,#4A0F35);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 80px">
<div style="font-size:60px;font-weight:700;color:#F3DCE7;line-height:1.35">उसने हर उम्र में<br>सबको संभाला।</div>
<div style="font-size:104px;font-weight:800;color:{GOLD};line-height:1.25;margin-top:20px">आज उसे भी<br>संभालिए ❤️</div>
<div style="margin-top:70px;background:{BLUSH};border-radius:32px;padding:28px 44px;font-size:48px;font-weight:800;color:{PLUM};line-height:1.35">उस माँ को भेजिए<br>जिसने आपको पाला</div>
<div style="margin-top:70px;display:flex;align-items:center;gap:18px">
<div style="background:{BLUSH};border-radius:999px;width:120px;height:120px;display:flex;align-items:center;justify-content:center;border:6px solid {GOLD}">{MARK(PLUM,GOLD,84)}</div>
<div style="text-align:left"><div style="font-family:O;font-size:64px;font-weight:700;color:#fff;line-height:1">mera bachcha</div><div style="font-size:32px;font-weight:700;color:{GOLD};margin-top:8px">माँ की गोद से सपनों तक</div></div></div>
<div style="margin-top:50px;background:{GOLD};border-radius:999px;padding:20px 48px;font-size:48px;font-weight:800;color:{PLUM}">फ़ॉलो करें <span style="font-family:O">@merabachcha_india</span></div></div>''')
json.dump(items,open(f'{W}/items.json','w')); print(len(items))
