"""Mera Bachcha reel: Dt. Vijaylaxmi – breastfeeding + tea/coffee (caffeine). 1080x1920.
Source: her InShot recording (not in repo). words.json = Speko transcript with word timings.
Cut: drop 0-4.2s ("last video mein..."), drop pause 8.9-9.9s. Overlays rendered with Playwright, composed with ffmpeg."""
import json, os, sys, subprocess, asyncio, re
from playwright.async_api import async_playwright
SRC=sys.argv[1]; W=json.load(open('/home/claude/mbc/src_reel/words.json'))
D='/home/claude/mbc/reelv'; os.makedirs(D+'/ov',exist_ok=True)
PLUM="#6D1B4F"; GOLD="#F2A33A"; BL="#FBF4F1"; CREAM="#F7E3C7"; INK="#3A1029"
SEGS=[(4.2,8.9),(9.9,67.95)]
def out_t(t):
    o=0
    for a,b in SEGS:
        if t<a: return None
        if t<=b: return o+(t-a)
        o+=b-a
    return None
VID=sum(b-a for a,b in SEGS); END=3.2; TOT=VID+END
FIX={"फीड":"फ़ीड","कॉफी":"कॉफ़ी","कैफीन":"कैफ़ीन","मां":"माँ","ज्यादा":"ज़्यादा","जरिए":"ज़रिए","पहुंच":"पहुँच","खासकर":"ख़ासकर","बोर्न":"बॉर्न","बेबीज":"बेबीज़","मेच्योर":"मैच्योर","बोला":"बोला"}
GOLDW={"कैफ़ीन","नींद","चिड़चिड़ापन","बेचैनी","सीमित","बंद","ग्रोथ","डेवलपमेंट","खान-पान","चाय","कॉफ़ी","न्यू","बॉर्न","प्री","मैच्योर","बेबीज़","ज़्यादा","शेयर"}
words=[]
for t,s,e in W:
    s2=out_t(s/1000);
    if s2 is None: continue
    base=t.strip("।?,"); punct=t[len(base):]
    base=FIX.get(base,base); words.append([base,punct,s2,out_t(e/1000) or s2+0.3])
# chunks: break on punctuation or 3 words / 16 chars
chunks=[];cur=[]
for w in words:
    cur.append(w)
    txt=" ".join(x[0] for x in cur)
    if w[1] or len(cur)>=3 or len(txt)>=15: chunks.append(cur); cur=[]
if cur: chunks.append(cur)
mg=[]
for c in chunks:
    if mg and len(c)==1 and len(" ".join(x[0] for x in mg[-1]+c))<=20 and not mg[-1][-1][1].startswith("?"): mg[-1]=mg[-1]+c
    else: mg.append(c)
chunks=mg
CAP=[]
for i,c in enumerate(chunks):
    a=c[0][2]; b=min(chunks[i+1][0][2] if i+1<len(chunks) else c[-1][3]+0.4, c[-1][3]+0.6)
    html=" ".join((f'<span style="color:{GOLD}">{x[0]}</span>' if x[0] in GOLDW else x[0])+x[1].replace("।","").replace(",","") for x in c)
    CAP.append((a,b,html))
FONT=("@font-face{font-family:Outfit;src:url(file:///home/claude/fonts/Outfit.ttf);font-weight:100 900}"
      "@font-face{font-family:NotoDeva;src:url(file:///home/claude/fonts/NotoSansDevanagari.ttf);font-weight:100 900}"
      "body{margin:0;background:transparent}*{box-sizing:border-box;letter-spacing:0}")
def rpage(inner,bg="transparent"):
    return f'<!doctype html><html lang="hi"><head><meta charset="utf-8"><style>{FONT}</style></head><body><div style="width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Outfit,NotoDeva,sans-serif;background:{bg}">{inner}</div></body></html>'
