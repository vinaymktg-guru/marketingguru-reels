# Mera Bachcha – "dietician as influencer" style (Vinay, 9 Dec 2026):
# cover = dietician's real photo big + name card; every inner page = her photo blurred + creator header (round photo, name, handle).
import os, sys, asyncio
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'build.py')).read(); exec(src[:src.index('S={}')])   # reuse helpers (doc, pill, foot, row, stack, glass, ...)
from PIL import Image, ImageFilter
TINT="rgba(60,12,42,.66)"
OUT="/home/claude/mbc/wki/out"; os.makedirs(OUT,exist_ok=True)
# upscale the small dietician photos once (LANCZOS + light sharpen) so the cover stays crisp
HI="/home/claude/mbc/img/hi/"; os.makedirs(HI,exist_ok=True)
D={"nisha":("nisha.jpg","Dt. Nisha Das","@nishaa.das2026","Dietician &#183; MSc, BNYS","center 22%"),
   "priyanka":("priyanka-crop.jpg","Dt. Priyanka Sharma","@dt.priyanka_sharma","Kids Nutrition Dietician","center 18%"),
   "prerna":("prerna-saree.jpg","Dt. Prerna Sharma","@nutrieezen","Dietician &#183; MSc Food &amp; Nutrition","center 14%"),
   "prerna_b":("prerna-blazer.jpg","Dt. Prerna Sharma","@nutrieezen","Dietician &#183; MSc Food &amp; Nutrition","center 4%"),
   "vijaylaxmi":("vijaylaxmi.jpg","Dt. Vijaylaxmi","@dt.vijaylaxmi","Dietician &#183; MSc Food &amp; Nutrition","center 18%")}
