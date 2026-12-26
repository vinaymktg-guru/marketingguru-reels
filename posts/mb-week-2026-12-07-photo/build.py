# Mera Bachcha 8-13 Dec 2026: photo carousels (approved photo system, 6 Dec 2026).
# Setup: cp -r mb-kit/* /home/claude/mbc/; Maa photos from Drive "Mera Bachcha – Maa Photo Library" in /home/claude/mbc/maa/NN.jpg
import os, sys, asyncio
os.chdir('/home/claude/mbc')
src=open('gen.py').read(); exec(src[:src.index('files={}')])
from playwright.async_api import async_playwright
IMG="file:///home/claude/mbc/img/"; MAA_DIR="file:///home/claude/mbc/maa/"
OUT="/home/claude/mbc/wkp/out"; os.makedirs(OUT,exist_ok=True)
BL="#FBF4F1"; PINK="#F3DCE7"; TINT="rgba(60,12,42,.74)"
EXP={"priyanka":("priyanka-crop.jpg","Dt. Priyanka Sharma","center 20%"),
     "prerna":("prerna-saree.jpg","Dt. Prerna Sharma","center 15%"),
     "nisha":("nisha.jpg","Dt. Nisha Das","center 25%")}
DR="Apne doctor se salah zaroor lein."
AI='<div style="position:absolute;right:28px;{pos};font-size:18px;color:#FFFFFF;opacity:.7;letter-spacing:.5px;z-index:3">Representative AI image</div>'