MARKSVG=open('/home/claude/mbc/gen.py').read()
exec(MARKSVG[:MARKSVG.index('files={}')]) if 'files={}' in MARKSVG else None
def mark(c): return MARK(c)
OV={}
# static frame: logo top-left, bottom plum band (covers source watermark), handle
OV['static']=rpage(f'''<div style="position:absolute;left:56px;top:70px;display:flex;align-items:center;gap:12px;background:rgba(109,27,79,.85);border-radius:999px;padding:10px 26px 10px 16px">{mark("#FFFFFF")}<div style="font-size:32px;font-weight:500;color:#fff">mera bachcha</div></div>
<div style="position:absolute;left:0;top:1640px;width:1080px;height:280px;background:linear-gradient(rgba(109,27,79,0),{PLUM} 38%)"></div>
<div style="position:absolute;left:0;top:1800px;width:1080px;text-align:center;font-size:30px;font-weight:600;color:{GOLD}">@merabachcha_india</div>''')
OV['pill']=rpage(f'''<div style="position:absolute;left:56px;top:1000px;display:inline-flex;align-items:center;gap:16px;background:{BL};border-radius:999px;padding:12px 30px 12px 12px;box-shadow:0 8px 30px rgba(0,0,0,.18)"><img src="file:///home/claude/mbc/img/vijaylaxmi.jpg" style="width:70px;height:70px;border-radius:999px;object-fit:cover;object-position:center 18%;border:4px solid {GOLD}"><div><div style="font-size:32px;font-weight:700;color:{PLUM}">Dt. Vijaylaxmi</div><div style="font-size:24px;color:#6E5A63">MSc Food &amp; Nutrition &#183; @dt.vijaylaxmi</div></div></div>''')
OV['hook']=rpage(f'''<div style="position:absolute;left:0;top:0;width:1080px;height:760px;background:linear-gradient({PLUM} 55%,rgba(109,27,79,0))"></div>
<div style="position:absolute;left:60px;top:190px;width:960px"><div style="display:inline-block;background:{GOLD};color:{PLUM};border-radius:999px;padding:10px 28px;font-size:34px;font-weight:700">दूध पिलाने वाली माँ</div>
<div style="margin-top:22px;font-size:96px;line-height:1.22;font-weight:800;color:#fff">चाय-कॉफ़ी पीती हैं?<br><span style="color:{GOLD}">बेबी तक क्या पहुँचता है?</span></div></div>''')
def card(top,inner):
    return rpage(f'<div style="position:absolute;left:60px;top:{top}px;width:960px;background:{BL};border-radius:36px;padding:34px 44px;box-shadow:0 12px 40px rgba(0,0,0,.25);border:5px solid {GOLD}">{inner}</div>')
T=lambda s,c=PLUM,sz=58,w=800: f'<div style="font-size:{sz}px;line-height:1.25;font-weight:{w};color:{c}">{s}</div>'
CARDS=[ (out_t(14.5),out_t(17.4), card(200,T("☕ चाय + कॉफ़ी")+T(f"= <span style='color:{GOLD}'>कैफ़ीन</span>",PLUM,78))),
        (out_t(17.5),out_t(22.6), card(200,T("माँ का दूध")+T("कैफ़ीन बेबी तक पहुँच सकता है",INK,44,600))),
        (out_t(25.5),out_t(32.5), card(200,T("ज़्यादा कैफ़ीन से कुछ बेबी में:",INK,40,600)+'<div style="margin-top:14px;display:flex;gap:16px;flex-wrap:wrap">'+"".join(f'<div style="background:{PLUM};color:#fff;border-radius:999px;padding:10px 26px;font-size:40px;font-weight:700">{x}</div>' for x in ["नींद न आना","चिड़चिड़ापन","बेचैनी"])+'</div>')),
        (out_t(32.6),out_t(39.6), card(200,T("ध्यान रखें")+T("नवजात और प्रीमैच्योर बेबी में कैफ़ीन का असर ज़्यादा देर तक रहता है",INK,42,600))),
        (out_t(45.6),out_t(53.8), card(200,'<div style="display:flex;gap:30px;align-items:center">'+T(f"<span style='color:#1E7B4A'>&#10004;</span> सीमित",PLUM,62)+T(f"<span style='color:#B3261E'>&#10008;</span> पूरी तरह बंद नहीं",PLUM,50)+'</div>')),
        (out_t(54.2),out_t(61.4), card(200,T("माँ की सही थाली")+T(f"= बेबी की <span style='color:{GOLD}'>ग्रोथ और डेवलपमेंट</span>",INK,48,700))),
]
OV['end']=rpage(f'''<div style="position:absolute;inset:0;background:{PLUM};padding:150px 80px 120px;display:flex;flex-direction:column;align-items:center;text-align:center">
<div style="display:flex;align-items:center;gap:14px">{mark("#FFFFFF")}<div style="font-size:44px;font-weight:500;color:#fff">mera bachcha</div></div>
<div style="margin-top:70px">{MAA(360,"heart","e1")}</div>
<div style="margin-top:60px;font-size:74px;line-height:1.3;font-weight:800;color:#fff">उस माँ को भेजिए<br><span style="color:{GOLD}">जिसकी चाय हर बार ठंडी हो जाती है।</span></div>
<div style="margin-top:50px;font-size:36px;line-height:1.5;color:#F3DCE7">Dt. Vijaylaxmi (@dt.vijaylaxmi) &#183; MSc Food &amp; Nutrition<br>स्रोत: LactMed (NIH) &#183; अपने डॉक्टर से सलाह ज़रूर लें।</div>
<div style="margin-top:auto;font-size:40px;font-weight:700;color:{GOLD}">सेव करें &#183; शेयर करें &#183; फ़ॉलो करें<br><span style="font-size:34px;font-weight:600">@merabachcha_india</span></div></div>''',PLUM)
for i,(a,b,h) in enumerate(CAP):
    OV[f'cap{i:02d}']=rpage(f'<div style="position:absolute;left:50px;top:1330px;width:980px;text-align:center"><span style="display:inline-block;background:rgba(58,16,41,.78);border-radius:26px;padding:14px 34px;font-size:76px;line-height:1.3;font-weight:800;color:#fff">{h}</span></div>')
