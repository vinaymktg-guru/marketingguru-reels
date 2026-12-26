import os, sys, asyncio
os.chdir('/home/claude/mbc')
src=open('gen.py').read(); exec(src[:src.index('files={}')])
from playwright.async_api import async_playwright
IMG="file:///home/claude/mbc/img/"
OUT="/home/claude/mbc/wk/out"; os.makedirs(OUT,exist_ok=True)
EXP={"priyanka":("priyanka-crop.jpg","Dt. Priyanka Sharma","Kids Nutrition &#183; MSc Food &amp; Nutrition","@dt.priyanka_sharma","center 20%"),
     "prerna":("prerna-saree.jpg","Dt. Prerna Sharma","MSc Food &amp; Nutrition","@nutrieezen","center 15%"),
     "nisha":("nisha.jpg","Dt. Nisha Das","MSc Food &amp; Nutrition &#183; BNYS","@nishaa.das2026","center 25%")}
DR="Apne doctor se salah zaroor lein."

def wrap(body,bg):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:Outfit;src:url(file:///home/claude/fonts/Outfit.ttf);font-weight:100 900}}body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:{bg};font-family:Outfit,sans-serif;position:relative;overflow:hidden;display:flex;flex-direction:column;padding:72px 80px 64px">{body}</div></body></html>'''

def chip(k,onplum,label="Reviewed by"):
    f,n,q,h,pos=EXP[k]
    tc="#F3DCE7" if onplum else GREY; nc="#FFFFFF" if onplum else PLUM
    return f'<div style="display:flex;align-items:center;gap:20px"><img src="{IMG}{f}" style="flex:none;width:76px;height:76px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}"><div style="font-size:27px;color:{tc};line-height:1.35">{label} <span style="color:{nc};font-weight:600">{n}</span><br>{DR}</div></div>'

def h1(t,c,size=104,mt=60):
    return f'<h1 style="margin:{mt}px 0 0;font-size:{size}px;line-height:1.03;font-weight:700;color:{c};letter-spacing:-3px">{t}</h1>'
def sub(t,c,size=44,mt=28):
    return f'<p style="margin:{mt}px 0 0;font-size:{size}px;line-height:1.32;color:{c}">{t}</p>'
def swipe(left, onplum=True):
    lc="#F3DCE7" if onplum else GREY
    return f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div style="font-size:30px;color:{lc}">{left}</div><div style="font-size:34px;font-weight:600;color:{GOLD}">Swipe karein &#8594;</div></div>'
def card(num,t,s=None,big=40):
    ss=f'<div style="margin-top:10px;font-size:33px;line-height:1.35;color:{GREY}">{s}</div>' if s else ""
    return f'<div style="background:#FFFFFF;border-radius:28px;padding:28px 36px;display:flex;gap:28px;align-items:flex-start"><div style="flex:none;font-size:60px;font-weight:800;color:{GOLD};line-height:1">{num}</div><div><div style="font-size:{big}px;line-height:1.25;color:{INK};font-weight:600">{t}</div>{ss}</div></div>'
def checkrow(t,s,onplum=False,icon=None):
    tc="#FFFFFF" if onplum else PLUM; sc="#F3DCE7" if onplum else GREY
    ic=icon or (CROSS if onplum else CHECK)
    return f'<div style="display:flex;gap:28px;align-items:flex-start"><div style="flex:none;margin-top:4px">{ic}</div><div><div style="font-size:52px;font-weight:700;color:{tc};line-height:1.12;letter-spacing:-1px">{t}</div><div style="margin-top:12px;font-size:37px;color:{sc};line-height:1.35">{s}</div></div></div>'
def stack(items,gap=48,mt=60):
    return f'<div style="margin-top:{mt}px;display:flex;flex-direction:column;gap:{gap}px">{"".join(items)}</div>'
def share_slide(counter,headline,subl,question,expert,src,onplum=False,maa_badge="heart",uid="z"):
    bg=PLUM if onplum else BLUSH; hc="#FFFFFF" if onplum else PLUM; sc=GOLD if onplum else GREY
    acts=f'<div style="margin-top:44px;display:flex;justify-content:center;gap:70px">{action("Bhejiye",SEND)}{action("Save",SAVE)}{action("Comment",CMT)}</div>'
    if onplum: acts=acts.replace(f'color: {PLUM}">',f'color: #FFFFFF">')
    exp=f'<div style="margin-top:32px;display:flex;justify-content:center">{chip(expert,onplum)}</div>' if expert else ""
    body=f'''{header(onplum,counter=counter)}
<div style="display:flex;justify-content:center;margin-top:36px">{MAA(200,maa_badge,uid)}</div>
<h2 style="margin:30px 0 0;font-size:66px;line-height:1.08;font-weight:700;color:{hc};letter-spacing:-2px;text-align:center">{headline}</h2>
<p style="margin:20px 0 0;font-size:38px;line-height:1.3;color:{sc};text-align:center">{subl}</p>
{acts}
<div style="margin-top:36px;background:{"#FFFFFF" if not onplum else "rgba(255,255,255,0.1)"};border-radius:28px;padding:24px 32px;font-size:33px;line-height:1.35;color:{INK if not onplum else "#FFFFFF"};text-align:center">{question}</div>
{exp}
{footer(onplum,right=src)}'''
    return wrap(body,bg)

# action() / SEND etc. come from gen.py bottom part; redefine
def action(label, svg):
    return f'<div style="display: flex; flex-direction: column; align-items: center; gap: 14px"><div style="width: 110px; height: 110px; border-radius: 999px; background: {PLUM}; display: flex; align-items: center; justify-content: center; border: 3px solid {GOLD}">{svg}</div><div style="font-size: 28px; font-weight: 600; color: {PLUM}">{label}</div></div>'
SEND=f'<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13"></path><path d="M22 2 15 22l-4-9-9-4 20-7z"></path></svg>'
SAVE=f'<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path></svg>'
CMT=f'<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.6 8.6 0 0 1-3.8-.9L3 21l1.9-5.2A8.4 8.4 0 1 1 21 11.5z"></path></svg>'
CHECK=f'<svg width="60" height="60" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="{GOLD}"></circle><path d="M18 33 L28 43 L47 22" fill="none" stroke="{PLUM}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
CROSS=f'<svg width="60" height="60" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="none" stroke="{GOLD}" stroke-width="4"></circle><path d="M22 22 L42 42 M42 22 L22 42" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"></path></svg>'
CROSSP=CROSS.replace(f'stroke="{GOLD}"',f'stroke="{PLUM}"')
ALERT=f'<svg width="60" height="60" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="{GOLD}"></circle><rect x="28" y="14" width="8" height="24" rx="4" fill="{PLUM}"></rect><circle cx="32" cy="48" r="5" fill="{PLUM}"></circle></svg>'
ICONS["drop"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><path d="M100 40 C120 70 140 92 140 118 A40 40 0 0 1 60 118 C60 92 80 70 100 40 Z" fill="{PLUM}"></path><path d="M84 120 A18 18 0 0 0 100 138" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"></path></svg>'
ICONS["plate"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><circle cx="100" cy="104" r="58" fill="#FFFFFF" stroke="{PLUM}" stroke-width="7"></circle><circle cx="82" cy="92" r="16" fill="{GOLD}"></circle><circle cx="118" cy="92" r="14" fill="{PLUM}"></circle><circle cx="100" cy="124" r="16" fill="#8FAE5A"></circle></svg>'
ICONS["tissue"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><rect x="52" y="98" width="96" height="52" rx="10" fill="{PLUM}"></rect><path d="M86 98 C82 76 96 64 100 52 C108 66 120 76 114 98 Z" fill="#FFFFFF" stroke="{PLUM}" stroke-width="5"></path><circle cx="148" cy="60" r="8" fill="{GOLD}"></circle><circle cx="162" cy="80" r="5" fill="{GOLD}"></circle></svg>'
ICONS["kambal"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><path d="M46 92 Q100 64 154 92 L154 150 Q100 170 46 150 Z" fill="{PLUM}"></path><path d="M46 92 Q100 64 154 92" fill="none" stroke="{GOLD}" stroke-width="8"></path><path d="M150 44 l5 12 12 5 -12 5 -5 12 -5 -12 -12 -5 12 -5 Z" fill="{GOLD}"></path></svg>'

S={}
# ================= MON 7 Dec: Parvarish Lab question card (Priyanka) =================
k="2026-12-07_2030_parvarish-muh-banana"
f,n,q,h,pos=EXP["priyanka"]
S[k+"-1"]=wrap(f'''<div style="display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:14px">{MARK(PLUM)}<div style="font-size:36px;font-weight:500;color:{PLUM};letter-spacing:-1px">mera bachcha</div></div><div style="background:{PLUM};color:{GOLD};border-radius:999px;padding:12px 28px;font-size:26px;font-weight:700;letter-spacing:3px">PARVARISH LAB &#183; SAWAAL</div></div>
<div style="margin-top:56px;font-size:30px;font-weight:700;color:{PLUM};letter-spacing:4px">EK MAA NE POOCHA</div>
<h1 style="margin:14px 0 0;font-size:80px;line-height:1.16;font-weight:700;color:{PLUM};letter-spacing:-2px">&#8220;Pehla niwala diya, usne muh bana ke thook diya.<br><span style="background:{PLUM};color:{GOLD};padding:0 14px;border-radius:12px">Kya use pasand nahi?&#8221;</span></h1>
<div style="margin-top:auto;position:relative;height:620px;display:flex;justify-content:flex-end;align-items:flex-end">
<div style="width:520px;height:600px;border-radius:260px 260px 40px 40px;background:{CREAM};overflow:hidden;border:8px solid #FFFFFF;box-sizing:border-box"><img src="{IMG}{f}" style="width:100%;height:100%;object-fit:cover;object-position:center top;display:block"></div>
<div style="position:absolute;left:0;bottom:150px;background:#FFFFFF;border-radius:20px;padding:22px 30px;box-shadow:0 8px 30px rgba(109,27,79,0.15)"><div style="font-size:24px;color:{GREY}">Jawab dein</div><div style="font-size:38px;font-weight:700;color:{PLUM}">{n}</div><div style="font-size:24px;color:{GREY}">{q}</div><div style="margin-top:4px;font-size:24px;font-weight:600;color:{PLUM}">{h}</div></div>
<div style="position:absolute;left:0;bottom:30px;font-size:34px;font-weight:600;color:{PLUM}">Swipe karein &#8594;</div>
</div>''',GOLD)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:70px">{tag("JAWAB",False)}</div>
{h1("Ghabraiye mat. Yeh bilkul normal hai.",PLUM,96,44)}
{sub("Maa ke doodh ke baad yeh ek bilkul naya swaad aur naya ehsaas hai. Naak sikodna, muh banana, khana bahar nikaal dena: bahut bachche shuru mein aisa karte hain.",GREY,40)}
<div style="margin-top:50px;background:{PLUM};border-radius:32px;padding:40px 44px;display:flex;gap:34px;align-items:center"><div style="flex:none;font-size:120px;font-weight:800;color:{GOLD};line-height:1">10+</div><div style="font-size:38px;line-height:1.3;color:#FFFFFF">Naya khana pasand aane mein chhote bachchon ko <b style="color:{GOLD}">10 se zyada baar</b> chakhna pad sakta hai.</div></div>
{footer(False,right="Source: AAP (HealthyChildren.org), UNICEF")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:70px">{tag("TOH KYA KAREIN?",True)}</div>
{stack([checkrow("Zabardasti nahi","Ro raha hai ya muh pher raha hai? Ruk jaiye. Doodh pilaiye, phir kabhi aur try kijiye.",True,CHECK),
        checkrow("Kuch din baad phir se","Wahi cheez, pyaar se, chhoti si matra mein. Har baar thoda aur dosti hogi.",True,CHECK),
        checkrow("Saath baith ke khaaiye","Bachche apno ko dekh ke seekhte hain. Aap khaaiye, woh dekhega, phir chakhega.",True,CHECK)],52,64)}
{footer(True,right="Source: AAP, UNICEF")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jiska bachcha abhi pehla niwala seekh raha hai.","Sabr hi sabse badi recipe hai.","Comment mein likhiye: aapke bachche ka <b style='color:#6D1B4F'>pehla niwala</b> kya tha?","priyanka","Source: AAP, UNICEF",False,"spoon","a4")

# ================= TUE 8 Dec: Kitna aur Kab – roz ki thaali =================
k="2026-12-08_2030_roz-ki-thaali"
S[k+"-1"]=wrap(f'''{header(True,pill="KITNA AUR KAB")}
<div style="display:flex;justify-content:center;margin-top:60px">{MAA(330,"spoon","t1")}</div>
<div style="margin-top:56px;font-size:30px;font-weight:600;color:{GOLD};letter-spacing:4px;text-align:center">6 SE 23 MAHINE</div>
<h1 style="margin:16px 0 0;font-size:118px;line-height:1;font-weight:700;color:#FFFFFF;letter-spacing:-4px;text-align:center">Roz ki thaali<br><span style="color:{GOLD}">checklist.</span></h1>
{sub("Kya roz, kya kabhi kabhi, aur kya bilkul nahi.","#F3DCE7",42,30).replace("<p ","<p align=center ")}
{swipe("Save karein, roz kaam aayega")}''',PLUM)
roz=[("Maa ka doodh","Jaari rakhein, 2 saal ya usse aage tak."),
     ("Sabzi aur phal","Roz thaali mein. Rang jitne zyada, utna achha."),
     ("Anda, machhli ya meat","Agar ghar mein khaate hain, to roz thoda sa."),
     ("Dal, chana, pise hue meve aur beej","Baar baar dein. Shakahari ghar ke liye khaas zaroori.")]
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:64px">{tag("ROZ YA BAAR BAAR",False)}</div>
{stack([checkrow(a,b) for a,b in roz],58,64)}
<div style="margin-top:56px;font-size:34px;color:{INK};line-height:1.4;background:#FFFFFF;border-radius:24px;padding:24px 30px"><b style="color:{PLUM}">Dhyan rahe:</b> meve hamesha pise hue, sabut nahi. Khana naram aur umar ke hisaab se.</div>
{footer(False,right="Source: WHO Complementary Feeding Guideline (2023)")}''',BLUSH)
nahi=[("Meethe drinks","Cold drink, packet wala meetha sharbat."),
      ("Juice","Kam se kam. Saabut phal behtar hai."),
      ("Chips, namkeen, biscuit, mithai","Zyada cheeni, namak ya trans fat wali cheezein."),
      ("Upar se namak-cheeni","Bachche ke khane mein cheeni nahi, namak bahut kam.")]
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("ISSE DOOR RAKHEIN",True)}</div>
{stack([checkrow(a,b,True) for a,b in nahi],62,64)}
{footer(True,right="Source: WHO (2023), ICMR-NIN Dietary Guidelines (2024)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jo roz sochti hai &#8216;aaj kya khilaun?&#8217;","Yeh list fridge pe chipka dijiye.","Comment kijiye: aapke bachche ki <b style='color:#6D1B4F'>favourite sabzi</b> kaunsi hai?","prerna","Source: WHO, ICMR-NIN",False,"spoon","t4")

# ================= WED 9 Dec: Dadi vs Doctor – pehla niwala =================
k="2026-12-09_2030_dadi-doctor-pehla-niwala"
S[k+"-1"]=wrap(f'''{header(True,pill="DADI vs DOCTOR")}
<div style="margin-top:110px;font-size:30px;font-weight:600;color:{GOLD};letter-spacing:4px">PEHLA NIWALA EDITION</div>
<h1 style="margin:18px 0 0;font-size:150px;line-height:0.98;font-weight:700;color:#FFFFFF;letter-spacing:-5px">Dadi ki<br><span style="color:{GOLD}">3 baatein.</span></h1>
<p style="margin:40px 0 0;font-size:50px;line-height:1.3;color:#F3DCE7">1 bilkul sahi thi.<br>2 ab badal gayi hain.</p>
<div style="margin-top:70px;display:flex;gap:28px">
<div style="flex:1;background:{GOLD};border-radius:32px;padding:36px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{PLUM};line-height:1">1</div><div style="font-size:36px;font-weight:600;color:{PLUM};line-height:1.15">Sahi thi<br>Dadi</div></div>
<div style="flex:1;border:4px solid {GOLD};border-radius:32px;padding:32px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{GOLD};line-height:1">2</div><div style="font-size:36px;font-weight:600;color:#FFFFFF;line-height:1.15">Ab badal<br>gayi hain</div></div></div>
{swipe("Pyaar se, izzat se")}''',PLUM)
def mythslide(cnt,myth,fact,detail,src):
    return wrap(f'''{header(False,counter=cnt)}
<div style="margin-top:70px">{tag("AB BADAL GAYA HAI",False)}</div>
<div style="margin-top:70px;background:#FFFFFF;border-radius:32px;padding:48px 48px"><div style="font-size:30px;font-weight:700;color:{GREY};letter-spacing:3px">DADI KEHTI THI</div><div style="margin-top:18px;font-size:66px;line-height:1.12;font-weight:700;color:{GREY};letter-spacing:-1px">&#8220;{myth}&#8221;</div></div>
<div style="margin-top:36px;background:{PLUM};border-radius:32px;padding:48px 48px"><div style="font-size:30px;font-weight:700;color:{GOLD};letter-spacing:3px">AAJ DOCTOR KEHTE HAIN</div><div style="margin-top:18px;font-size:66px;line-height:1.12;font-weight:700;color:#FFFFFF;letter-spacing:-1px">{fact}</div><div style="margin-top:22px;font-size:39px;line-height:1.4;color:#F3DCE7">{detail}</div></div>
{footer(False,right=src)}''',BLUSH)
S[k+"-2"]=mythslide("2/5","Pehle kai mahine sirf dal ka paani do.","Paani nahi, gaadha khana.","Shuru ke kuch din patla (par paani jaisa nahi) dal ka ghol, phir dheere dheere gaadha. Khana itna gaadha ho ki thaali mein na behe.","Source: ICMR-NIN Dietary Guidelines (2024)")
S[k+"-3"]=mythslide("3/5","Daant nahi aaye, to sab pees ke do.","Masoode bhi chabate hain.","Umar ke saath khana dheere dheere gaadha aur dardara karein. Zyaadatar bachche 8 mahine tak haath se pakad ke khaane wali naram cheezein kha lete hain.","Source: WHO (Complementary feeding)")
S[k+"-4"]=wrap(f'''{header(True,counter="4/5")}
<div style="margin-top:70px">{tag("SAHI THI DADI",True)}</div>
<div style="margin-top:60px">{ICONS["bowl"]}</div>
<h2 style="margin:50px 0 0;font-size:92px;line-height:1.04;font-weight:700;color:#FFFFFF;letter-spacing:-3px">&#8220;Bachche ko pyaar se, saath baith ke khilao.&#8221;</h2>
<p style="margin:30px 0 0;font-size:40px;line-height:1.35;color:#F3DCE7">WHO bhi yahi kehta hai: bachche ke ishaare samjhiye, pyaar se protsahan dijiye, zabardasti nahi. Isse <span style="color:{GOLD};font-weight:600">responsive feeding</span> kehte hain.</p>
{footer(True,right="Source: WHO (2023)")}''',PLUM)
S[k+"-5"]=share_slide("5/5","Yeh post family group mein bhejiye.","Dadi bhi samjhengi, maa bhi.","Comment kijiye: Dadi-Nani ki <b style='color:#6D1B4F'>kaunsi baat</b> aaj bhi aapke ghar mein chalti hai?","nisha","Source: ICMR-NIN, WHO",False,"heart","w5")

# ================= THU 10 Dec: Maa ka Plate – iron =================
k="2026-12-10_2030_maa-ka-plate-iron"
S[k+"-1"]=wrap(f'''{header(True,pill="MAA KA PLATE")}
<div style="display:flex;justify-content:center;margin-top:60px">{MAA(330,"heart","m1")}</div>
<h1 style="margin:56px 0 0;font-size:108px;line-height:1.02;font-weight:700;color:#FFFFFF;letter-spacing:-4px;text-align:center">Sabki thaali bhari.<br><span style="color:{GOLD}">Aur aapki, Maa?</span></h1>
<p style="margin:30px auto 0;max-width:860px;font-size:40px;line-height:1.35;color:#F3DCE7;text-align:center">Doodh pilane wali maa ke liye 3 chhoti aadatein.</p>
{swipe("Aapke liye, sirf aapke liye")}''',PLUM)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:64px">{tag("IRON + VITAMIN C",False)}</div>
{h1("Iron wali cheezein, saath mein khatta phal.",PLUM,80,44)}
{stack([card("1","Hari pattedar sabzi, dal, chana, sookhe meve","Inmein iron hota hai. Roz ki thaali mein shamil karein.",38),
        card("2","Saath mein amrood ya santra","Vitamin C se paudhon wale khane ka iron behtar absorb hota hai.",38),
        card("3","Roz thoda zyada khaana","Doodh pilane ke pehle 6 mahine maa ko roz extra khana aur protein chahiye.",38) ],30,50)}
{footer(False,right="Source: ICMR-NIN Dietary Guidelines (2024)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("CHAI AUR PAANI",True)}</div>
{stack([checkrow("Chai khane ke saath nahi","Chai khane ka iron bandh deti hai. Khane se pehle, saath ya turant baad chai na lein.",True,CROSS),
        checkrow("Paani, 2 litre se zyada","Doodh pilane wali maa din bhar mein bharpoor paani aur taral lein. Feeding ke paas ek glass rakhiye.",True,CHECK),
        checkrow("Baith ke, garam khaana","Sabko khila ke bacha-khucha nahi. Aapka khana bhi utna hi zaroori hai.",True,CHECK)],50,60)}
{footer(True,right="Source: ICMR-NIN Dietary Guidelines (2024)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jo sabse aakhir mein khaati hai.","Aaj usse kahiye: pehle aap.","Comment kijiye: aaj aapne <b style='color:#6D1B4F'>apne liye</b> kya khaaya?","priyanka","Source: ICMR-NIN (2024)",False,"heart","m4")

# ================= FRI 11 Dec: Ek Maa Ki Diary – jab maa ko zukaam hua =================
k="2026-12-11_2030_diary-maa-ko-zukaam"
S[k+"-1"]=wrap(f'''{header(True,pill="EK MAA KI DIARY")}
<div style="display:flex;justify-content:center;margin-top:70px">{MAA(400,"heart","d1")}</div>
<h1 style="margin:56px 0 0;font-size:118px;line-height:1;font-weight:700;color:#FFFFFF;letter-spacing:-4px;text-align:center">Jab maa ko<br>zukaam hua.</h1>
<p style="margin:32px auto 0;max-width:840px;font-size:42px;line-height:1.35;color:#F3DCE7;text-align:center">Naak band, sar bhaari... aur god mein <span style="color:{GOLD};font-weight:600">bhookha</span> bachcha.</p>
{swipe("Sardi ki ek raat")}''',PLUM)
dia=[("RAAT 11 BAJE","tissue","Chheenk pe chheenk.","Aur pehla khayal: kahin use na lag jaaye."),
     ("RAAT 1 BAJE","moon","Woh bhookh se roya.","Main door baith ke soch rahi thi, pilaun ya nahi?"),
     ("SUBAH 6 BAJE","hand","Saas ne kaha, &#8220;Doodh mat chhudana.&#8221;","Doctor ne bhi wahi kaha. Main ro padi. Raahat se.")]
for i,(lab,ic,big,s2) in enumerate(dia,start=2):
    S[f"{k}-{i}"]=wrap(f'''{header(False,counter=f"{i}/6")}
<div style="margin-top:90px">{tag(lab,False)}</div>
<div style="margin-top:50px">{ICONS[ic]}</div>
<h2 style="margin:50px 0 0;font-size:96px;line-height:1.04;font-weight:700;color:{PLUM};letter-spacing:-3px">{big}</h2>
<p style="margin:26px 0 0;font-size:50px;line-height:1.3;color:{GREY}">{s2}</p>
{footer(False,right="Ek Maa Ki Diary")}''',BLUSH)
f,n,q,h,pos=EXP["prerna"]
S[k+"-5"]=wrap(f'''{header(True,counter="5/6")}
<div style="margin-top:70px">{tag("SCIENCE KYA KEHTI HAI",True)}</div>
{h1("Zukaam-flu mein bhi doodh pilana safe hai.",'#FFFFFF',84,44)}
{sub(f"Aapke doodh se bachche ko us bimari se <span style='color:{GOLD};font-weight:600'>bachav</span> bhi milta hai.","#F3DCE7",42,26)}
<div style="margin-top:48px;background:#FFFFFF;border-radius:28px;padding:32px 36px;display:flex;gap:24px;align-items:flex-start"><img src="{IMG}{f}" style="flex:none;width:96px;height:96px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}"><div><div style="font-size:24px;font-weight:700;color:{PLUM};letter-spacing:1px">DT. PRERNA SHARMA KI TIP &#183; MSc Food &amp; Nutrition</div><div style="margin-top:10px;font-size:33px;line-height:1.4;color:{INK}">Baby ko chhoone se pehle aur baad mein saabun se haath dhoiye. Chheenk aaye to muh dhak lijiye. Aur doodh jaari rakhiye.</div></div></div>
<div style="margin-top:30px;font-size:28px;color:#F3DCE7;line-height:1.4">Bukhaar tez ho ya tabiyat zyada kharab ho, to {DR}</div>
{footer(True,right="Source: UNICEF, Breastfeeding when sick")}''',PLUM)
S[k+"-6"]=share_slide("6/6","Har us maa ko bhejiye jo bimaar hokar bhi raat bhar jaagti hai.","Use bataiye, woh akeli nahi hai.","Comment mein likhiye: bimari mein <b style='color:#6D1B4F'>kisne aapka saath</b> diya?",None,"Maa ki god se sapno tak",False,"heart","d6")

# ================= SAT 12 Dec: Warning Signs – dast mein paani ki kami =================
k="2026-12-12_2030_dast-warning-signs"
S[k+"-1"]=wrap(f'''{header(True,pill="WARNING SIGNS")}
<div style="margin-top:80px">{ICONS["drop"]}</div>
<h1 style="margin:50px 0 0;font-size:108px;line-height:1.02;font-weight:700;color:#FFFFFF;letter-spacing:-4px">Bachche ko dast?<br><span style="color:{GOLD}">Yeh sign dikhein to turant doctor.</span></h1>
<p style="margin:34px 0 0;font-size:42px;line-height:1.35;color:#F3DCE7">Sabse bada khatra hai sharir mein paani ki kami (dehydration).</p>
{swipe("Save karein, zaroorat pe kaam aayega")}''',PLUM)
signs=[("Bahut sust, jagaane pe bhi na jaage",""),("Aankhein andar dhansi hui",""),("Pee nahi pa raha, ya bahut kam pee raha hai",""),("Pet ki chamdi chutki se uthayein, dheere dheere wapas jaaye",""),("Potty mein khoon",""),("Dast kai din se ruk nahi rahe","")]
rows="".join(f'<div style="display:flex;gap:26px;align-items:center;background:#FFFFFF;border-radius:24px;padding:22px 30px"><div style="flex:none">{ALERT}</div><div style="font-size:38px;line-height:1.22;font-weight:600;color:{INK}">{a}</div></div>' for a,_ in signs)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:60px">{tag("TURANT DOCTOR KE PAAS",False)}</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:18px">{rows}</div>
<div style="margin-top:30px;font-size:30px;color:{INK};line-height:1.4">Inmein se <b style="color:{PLUM}">ek bhi</b> sign dikhe to intezaar na karein.</div>
{footer(False,right="Source: WHO fact sheet, Diarrhoeal disease")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("TAB TAK KYA KAREIN",True)}</div>
{stack([checkrow("Maa ka doodh band nahi","Dast mein bhi doodh pilate rahiye. Bade bachche ko khana bhi jaari.",True,CHECK),
        checkrow("ORS ke baare mein poochein","Dast mein paani ki kami ka sabse zaroori ilaaj ORS hai. Doctor ya ASHA didi se poochein.",True,CHECK),
        checkrow("Saabun se haath dhona","Potty ke baad aur khana banane se pehle.",True,CHECK)],50,60)}
<div style="margin-top:44px;font-size:30px;color:#F3DCE7;line-height:1.4">Rotavirus ka teeka dast se bachata hai. Teekakaran card check karein.</div>
{footer(True,right="Source: WHO fact sheet, Diarrhoeal disease")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jiska bachcha abhi chhota hai.","Ek sahi jaankari, sahi waqt pe.","Comment kijiye: aap emergency ke liye <b style='color:#6D1B4F'>kya taiyaar</b> rakhti hain?","nisha","Source: WHO",False,"heart","s4")

# ================= SUN 13 Dec: quote poster =================
k="2026-12-13_2030_quote-sardi-ki-raat"
S[k]=wrap(f'''{header(True)}
<div style="margin-top:120px;display:flex;flex-direction:column;gap:24px">
<div style="font-size:84px;line-height:1.08;font-weight:600;color:#F3DCE7;letter-spacing:-2px">Sardi ki raat.</div>
<div style="font-size:84px;line-height:1.08;font-weight:600;color:#F3DCE7;letter-spacing:-2px">Teen baar uthi, teen baar kambal theek kiya.</div>
<div style="font-size:84px;line-height:1.08;font-weight:600;color:#F3DCE7;letter-spacing:-2px">Kisi ne nahi dekha.</div>
<div style="margin-top:26px;font-size:112px;line-height:1.02;font-weight:700;color:{GOLD};letter-spacing:-4px">Par usne mehsoos kiya.</div>
</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div style="display:flex;flex-direction:column;gap:10px"><div style="font-size:30px;color:#F3DCE7">Tag karein us maa ko</div><div style="font-size:30px;font-weight:500;color:{GOLD}">@merabachcha_india</div></div>{MAA(260,"heart","q1")}</div>''',PLUM)

async def main(only=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for name,html in S.items():
            if only and not name.startswith(only): continue
            hp=f"/home/claude/mbc/wk/{name}.html"; open(hp,"w").write(html)
            await pg.goto("file://"+hp); await pg.wait_for_timeout(250)
            # overflow check: content bottom vs container
            ov=await pg.evaluate("""()=>{const c=document.body.firstElementChild;const r=c.getBoundingClientRect();let bad=[];c.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>r.bottom-40||q.right>r.right-40)bad.push(e.tagName+':'+(e.textContent||'').slice(0,30))});return bad.slice(0,3)}""")
            if ov: print("OVERFLOW",name,ov)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else None))
print(len(S),"slides")
