import os, sys, asyncio
os.chdir('/home/claude/mbc')
exec(open('/home/claude/mbc/helpers.py').read())
OUT="/home/claude/mbc/wk14/out"; os.makedirs(OUT,exist_ok=True)
EXP["vijaylaxmi"]=("vijaylaxmi.jpg","Dt. Vijaylaxmi","MSc Food &amp; Nutrition","@dt.vijaylaxmi","center 20%")

ICONS["glass"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><path d="M66 50 H134 L124 156 H76 Z" fill="#FFFFFF" stroke="{PLUM}" stroke-width="7" stroke-linejoin="round"></path><path d="M70 84 H130 L123 152 H77 Z" fill="{PLUM}"></path><circle cx="150" cy="60" r="8" fill="{GOLD}"></circle></svg>'
ICONS["flame"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><path d="M100 40 C128 74 142 96 136 124 A36 36 0 0 1 64 124 C60 104 72 92 82 80 C84 96 92 102 98 104 C94 82 96 62 100 40 Z" fill="{PLUM}"></path><path d="M100 98 C112 112 116 124 110 136 A12 12 0 0 1 90 136 C86 124 92 112 100 98 Z" fill="{GOLD}"></path></svg>'
ICONS["sugar"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><rect x="58" y="70" width="40" height="40" rx="6" fill="{PLUM}"></rect><rect x="104" y="70" width="40" height="40" rx="6" fill="{PLUM}"></rect><rect x="81" y="116" width="40" height="40" rx="6" fill="{GOLD}"></rect><path d="M150 40 l5 12 12 5 -12 5 -5 12 -5 -12 -12 -5 12 -5 Z" fill="{GOLD}"></path></svg>'
ICONS["eyes"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><circle cx="76" cy="96" r="24" fill="#FFFFFF" stroke="{PLUM}" stroke-width="7"></circle><circle cx="124" cy="96" r="24" fill="#FFFFFF" stroke="{PLUM}" stroke-width="7"></circle><circle cx="82" cy="100" r="10" fill="{PLUM}"></circle><circle cx="130" cy="100" r="10" fill="{PLUM}"></circle><path d="M74 140 Q100 156 126 140" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"></path></svg>'
ICONS["sun"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><circle cx="100" cy="100" r="30" fill="{GOLD}"></circle>'+"".join(f'<rect x="96" y="40" width="8" height="20" rx="4" fill="{PLUM}" transform="rotate({a} 100 100)"></rect>' for a in range(0,360,45))+'</svg>'

def cover_c(pill,icon_html,over,title,subl,swl,uid="c"):
    return wrap(f'''{header(True,pill=pill)}
<div style="display:flex;justify-content:center;margin-top:70px;transform:scale(1.35);transform-origin:top center;margin-bottom:84px">{icon_html}</div>
<div style="margin-top:50px;font-size:30px;font-weight:600;color:{GOLD};letter-spacing:4px;text-align:center">{over}</div>
<h1 style="margin:16px 0 0;font-size:140px;line-height:1;font-weight:700;color:#FFFFFF;letter-spacing:-5px;text-align:center">{title}</h1>
<p style="margin:30px auto 0;max-width:880px;font-size:42px;line-height:1.35;color:#F3DCE7;text-align:center">{subl}</p>
{swipe(swl)}''',PLUM)

S={}
# ================= MON 14 Dec: Parvarish Lab (Prerna) – sirf doodh, khana nahi =================
k="2026-12-14_2030_parvarish-sirf-doodh"
f,n,q,h,pos=EXP["prerna"]
S[k+"-1"]=wrap(f'''<div style="display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:14px">{MARK(PLUM)}<div style="font-size:36px;font-weight:500;color:{PLUM};letter-spacing:-1px">mera bachcha</div></div><div style="background:{PLUM};color:{GOLD};border-radius:999px;padding:12px 28px;font-size:26px;font-weight:700;letter-spacing:3px">PARVARISH LAB &#183; SAWAAL</div></div>
<div style="margin-top:56px;font-size:30px;font-weight:700;color:{PLUM};letter-spacing:4px">EK MAA NE POOCHA</div>
<h1 style="margin:14px 0 0;font-size:76px;line-height:1.16;font-weight:700;color:{PLUM};letter-spacing:-2px">&#8220;Mera 1.5 saal ka beta din bhar doodh hi maangta hai.<br><span style="background:{PLUM};color:{GOLD};padding:0 14px;border-radius:12px">Khana nahi khaata.&#8221;</span></h1>
<div style="margin-top:auto;position:relative;height:620px;display:flex;justify-content:flex-end;align-items:flex-end">
<div style="width:520px;height:600px;border-radius:260px 260px 40px 40px;background:{CREAM};overflow:hidden;border:8px solid #FFFFFF;box-sizing:border-box"><img src="{IMG}{f}" style="width:100%;height:100%;object-fit:cover;object-position:center top;display:block"></div>
<div style="position:absolute;left:0;bottom:150px;background:#FFFFFF;border-radius:20px;padding:22px 30px;box-shadow:0 8px 30px rgba(109,27,79,0.15)"><div style="font-size:24px;color:{GREY}">Jawab dein</div><div style="font-size:38px;font-weight:700;color:{PLUM}">{n}</div><div style="font-size:24px;color:{GREY}">{q}</div><div style="margin-top:4px;font-size:24px;font-weight:600;color:{PLUM}">{h}</div></div>
<div style="position:absolute;left:0;bottom:30px;font-size:34px;font-weight:600;color:{PLUM}">Swipe karein &#8594;</div>
</div>''',GOLD)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:64px">{tag("JAWAB",False)}</div>
{h1("Doodh achha hai. Par zyada doodh pet bhar deta hai.",PLUM,84,40)}
{sub("Khane ke waqt bhookh hi nahi bachti. Aur doodh mein iron kam hota hai, isliye sirf doodh pe rehne se khoon ki kami (iron deficiency anaemia) ho sakti hai.",GREY,38)}
<div style="margin-top:44px;background:{PLUM};border-radius:32px;padding:36px 42px"><div style="font-size:28px;font-weight:700;color:{GOLD};letter-spacing:3px">1 SAAL KE BAAD, GAAY/BHAINS KA DOODH</div><div style="margin-top:12px;font-size:40px;line-height:1.3;color:#FFFFFF">Din bhar mein <b style="color:{GOLD}">lagbhag 500&#8211;750 ml se zyada nahi</b>.</div><div style="margin-top:14px;font-size:30px;line-height:1.35;color:#F3DCE7">Maa ka doodh 2 saal ya usse aage tak jaari rakhiye. Bas khana pehle.</div></div>
{footer(False,right="Source: AAP (HealthyChildren.org), WHO (2023)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("TOH KYA KAREIN?",True)}</div>
{stack([checkrow("Pehle khana, phir doodh","Doodh sirf khane ke saath dijiye, jab bachcha thoda khana kha le.",True,CHECK),
        checkrow("Beech mein paani","Do khano ke beech pyaas lage to paani dijiye, doodh nahi.",True,CHECK),
        checkrow("Thaali mein iron","Dal, hari sabzi, chana, aur agar ghar mein khaate hain to anda. Glass ya cup se doodh.",True,CHECK)],50,60)}
{footer(True,right="Source: AAP, ICMR-NIN (2024)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jiska bachcha sirf doodh pe chal raha hai.","Ek chhota badlaav, badi bhookh.","Comment mein likhiye: aapka bachcha <b style='color:#6D1B4F'>din mein kitni baar</b> doodh maangta hai?","prerna","Source: AAP, WHO, ICMR-NIN",False,"spoon","a4")

# ================= TUE 15 Dec: Kitna aur Kab – cheeni (Priyanka) =================
k="2026-12-15_2030_cheeni-kab-kitni"
S[k+"-1"]=cover_c("KITNA AUR KAB",ICONS["sugar"],"CHEENI KA AGE CHART","Pehli mithai<br><span style='color:#F2A33A'>kab?</span>","Bachche ko cheeni kab se, aur kitni. Ek chart mein.","Save karein, kaam aayega")
def agerow(age,title,detail,dark=False):
    bg=PLUM if dark else "#FFFFFF"; ac=GOLD; tc="#FFFFFF" if dark else PLUM; dc="#F3DCE7" if dark else GREY
    return f'<div style="background:{bg};border-radius:28px;padding:30px 36px;display:flex;gap:30px;align-items:center"><div style="flex:none;width:230px;font-size:40px;font-weight:800;color:{ac};line-height:1.1">{age}</div><div><div style="font-size:48px;font-weight:700;color:{tc};line-height:1.15">{title}</div><div style="margin-top:10px;font-size:34px;line-height:1.35;color:{dc}">{detail}</div></div></div>'
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:60px">{tag("CHEENI KA CHART",False)}</div>
<div style="margin-top:56px;display:flex;flex-direction:column;gap:30px">
{agerow("0&#8211;6 mahine","Sirf maa ka doodh","Paani, ghutti, shahad, cheeni: kuch nahi.")}
{agerow("6 mahine&#8211;2 saal","Upar se cheeni bilkul nahi","Khaane mein cheeni, gud ya meetha drink na milayein. Phal ka apna meetha kaafi hai.",True)}
{agerow("2 saal ke baad","Kam se kam","Upar se cheeni din bhar mein 25 g (lagbhag 6 chhoti chammach) se kam.")}
</div>
<div style="margin-top:40px;font-size:34px;color:{INK};line-height:1.4;background:#FFFFFF;border-radius:24px;padding:24px 30px"><b style="color:{PLUM}">Dhyan rahe:</b> 1 saal se pehle phal ka juice bhi nahi. Saabut phal behtar.</div>
{footer(False,right="Source: ICMR-NIN (2024), WHO (2023), AAP")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("CHHUPI HUI CHEENI",True)}</div>
{sub("Inmein cheeni dikhti nahi, par hoti hai:","#F3DCE7",42,40)}
{stack([checkrow("Meethe biscuit aur cake","Chai ke saath roz ka biscuit bhi ginti mein aata hai.",True,CROSS),
        checkrow("Packet wala juice, cold drink","Fruit drink aur sharbat mein bhi cheeni hai.",True,CROSS),
        checkrow("Ketchup aur meetha sauce","Thoda sa bhi, roz roz.",True,CROSS),
        checkrow("Badle mein: saabut phal","Kela, chikoo, amrood, papita. Meetha bhi, fibre bhi.",True,CHECK)],40,44)}
{footer(True,right="Source: AAP, WHO (2023)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jiske ghar mein sab bachche ko &#8216;thoda sa meetha&#8217; chakhaate hain.","Pyaar mithai se nahi, god se hota hai.","Comment kijiye: aapke bachche ka <b style='color:#6D1B4F'>favourite phal</b> kaunsa hai?","priyanka","Source: ICMR-NIN, WHO, AAP",False,"spoon","t4")

# ================= WED 16 Dec: Dadi vs Doctor – Sardi edition (Nisha) =================
k="2026-12-16_2030_dadi-doctor-sardi"
S[k+"-1"]=wrap(f'''{header(True,pill="DADI vs DOCTOR")}
<div style="margin-top:110px;font-size:30px;font-weight:600;color:{GOLD};letter-spacing:4px">SARDI EDITION</div>
<h1 style="margin:18px 0 0;font-size:150px;line-height:0.98;font-weight:700;color:#FFFFFF;letter-spacing:-5px">Dadi ki<br><span style="color:{GOLD}">3 baatein.</span></h1>
<p style="margin:40px 0 0;font-size:50px;line-height:1.3;color:#F3DCE7">1 bilkul sahi thi.<br>2 ab badal gayi hain.</p>
<div style="margin-top:70px;display:flex;gap:28px">
<div style="flex:1;background:{GOLD};border-radius:32px;padding:36px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{PLUM};line-height:1">1</div><div style="font-size:36px;font-weight:600;color:{PLUM};line-height:1.15">Sahi thi<br>Dadi</div></div>
<div style="flex:1;border:4px solid {GOLD};border-radius:32px;padding:32px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{GOLD};line-height:1">2</div><div style="font-size:36px;font-weight:600;color:#FFFFFF;line-height:1.15">Ab badal<br>gayi hain</div></div></div>
{swipe("Pyaar se, izzat se")}''',PLUM)
def mythslide(cnt,myth,fact,detail,src):
    return wrap(f'''{header(False,counter=cnt)}
<div style="margin-top:70px">{tag("AB BADAL GAYA HAI",False)}</div>
<div style="margin-top:60px;background:#FFFFFF;border-radius:32px;padding:44px 48px"><div style="font-size:30px;font-weight:700;color:{GREY};letter-spacing:3px">DADI KEHTI THI</div><div style="margin-top:18px;font-size:60px;line-height:1.12;font-weight:700;color:{GREY};letter-spacing:-1px">&#8220;{myth}&#8221;</div></div>
<div style="margin-top:32px;background:{PLUM};border-radius:32px;padding:44px 48px"><div style="font-size:30px;font-weight:700;color:{GOLD};letter-spacing:3px">AAJ DOCTOR KEHTE HAIN</div><div style="margin-top:18px;font-size:60px;line-height:1.12;font-weight:700;color:#FFFFFF;letter-spacing:-1px">{fact}</div><div style="margin-top:22px;font-size:37px;line-height:1.4;color:#F3DCE7">{detail}</div></div>
{footer(False,right=src)}''',BLUSH)
S[k+"-2"]=mythslide("2/5","Sar dhak ke, mote kambal mein lapet ke sulao.","Zyada garmi bhi khatra hai.","Sote waqt ghar ke andar topi nahi, dheela kambal ya razai nahi. Baby ko aapse bas ek layer zyada pehnaiye. Pasina ya garam seena ho to layer kam karein.","Source: AAP (HealthyChildren.org), Safe Sleep")
S[k+"-3"]=mythslide("3/5","Sardi hai, bachche ko garam meethi chai pila do.","Chai nahi. Cheeni bhi nahi.","2 saal se chhote bachche ko upar se cheeni bilkul nahi. Aur chai ki caffeine ki bachche ke sharir ko zaroorat nahi. Garmi ke liye: maa ka doodh, garam khana, sahi kapde.","Source: AAP, ICMR-NIN (2024)")
S[k+"-4"]=wrap(f'''{header(True,counter="4/5")}
<div style="margin-top:70px">{tag("SAHI THI DADI",True)}</div>
<div style="margin-top:60px">{ICONS["drop"]}</div>
<h2 style="margin:50px 0 0;font-size:92px;line-height:1.04;font-weight:700;color:#FFFFFF;letter-spacing:-3px">&#8220;Itni sardi mein roz nahlana zaroori nahi.&#8221;</h2>
<p style="margin:30px 0 0;font-size:40px;line-height:1.35;color:#F3DCE7">Pehle saal mein <span style="color:{GOLD};font-weight:600">hafte mein 3 baar</span> nahlana kaafi ho sakta hai. Roz nahlane se naazuk chamdi sookh sakti hai. Paani gunguna, aur baby ko ek pal bhi akela nahi.</p>
{footer(True,right="Source: AAP (HealthyChildren.org)")}''',PLUM)
S[k+"-5"]=share_slide("5/5","Yeh post family group mein bhejiye.","Dadi bhi samjhengi, maa bhi.","Comment kijiye: sardi mein Dadi-Nani ka <b style='color:#6D1B4F'>kaunsa nuskha</b> aapke ghar chalta hai?","nisha","Source: AAP, ICMR-NIN",False,"heart","w5")

# ================= THU 17 Dec: Maa ka Plate – Smart Plate (Priyanka) =================
k="2026-12-17_2030_maa-ka-smart-plate"
S[k+"-1"]=wrap(f'''{header(True,pill="MAA KA PLATE")}
<div style="display:flex;justify-content:center;margin-top:60px">{MAA(330,"heart","m1")}</div>
<h1 style="margin:56px 0 0;font-size:104px;line-height:1.02;font-weight:700;color:#FFFFFF;letter-spacing:-4px;text-align:center">Maa, aapki thaali ka<br><span style="color:{GOLD}">aadha hissa kiska?</span></h1>
<p style="margin:30px auto 0;max-width:860px;font-size:40px;line-height:1.35;color:#F3DCE7;text-align:center">ICMR-NIN ki &#8220;My Plate&#8221;, ek maa ke liye.</p>
{swipe("Aapke liye, sirf aapke liye")}''',PLUM)
plate=f'''<svg width="500" height="500" viewBox="0 0 500 500"><circle cx="250" cy="250" r="240" fill="#FFFFFF" stroke="{PLUM}" stroke-width="10"></circle>
<path d="M250 250 L250 14 A236 236 0 0 0 250 486 Z" fill="#8FAE5A"></path>
<path d="M250 250 L250 14 A236 236 0 0 1 454 368 Z" fill="{GOLD}"></path>
<path d="M250 250 L454 368 A236 236 0 0 1 340 468 Z" fill="{PLUM}"></path>
<path d="M250 250 L340 468 A236 236 0 0 1 250 486 Z" fill="{CREAM}"></path>
<text x="140" y="250" text-anchor="middle" font-family="Outfit" font-size="34" font-weight="700" fill="#FFFFFF">Sabzi</text><text x="140" y="290" text-anchor="middle" font-family="Outfit" font-size="34" font-weight="700" fill="#FFFFFF">+ phal</text>
<text x="340" y="200" text-anchor="middle" font-family="Outfit" font-size="32" font-weight="700" fill="{PLUM}">Anaaj,</text><text x="340" y="236" text-anchor="middle" font-family="Outfit" font-size="32" font-weight="700" fill="{PLUM}">mota anaaj</text>
</svg>'''
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:56px">{tag("SMART PLATE",False)}</div>
<div style="margin-top:40px;display:flex;gap:40px;align-items:center"><div style="flex:none">{plate}</div>
<div style="display:flex;flex-direction:column;gap:22px">
<div style="font-size:34px;line-height:1.3;color:{INK}"><span style="display:inline-block;width:26px;height:26px;border-radius:999px;background:#8FAE5A;margin-right:10px;vertical-align:-3px"></span><b style="color:{PLUM}">Lagbhag aadhi thaali:</b> sabzi, hari pattedar sabzi aur phal</div>
<div style="font-size:34px;line-height:1.3;color:{INK}"><span style="display:inline-block;width:26px;height:26px;border-radius:999px;background:{GOLD};margin-right:10px;vertical-align:-3px"></span><b style="color:{PLUM}">Phir:</b> roti, chawal, bajra, ragi</div>
<div style="font-size:34px;line-height:1.3;color:{INK}"><span style="display:inline-block;width:26px;height:26px;border-radius:999px;background:{PLUM};margin-right:10px;vertical-align:-3px"></span><b style="color:{PLUM}">Saath mein:</b> dal, chana, ya anda-machhli</div>
<div style="font-size:34px;line-height:1.3;color:{INK}"><span style="display:inline-block;width:26px;height:26px;border-radius:999px;background:{CREAM};margin-right:10px;vertical-align:-3px;border:2px solid {PLUM};box-sizing:border-box"></span><b style="color:{PLUM}">Thoda sa:</b> meve-beej, aur doodh ya dahi</div></div></div>
<div style="margin-top:60px;background:{PLUM};border-radius:28px;padding:34px 40px;font-size:40px;line-height:1.35;color:#FFFFFF">Din bhar mein <b style="color:{GOLD}">kam se kam 500 g sabzi aur phal</b>. Aaloo isme nahi ginte.</div>
{footer(False,right="Source: ICMR-NIN (2024), My Plate for the Day")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("3 AASAAN BADLAAV",True)}</div>
{stack([checkrow("Ek katori sabzi aur","Roti wahi, bas sabzi ki katori do. Ek hari pattedar ho.",True,CHECK),
        checkrow("Snack mein phal ya bhuna chana","Biscuit ki jagah amrood, santra ya ek muthhi chana.",True,CHECK),
        checkrow("Baith ke khaaiye","Baby ko sula ke, khade khade nahi. 10 minute sirf aapke.",True,CHECK)],52,60)}
<div style="margin-top:40px;font-size:30px;color:#F3DCE7;line-height:1.4">Doodh pilane wali maa ko roz thoda extra khana aur bharpoor paani chahiye.</div>
{footer(True,right="Source: ICMR-NIN (2024)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jo sabki thaali sajati hai, apni nahi.","Aaj uski thaali bhi bhari ho.","Comment kijiye: aaj aapki thaali mein <b style='color:#6D1B4F'>kitne rang</b> the?","vijaylaxmi","Source: ICMR-NIN (2024)",False,"heart","m4")

# ================= FRI 18 Dec: Ek Maa Ki Diary – woh meri nakal karta hai (Prerna tip) =================
k="2026-12-18_2030_diary-meri-nakal"
S[k+"-1"]=wrap(f'''{header(True,pill="EK MAA KI DIARY")}
<div style="display:flex;justify-content:center;margin-top:70px">{MAA(400,"heart","d1")}</div>
<h1 style="margin:56px 0 0;font-size:112px;line-height:1;font-weight:700;color:#FFFFFF;letter-spacing:-4px;text-align:center">Woh meri nakal<br>karta hai.</h1>
<p style="margin:32px auto 0;max-width:840px;font-size:42px;line-height:1.35;color:#F3DCE7;text-align:center">Phir ek din usne <span style="color:{GOLD};font-weight:600">meri thaali</span> dekhi.</p>
{swipe("Ek chhoti si seekh")}''',PLUM)
dia=[("SUBAH","glass","Meri chai, mera biscuit.","Ab woh bhi har subah biscuit maangta hai."),
     ("DOPAHAR","bowl","Uski katori mein sabzi.","Meri thaali mein? Kuch nahi. Usne sabzi door kar di."),
     ("RAAT","eyes","Maine wahi lauki khaayi.","Uske saamne, swaad le le ke. Woh chupchaap dekhta raha.")]
for i,(lab,ic,big,s2) in enumerate(dia,start=2):
    S[f"{k}-{i}"]=wrap(f'''{header(False,counter=f"{i}/6")}
<div style="margin-top:90px">{tag(lab,False)}</div>
<div style="margin-top:50px">{ICONS[ic]}</div>
<h2 style="margin:50px 0 0;font-size:96px;line-height:1.04;font-weight:700;color:{PLUM};letter-spacing:-3px">{big}</h2>
<p style="margin:26px 0 0;font-size:50px;line-height:1.3;color:{GREY}">{s2}</p>
{footer(False,right="Ek Maa Ki Diary")}''',BLUSH)
f,n,q,h,pos=EXP["prerna"]
S[k+"-5"]=wrap(f'''{header(True,counter="5/6")}
<div style="margin-top:70px">{tag("AGLE DIN",True)}</div>
{h1("Usne khud lauki ka tukda uthaya.",'#FFFFFF',90,44)}
{sub(f"Science bhi yahi kehti hai: chhote bachche un badon ki <span style='color:{GOLD};font-weight:600'>nakal</span> karte hain jinse woh pyaar karte hain.","#F3DCE7",40,26)}
<div style="margin-top:44px;background:#FFFFFF;border-radius:28px;padding:32px 36px;display:flex;gap:24px;align-items:flex-start"><img src="{IMG}{f}" style="flex:none;width:96px;height:96px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}"><div><div style="font-size:24px;font-weight:700;color:{PLUM};letter-spacing:1px">DT. PRERNA SHARMA KI TIP &#183; MSc Food &amp; Nutrition</div><div style="margin-top:10px;font-size:33px;line-height:1.4;color:{INK}">Din mein ek baar saath baith ke khaaiye. Wahi sabzi apni thaali mein bhi rakhiye, aur uske swaad ki baat kijiye.</div></div></div>
<div style="margin-top:34px;font-size:30px;color:#F3DCE7;line-height:1.4">Bachcha khana bilkul na khaye ya vazan na badhe, to apne doctor se salah zaroor lein.</div>
{footer(True,right="Source: UNICEF, 7 tips for winning over a picky eater")}''',PLUM)
S[k+"-6"]=share_slide("6/6","Us maa ko bhejiye jo bachche ke liye sab karti hai, apne liye kuch nahi.","Uski thaali hi bachche ki pehli class hai.","Comment mein likhiye: aapka bachcha aapki <b style='color:#6D1B4F'>kaunsi aadat</b> copy karta hai?",None,"Maa ki god se sapno tak",False,"heart","d6")

# ================= SAT 19 Dec: Warning Signs – jalna (Nisha) =================
k="2026-12-19_2030_jalne-warning-signs"
S[k+"-1"]=wrap(f'''{header(True,pill="WARNING SIGNS")}
<div style="margin-top:80px">{ICONS["flame"]}</div>
<h1 style="margin:50px 0 0;font-size:100px;line-height:1.03;font-weight:700;color:#FFFFFF;letter-spacing:-4px">Garam paani ya chai se jal gaya?<br><span style="color:{GOLD}">Toothpaste ya haldi nahi.</span></h1>
<p style="margin:34px 0 0;font-size:42px;line-height:1.35;color:#F3DCE7">Sardi mein heater, angeethi aur garam paani. Pehle kya karein, aur kab turant hospital.</p>
{swipe("Save karein, zaroorat pe kaam aayega")}''',PLUM)
signs=["Chehra, haath, pair, jod (joint) ya private part jala ho","Chhale wala hissa bachche ki hatheli se bada ho","Bijli (current) ya chemical se jala ho","Chamdi safed, kaali ya sun ho gayi ho","Dhuaan saans mein gaya ho","Koi bhi jalan jisse aap pareshaan hain"]
rows="".join(f'<div style="display:flex;gap:26px;align-items:center;background:#FFFFFF;border-radius:24px;padding:20px 30px"><div style="flex:none">{ALERT}</div><div style="font-size:36px;line-height:1.22;font-weight:600;color:{INK}">{a}</div></div>' for a in signs)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:60px">{tag("TURANT DOCTOR / HOSPITAL",False)}</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:18px">{rows}</div>
{footer(False,right="Source: WHO fact sheet Burns, AAP (HealthyChildren.org)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("PEHLE KYA KAREIN",True)}</div>
{stack([checkrow("Thanda behta paani","Turant jale hisse pe thanda (barf wala nahi) behta paani daaliye.",True,CHECK),
        checkrow("Tight cheezein hatayein","Angoothi, kada, payal jaldi utaariye. Chipka kapda mat kheenchiye.",True,CHECK),
        checkrow("Yeh bilkul nahi","Barf, tel, ghee, makkhan, toothpaste, haldi ka lep. Chhale mat phodiye.",True,CROSS)],48,56)}
<div style="margin-top:40px;font-size:30px;color:#F3DCE7;line-height:1.4">Chhote baby ko thand na lagne dein. Saaf kapde se dhak ke doctor ke paas le jaayein.</div>
{footer(True,right="Source: WHO fact sheet Burns, AAP")}''',PLUM)
S[k+"-4"]=share_slide("4/4","Us maa ko bhejiye jiske ghar mein abhi heater ya angeethi jalti hai.","Garam chai aur paani bachche ki pahunch se door.","Comment kijiye: aap nahane ka paani <b style='color:#6D1B4F'>kaise check</b> karti hain?","nisha","Source: WHO, AAP",False,"heart","s4")

# ================= SUN 20 Dec: quote poster =================
k="2026-12-20_2030_quote-dadi-ki-god"
S[k]=wrap(f'''{header(True)}
<div style="margin-top:120px;display:flex;flex-direction:column;gap:24px">
<div style="font-size:84px;line-height:1.08;font-weight:600;color:#F3DCE7;letter-spacing:-2px">Dadi ke nuskhe badal sakte hain.</div>
<div style="font-size:84px;line-height:1.08;font-weight:600;color:#F3DCE7;letter-spacing:-2px">Dadi ki god nahi.</div>
<div style="margin-top:26px;font-size:108px;line-height:1.02;font-weight:700;color:{GOLD};letter-spacing:-4px">Woh aaj bhi sabse garam kambal hai.</div>
</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div style="display:flex;flex-direction:column;gap:10px"><div style="font-size:30px;color:#F3DCE7">Tag karein apni Dadi-Nani ko</div><div style="font-size:30px;font-weight:500;color:{GOLD}">@merabachcha_india</div></div>{MAA(260,"heart","q1")}</div>''',PLUM)

async def main(only=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for name,html in S.items():
            if only and not name.startswith(only): continue
            hp=f"/home/claude/mbc/wk14/{name}.html"; open(hp,"w").write(html)
            await pg.goto("file://"+hp); await pg.wait_for_timeout(250)
            ov=await pg.evaluate("""()=>{const c=document.body.firstElementChild;const r=c.getBoundingClientRect();let bad=[];c.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>r.bottom-40||q.right>r.right-40)bad.push(e.tagName+':'+(e.textContent||'').slice(0,30))});return bad.slice(0,3)}""")
            if ov: print("OVERFLOW",name,ov)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else None))
print(len(S),"slides")