for i,(a,b,h) in enumerate(CARDS): OV[f'card{i}']=h
async def render():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await br.new_page(viewport={"width":1080,"height":1920})
        for k,h in OV.items():
            f=f"{D}/ov/{k}.html"; open(f,"w").write(h); await pg.goto("file://"+f); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f"{D}/ov/{k}.png",omit_background=(k!='end'))
        await br.close()
if 'norender' not in sys.argv: asyncio.run(render())
# ---- audio: music bed
if not os.path.exists(D+'/music.wav'):
    subprocess.run(["python3","/home/claude/marketingguru-reels/posts/mb-jan-2027/src/music.py","tender",str(TOT+1),"7",D+"/music.wav"],check=True)
# ---- ffmpeg compose
segf="".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i,(a,b) in enumerate(SEGS))
n=len(SEGS)
fc=segf+"".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[vc][ac];"
fc+=(f"[vc]scale=1080:1905,setsar=1,zoompan=z='1.0+0.05*it/{VID:.2f}+0.07*(between(it,{out_t(27.2):.2f},{out_t(31.9):.2f})+between(it,{out_t(46.3):.2f},{out_t(49.8):.2f})+between(it,{out_t(54.2):.2f},{out_t(55.3):.2f}))'"
     f":x='iw/2-(iw/zoom/2)':y='ih*0.35-(ih*0.35/zoom)':d=1:s=1080x1905:fps=30,pad=1080:1920:0:0:color=0x6D1B4F[vz];")
# ---- flatten all overlay layers into one timeline (PIL), fed via concat demuxer
from PIL import Image
LAY=[('static',0,VID),('hook',0,3.0),('pill',3.0,VID-0.5)]+[(f'card{i}',a,b) for i,(a,b,h) in enumerate(CARDS)]+[(f'cap{i:02d}',a,b) for i,(a,b,h) in enumerate(CAP)]
cuts=sorted(set([0.0,VID]+[round(x,2) for _,a,b in LAY for x in (a,b) if 0<=x<=VID]))
IM={}
def im(k):
    if k not in IM: IM[k]=Image.open(f"{D}/ov/{k}.png").convert("RGBA")
    return IM[k]
os.makedirs(D+"/flat",exist_ok=True); lines=[]
for n,(a,b) in enumerate(zip(cuts,cuts[1:])):
    if b-a<0.01: continue
    m=(a+b)/2; base=Image.new("RGBA",(1080,1920),(0,0,0,0))
    for k,x,y in LAY:
        if x<=m<y: base=Image.alpha_composite(base,im(k))
    p=f"{D}/flat/f{n:03d}.png"; base.save(p); lines+= [f"file '{p}'",f"duration {b-a:.3f}"]
lines.append(f"file '{p}'")
open(D+"/flat/list.txt","w").write("\n".join(lines))
inputs=["-i",SRC,"-f","concat","-safe","0","-i",D+"/flat/list.txt","-loop","1","-t",str(END),"-i",f"{D}/ov/end.png"]
fc+=f"[1:v]fps=30,format=rgba[ovl];[vz][ovl]overlay=0:0:eof_action=pass,trim=0:{VID:.3f},setpts=PTS-STARTPTS,format=yuv420p[vm2];[2:v]scale=1080:1920,fps=30,setsar=1,format=yuv420p[ve];[vm2][ve]concat=n=2:v=1:a=0,format=yuv420p[vout];"
idx=3
inputs.extend(["-i",D+"/music.wav"]); mi=idx
fc+=(f"[ac]highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-1.5:LRA=9,apad=pad_dur={END}[vo];"
     f"[{mi}:a]atrim=0:{TOT:.2f},volume=0.11,afade=t=in:d=1.5,afade=t=out:st={TOT-2.5:.2f}:d=2.5,aformat=channel_layouts=stereo[mu];"
     f"[vo]aformat=channel_layouts=stereo[vo2];[mu][vo2]amix=inputs=2:duration=first:normalize=0,atrim=0:{TOT:.2f}[aout]")
out=sys.argv[2]
cmd=["ffmpeg","-y","-v","error"]+inputs+["-filter_complex",fc,"-map","[vout]","-map","[aout]","-t",f"{TOT:.2f}","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-movflags","+faststart",out]
open(D+"/cmd.txt","w").write(" ".join(cmd))
subprocess.run(cmd,check=True)
print("done",out,round(TOT,2),"s",len(CAP),"captions")
