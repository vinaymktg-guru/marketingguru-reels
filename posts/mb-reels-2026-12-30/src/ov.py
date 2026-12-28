import json,base64,sys
W=sys.argv[1]; N=sys.argv[2]+'/node_modules/@fontsource/noto-sans-devanagari/files/'
OUTF='/home/claude/marketingguru-reels/mb-kit/Outfit.ttf'
B64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
PLUM='#6D1B4F';GOLD='#F2A33A';BLUSH='#FBF4F1';INK='#3A1029'
ff=''.join(f"@font-face{{font-family:D;src:url(file://{N}noto-sans-devanagari-{s}-{w}-normal.woff2);font-weight:{w}}}" for s in ('devanagari','latin') for w in (500,700,800))
CSS=ff+f"@font-face{{font-family:O;src:url({B64(OUTF,'font/ttf')});font-weight:100 900}}html,body{{margin:0;background:transparent}}*{{box-sizing:border-box}}"
page=lambda inner,w=1080:f'<html lang="hi"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id=w style="width:{w}px;display:inline-block;font-family:D,O">{inner}</div></body></html>'
MARK=lambda body,dot=GOLD,s=56:f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M77.98 41 A30 30 0 1 1 34.79 31.42" fill="none" stroke="{body}" stroke-width="12" stroke-linecap="round"/><circle cx="36" cy="17" r="11" fill="{body}"/><circle cx="52" cy="58" r="11" fill="{dot}"/></svg>'
items=[]
def add(n,inner,w=1080): items.append(dict(out=f'{W}/ov_{n}.png',html=page(inner,w)))
# round badge (covers 180px source logo) - 210px
badge=f'<div style="width:210px;height:210px;border-radius:999px;background:{BLUSH};border:7px solid {GOLD};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 20px rgba(0,0,0,.25)">{MARK(PLUM,GOLD,104)}<div style="font-family:O;font-size:27px;font-weight:600;color:{PLUM};letter-spacing:-.5px;margin-top:2px">mera bachcha</div></div>'
add('badge',badge,210)
handle=lambda: f'<div style="display:inline-block;background:{PLUM};color:#fff;border-radius:999px;padding:12px 26px;font-family:O;font-size:32px;font-weight:600;box-shadow:0 6px 18px rgba(0,0,0,.3)">@merabachcha_india</div>'
add('handle',handle(),420)
# top-right pill for expert reel
add('pill',f'''<div style="padding:6px"><div style="display:flex;align-items:center;gap:14px;background:rgba(109,27,79,.92);border-radius:999px;padding:10px 28px 10px 10px;box-shadow:0 8px 22px rgba(0,0,0,.3)">
<div style="background:{BLUSH};border-radius:999px;width:78px;height:78px;display:flex;align-items:center;justify-content:center">{MARK(PLUM,GOLD,56)}</div>
<div><div style="font-family:O;font-size:36px;font-weight:600;color:#fff;line-height:1.05;letter-spacing:-.5px">mera bachcha</div><div style="font-family:O;font-size:22px;font-weight:500;color:{GOLD};margin-top:3px">@merabachcha_india</div></div></div></div>''',440)
def end(name,line1,line2,who):
    add(name,f'''<div style="width:1080px;height:1920px;background:radial-gradient(circle at 50% 36%,#8A2A66,{PLUM} 60%,#4A0F35);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 90px">
<div style="background:{BLUSH};border-radius:999px;width:220px;height:220px;display:flex;align-items:center;justify-content:center;border:8px solid {GOLD}">{MARK(PLUM,GOLD,150)}</div>
<div style="font-family:O;font-size:96px;font-weight:700;color:#fff;margin-top:28px">mera bachcha</div>
<div style="font-size:44px;font-weight:700;color:{GOLD};margin-top:4px">माँ की गोद से सपनों तक</div>
<div style="margin-top:64px;background:{BLUSH};border-radius:32px;padding:30px 44px;font-size:50px;font-weight:800;color:{PLUM};line-height:1.35">{line1}<br><span style="font-size:40px;font-weight:700;color:#6E5A63">{line2}</span></div>
<div style="margin-top:56px;display:flex;align-items:center;gap:20px;background:{GOLD};border-radius:999px;padding:22px 50px;font-size:52px;font-weight:800;color:{PLUM}">फ़ॉलो करें <span style="font-family:O;font-weight:700">@merabachcha_india</span></div>
<div style="font-size:30px;font-weight:500;color:#F3DCE7;margin-top:46px;line-height:1.5">{who}अपने डॉक्टर से सलाह ज़रूर लें।</div></div>''')
end('endA','सेव करें, हर माँ को भेजिए','रोज़ की थाली में ये 6 चीज़ें','1 साल से छोटे बच्चे को साबुत मेवे नहीं, सिर्फ़ पाउडर।<br>')
end('endB','सर्दी की ये 5 बातें सेव करें','और हर माँ तक भेजिए','Dt. Nisha Das · Dietitian, Doctor of Naturopathy<br>')
json.dump(items,open(f'{W}/items.json','w')); print(len(items))
