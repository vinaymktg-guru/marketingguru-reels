"""Mera Bachcha 4-10 Jan 2027 (Devanagari). Template: posts/mb-week-2026-12-21-hi/build.py
(via posts/mb-week-2026-12-28/build.py, which adds crow/alerts/tipcard on top of it).
Dt. Nisha Das handle: @nisha_das1207 (new ID from 30 Dec 2026)."""
import os, re, sys, asyncio
R='/home/claude/marketingguru-reels/posts/'
src=open(R+'mb-week-2026-12-28/build.py').read()
exec(src[:src.index('\nS={}\n')])
EXP["nisha"]=("nisha.jpg","Dt. Nisha Das","MSc Food &amp; Nutrition &#183; BNYS","@nisha_das1207","center 25%")
OUT="/home/claude/mbc/wk04/out"; os.makedirs(OUT,exist_ok=True)

ICONS["salt"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><path d="M72 80 h56 l-6 80 h-44 Z" fill="#FFFFFF" stroke="{PLUM}" stroke-width="7" stroke-linejoin="round"></path><path d="M74 80 C74 56 126 56 126 80 Z" fill="{PLUM}"></path><circle cx="92" cy="66" r="4" fill="{GOLD}"></circle><circle cx="108" cy="66" r="4" fill="{GOLD}"></circle><circle cx="100" cy="60" r="4" fill="{GOLD}"></circle><path d="M40 60 L62 82 M62 60 L40 82" stroke="{PLUM}" stroke-width="8" stroke-linecap="round"></path></svg>'
ICONS["clock"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><circle cx="100" cy="104" r="54" fill="#FFFFFF" stroke="{PLUM}" stroke-width="8"></circle><path d="M100 76 V104 L120 116" stroke="{PLUM}" stroke-width="8" stroke-linecap="round" fill="none"></path><circle cx="100" cy="104" r="6" fill="{GOLD}"></circle><path d="M70 44 l-14 14 M130 44 l14 14" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"></path></svg>'
ICONS["carrot"]=f'<svg width="240" height="240" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{CREAM}"></circle><path d="M64 146 L122 74 C132 64 146 76 138 88 L74 150 C68 156 58 152 64 146 Z" fill="{GOLD}" stroke="{PLUM}" stroke-width="6" stroke-linejoin="round"></path><path d="M130 70 C128 52 138 44 148 40 M136 76 C150 66 160 68 166 72 M134 72 C142 58 154 54 160 54" stroke="{PLUM}" stroke-width="7" stroke-linecap="round" fill="none"></path><path d="M96 110 l10 8 M84 126 l10 8" stroke="{PLUM}" stroke-width="5" stroke-linecap="round"></path></svg>'

def qcover(key,question,hl):
    f,n,q,h,pos=EXP[key]
    return wrap(f'''<div style="display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:14px">{MARK(PLUM)}<div style="font-size:36px;font-weight:500;color:{PLUM};letter-spacing:-1px">mera bachcha</div></div><div style="background:{PLUM};color:{GOLD};border-radius:999px;padding:12px 28px;font-size:28px;font-weight:700">परवरिश लैब &#183; सवाल</div></div>
<div style="margin-top:50px;font-size:34px;font-weight:700;color:{PLUM}">एक माँ ने पूछा</div>
<h1 style="margin:14px 0 0;font-size:70px;line-height:1.3;font-weight:700;color:{PLUM}">&#8220;{question}<br><span style="background:{PLUM};color:{GOLD};padding:0 14px;border-radius:12px">{hl}&#8221;</span></h1>
<div style="margin-top:auto;position:relative;height:560px;display:flex;justify-content:flex-end;align-items:flex-end">
<div style="width:470px;height:550px;border-radius:235px 235px 40px 40px;background:{CREAM};overflow:hidden;border:8px solid #FFFFFF;box-sizing:border-box"><img src="{IMG}{f}" style="width:100%;height:100%;object-fit:cover;object-position:center top;display:block"></div>
<div style="position:absolute;left:0;bottom:150px;background:#FFFFFF;border-radius:20px;padding:22px 30px;box-shadow:0 8px 30px rgba(109,27,79,0.15)"><div style="font-size:26px;color:{GREY}">जवाब दें</div><div style="font-size:38px;font-weight:700;color:{PLUM}">{n}</div><div style="font-size:24px;color:{GREY}">{q}</div><div style="margin-top:4px;font-size:24px;font-weight:600;color:{PLUM}">{h}</div></div>
<div style="position:absolute;left:0;bottom:30px;font-size:34px;font-weight:600;color:{PLUM}">स्वाइप करें &#8594;</div>
</div>''',GOLD)

S={}
# ================= MON 4 Jan: Parvarish Lab – namak (Priyanka) =================
k="2027-01-04_2030_parvarish-namak"
S[k+"-1"]=qcover("priyanka","मेरा 9 महीने का बेबी फीका खाना थूक देता है।","क्या थोड़ा नमक डाल दूँ?")
S[k+"-2"]=wrap(f'''{header(False,counter="2/5")}
<div style="margin-top:56px">{tag("जवाब",False)}</div>
{h1("नहीं। बेबी के खाने में ऊपर से नमक मत डालिए।",PLUM,80,44)}
{sub("WHO कहता है: 6 महीने से 2 साल तक के बच्चे को ज़्यादा नमक, ज़्यादा चीनी वाली चीज़ें नहीं देनी चाहिए। फीका खाना बेबी के लिए फीका नहीं, एक नया स्वाद है।",GREY,42,34)}
<div style="margin-top:60px;background:{PLUM};border-radius:32px;padding:34px 42px"><div style="font-size:32px;font-weight:700;color:{GOLD}">थूकना मतलब &#8220;नापसंद&#8221; नहीं</div><div style="margin-top:12px;font-size:38px;line-height:1.45;color:#FFFFFF">नया स्वाद सीखने में वक़्त लगता है। वही चीज़ <b style="color:{GOLD}">कई बार, प्यार से</b> दीजिए।</div></div>
{footer(False,right="स्रोत: WHO Complementary Feeding Guideline (2023)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/5")}
<div style="margin-top:56px">{tag("नमक के बिना स्वाद कैसे?",True)}</div>
{stack([crow("बेबी की कटोरी पहले निकालिए","दाल-सब्ज़ी में नमक डालने से पहले बेबी का हिस्सा अलग कर लीजिए।",True,None,58,42),
        crow("हल्का तड़का","जीरा, हींग या अजवाइन का हल्का-सा तड़का। तीखी मिर्च नहीं।",True,None,58,42),
        crow("सब्ज़ी का अपना स्वाद","टमाटर, गाजर, कद्दू, हरा धनिया। घर की चीज़ें ही काफ़ी हैं।",True,None,58,42)],80,80)}
<div style="margin-top:80px;font-size:36px;color:#F3DCE7;line-height:1.5">बड़ों के खाने में भी नमक कम रखिए। पूरे घर की सेहत के लिए अच्छा है।</div>
{footer(True,right="स्रोत: WHO (2023)")}''',PLUM)
S[k+"-4"]=wrap(f'''{header(False,counter="4/5")}
<div style="margin-top:56px">{tag("2 साल तक ये नहीं",False)}</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:30px">
{crow("पापड़, नमकीन, चिप्स","बड़ों की प्लेट से &#8220;बस थोड़ा-सा&#8221; भी नहीं।",False,CROSSP,46,34)}
{crow("अचार और चटनी वाला मसाला","इनमें नमक बहुत ज़्यादा होता है।",False,CROSSP,46,34)}
{crow("पैकेट वाले सूप, नूडल्स, स्नैक्स","घर का बना, सादा खाना सबसे अच्छा।",False,CROSSP,46,34)}
</div>
{tipcard("priyanka","की टिप","कोई नया स्वाद पसंद आने में 10 या उससे ज़्यादा बार लग सकते हैं। ज़बरदस्ती नहीं, बस अगले दिन फिर परोसिए।",False)}
<div style="margin-top:22px;font-size:30px;color:{GREY};line-height:1.4">{DR}</div>
{footer(False,right="स्रोत: WHO (2023), AAP (HealthyChildren.org)")}''',BLUSH)
S[k+"-5"]=share_slide("5/5","उस माँ को भेजिए जो बेबी के खाने में &#8220;बस एक चुटकी&#8221; नमक डाल देती है।","फीका खाना, पूरा प्यार।","कमेंट कीजिए: आपके बेबी को <b style='color:#6D1B4F'>कौन-सी सब्ज़ी</b> सबसे ज़्यादा पसंद है?","priyanka","स्रोत: WHO, AAP",False,"spoon","n5")

# ================= TUE 5 Jan: Kitna aur Kab – kitni baar khilayen (Prerna) =================
k="2027-01-05_2030_kitni-baar-khilayen"
S[k+"-1"]=cover_c("कितना और कब",ICONS["clock"],"उम्र के हिसाब से चार्ट","दिन में<br><span style='color:#F2A33A'>कितनी बार?</span>","6 महीने से 2 साल तक: बच्चे को खाना कितनी बार, और माँ का दूध कब तक।","सेव करें, काम आएगा")
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:50px">{tag("खाने का चार्ट",False)}</div>
<div style="margin-top:40px;display:flex;flex-direction:column;gap:22px">
{agerow("0&#8211;6 महीने","सिर्फ़ माँ का दूध","ऊपर से कुछ नहीं। बच्चा जब माँगे, तब दूध।")}
{agerow("6&#8211;8 महीने","दिन में 2&#8211;3 बार खाना","साथ में माँ का दूध बार-बार।",True)}
{agerow("9&#8211;23 महीने","दिन में 3&#8211;4 बार खाना","भूख हो तो 1&#8211;2 बार हल्का नाश्ता भी।")}
</div>
<div style="margin-top:28px;font-size:33px;color:{INK};line-height:1.45;background:#FFFFFF;border-radius:24px;padding:22px 30px"><b style="color:{PLUM}">माँ का दूध 2 साल या उससे आगे तक</b> जारी रखिए। खाना दूध की जगह नहीं, साथ में।</div>
{footer(False,right="स्रोत: WHO (Infant and young child feeding)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:56px">{tag("घड़ी से ज़्यादा, इशारे देखिए",True)}</div>
{stack([crow("भूख के इशारे","मुँह खोलना, खाने की ओर झुकना, हाथ बढ़ाना।",True,None,50,37),
        crow("पेट भरने के इशारे","मुँह फेरना, होंठ बंद करना, प्लेट धकेलना। तब बस।",True,None,50,37),
        crow("नाश्ता भी घर का","मसला केला, फल, दही, नरम पनीर। पैकेट वाला नहीं।",True,None,50,37)],52,64)}
<div style="margin-top:56px;font-size:34px;color:#F3DCE7;line-height:1.5">वज़न न बढ़े या बच्चा हमेशा सुस्त लगे, तो डॉक्टर को दिखाएँ।<br>{DR}</div>
{footer(True,right="स्रोत: WHO (responsive feeding)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ को भेजिए जो रोज़ सोचती है: आज बच्चे ने कम तो नहीं खाया?","चार्ट सेव कीजिए, फ़िक्र थोड़ी कम।","कमेंट कीजिए: आपका बच्चा दिन में <b style='color:#6D1B4F'>कितनी बार</b> खाना खाता है?","prerna","स्रोत: WHO",False,"spoon","k4")

# ================= WED 6 Jan: Dadi vs Doctor – kajal, daant, god (Nisha) =================
k="2027-01-06_2030_dadi-doctor-kajal"
S[k+"-1"]=wrap(f'''{header(True,pill="दादी बनाम डॉक्टर")}
<div style="margin-top:80px;font-size:34px;font-weight:600;color:{GOLD}">नन्हे बेबी की 3 बातें</div>
<h1 style="margin:18px 0 0;font-size:112px;line-height:1.22;font-weight:700;color:#FFFFFF">दादी की दुआ।<br><span style="color:{GOLD}">डॉक्टर की सलाह।</span></h1>
<p style="margin:36px 0 0;font-size:44px;line-height:1.45;color:#F3DCE7">काजल, दाँत और गोद। दादी का प्यार सच्चा है, और एक बात में दादी बिल्कुल सही हैं।</p>
<div style="margin-top:56px;display:flex;gap:28px">
<div style="flex:1;border:4px solid {GOLD};border-radius:32px;padding:32px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{GOLD};line-height:1.2">2</div><div style="font-size:38px;font-weight:600;color:#FFFFFF;line-height:1.3">अब बदल<br>गई हैं</div></div>
<div style="flex:1;background:{GOLD};border-radius:32px;padding:36px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{PLUM};line-height:1.2">1</div><div style="font-size:38px;font-weight:600;color:{PLUM};line-height:1.3">सही थीं<br>दादी</div></div></div>
{swipe("प्यार से, इज़्ज़त से")}''',PLUM)
S[k+"-2"]=mythslide("2/5","काजल लगाओ, नज़र नहीं लगेगी।","बेबी की आँखों में काजल या सुरमा नहीं।","कई काजल और सुरमे में लेड (सीसा) बहुत ज़्यादा पाया गया है, जो बच्चे के लिए ज़हरीला है। दुआ दिल से दीजिए, काजल से नहीं।","स्रोत: AAP (HealthyChildren.org), US FDA")
S[k+"-3"]=mythslide("3/5","दाँत निकल रहे हैं, इसीलिए बुखार और दस्त हैं।","दाँत निकलने से बुखार या दस्त नहीं होते।","मसूड़ों में दर्द, लार, चिड़चिड़ापन: हाँ। पर बुखार या दस्त हों, तो वजह कुछ और हो सकती है। डॉक्टर को दिखाइए।","स्रोत: AAP (HealthyChildren.org, Teething)")
S[k+"-4"]=wrap(f'''{header(True,counter="4/5")}
<div style="margin-top:64px">{tag("सही थीं दादी",True)}</div>
<div style="margin-top:44px">{MAA(260,"heart","g4")}</div>
<h2 style="margin:44px 0 0;font-size:80px;line-height:1.25;font-weight:700;color:#FFFFFF">&#8220;बच्चे को सीने से लगाकर रखो, गरम रहेगा।&#8221;</h2>
<p style="margin:30px 0 0;font-size:40px;line-height:1.45;color:#F3DCE7">जन्म के बाद माँ की छाती से <span style="color:{GOLD};font-weight:600">त्वचा-से-त्वचा</span> लगाव बेबी का तापमान स्थिर रखता है, और पहली बार दूध पिलाना आसान करता है।</p>
<div style="margin-top:30px;font-size:32px;color:#F3DCE7;line-height:1.45">{DR}</div>
{footer(True,right="स्रोत: WHO (skin-to-skin contact)")}''',PLUM)
S[k+"-5"]=share_slide("5/5","फ़ैमिली ग्रुप में भेजिए, दादी-नानी के साथ।","पुराना प्यार, नई जानकारी।","कमेंट कीजिए: आपके घर में <b style='color:#6D1B4F'>दादी की कौन-सी बात</b> आज भी मानी जाती है?","nisha","स्रोत: AAP, WHO, US FDA",False,"heart","w5")

# ================= THU 7 Jan: Maa ka Plate – Part 5, 6-12 mahine (Vijaylaxmi) =================
k="2027-01-07_2030_maa-ki-thaali-5"
S[k+"-1"]=photo_hook("vijaylaxmi.jpg","center 18%","Dt. Vijaylaxmi","माँ की थाली &#183; पार्ट 5",f"बेबी खाना खाने लगा।<br><span style='color:{GOLD}'>आपकी थाली अब भी ख़ास है।</span>","दूध अभी चल रहा है, तो माँ की ज़रूरत भी अभी कम नहीं हुई।",size=70)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:56px">{tag("माँ की थाली &#183; पार्ट 5",False)}</div>
{h1("6 से 12 महीने: रोज़ थोड़ा ज़्यादा, अब भी।",PLUM,74,36)}
{sub("जब तक आप दूध पिला रही हैं, दूसरे 6 महीनों में भी रोज़ लगभग <b style='color:#6D1B4F'>520 कैलोरी और 10.6 g प्रोटीन</b> ज़्यादा चाहिए। (पहले 6 महीने: 600 कैलोरी, 13.6 g प्रोटीन।)",GREY,38)}
<div style="margin-top:40px;background:{PLUM};border-radius:32px;padding:34px 42px"><div style="font-size:32px;font-weight:700;color:{GOLD}">हर खाने में प्रोटीन</div><div style="margin-top:12px;font-size:40px;line-height:1.45;color:#FFFFFF;font-weight:600">दाल, दही, पनीर, अंडा, चना, भुनी मूँगफली</div></div>
{footer(False,right="स्रोत: ICMR-NIN RDA (2020)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:56px">{tag("आराम भी थाली का हिस्सा",True)}</div>
{stack([crow("दिन में एक गरम खाना, बैठकर","खड़े-खड़े बचा हुआ नहीं। अपनी थाली ख़ुद परोसिए।",True,None,52,38),
        crow("दूध पिलाने की जगह पर पानी","एक भरा गिलास हमेशा पास रखिए।",True,None,52,38),
        crow("घरवाले: रात की एक ड्यूटी आपकी","डकार दिलाना, कपड़े बदलना। माँ को थोड़ी लंबी नींद मिले।",True,None,52,38)],56,64)}
<div style="margin-top:56px;font-size:35px;color:#F3DCE7;line-height:1.5">माँ का दूध 2 साल या उससे आगे तक, और माँ की भरी थाली भी तब तक।</div>
{footer(True,right="स्रोत: ICMR-NIN (2020), WHO")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ को भेजिए जिसका बेबी खाना खाने लगा, और वह ख़ुद खाना भूल गई।","बेबी की कटोरी भी, माँ की थाली भी।","कमेंट कीजिए: आप दिन में <b style='color:#6D1B4F'>कितनी बार बैठकर</b> खाना खा पाती हैं?","vijaylaxmi","स्रोत: ICMR-NIN, WHO",False,"heart","m4")

# ================= FRI 8 Jan: Ek Maa Ki Diary – khud khaya (Prerna tip) =================
k="2027-01-08_2030_diary-khud-khaya"
S[k+"-1"]=wrap(f'''{header(True,pill="एक माँ की डायरी")}
<div style="display:flex;justify-content:center;margin-top:60px">{MAA(380,"spoon","d1")}</div>
<h1 style="margin:50px 0 0;font-size:100px;line-height:1.22;font-weight:700;color:#FFFFFF;text-align:center">आज उसने पहली बार<br><span style="color:{GOLD}">ख़ुद खाया।</span></h1>
<p style="margin:28px auto 0;max-width:880px;font-size:42px;line-height:1.45;color:#F3DCE7;text-align:center">छोटी-सी उँगलियों में गाजर का एक टुकड़ा। और चेहरे पर पूरी दुनिया जीतने वाली हँसी।</p>
{swipe("एक दिन, एक डायरी")}''',PLUM)
dia=[("सुबह","bowl","दादी बोलीं: इतना गंदा करेगी, लाओ मैं खिला देती हूँ।","और सच कहूँ, मैं भी हर बार चम्मच ख़ुद ही पकड़ लेती थी। जल्दी, साफ़, आसान।"),
     ("दोपहर","carrot","आज मैंने चम्मच नीचे रख दिया।","उसके आगे उबली गाजर के नरम टुकड़े रखे। उसने एक उठाया, देर तक देखा, और मुँह में डाल लिया।"),
     ("रात","moon","फ़र्श पर खाना था। दिल में सुकून था।","दादी भी हँस पड़ीं: बिल्कुल अपनी माँ पर गई है, सब ख़ुद करेगी।")]
for i,(lab,ic,big,s2) in enumerate(dia,start=2):
    S[f"{k}-{i}"]=wrap(f'''{header(False,counter=f"{i}/6")}
<div style="margin-top:90px">{tag(lab,False)}</div>
<div style="margin-top:50px">{ICONS[ic]}</div>
<h2 style="margin:46px 0 0;font-size:80px;line-height:1.25;font-weight:700;color:{PLUM}">{big}</h2>
<p style="margin:24px 0 0;font-size:46px;line-height:1.45;color:{GREY}">{s2}</p>
{footer(False,right="एक माँ की डायरी")}''',BLUSH)
S[k+"-5"]=wrap(f'''{header(True,counter="5/6")}
<div style="margin-top:56px">{tag("आज की साइंस",True)}</div>
{h1("8 महीने तक ज़्यादातर बच्चे ख़ुद पकड़कर खा सकते हैं।",'#FFFFFF',66,36)}
{sub(f"नरम, उँगली जितने लंबे टुकड़े: <span style='color:{GOLD};font-weight:600'>उबली गाजर, पका केला, नरम पनीर।</span> गंदगी सीखने का हिस्सा है।","#F3DCE7",38,22)}
{tipcard("prerna","की टिप","पास बैठिए, नज़र रखिए। बच्चा सीधा बैठकर खाए। साबुत अंगूर, साबुत मेवे जैसी गोल और सख़्त चीज़ें नहीं।")}
<div style="margin-top:26px;font-size:30px;color:#F3DCE7;line-height:1.4">{DR}</div>
{footer(True,right="स्रोत: WHO (complementary feeding), AAP")}''',PLUM)
S[k+"-6"]=share_slide("6/6","उस माँ को भेजिए जो बेबी के हाथ से चम्मच ले लेती है।","थोड़ी गंदगी, बहुत सारा आत्मविश्वास।","कमेंट कीजिए: आपके बच्चे ने <b style='color:#6D1B4F'>ख़ुद से पहली बार</b> क्या खाया था?","prerna","स्रोत: WHO, AAP",False,"heart","d6")

# ================= SAT 9 Jan: Warning Signs – food allergy (Priyanka) =================
k="2027-01-09_2030_allergy-warning"
S[k+"-1"]=wrap(f'''{header(True,pill="ख़तरे के संकेत")}
<div style="margin-top:70px">{ICONS["bowl"]}</div>
<h1 style="margin:46px 0 0;font-size:86px;line-height:1.22;font-weight:700;color:#FFFFFF">नया खाना शुरू किया?<br><span style="color:{GOLD}">एलर्जी के ये संकेत पहचानिए।</span></h1>
<p style="margin:30px 0 0;font-size:42px;line-height:1.45;color:#F3DCE7">घबराइए नहीं, बस जानकारी रखिए। नया खाना देने के बाद ये बातें ध्यान से देखिए।</p>
{swipe("सेव करें, ज़रूरत पर काम आएगा")}''',PLUM)
signs=["त्वचा पर पित्ती, लाल चकत्ते या खुजली","होंठ, चेहरे या आँखों के आसपास सूजन","उल्टी, दस्त या पेट में दर्द","छींक, खाँसी या साँस में घरघराहट","बेबी बार-बार जीभ बाहर निकाले, आँखें मले, पीठ अकड़ाए या बहुत रोए"]
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:50px">{tag("नया खाना खाने के बाद ये दिखें, तो डॉक्टर से बात करें",False)}</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:22px">{alerts(signs,40)}</div>
{footer(False,right="स्रोत: AAP (HealthyChildren.org, Food Allergies)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:56px">{tag("ये दिखे तो तुरंत 112",True)}</div>
{stack([crow("साँस लेने में दिक़्क़त, गले में जकड़न","देर मत कीजिए। तुरंत 112 पर कॉल करें या अस्पताल जाएँ।",True,ALERT,48,36),
        crow("चेहरा पीला, बेबी बहुत सुस्त या बेहोश जैसा","यह गंभीर एलर्जी हो सकती है। तुरंत इमरजेंसी मदद लीजिए।",True,ALERT,48,36),
        crow("नया खाना: एक बार में एक, थोड़ा-सा","बेबी को एक्ज़िमा हो या घर में एलर्जी हो, तो पहले डॉक्टर से पूछें।",True,None,48,36)],50,60)}
<div style="margin-top:48px;font-size:35px;color:#F3DCE7;line-height:1.5">{DR}</div>
{footer(True,right="स्रोत: AAP (HealthyChildren.org, Food Allergies)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ को भेजिए जिसने अभी-अभी बेबी को खाना शुरू किया है।","जानकारी ही सबसे बड़ी तैयारी है।","कमेंट कीजिए: आपने बेबी को <b style='color:#6D1B4F'>सबसे पहले कौन-सा</b> नया खाना दिया था?","priyanka","स्रोत: AAP",False,"heart","a4")

# ================= SUN 10 Jan: quote – har niwala =================
k="2027-01-10_2030_quote-har-niwala"
S[k+"-1"]=wrap(f'''{header(True,counter="1/3")}
<div style="margin-top:80px">{tag("संडे की बात",True)}</div>
<div style="margin-top:60px;font-size:96px;line-height:1.3;font-weight:600;color:#F3DCE7">हर निवाले के साथ,</div>
<div style="margin-top:10px;font-size:112px;line-height:1.25;font-weight:700;color:{GOLD}">माँ थोड़ा-सा प्यार भी खिलाती है।</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div style="font-size:34px;font-weight:600;color:{GOLD}">स्वाइप करें &#8594;</div>{MAA(300,"spoon","q1")}</div>''',PLUM)
S[k+"-2"]=wrap(f'''{header(False,counter="2/3")}
<div style="margin-top:90px">{tag("आज सिर्फ़ एक काम",False)}</div>
<div style="margin-top:50px">{ICONS["bowl"]}</div>
<h2 style="margin:46px 0 0;font-size:88px;line-height:1.25;font-weight:700;color:{PLUM}">आज एक खाना,<br>फ़ोन से दूर।</h2>
<p style="margin:26px 0 0;font-size:44px;line-height:1.45;color:{GREY}">बच्चे की आँखों में देखिए, बातें कीजिए, और उसे अपनी रफ़्तार से खाने दीजिए।</p>
{footer(False,right="माँ की गोद से सपनों तक")}''',BLUSH)
S[k+"-3"]=share_slide("3/3","उस माँ को भेजिए जो हर निवाले में दुआ मिलाती है।","आज का खाना, कल की याद।","कमेंट कीजिए: बचपन में माँ के हाथ का <b style='color:#6D1B4F'>कौन-सा खाना</b> सबसे प्यारा था?",None,"माँ की गोद से सपनों तक",False,"heart","q3")

SWAP=[("Swipe karein","स्वाइप करें"),("Jawab dein","जवाब दें"),("Reviewed by","समीक्षा:"),
      ("Apne doctor se salah zaroor lein.",DR),(">Bhejiye<",">भेजिए<"),(">Save<",">सेव करें<"),(">Comment<",">कमेंट<")]
def fix(html):
    for a,b in SWAP: html=html.replace(a,b)
    html=re.sub(r'line-height:\s*(0?\.\d+|1(\.[01]\d*)?)(?=[;"])',lambda m:'line-height:1.22' if float(m.group(1))<1.2 else m.group(0),html)
    return html

async def main(only=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for name,html in S.items():
            if only and not name.startswith(only): continue
            hp=f"/home/claude/mbc/wk04/{name}.html"; open(hp,"w").write(fix(html))
            await pg.goto("file://"+hp); await pg.wait_for_timeout(300)
            ov=await pg.evaluate("""()=>{const c=document.body.firstElementChild;const r=c.getBoundingClientRect();let bad=[];c.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width>0&&(q.bottom>r.bottom-40||q.right>r.right-40))bad.push(e.tagName+':'+(e.textContent||'').slice(0,30))});return bad.slice(0,3)}""")
            if ov: print("OVERFLOW",name,ov)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else None))
print(len(S),"slides")
