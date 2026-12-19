import os, sys, asyncio
os.chdir('/home/claude/mbc')
# helpers.py = mb-week-2026-12-07/build.py (top, before S={}) + mb-week-2026-12-14/build.py additions (vijaylaxmi, icons, cover_c)
if not os.path.exists('/home/claude/mbc/helpers.py'):
    R='/home/claude/marketingguru-reels/posts/'
    a=open(R+'mb-week-2026-12-07/build.py').read(); a=a[:a.index('S={}')]
    b=open(R+'mb-week-2026-12-14/build.py').read(); b=b[b.index('EXP["vijaylaxmi"]'):b.index('S={}')]
    open('/home/claude/mbc/helpers.py','w').write(a+"\n"+b)
exec(open('/home/claude/mbc/helpers.py').read())
from PIL import Image, ImageFilter
OUT="/home/claude/mbc/wk21/out"; os.makedirs(OUT,exist_ok=True)
BL="#FBF4F1"; PINK="#F3DCE7"

ICONS["tooth"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><path d="M64 62 C64 44 84 40 100 50 C116 40 136 44 136 62 C136 84 128 96 126 120 C124 146 116 156 110 156 C102 156 104 128 100 128 C96 128 98 156 90 156 C84 156 76 146 74 120 C72 96 64 84 64 62 Z" fill="#FFFFFF" stroke="{PLUM}" stroke-width="7" stroke-linejoin="round"></path><path d="M146 46 l5 12 12 5 -12 5 -5 12 -5 -12 -12 -5 12 -5 Z" fill="{GOLD}"></path></svg>'
ICONS["thermo"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><rect x="86" y="36" width="28" height="92" rx="14" fill="#FFFFFF" stroke="{PLUM}" stroke-width="7"></rect><circle cx="100" cy="138" r="24" fill="{PLUM}"></circle><rect x="94" y="84" width="12" height="50" rx="6" fill="{PLUM}"></rect><path d="M134 60 h18 M134 80 h12 M134 100 h18" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"></path></svg>'
ICONS["gift"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><rect x="52" y="86" width="96" height="70" rx="8" fill="{PLUM}"></rect><rect x="46" y="70" width="108" height="24" rx="6" fill="{PLUM}"></rect><rect x="93" y="70" width="14" height="86" fill="{GOLD}"></rect><path d="M100 70 C84 44 62 52 74 68 Z M100 70 C116 44 138 52 126 68 Z" fill="{GOLD}"></path></svg>'

# ---- dietician photo hook (same look as the 10 Dec "Maa Ki Thaali" cover) ----
HI="/home/claude/mbc/img/hi/"; os.makedirs(HI,exist_ok=True)
def hi(f):
    im=Image.open("/home/claude/mbc/img/"+f).convert("RGB"); s=1600/im.size[0]
    if s>1: im=im.resize((1600,int(im.size[1]*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    im.save(HI+f,quality=94); return "file://"+HI+f
def doc(inner):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:Outfit;src:url(file:///home/claude/fonts/Outfit.ttf);font-weight:100 900}}body{{margin:0}}*{{box-sizing:border-box}}</style></head><body>
<div style="width:1080px;height:1350px;font-family:Outfit,sans-serif;position:relative;overflow:hidden;background:{PLUM}">{inner}</div></body></html>'''
def photo_hook(f,pos,name,label,title,subl,h=790,size=78):
    u=hi(f)
    return doc(f'''<img src="{u}" style="position:absolute;left:0;top:0;width:1080px;height:{h}px;object-fit:cover;object-position:{pos}">
<div style="position:absolute;left:0;top:0;width:1080px;height:220px;background:linear-gradient(rgba(60,12,42,.55),rgba(60,12,42,0))"></div>
<div style="position:absolute;left:0;top:{h-220}px;width:1080px;height:220px;background:linear-gradient(rgba(109,27,79,0),{PLUM})"></div>
<div style="position:absolute;left:80px;top:60px;z-index:2;display:flex;align-items:center;gap:14px">{MARK("#FFFFFF")}<div style="font-size:36px;font-weight:500;color:#FFFFFF;letter-spacing:-1px">mera bachcha</div></div>
<div style="position:absolute;left:80px;top:{h-110}px;z-index:3;display:inline-flex;align-items:center;gap:16px;background:{BL};border-radius:999px;padding:12px 30px 12px 14px"><div style="width:22px;height:22px;border-radius:999px;background:{GOLD};border:5px solid {PLUM}"></div><div style="font-size:28px;color:{PLUM}"><b>{name}</b> &#183; {label}</div></div>
<div style="position:absolute;left:0;top:{h}px;width:1080px;height:{1350-h}px;background:{PLUM};padding:28px 80px 58px;display:flex;flex-direction:column">
<h1 style="margin:0;font-size:{size}px;line-height:1.06;font-weight:800;color:{BL};letter-spacing:-2px">{title}</h1>
<p style="margin:18px 0 0;font-size:36px;line-height:1.3;color:{PINK}">{subl}</p>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div style="font-size:26px;font-weight:500;color:{GOLD}">@merabachcha_india</div><div style="font-size:32px;font-weight:600;color:{GOLD}">Swipe karein &#8594;</div></div></div>''')

def agerow(age,title,detail,dark=False):
    bg=PLUM if dark else "#FFFFFF"; tc="#FFFFFF" if dark else PLUM; dc="#F3DCE7" if dark else GREY
    return f'<div style="background:{bg};border-radius:28px;padding:26px 34px;display:flex;gap:30px;align-items:center"><div style="flex:none;width:220px;font-size:38px;font-weight:800;color:{GOLD};line-height:1.1">{age}</div><div><div style="font-size:44px;font-weight:700;color:{tc};line-height:1.15">{title}</div><div style="margin-top:8px;font-size:32px;line-height:1.33;color:{dc}">{detail}</div></div></div>'
def mythslide(cnt,myth,fact,detail,src):
    return wrap(f'''{header(False,counter=cnt)}
<div style="margin-top:70px">{tag("AB BADAL GAYA HAI",False)}</div>
<div style="margin-top:56px;background:#FFFFFF;border-radius:32px;padding:44px 48px"><div style="font-size:30px;font-weight:700;color:{GREY};letter-spacing:3px">DADI KEHTI THI</div><div style="margin-top:18px;font-size:60px;line-height:1.12;font-weight:700;color:{GREY};letter-spacing:-1px">&#8220;{myth}&#8221;</div></div>
<div style="margin-top:32px;background:{PLUM};border-radius:32px;padding:44px 48px"><div style="font-size:30px;font-weight:700;color:{GOLD};letter-spacing:3px">AAJ DOCTOR KEHTE HAIN</div><div style="margin-top:18px;font-size:60px;line-height:1.12;font-weight:700;color:#FFFFFF;letter-spacing:-1px">{fact}</div><div style="margin-top:22px;font-size:37px;line-height:1.4;color:#F3DCE7">{detail}</div></div>
{footer(False,right=src)}''',BLUSH)

S={}
# ================= MON 21 Dec: Parvarish Lab (Priyanka) – gag aana =================
k="2026-12-21_2030_parvarish-gag-aana"
f,n,q,h,pos=EXP["priyanka"]
S[k+"-1"]=wrap(f'''<div style="display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:14px">{MARK(PLUM)}<div style="font-size:36px;font-weight:500;color:{PLUM};letter-spacing:-1px">mera bachcha</div></div><div style="background:{PLUM};color:{GOLD};border-radius:999px;padding:12px 28px;font-size:26px;font-weight:700;letter-spacing:3px">PARVARISH LAB &#183; SAWAAL</div></div>
<div style="margin-top:56px;font-size:30px;font-weight:700;color:{PLUM};letter-spacing:4px">EK MAA NE POOCHA</div>
<h1 style="margin:14px 0 0;font-size:74px;line-height:1.16;font-weight:700;color:{PLUM};letter-spacing:-2px">&#8220;Mera 7 mahine ka baby har niwale pe ubkaai leta hai.<br><span style="background:{PLUM};color:{GOLD};padding:0 14px;border-radius:12px">Kya sirf puree hi doon?&#8221;</span></h1>
<div style="margin-top:auto;position:relative;height:600px;display:flex;justify-content:flex-end;align-items:flex-end">
<div style="width:500px;height:580px;border-radius:250px 250px 40px 40px;background:{CREAM};overflow:hidden;border:8px solid #FFFFFF;box-sizing:border-box"><img src="{IMG}{f}" style="width:100%;height:100%;object-fit:cover;object-position:center top;display:block"></div>
<div style="position:absolute;left:0;bottom:150px;background:#FFFFFF;border-radius:20px;padding:22px 30px;box-shadow:0 8px 30px rgba(109,27,79,0.15)"><div style="font-size:24px;color:{GREY}">Jawab dein</div><div style="font-size:38px;font-weight:700;color:{PLUM}">{n}</div><div style="font-size:24px;color:{GREY}">{q}</div><div style="margin-top:4px;font-size:24px;font-weight:600;color:{PLUM}">{h}</div></div>
<div style="position:absolute;left:0;bottom:30px;font-size:34px;font-weight:600;color:{PLUM}">Swipe karein &#8594;</div>
</div>''',GOLD)
S[k+"-2"]=wrap(f'''{header(False,counter="2/5")}
<div style="margin-top:64px">{tag("JAWAB",False)}</div>
{h1("Ubkaai (gag) aana seekhne ka hissa hai.",PLUM,86,40)}
{sub("Naya texture muh mein jaata hai to gag hona aam hai. Bada tukda ho to bachcha use khud bahar nikaal deta hai. Roz ki practice se gag kam hota jaata hai.",GREY,38)}
<div style="margin-top:44px;background:{PLUM};border-radius:32px;padding:36px 42px"><div style="font-size:28px;font-weight:700;color:{GOLD};letter-spacing:3px">ISLIYE SIRF PUREE NAHI</div><div style="margin-top:12px;font-size:40px;line-height:1.3;color:#FFFFFF">Texture <b style="color:{GOLD}">dheere dheere</b> badhaiye: patla se gaadha, phir masla hua, phir naram chhote tukde.</div></div>
{footer(False,right="Source: AAP (HealthyChildren.org), WHO complementary feeding")}''',BLUSH)
def gc(title,items,dark):
    bg=PLUM if dark else "#FFFFFF"; tc=GOLD if dark else PLUM; ic="#FFFFFF" if dark else INK
    li="".join(f'<div style="font-size:34px;line-height:1.3;color:{ic};margin-top:14px">&#8226; {x}</div>' for x in items)
    return f'<div style="flex:1;background:{bg};border-radius:30px;padding:36px 34px;{"" if dark else "border:4px solid "+GOLD}"><div style="font-size:52px;font-weight:800;color:{tc};letter-spacing:-1px">{title}</div>{li}</div>'
S[k+"-3"]=wrap(f'''{header(False,counter="3/5")}
<div style="margin-top:64px">{tag("GAG YA CHOKING?",False)}</div>
{h1("Dono alag hain. Pehchaan lijiye.",PLUM,80,36)}
<div style="margin-top:44px;display:flex;gap:26px">
{gc("GAG",["Khaansi ya ubkaai ki aawaz aati hai","Chehra laal, aankh mein paani","Bachcha khud sambhal leta hai"],False)}
{gc("CHOKING",["Aawaz nahi aati","Na ro paata, na khaans paata","Saans mein dikkat, hont neele"],True)}
</div>
<div style="margin-top:36px;font-size:36px;line-height:1.35;color:{INK}"><b style="color:{PLUM}">Gag:</b> paas rahiye, shaant rahiye. <b style="color:{PLUM}">Choking:</b> turant emergency madad lijiye.</div>
{footer(False,right="Source: AAP (HealthyChildren.org)")}''',BLUSH)
S[k+"-4"]=wrap(f'''{header(True,counter="4/5")}
<div style="margin-top:64px">{tag("SURAKSHIT NIWALE KE 3 NIYAM",True)}</div>
{stack([checkrow("Seedha bitha ke","Godi mein ya seat mein seedha, letaa ke ya chalte-phirte nahi.",True,CHECK),
        checkrow("Ungli jaise lambe tukde","Naram, masoodon se masle ja sakein. Gol sikke jaise tukde nahi.",True,CHECK),
        checkrow("Ek pal bhi akela nahi","Khaate waqt hamesha saamne baithiye.",True,CHECK)],50,60)}
{footer(True,right="Source: AAP (HealthyChildren.org)")}''',PLUM)
S[k+"-5"]=share_slide("5/5","Us maa ko bhejiye jo har ubkaai pe darr jaati hai.","Thoda sabr, roz thodi practice.","Comment kijiye: aapke baby ka <b style='color:#6D1B4F'>pehla naram tukda</b> kya tha?","priyanka","Source: AAP, WHO",False,"spoon","a5")

# ================= TUE 22 Dec: Kitna aur Kab – paani (Nisha) =================
k="2026-12-22_2030_paani-kitna-kab"
S[k+"-1"]=cover_c("KITNA AUR KAB",ICONS["glass"],"PAANI KA AGE CHART","Sardi mein<br><span style='color:#F2A33A'>paani kitna?</span>","Thand mein pyaas kam lagti hai. Bachche ko paani kab se, aur kitna.","Save karein, kaam aayega")
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:56px">{tag("PAANI KA CHART",False)}</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:22px">
{agerow("0&#8211;6 mahine","Sirf maa ka doodh","Upar se paani nahi. Sardi ho ya garmi.")}
{agerow("6&#8211;12 mahine","Thoda thoda paani","Din bhar mein &#189; se 1 cup (lagbhag 120&#8211;240 ml), khaane ke saath.",True)}
{agerow("1&#8211;2 saal","1 se 4 cup","Din bhar mein lagbhag 240&#8211;950 ml.")}
{agerow("2&#8211;5 saal","1 se 5 cup","Din bhar mein lagbhag 240 ml se 1.2 litre.")}
</div>
<div style="margin-top:30px;font-size:31px;color:{INK};line-height:1.4;background:#FFFFFF;border-radius:24px;padding:22px 30px"><b style="color:{PLUM}">1 cup = lagbhag 240 ml.</b> Maa ka doodh 2 saal ya usse aage tak jaari rakhiye.</div>
{footer(False,right="Source: AAP (HealthyChildren.org), WHO")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("SARDI MEIN PAANI KAISE DEIN",True)}</div>
{stack([checkrow("Cup se, ghoont ghoont","Har khaane ke saath cup paas rakhiye. Thanda na piye to halka gunguna.",True,CHECK),
        checkrow("Juice nahi, saabut phal","1 saal se pehle juice bilkul nahi. Baad mein bhi saabut phal behtar.",True,CHECK),
        checkrow("Sharbat, cold drink nahi","Meetha drink paani ki jagah nahi le sakta.",True,CROSS)],46,56)}
<div style="margin-top:40px;font-size:31px;color:#F3DCE7;line-height:1.4">Susu kam ho, hont sookhe hon, ya bachcha bahut sust lage, to doctor ko dikhayein.</div>
{footer(True,right="Source: AAP (HealthyChildren.org)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jo sardi mein bachche ko paani dena bhool jaati hai.","Thand mein bhi sharir ko paani chahiye.","Comment kijiye: aapka bachcha din mein <b style='color:#6D1B4F'>kitne cup</b> paani peeta hai?","nisha","Source: AAP, WHO",False,"heart","t4")

# ================= WED 23 Dec: Dadi vs Doctor (Prerna) =================
k="2026-12-23_2030_dadi-doctor-shahad"
S[k+"-1"]=wrap(f'''{header(True,pill="DADI vs DOCTOR")}
<div style="margin-top:100px;font-size:30px;font-weight:600;color:{GOLD};letter-spacing:4px">HAR GHAR KI 3 BAATEIN</div>
<h1 style="margin:18px 0 0;font-size:136px;line-height:0.98;font-weight:700;color:#FFFFFF;letter-spacing:-5px">Dadi ka pyaar.<br><span style="color:{GOLD}">Doctor ki science.</span></h1>
<p style="margin:40px 0 0;font-size:48px;line-height:1.3;color:#F3DCE7">Shahad, gol-matol bachcha, aur ghar ka khana. Ek baat mein Dadi bilkul sahi hain.</p>
<div style="margin-top:70px;display:flex;gap:28px">
<div style="flex:1;border:4px solid {GOLD};border-radius:32px;padding:32px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{GOLD};line-height:1">2</div><div style="font-size:36px;font-weight:600;color:#FFFFFF;line-height:1.15">Ab badal<br>gayi hain</div></div>
<div style="flex:1;background:{GOLD};border-radius:32px;padding:36px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{PLUM};line-height:1">1</div><div style="font-size:36px;font-weight:600;color:{PLUM};line-height:1.15">Sahi thi<br>Dadi</div></div></div>
{swipe("Pyaar se, izzat se")}''',PLUM)
S[k+"-2"]=mythslide("2/5","Janam ke baad shahad chatao, meetha bolega.","1 saal se pehle shahad bilkul nahi.","Shahad mein ek bacteria ke spore ho sakte hain jo chhote bachche mein botulism naam ki gambhir bimari kar sakte hain. Ghutti mein bhi nahi.","Source: AAP (HealthyChildren.org, Botulism)")
S[k+"-3"]=mythslide("3/5","Gol-matol bachcha hi swasth bachcha.","Mota nahi, sahi raftaar se badhna.","Doctor har visit pe vazan aur lambai growth chart pe dekhte hain. Chart pe apni line pe badhna hi asli sehat hai.","Source: WHO Child Growth Standards")
S[k+"-4"]=wrap(f'''{header(True,counter="4/5")}
<div style="margin-top:70px">{tag("SAHI THI DADI",True)}</div>
<div style="margin-top:60px">{ICONS["bowl"]}</div>
<h2 style="margin:50px 0 0;font-size:90px;line-height:1.04;font-weight:700;color:#FFFFFF;letter-spacing:-3px">&#8220;Ghar ka taaza khana hi do. Packet wala nahi.&#8221;</h2>
<p style="margin:30px 0 0;font-size:40px;line-height:1.35;color:#F3DCE7">ICMR-NIN ke 2024 guidelines bhi yahi kehte hain: <span style="color:{GOLD};font-weight:600">ghar ka bana, kam namak-cheeni</span> wala khana. Packet wale ultra-processed khane se door.</p>
{footer(True,right="Source: ICMR-NIN Dietary Guidelines (2024)")}''',PLUM)
S[k+"-5"]=share_slide("5/5","Yeh post family group mein bhejiye.","Dadi bhi samjhengi, maa bhi.","Comment kijiye: Dadi ki kaunsi baat aapke ghar mein <b style='color:#6D1B4F'>aaj bhi</b> chalti hai?","prerna","Source: AAP, WHO, ICMR-NIN",False,"heart","w5")

# ================= THU 24 Dec: Maa Ki Thaali Part 3 (Vijaylaxmi) =================
k="2026-12-24_2030_maa-ki-thaali-3"
S[k+"-1"]=photo_hook("vijaylaxmi.jpg","center 18%","Dt. Vijaylaxmi","Maa Ki Thaali &#183; Part 3",f"Sabko garam khilaati hain.<br><span style='color:{GOLD}'>Aur aap, Maa?</span>","Doodh pilane wali maa ke liye sardi ki 3 aadatein.")
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:64px">{tag("MAA KI THAALI &#183; PART 3",False)}</div>
{h1("Aapki thaali bhi utni hi zaroori hai.",PLUM,84,40)}
{sub("Doodh pilane wali maa ko ghar ka bana, protein wala khana aur mausam ki sabzi-phal chahiye.",GREY,40)}
<div style="margin-top:44px;display:flex;flex-direction:column;gap:22px">
<div style="background:#FFFFFF;border-radius:28px;padding:28px 36px"><div style="font-size:28px;font-weight:700;color:{GOLD};letter-spacing:3px">PROTEIN</div><div style="margin-top:8px;font-size:40px;line-height:1.3;color:{INK};font-weight:600">Dal, chana, rajma, paneer, dahi, anda</div></div>
<div style="background:{PLUM};border-radius:28px;padding:28px 36px"><div style="font-size:28px;font-weight:700;color:{GOLD};letter-spacing:3px">SARDI KI SABZI-PHAL</div><div style="margin-top:8px;font-size:40px;line-height:1.3;color:#FFFFFF;font-weight:600">Gajar, palak, methi, matar, amrood, santra</div></div>
<div style="background:#FFFFFF;border-radius:28px;padding:28px 36px"><div style="font-size:28px;font-weight:700;color:{GOLD};letter-spacing:3px">ANAAJ</div><div style="margin-top:8px;font-size:40px;line-height:1.3;color:{INK};font-weight:600">Roti, chawal, bajra, ragi, jowar</div></div></div>
{footer(False,right="Source: UNICEF (breastfeeding diet), ICMR-NIN (2024)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("SARDI KI 3 AADATEIN",True)}</div>
{stack([checkrow("Pyaas na lage, phir bhi paani","Doodh pilane wali maa ko din mein 8&#8211;10 glass paani chahiye. Har feed ke saath ek glass.",True,CHECK),
        checkrow("Raat ki feed ke liye snack paas","Bhuna chana, mungfali, makhana ya ek phal. Bhookhe pet raat na nikle.",True,CHECK),
        checkrow("Madad maangiye","Ghar ke kaam aur baby mein family ka haath. Aapka aaram bhi zaroori hai.",True,CHECK)],46,56)}
{footer(True,right="Source: UNICEF (breastfeeding: things to do)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jo sabko garam khilaati hai, khud thanda khaati hai.","Aaj uski thaali bhi garam ho.","Comment kijiye <b style='color:#6D1B4F'>THAALI</b>, hum aapko Maa ki thaali chart DM karenge.","vijaylaxmi","Source: UNICEF, ICMR-NIN",False,"heart","m4")

# ================= FRI 25 Dec: Ek Maa Ki Diary – pehla daant (Prerna tip) =================
k="2026-12-25_2030_diary-pehla-daant"
S[k+"-1"]=wrap(f'''{header(True,pill="EK MAA KI DIARY")}
<div style="display:flex;justify-content:center;margin-top:70px">{MAA(400,"heart","d1")}</div>
<h1 style="margin:56px 0 0;font-size:118px;line-height:1;font-weight:700;color:#FFFFFF;letter-spacing:-4px;text-align:center">Uska pehla daant.</h1>
<p style="margin:32px auto 0;max-width:860px;font-size:42px;line-height:1.35;color:#F3DCE7;text-align:center">Aur ek baat jo humare ghar mein <span style="color:{GOLD};font-weight:600">sab maante the</span>.</p>
{swipe("Ek chhoti si seekh")}''',PLUM)
dia=[("RAAT 2 BAJE","moon","Woh baar baar uth jaata.","Meri ungli chabata, raal tapakti, aur rota."),
     ("AGLI SUBAH","thermo","Phir bukhar aur dast.","Sab ne kaha: daant nikal raha hai, isi se hai. Main bhi maan gayi."),
     ("CLINIC MEIN","hand","Doctor ne pyaar se samjhaya.","Daant se tez bukhar ya dast nahi hota. Wajah kuch aur thi. Achha hua hum waqt pe aaye.")]
for i,(lab,ic,big,s2) in enumerate(dia,start=2):
    S[f"{k}-{i}"]=wrap(f'''{header(False,counter=f"{i}/6")}
<div style="margin-top:90px">{tag(lab,False)}</div>
<div style="margin-top:50px">{ICONS[ic]}</div>
<h2 style="margin:50px 0 0;font-size:96px;line-height:1.04;font-weight:700;color:{PLUM};letter-spacing:-3px">{big}</h2>
<p style="margin:26px 0 0;font-size:50px;line-height:1.3;color:{GREY}">{s2}</p>
{footer(False,right="Ek Maa Ki Diary")}''',BLUSH)
f,n,q,h,pos=EXP["prerna"]
S[k+"-5"]=wrap(f'''{header(True,counter="5/6")}
<div style="margin-top:64px">{tag("AAJ KI SCIENCE",True)}</div>
{h1("Raal, chidchidapan, chabana: daant mein normal.",'#FFFFFF',80,40)}
{sub(f"Par <span style='color:{GOLD};font-weight:600'>tez bukhar, dast ya bahut zyada rona</span> daant se nahi hota. Aisa ho to doctor ko dikhayein.","#F3DCE7",40,24)}
<div style="margin-top:40px;background:#FFFFFF;border-radius:28px;padding:30px 36px;display:flex;gap:24px;align-items:flex-start"><img src="{IMG}{f}" style="flex:none;width:96px;height:96px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}"><div><div style="font-size:24px;font-weight:700;color:{PLUM};letter-spacing:1px">DT. PRERNA SHARMA KI TIP &#183; MSc Food &amp; Nutrition</div><div style="margin-top:10px;font-size:32px;line-height:1.4;color:{INK}">Saaf haath se masoodon pe halki maalish. Saaf geela kapda thanda karke chabane dein (jama hua nahi). Daant ke liye gale mein mala nahi.</div></div></div>
<div style="margin-top:30px;font-size:30px;color:#F3DCE7;line-height:1.4">{DR}</div>
{footer(True,right="Source: AAP (HealthyChildren.org, Teething Pain)")}''',PLUM)
S[k+"-6"]=share_slide("6/6","Us maa ko bhejiye jiske bachche ke daant aa rahe hain.","Raatein lambi hain, par guzar jaayengi.","Comment mein likhiye: aapke bachche ka pehla daant <b style='color:#6D1B4F'>kitne mahine</b> mein aaya?","prerna","Source: AAP",False,"heart","d6")

# ================= SAT 26 Dec: Warning Signs – newborn in winter (Nisha) =================
k="2026-12-26_2030_newborn-sardi-warning"
S[k+"-1"]=wrap(f'''{header(True,pill="WARNING SIGNS")}
<div style="margin-top:80px">{ICONS["thermo"]}</div>
<h1 style="margin:50px 0 0;font-size:100px;line-height:1.03;font-weight:700;color:#FFFFFF;letter-spacing:-4px">Sardi mein newborn:<br><span style="color:{GOLD}">yeh 6 sign dikhein to turant doctor.</span></h1>
<p style="margin:34px 0 0;font-size:42px;line-height:1.35;color:#F3DCE7">Pehle 2 mahine ka baby jaldi thanda ho jaata hai. Sign pehchaniye, der mat kijiye.</p>
{swipe("Save karein, zaroorat pe kaam aayega")}''',PLUM)
signs=["Doodh theek se nahi pee raha","Bahut sust: sirf chhoone pe hilta hai, ya bilkul nahi","Garam karne ke baad bhi badan thanda (35.5&#176;C se kam)","Bukhar: 37.5&#176;C ya usse zyada","Saans tez (1 minute mein 60 ya zyada) ya pasli andar dhans rahi","Jhatke (daura) aana"]
rows="".join(f'<div style="display:flex;gap:26px;align-items:center;background:#FFFFFF;border-radius:24px;padding:20px 30px"><div style="flex:none">{ALERT}</div><div style="font-size:35px;line-height:1.22;font-weight:600;color:{INK}">{a}</div></div>' for a in signs)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:60px">{tag("TURANT DOCTOR / HOSPITAL",False)}</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:18px">{rows}</div>
{footer(False,right="Source: WHO IMNCI (young infant danger signs)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("BABY THANDA LAGE TO",True)}</div>
{stack([checkrow("Maa ke seene se lagaiye","Skin-to-skin: baby ko maa ki chhaati se lagaake upar se kambal, sir dhakiye.",True,CHECK),
        checkrow("Doodh pilaate rahiye","Maa ka doodh garmi aur taakat dono deta hai.",True,CHECK),
        checkrow("Kamra garam, hawa band","Khidki-darwaze ka draught band. Geele kapde turant badlein.",True,CHECK)],46,56)}
<div style="margin-top:40px;font-size:30px;color:#F3DCE7;line-height:1.4">Pasina aaye to ek layer kam karein. Sudhaar na ho to turant hospital.</div>
{footer(True,right="Source: ICMR newborn thermal care, WHO")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us nayi maa ko bhejiye jiska baby is sardi mein aaya hai.","Pehli sardi, pehli fikr. Aap akeli nahi.","Comment kijiye: aap baby ko <b style='color:#6D1B4F'>garam kaise</b> rakhti hain?","nisha","Source: WHO, ICMR",False,"heart","s4")

# ================= SUN 27 Dec: quote carousel – aapka waqt =================
k="2026-12-27_2030_quote-aapka-waqt"
S[k+"-1"]=wrap(f'''{header(True,counter="1/4")}
<div style="margin-top:120px;font-size:84px;line-height:1.08;font-weight:600;color:#F3DCE7;letter-spacing:-2px">Bachche ko sabse achha gift?</div>
<div style="margin-top:30px;font-size:170px;line-height:1;font-weight:700;color:{GOLD};letter-spacing:-6px">Aapka waqt.</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div style="font-size:34px;font-weight:600;color:{GOLD}">Swipe karein &#8594;</div>{MAA(300,"heart","q1")}</div>''',PLUM)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:90px">{tag("AAJ SIRF 10 MINUTE",False)}</div>
<div style="margin-top:50px">{ICONS["gift"]}</div>
<h2 style="margin:50px 0 0;font-size:104px;line-height:1.02;font-weight:700;color:{PLUM};letter-spacing:-3px">Phone door.<br>Sirf aap aur woh.</h2>
<p style="margin:28px 0 0;font-size:48px;line-height:1.3;color:{GREY}">Na koi kaam, na koi screen. Bas uski aankhon mein dekhiye, aur uski baat suniye.</p>
{footer(False,right="Maa ki god se sapno tak")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("10 MINUTE MEIN KYA KAREIN",True)}</div>
{stack([checkrow("Ek gaana, uske liye","Lori ho ya koi bhi gaana. Aawaz aapki honi chahiye.",True,CHECK),
        checkrow("Saath baith ke khaana","Ek niwala aap, ek woh. Hansi bhi, gandagi bhi.",True,CHECK),
        checkrow("God mein baatein","Woh jawab na de, phir bhi baat kijiye. Woh sab sun raha hai.",True,CHECK)],52,64)}
{footer(True,right="Maa ki god se sapno tak")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa-papa ko bhejiye jo saal bhar daude. Ab ek pal ruk jaayein.","Saal ka aakhri Sunday, sabse keemti gift.","Comment kijiye: is saal aapke bachche ke saath <b style='color:#6D1B4F'>sabse pyaara pal</b> kaunsa tha?",None,"Maa ki god se sapno tak",False,"heart","q4")

async def main(only=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for name,html in S.items():
            if only and not name.startswith(only): continue
            hp=f"/home/claude/mbc/wk21/{name}.html"; open(hp,"w").write(html)
            await pg.goto("file://"+hp); await pg.wait_for_timeout(300)
            ov=await pg.evaluate("""()=>{const c=document.body.firstElementChild;const r=c.getBoundingClientRect();let bad=[];c.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width>0&&(q.bottom>r.bottom-40||q.right>r.right-40))bad.push(e.tagName+':'+(e.textContent||'').slice(0,30))});return bad.slice(0,3)}""")
            if ov: print("OVERFLOW",name,ov)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else None))
print(len(S),"slides")