for k,(f,*_) in D.items():
    im=Image.open("/home/claude/mbc/img/"+f).convert("RGB")
    s=1600/im.size[0]
    if s>1: im=im.resize((1600,int(im.size[1]*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    im.save(HI+f,quality=94)
HIU="file://"+HI

def creator(k,big=False):
    f,n,h,role,pos=D[k]; s=104 if big else 92
    return (f'<div style="display:flex;align-items:center;gap:22px"><img src="{HIU}{f}" style="flex:none;width:{s}px;height:{s}px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}">'
            f'<div><div style="font-size:{38 if big else 35}px;font-weight:700;color:#FFFFFF;line-height:1.1">{n}</div><div style="margin-top:4px;font-size:26px;color:{PINK}">{h} &#183; {role}</div></div></div>')

def topbar(k):
    return f'<div style="display:flex;justify-content:space-between;align-items:center">{creator(k)}<div style="opacity:.9">{MARK("#FFFFFF")}</div></div>'

def bgphoto(k):
    f,n,h,role,pos=D[k]
    return (f'<img src="{HIU}{f}" style="position:absolute;left:-40px;top:-40px;width:1160px;height:1430px;object-fit:cover;object-position:{pos};filter:blur(9px)">'
            f'<div style="position:absolute;inset:0;background:{TINT}"></div>')

def i_blur(k,body):
    return doc(bgphoto(k)+f'<div style="position:relative;z-index:1;height:1350px;padding:64px 80px 64px;display:flex;flex-direction:column">{topbar(k)}{body}</div>')

def i_top(k,h):
    f,n,hd,role,pos=D[k]
    return (f'<img src="{HIU}{f}" style="position:absolute;left:0;top:0;width:1080px;height:{h}px;object-fit:cover;object-position:{pos}">'
            f'<div style="position:absolute;left:0;top:0;width:1080px;height:220px;background:linear-gradient(rgba(60,12,42,.55),rgba(60,12,42,0))"></div>'
            f'<div style="position:absolute;left:0;top:{h-220}px;width:1080px;height:220px;background:linear-gradient(rgba(109,27,79,0),{PLUM})"></div>'
            f'<div style="position:absolute;left:80px;top:60px;z-index:2">{head()}</div>')

def namecard(k,label):
    f,n,hd,role,pos=D[k]
    return (f'<div style="display:inline-flex;align-items:center;gap:16px;background:{BL};border-radius:999px;padding:12px 30px 12px 14px">'
            f'<div style="width:22px;height:22px;border-radius:999px;background:{GOLD};border:5px solid {PLUM}"></div>'
            f'<div style="font-size:28px;color:{PLUM}"><b>{n}</b> &#183; {label}</div></div>')

def i_hook(k,label,title,sub=None,h=790,size=78):
    s=f'<p style="margin:18px 0 0;font-size:36px;line-height:1.3;color:{PINK}">{sub}</p>' if sub else ""
    return doc(i_top(k,h)+f'''<div style="position:absolute;left:80px;top:{h-110}px;z-index:3">{namecard(k,label)}</div>
<div style="position:absolute;left:0;top:{h}px;width:1080px;height:{1350-h}px;background:{PLUM};padding:28px 80px 58px;display:flex;flex-direction:column">
<h1 style="margin:0;font-size:{size}px;line-height:1.06;font-weight:800;color:{BL};letter-spacing:-2px">{title}</h1>{s}
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div style="font-size:26px;font-weight:500;color:{GOLD}">@merabachcha_india</div><div style="font-size:32px;font-weight:600;color:{GOLD}">Swipe karein &#8594;</div></div></div>''')

def i_end(k,warm,ask,h=690):
    return doc(i_top(k,h)+f'''<div style="position:absolute;left:0;top:{h}px;width:1080px;height:{1350-h}px;background:{PLUM};padding:24px 80px 60px;display:flex;flex-direction:column">
{creator(k,True)}
<h2 style="margin:30px 0 0;font-size:64px;line-height:1.08;font-weight:800;color:{BL};letter-spacing:-2px">{warm}</h2>
<div style="margin-top:30px;background:{BL};border-radius:28px;padding:26px 34px;display:flex;gap:24px;align-items:center"><div style="flex:none;width:80px;height:80px;border-radius:999px;background:{PLUM};display:flex;align-items:center;justify-content:center">{SEND}</div><div style="font-size:36px;line-height:1.28;font-weight:600;color:{PLUM}">{ask}</div></div>
{foot()}</div>''')

def big(t,size=86,mt=70,c="#FFFFFF"): return f'<div style="margin-top:{mt}px;font-size:{size}px;line-height:1.04;font-weight:800;color:{c};letter-spacing:-2.5px">{t}</div>'
NUM=lambda n: f'<div style="margin-top:56px;font-size:30px;font-weight:700;color:{GOLD};letter-spacing:4px">{n}</div>'
SRC=lambda s: f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;gap:30px"><div style="flex:none;font-size:26px;font-weight:500;color:{GOLD}">@merabachcha_india</div><div style="font-size:22px;color:#FFFFFF;opacity:.85;text-align:right;max-width:600px;line-height:1.35">{s}<br>{DR}</div></div>'

S={}
# ===== WED 9 Dec – Dadi vs Doctor (Dt. Nisha Das)
k="2026-12-09_2030_dadi-doctor-pehla-niwala"; w="nisha"
S[k+"-1"]=i_hook(w,"Dadi vs Doctor",f"Dadi ki 3 baatein pehle niwale pe.<br>{G('1 sahi thi. 2 ab badal gayi.')}","Pyaar se, izzat se. Swipe karke dekhiye.")
def i_myth(n,m,f,d,s):
    return i_blur(w,NUM(n)+glass(label("DADI KEHTI THI")+t1(f"&#8220;{m}&#8221;",52,PINK),22,"34px 40px")
        +f'<div style="margin-top:24px;background:{PLUM};border:3px solid {GOLD};border-radius:28px;padding:36px 40px">{label("AAJ KI SCIENCE")}{t1(f,64)}{p(d,35,16)}</div>'+SRC(s))
S[k+"-2"]=i_myth("BAAT #1 &#183; AB BADAL GAYI","Pehle kai mahine sirf dal ka paani do.","Paani nahi, gaadha khana.","Shuru ke kuch din patla ghol, phir dheere dheere gaadha. Itna gaadha ki thaali mein na behe.","Source: ICMR-NIN Dietary Guidelines (2024)")
S[k+"-3"]=i_myth("BAAT #2 &#183; AB BADAL GAYI","Daant nahi aaye, to sab pees ke do.","Masoode bhi chabate hain.","Zyaadatar bachche 8 mahine tak haath se pakad ke khaane wali naram cheezein kha lete hain.","Source: WHO (complementary feeding)")
S[k+"-4"]=i_blur(w,NUM("BAAT #3 &#183; DADI BILKUL SAHI THI")+big("&#8220;Bachche ko pyaar se, saath baith ke khilao.&#8221;",84,22)
    +p(f"WHO bhi yahi kehta hai: ishaare samjhiye, pyaar se protsahan dijiye, zabardasti nahi. Ise {G('<b>responsive feeding</b>')} kehte hain.",38,30)+SRC("Source: WHO (2023), ICMR-NIN (2024)"))
S[k+"-5"]=i_end(w,"Dadi ka pyaar + aaj ki science.","Yeh post family group mein bhejiye. Dadi bhi samjhengi, maa bhi.")

# ===== THU 10 Dec – Maa ka Plate (Dt. Priyanka Sharma)
k="2026-12-10_2030_maa-ka-plate-iron"; w="priyanka"
S[k+"-1"]=i_hook(w,"Maa ka Plate",f"Sabki thaali bhari.<br>{G('Aur aapki, Maa?')}","Doodh pilane wali maa ke liye 3 chhoti aadatein.")
S[k+"-2"]=i_blur(w,NUM("AADAT #1")+big(f"Iron wali cheezein + {G('khatta phal.')}",84,18)
    +stack([row("Hari sabzi, dal, chana, sookhe meve","Inmein iron hota hai. Roz thaali mein.",CHECK,44,32),
            row("Saath mein amrood ya santra","Vitamin C se iron behtar absorb hota hai.",CHECK,44,32)],34,48)+SRC("Source: ICMR-NIN Dietary Guidelines (2024)"))
S[k+"-3"]=i_blur(w,NUM("AADAT #2")+big(f"Chai khane ke saath {G('nahi.')}",92,18)
    +p("Chai khane ka iron bandh deti hai. Khane ke saath ya turant baad chai na lein. Chai ka time: khane se kuch der pehle ya baad mein.",40,30)
    +stack([row("Feeding ke paas ek glass paani","Doodh pilane wali maa ko bharpoor paani chahiye.",CHECK,44,32)],0,44)+SRC("Source: ICMR-NIN Dietary Guidelines (2024)"))
S[k+"-4"]=i_blur(w,NUM("AADAT #3")+big(f"Baith ke, {G('garam khaana.')}",96,18)
    +p("Sabko khila ke bacha-khucha nahi. Doodh pilane wali maa ko roz thoda zyada khana aur protein chahiye.",40,30)
    +glass(p(f"<b style='color:{GOLD}'>Aaj se:</b> pehli roti aapki.",38,0,"#FFFFFF"),44,"26px 34px")+SRC("Source: ICMR-NIN Dietary Guidelines (2024)"))
S[k+"-5"]=i_end(w,"Aaj pehla niwala aap lijiye, Maa.","Us maa ko bhejiye jo sabse aakhir mein khaati hai.")

# ===== FRI 11 Dec – Ek Maa Ki Diary (story stays with Maa photos; Dt. Prerna Sharma explains the science)
k="2026-12-11_2030_diary-maa-ko-zukaam"; w="prerna_b"
S[k+"-5"]=i_blur(w,NUM("DT. PRERNA SHARMA SAMJHATI HAIN")+big(f"Zukaam-flu mein bhi doodh pilana {G('safe hai.')}",80,18)
    +p(f"Aapke doodh se bachche ko us bimari se {G('<b>bachav</b>')} bhi milta hai.",40,24)
    +stack([row("Haath dhoiye","Baby ko chhoone se pehle aur baad mein, saabun se.",CHECK,44,32),
            row("Muh dhakiye","Chheenk ya khaansi aaye to.",CHECK,44,32),
            row("Doodh jaari rakhiye","Bukhaar tez ho ya tabiyat zyada kharab ho, to doctor ko dikhayein.",CHECK,44,32)],30,40)
    +SRC("Source: UNICEF, Breastfeeding when sick"))
S[k+"-6"]=i_end(w,"Woh akeli nahi hai.","Har us maa ko bhejiye jo bimaar hokar bhi raat bhar jaagti hai.")

# ===== SAT 12 Dec – Warning signs: dast (Dt. Nisha Das)
k="2026-12-12_2030_dast-warning-signs"; w="nisha"
S[k+"-1"]=i_hook(w,"Warning Signs",f"Bachche ko dast?<br>{G('Yeh 6 sign dikhein to turant doctor.')}","Sabse bada khatra: sharir mein paani ki kami.",size=76)
signs=["Bahut sust, jagaane pe bhi na jaage","Aankhein andar dhansi hui","Pee nahi pa raha, ya bahut kam","Chamdi chutki se uthayein, dheere wapas jaaye","Potty mein khoon","Dast kai din se ruk nahi rahe"]
rows="".join(f'<div style="display:flex;gap:22px;align-items:center;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.18);border-radius:22px;padding:16px 26px"><div style="flex:none">{ALERT}</div><div style="font-size:35px;line-height:1.2;font-weight:600;color:#FFFFFF">{a}</div></div>' for a in signs)
S[k+"-2"]=i_blur(w,NUM("TURANT DOCTOR KE PAAS")+f'<div style="margin-top:26px;display:flex;flex-direction:column;gap:14px">{rows}</div>'
    +p(f"Inmein se {G('<b>ek bhi</b>')} sign dikhe to intezaar na karein.",32,24,"#FFFFFF")+SRC("Source: WHO fact sheet, Diarrhoeal disease"))
S[k+"-3"]=i_blur(w,NUM("TAB TAK KYA KAREIN")+stack([
    row("Maa ka doodh band nahi","Dast mein bhi pilate rahiye. Bade bachche ko khana bhi jaari.",CHECK,46,32),
    row("ORS ke baare mein poochein","Paani ki kami ka sabse zaroori ilaaj. Doctor ya ASHA didi se poochein.",CHECK,46,32),
    row("Saabun se haath","Potty ke baad aur khana banane se pehle.",CHECK,46,32),
    row("Rotavirus ka teeka","Dast se bachata hai. Teekakaran card check karein.",CHECK,46,32)],34,36)+SRC("Source: WHO fact sheet, Diarrhoeal disease"))
S[k+"-4"]=i_end(w,"Ek sahi jaankari, sahi waqt pe.","Us maa ko bhejiye jiska bachcha abhi chhota hai.")

async def main(only=None):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for name,html in S.items():
            if only and not name.startswith(only): continue
            hp=f"/home/claude/mbc/wki/{name}.html"; open(hp,"w").write(html)
            await pg.goto("file://"+hp); await pg.wait_for_timeout(300)
            ov=await pg.evaluate("""()=>{const c=document.getElementById('c');const r=c.getBoundingClientRect();let bad=[];c.querySelectorAll('h1,h2,p,div').forEach(e=>{if(e.children.length||!(e.textContent||'').trim())return;const q=e.getBoundingClientRect();if(q.bottom>r.bottom-30||q.right>r.right-30)bad.push((e.textContent||'').slice(0,30))});return bad.slice(0,4)}""")
            if ov: print("OVERFLOW",name,ov)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else None))
print(len(S),"slides")