def doc(inner):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:Outfit;src:url(file:///home/claude/fonts/Outfit.ttf);font-weight:100 900}}body{{margin:0}}*{{box-sizing:border-box}}</style></head><body>
<div id="c" style="width:1080px;height:1350px;font-family:Outfit,sans-serif;position:relative;overflow:hidden;background:{PLUM}">{inner}</div></body></html>'''

def head():
    return f'<div style="display:flex;align-items:center;gap:14px">{MARK("#FFFFFF")}<div style="font-size:36px;font-weight:500;color:#FFFFFF;letter-spacing:-1px">mera bachcha</div></div>'

def pill(t):
    return f'<div style="display:inline-block;background:{GOLD};color:{PLUM};border-radius:999px;padding:11px 28px;font-size:26px;font-weight:700;letter-spacing:3px">{t}</div>'

def foot(right=None):
    r=f'<div style="font-size:22px;color:#FFFFFF;opacity:.85;text-align:right;max-width:620px;line-height:1.35">{right}</div>' if right else ""
    return f'<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:30px;margin-top:auto"><div style="flex:none;font-size:26px;font-weight:500;color:{GOLD}">@merabachcha_india</div>{r}</div>'

def chip(k,label="Reviewed by"):
    f,n,pos=EXP[k]
    return f'<div style="display:flex;align-items:center;gap:20px"><img src="{IMG}{f}" style="flex:none;width:80px;height:80px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}"><div style="font-size:27px;color:{PINK};line-height:1.35">{label} <span style="color:#FFFFFF;font-weight:600">{n}</span>, MSc Food &amp; Nutrition<br>{DR}</div></div>'

def photo_top(photo,pos,h):
    return (f'<img src="{MAA_DIR}{photo}.jpg" style="position:absolute;left:0;top:0;width:1080px;height:{h}px;object-fit:cover;object-position:{pos}">'
            f'<div style="position:absolute;left:0;top:0;width:1080px;height:230px;background:linear-gradient(rgba(60,12,42,.62),rgba(60,12,42,0))"></div>'
            f'<div style="position:absolute;left:0;top:{h-160}px;width:1080px;height:160px;background:linear-gradient(rgba(109,27,79,0),{PLUM})"></div>'
            f'<div style="position:absolute;left:80px;top:64px;z-index:2">{head()}</div>'
            + AI.format(pos=f"top:{h-44}px"))

def hook(photo,pos,tagt,title,sub=None,h=756,size=76):
    s=f'<p style="margin:20px 0 0;font-size:36px;line-height:1.3;color:{PINK}">{sub}</p>' if sub else ""
    panel=f'''<div style="position:absolute;left:0;top:{h}px;width:1080px;height:{1350-h}px;background:{PLUM};padding:26px 80px 60px;display:flex;flex-direction:column">
<div>{pill(tagt)}</div>
<h1 style="margin:26px 0 0;font-size:{size}px;line-height:1.08;font-weight:700;color:{BL};letter-spacing:-2px">{title}</h1>{s}
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div style="font-size:26px;font-weight:500;color:{GOLD}">@merabachcha_india</div><div style="font-size:32px;font-weight:600;color:{GOLD}">Swipe karein &#8594;</div></div></div>'''
    return doc(photo_top(photo,pos,h)+panel)

def photo_story(photo,pos,timepill,big,small,h=760):
    # matching photo sharp on top, story text below
    panel=f'''<div style="position:absolute;left:0;top:{h}px;width:1080px;height:{1350-h}px;background:{PLUM};padding:24px 80px 60px;display:flex;flex-direction:column">
<div>{pill(timepill)}</div>
<h2 style="margin:28px 0 0;font-size:82px;line-height:1.05;font-weight:700;color:{BL};letter-spacing:-2px">{big}</h2>
<p style="margin:20px 0 0;font-size:42px;line-height:1.3;color:{PINK}">{small}</p>
{foot("Ek Maa Ki Diary")}</div>'''
    return doc(photo_top(photo,pos,h)+panel)

def blur(photo,pos,body):
    return doc(f'''<img src="{MAA_DIR}{photo}.jpg" style="position:absolute;left:-40px;top:-40px;width:1160px;height:1430px;object-fit:cover;object-position:{pos};filter:blur(9px)">
<div style="position:absolute;inset:0;background:{TINT}"></div>{AI.format(pos="bottom:22px")}
<div style="position:relative;z-index:1;height:1350px;padding:72px 80px 64px;display:flex;flex-direction:column">{head()}{body}</div>''')

def ending(photo,pos,warm,ask,h=700):
    panel=f'''<div style="position:absolute;left:0;top:{h}px;width:1080px;height:{1350-h}px;background:{PLUM};padding:30px 80px 60px;display:flex;flex-direction:column">
<h2 style="margin:0;font-size:70px;line-height:1.08;font-weight:700;color:{BL};letter-spacing:-2px">{warm}</h2>
<div style="margin-top:40px;background:{BL};border-radius:28px;padding:30px 36px;display:flex;gap:24px;align-items:center"><div style="flex:none;width:84px;height:84px;border-radius:999px;background:{PLUM};display:flex;align-items:center;justify-content:center">{SEND}</div><div style="font-size:38px;line-height:1.28;font-weight:600;color:{PLUM}">{ask}</div></div>
{foot()}</div>'''
    return doc(photo_top(photo,pos,h)+panel)

SEND=f'<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13"></path><path d="M22 2 15 22l-4-9-9-4 20-7z"></path></svg>'
CHECK=f'<svg width="56" height="56" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="{GOLD}"></circle><path d="M18 33 L28 43 L47 22" fill="none" stroke="{PLUM}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
CROSS=f'<svg width="56" height="56" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="none" stroke="{GOLD}" stroke-width="4"></circle><path d="M22 22 L42 42 M42 22 L22 42" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"></path></svg>'
ALERT=f'<svg width="52" height="52" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="{GOLD}"></circle><rect x="28" y="14" width="8" height="24" rx="4" fill="{PLUM}"></rect><circle cx="32" cy="48" r="5" fill="{PLUM}"></circle></svg>'

def row(t,s,icon,tsize=48,ssize=34):
    ss=f'<div style="margin-top:8px;font-size:{ssize}px;color:{PINK};line-height:1.35">{s}</div>' if s else ""
    return f'<div style="display:flex;gap:26px;align-items:flex-start"><div style="flex:none;margin-top:2px">{icon}</div><div><div style="font-size:{tsize}px;font-weight:700;color:#FFFFFF;line-height:1.12;letter-spacing:-1px">{t}</div>{ss}</div></div>'
def stack(items,gap=40,mt=50):
    return f'<div style="margin-top:{mt}px;display:flex;flex-direction:column;gap:{gap}px">{"".join(items)}</div>'
def glass(inner,mt=36,pad="34px 40px"):
    return f'<div style="margin-top:{mt}px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.18);border-radius:28px;padding:{pad}">{inner}</div>'
def label(t): return f'<div style="font-size:28px;font-weight:700;color:{GOLD};letter-spacing:3px">{t}</div>'
def t1(t,size=64,c="#FFFFFF",mt=14): return f'<div style="margin-top:{mt}px;font-size:{size}px;line-height:1.1;font-weight:700;color:{c};letter-spacing:-1px">{t}</div>'
def p(t,size=36,mt=16,c=PINK): return f'<div style="margin-top:{mt}px;font-size:{size}px;line-height:1.38;color:{c}">{t}</div>'
def tagm(t,mt=64): return f'<div style="margin-top:{mt}px">{pill(t)}</div>'
G=lambda t: f'<span style="color:{GOLD}">{t}</span>'

S={}
# ===== TUE 8 Dec – Kitna aur Kab: roz ki thaali (photos 01, 07, 06, 10)
k="2026-12-08_2030_roz-ki-thaali"
S[k+"-1"]=hook("01","center 28%","KITNA AUR KAB &#183; 6&#8211;23 MAHINE",f"Roz sochti hain {G('&#8216;aaj kya khilaun?&#8217;')}","Roz ki thaali ki checklist, ek nazar mein.")
S[k+"-2"]=blur("07","center 30%",tagm("ROZ YA BAAR BAAR")+stack([
    row("Maa ka doodh","2 saal ya usse aage tak jaari rakhein.",CHECK),
    row("Sabzi aur phal","Roz thaali mein. Jitne rang, utna achha.",CHECK),
    row("Anda, machhli ya meat","Agar ghar mein khaate hain, to roz thoda sa.",CHECK),
    row("Dal, chana, pise meve aur beej","Baar baar. Shakahari ghar ke liye khaas zaroori.",CHECK)],44,56)
    +glass(p(f"<b style='color:{GOLD}'>Dhyan rahe:</b> meve hamesha pise hue, sabut nahi. Khana naram aur umar ke hisaab se.",32,0,"#FFFFFF"),44,"24px 32px")
    +foot("Source: WHO Complementary Feeding Guideline (2023)"))
S[k+"-3"]=blur("06","center 30%",tagm("ISSE DOOR RAKHEIN")+stack([
    row("Meethe drinks","Cold drink, packet wala meetha sharbat.",CROSS,46,32),
    row("Juice","Kam se kam. Saabut phal behtar hai.",CROSS,46,32),
    row("Chips, namkeen, biscuit, mithai","Zyada cheeni, namak ya trans fat.",CROSS,46,32),
    row("Upar se namak-cheeni","Cheeni nahi, namak bahut kam.",CROSS,46,32)],38,52)
    +f'<div style="margin-top:50px">{chip("prerna")}</div>'+foot("Source: WHO (2023), ICMR-NIN (2024)"))
S[k+"-4"]=ending("10","center 30%","Thaali chhoti si,<br>pyaar bhari.","Us maa ko bhejiye jo roz sochti hai &#8216;aaj kya khilaun?&#8217;")

# ===== WED 9 Dec – Dadi vs Doctor, Pehla Niwala (photos 02, 08, 09)
k="2026-12-09_2030_dadi-doctor-pehla-niwala"
S[k+"-1"]=hook("02","center 25%","DADI vs DOCTOR &#183; PEHLA NIWALA",f"Dadi ki 3 baatein.<br>{G('1 sahi thi, 2 ab badal gayi.')}","Pyaar se, izzat se. Swipe karein.")
def myth(photo,pos,m,f,d,srcl):
    return blur(photo,pos,tagm("AB BADAL GAYA HAI",70)
        +glass(label("DADI KEHTI THI")+t1(f"&#8220;{m}&#8221;",56,PINK),50,"40px 44px")
        +f'<div style="margin-top:28px;background:{PLUM};border:3px solid {GOLD};border-radius:28px;padding:40px 44px">{label("AAJ DOCTOR KEHTE HAIN")}{t1(f,62)}{p(d,36,18)}</div>'
        +foot(srcl))
S[k+"-2"]=myth("08","center 40%","Pehle kai mahine sirf dal ka paani do.","Paani nahi, gaadha khana.","Shuru ke kuch din patla ghol, phir dheere dheere gaadha. Itna gaadha ki thaali mein na behe.","Source: ICMR-NIN Dietary Guidelines (2024)")
S[k+"-3"]=myth("09","center 40%","Daant nahi aaye, to sab pees ke do.","Masoode bhi chabate hain.","Zyaadatar bachche 8 mahine tak haath se pakad ke khaane wali naram cheezein kha lete hain.","Source: WHO (complementary feeding)")
S[k+"-4"]=blur("02","center 30%",tagm("SAHI THI DADI",70)
    +t1("&#8220;Bachche ko pyaar se, saath baith ke khilao.&#8221;",84,"#FFFFFF",50)
    +p(f"WHO bhi yahi kehta hai: bachche ke ishaare samjhiye, pyaar se protsahan dijiye, zabardasti nahi. Ise {G('<b>responsive feeding</b>')} kehte hain.",38,30)
    +f'<div style="margin-top:60px">{chip("nisha")}</div>'+foot("Source: WHO (2023), ICMR-NIN (2024)"))
S[k+"-5"]=ending("08","center 40%","Dadi ka pyaar + aaj ki science.","Yeh post family group mein bhejiye. Dadi bhi samjhengi, maa bhi.")

# ===== THU 10 Dec – Maa ka Plate: iron (photos 03, 06, 07, 01)
k="2026-12-10_2030_maa-ka-plate-iron"
S[k+"-1"]=hook("03","center 35%","MAA KA PLATE",f"Sabki thaali bhari.<br>{G('Aur aapki, Maa?')}","Doodh pilane wali maa ke liye 3 chhoti aadatein.")
def card(n,t,s):
    return f'<div style="display:flex;gap:26px;align-items:flex-start;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.18);border-radius:26px;padding:28px 34px"><div style="flex:none;font-size:62px;font-weight:800;color:{GOLD};line-height:1">{n}</div><div><div style="font-size:40px;line-height:1.2;font-weight:700;color:#FFFFFF">{t}</div><div style="margin-top:8px;font-size:32px;line-height:1.35;color:{PINK}">{s}</div></div></div>'
S[k+"-2"]=blur("06","center 30%",tagm("IRON + VITAMIN C")
    +t1("Iron wali cheezein, saath mein khatta phal.",70,"#FFFFFF",40)
    +stack([card("1","Hari pattedar sabzi, dal, chana, sookhe meve","Inmein iron hota hai. Roz ki thaali mein."),
            card("2","Saath mein amrood ya santra","Vitamin C se iron behtar absorb hota hai."),
            card("3","Roz thoda zyada khaana","Doodh pilane wali maa ko extra khana aur protein chahiye.")],24,44)
    +foot("Source: ICMR-NIN Dietary Guidelines (2024)"))
S[k+"-3"]=blur("07","center 30%",tagm("CHAI AUR PAANI")+stack([
    row("Chai khane ke saath nahi","Chai khane ka iron bandh deti hai. Khane ke saath ya turant baad nahi.",CROSS),
    row("Bharpoor paani","Feeding ke paas hamesha ek glass paani rakhiye.",CHECK),
    row("Baith ke, garam khaana","Bacha-khucha nahi. Aapka khana bhi utna hi zaroori hai.",CHECK)],46,56)
    +f'<div style="margin-top:56px">{chip("priyanka")}</div>'+foot("Source: ICMR-NIN Dietary Guidelines (2024)"))
S[k+"-4"]=ending("01","center 28%","Aaj pehla niwala<br>aap lijiye, Maa.","Us maa ko bhejiye jo sabse aakhir mein khaati hai.")

# ===== FRI 11 Dec – Ek Maa Ki Diary: jab maa ko zukaam hua (photos 05, 04, 02, 10, 08)
k="2026-12-11_2030_diary-maa-ko-zukaam"
S[k+"-1"]=hook("05","center 28%","EK MAA KI DIARY",f"Jab maa ko zukaam hua.<br>{G('Aur god mein bhookha bachcha.')}","Naak band, sar bhaari. Sardi ki ek raat.")
S[k+"-2"]=photo_story("04","center 30%","RAAT 11 BAJE","Chheenk pe chheenk.","Aur pehla khayal: kahin use na lag jaaye.")
S[k+"-3"]=photo_story("02","center 28%","RAAT 1 BAJE","Woh bhookh se roya.","Main door baith ke soch rahi thi: pilaun ya nahi?")
S[k+"-4"]=photo_story("10","center 28%","SUBAH 6 BAJE","Saas ne kaha, &#8220;Doodh mat chhudana.&#8221;","Doctor ne bhi wahi kaha. Main ro padi. Raahat se.")
f,n,pos=EXP["prerna"]
S[k+"-5"]=blur("05","center 30%",tagm("SCIENCE KYA KEHTI HAI",64)
    +t1("Zukaam-flu mein bhi doodh pilana safe hai.",80,"#FFFFFF",40)
    +p(f"Aapke doodh se bachche ko us bimari se {G('<b>bachav</b>')} bhi milta hai.",40,22)
    +glass(f'<div style="display:flex;gap:24px;align-items:flex-start"><img src="{IMG}{f}" style="flex:none;width:96px;height:96px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}"><div><div style="font-size:24px;font-weight:700;color:{GOLD};letter-spacing:1px">DT. PRERNA SHARMA KI TIP &#183; MSc Food &amp; Nutrition</div><div style="margin-top:10px;font-size:33px;line-height:1.4;color:#FFFFFF">Baby ko chhoone se pehle aur baad mein saabun se haath dhoiye. Chheenk aaye to muh dhak lijiye. Aur doodh jaari rakhiye.</div></div></div>',44,"30px 34px")
    +p("Bukhaar tez ho ya tabiyat zyada kharab ho, to apne doctor se salah zaroor lein.",28,28)
    +foot("Source: UNICEF, Breastfeeding when sick"))
S[k+"-6"]=ending("08","center 40%","Woh akeli nahi hai.","Har us maa ko bhejiye jo bimaar hokar bhi raat bhar jaagti hai.")

# ===== SAT 12 Dec – Warning signs: dast (photos 07, 06, 03, 01)
k="2026-12-12_2030_dast-warning-signs"
S[k+"-1"]=hook("07","center 30%","WARNING SIGNS",f"Bachche ko dast?<br>{G('Yeh sign dikhein to turant doctor.')}","Sabse bada khatra: sharir mein paani ki kami.")
signs=["Bahut sust, jagaane pe bhi na jaage","Aankhein andar dhansi hui","Pee nahi pa raha, ya bahut kam","Pet ki chamdi chutki se uthayein, dheere wapas jaaye","Potty mein khoon","Dast kai din se ruk nahi rahe"]
rows="".join(f'<div style="display:flex;gap:24px;align-items:center;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.18);border-radius:22px;padding:18px 28px"><div style="flex:none">{ALERT}</div><div style="font-size:36px;line-height:1.22;font-weight:600;color:#FFFFFF">{a}</div></div>' for a in signs)
S[k+"-2"]=blur("06","center 30%",tagm("TURANT DOCTOR KE PAAS",56)
    +f'<div style="margin-top:40px;display:flex;flex-direction:column;gap:16px">{rows}</div>'
    +p(f"Inmein se {G('<b>ek bhi</b>')} sign dikhe to intezaar na karein.",32,28,"#FFFFFF")
    +foot("Source: WHO fact sheet, Diarrhoeal disease"))
S[k+"-3"]=blur("03","center 35%",tagm("TAB TAK KYA KAREIN")+stack([
    row("Maa ka doodh band nahi","Dast mein bhi doodh pilate rahiye. Bade bachche ko khana bhi jaari.",CHECK,46,32),
    row("ORS ke baare mein poochein","Paani ki kami ka sabse zaroori ilaaj ORS hai. Doctor ya ASHA didi se poochein.",CHECK,46,32),
    row("Saabun se haath dhona","Potty ke baad aur khana banane se pehle.",CHECK,46,32)],40,52)
    +p("Rotavirus ka teeka dast se bachata hai. Teekakaran card check karein.",30,40)
    +f'<div style="margin-top:44px">{chip("nisha")}</div>'+foot("Source: WHO fact sheet, Diarrhoeal disease"))
S[k+"-4"]=ending("01","center 28%","Ek sahi jaankari,<br>sahi waqt pe.","Us maa ko bhejiye jiska bachcha abhi chhota hai.")

# ===== SUN 13 Dec – quote poster (photo 02)
k="2026-12-13_2030_quote-sardi-ki-raat"
h=820
S[k]=doc(photo_top("02","center 28%",h)+f'''<div style="position:absolute;left:0;top:{h}px;width:1080px;height:{1350-h}px;background:{PLUM};padding:30px 80px 60px;display:flex;flex-direction:column">
<div style="font-size:58px;line-height:1.16;font-weight:600;color:{PINK};letter-spacing:-1px">Sardi ki raat. Teen baar uthi, teen baar kambal theek kiya. Kisi ne nahi dekha.</div>
<div style="margin-top:22px;font-size:92px;line-height:1.02;font-weight:700;color:{GOLD};letter-spacing:-3px">Par usne mehsoos kiya.</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div style="font-size:30px;color:{PINK}">Tag karein us maa ko</div><div style="font-size:26px;font-weight:500;color:{GOLD}">@merabachcha_india</div></div></div>''')

async def main(only=None):
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for name,html in S.items():
            if only and not name.startswith(only): continue
            hp=f"/home/claude/mbc/wkp/{name}.html"; open(hp,"w").write(html)
            await pg.goto("file://"+hp); await pg.wait_for_timeout(300)
            ov=await pg.evaluate("""()=>{const c=document.getElementById('c');const r=c.getBoundingClientRect();let bad=[];c.querySelectorAll('h1,h2,p,div').forEach(e=>{if(e.children.length)return;const q=e.getBoundingClientRect();if(q.height&&(q.bottom>r.bottom-30||q.right>r.right-30))bad.push((e.textContent||'').slice(0,30))});return bad.slice(0,4)}""")
            if ov: print("OVERFLOW",name,ov)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else None))
print(len(S),"slides")
