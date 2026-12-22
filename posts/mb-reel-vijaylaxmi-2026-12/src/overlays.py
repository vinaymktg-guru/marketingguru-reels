import json,sys,os,base64
B64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
W=sys.argv[1]; N=sys.argv[2]+'/node_modules/@fontsource/noto-sans-devanagari/files/'
PLUM='#6D1B4F';GOLD='#F2A33A';BLUSH='#FBF4F1';INK='#3A1029'
CSS=f"""@font-face{{font-family:D;src:url(file://{N}noto-sans-devanagari-devanagari-800-normal.woff2);font-weight:800}}
@font-face{{font-family:D;src:url(file://{N}noto-sans-devanagari-latin-800-normal.woff2);font-weight:800}}
@font-face{{font-family:D;src:url(file://{N}noto-sans-devanagari-devanagari-700-normal.woff2);font-weight:700}}
@font-face{{font-family:D;src:url(file://{N}noto-sans-devanagari-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:D;src:url(file://{N}noto-sans-devanagari-devanagari-500-normal.woff2);font-weight:500}}
@font-face{{font-family:D;src:url(file://{N}noto-sans-devanagari-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:O;src:url({B64(W+'/Outfit.ttf','font/ttf')});font-weight:100 900}}
html,body{{margin:0;background:transparent}} *{{box-sizing:border-box}}"""
def page(inner,w=1080): return f'<html lang="hi"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id=w style="width:{w}px;display:inline-block;font-family:D,O">{inner}</div></body></html>'
MARK=lambda body,dot=GOLD,s=56:f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M77.98 41 A30 30 0 1 1 34.79 31.42" fill="none" stroke="{body}" stroke-width="12" stroke-linecap="round"/><circle cx="36" cy="17" r="11" fill="{body}"/><circle cx="52" cy="58" r="11" fill="{dot}"/></svg>'
items=[]
def add(id_,inner,w=1080): items.append(dict(out=f'{W}/ov_{id_}.png',html=page(inner,w)))
# creator header
add('header',f'''<div style="padding:24px 40px"><div style="display:flex;align-items:center;gap:20px;background:rgba(60,12,42,.78);border-radius:999px;padding:12px 30px 12px 12px;width:fit-content;box-shadow:0 8px 24px rgba(0,0,0,.25)">
<img src="{B64(W+'/vijaylaxmi.jpg','image/jpeg')}" style="width:104px;height:104px;border-radius:999px;object-fit:cover;object-position:38% 28%;border:5px solid {GOLD}">
<div><div style="font-family:O;font-size:40px;font-weight:700;color:#fff;line-height:1.1">Dt. Vijaylaxmi</div>
<div style="font-family:O;font-size:26px;font-weight:500;color:#F3DCE7;margin-top:4px">MSc Food &amp; Nutrition · @dt.vijaylaxmi</div></div>
<div style="margin-left:14px;background:{BLUSH};border-radius:999px;width:76px;height:76px;display:flex;align-items:center;justify-content:center">{MARK(PLUM,GOLD,54)}</div></div></div>''')
# hook
add('hook',f'''<div style="padding:10px 60px;text-align:center"><div style="display:inline-block;background:{PLUM};border-radius:36px;padding:26px 46px 30px;box-shadow:0 14px 40px rgba(0,0,0,.35)">
<div style="font-size:40px;font-weight:700;color:{GOLD}">दूध पिलाने वाली माँ</div>
<div style="font-size:92px;font-weight:800;color:#fff;line-height:1.15">खुद क्या खाएँ?</div></div></div>''')
def card(id_,num,title,sub=None,bad=False):
    badge=(f'<div style="flex:none;width:92px;height:92px;border-radius:999px;background:{"#C0392B" if bad else GOLD};color:{"#fff" if bad else PLUM};font-family:O;font-size:{58 if bad else 56}px;font-weight:800;display:flex;align-items:center;justify-content:center">{"✕" if bad else num}</div>')
    s=f'<div style="font-size:34px;font-weight:500;color:{"#6E5A63"};margin-top:2px">{sub}</div>' if sub else ''
    add(id_,f'''<div style="padding:10px 60px;display:flex;justify-content:center"><div style="display:flex;align-items:center;gap:28px;background:{BLUSH};border-radius:32px;padding:24px 40px 24px 26px;box-shadow:0 14px 40px rgba(0,0,0,.3);border-left:14px solid {"#C0392B" if bad else GOLD}">
{badge}<div><div style="font-size:58px;font-weight:800;color:{PLUM};line-height:1.25">{title}</div>{s}</div></div></div>''')
card('c1','1','रोज़ थोड़ा ज़्यादा खाना','माँ दो लोगों के लिए खा रही है')
card('c2','2','पास में एक गिलास पानी','हर फ़ीड के समय')
card('c3','3','थाली में ये ज़रूर','सब्ज़ी · दाल · फल · मेवे · दूध/दही')
card('c4','',' खाने के साथ चाय-कॉफ़ी नहीं',None,bad=True)
add('share',f'''<div style="padding:10px 60px;text-align:center"><div style="display:inline-block;background:{GOLD};border-radius:999px;padding:20px 48px;box-shadow:0 14px 40px rgba(0,0,0,.3);font-size:52px;font-weight:800;color:{PLUM}">हर उस माँ को भेजिए ➜</div></div>''')
add('doc',f'''<div style="padding:10px 60px;text-align:center"><div style="display:inline-block;background:{PLUM};border-radius:32px;padding:22px 44px;box-shadow:0 14px 40px rgba(0,0,0,.3);font-size:50px;font-weight:800;color:#fff">अपने डॉक्टर से सलाह <span style="color:{GOLD}">ज़रूर</span> लें</div></div>''')
# end card full screen
add('end',f'''<div style="width:1080px;height:1920px;background:radial-gradient(circle at 50% 38%,#8A2A66,{PLUM} 60%,#4A0F35);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 90px">
<div style="background:{BLUSH};border-radius:999px;width:220px;height:220px;display:flex;align-items:center;justify-content:center">{MARK(PLUM,GOLD,160)}</div>
<div style="font-family:O;font-size:96px;font-weight:700;color:#fff;margin-top:30px;letter-spacing:1px">mera bachcha</div>
<div style="font-size:46px;font-weight:700;color:{GOLD};margin-top:6px">माँ की गोद से सपनों तक</div>
<div style="margin-top:70px;background:{BLUSH};border-radius:32px;padding:30px 44px;font-size:48px;font-weight:800;color:{PLUM};line-height:1.35">उस माँ को भेजिए जो सबको खिलाकर<br>खुद आख़िर में खाती है</div>
<div style="font-family:O;font-size:42px;font-weight:600;color:#fff;margin-top:56px">@merabachcha_india</div>
<div style="font-size:30px;font-weight:500;color:#F3DCE7;margin-top:40px;line-height:1.5">Dt. Vijaylaxmi · MSc Food &amp; Nutrition<br>स्रोत: ICMR-NIN आहार दिशानिर्देश 2024 · अपने डॉक्टर से सलाह ज़रूर लें।</div></div>''')
# captions
chunks=json.load(open(f'{W}/chunks.json'))
for ci,ch in enumerate(chunks):
    for k in range(len(ch['words'])):
        ws=''.join(f'<span style="color:{GOLD if j==k else "#fff"}">{w}</span> ' for j,w in enumerate(ch['words']))
        add(f'cap_{ci}_{k}',f'''<div style="padding:10px 70px;text-align:center"><div style="font-size:78px;font-weight:800;line-height:1.25;-webkit-text-stroke:12px {INK};paint-order:stroke fill;text-shadow:0 6px 20px rgba(0,0,0,.55)">{ws.strip()}</div></div>''')
json.dump(items,open(f'{W}/items.json','w'))
print(len(items))
