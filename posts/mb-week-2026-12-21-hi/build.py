"""Mera Bachcha 22-27 Dec 2026, Devanagari edition (Vinay, 22 Dec 2026: Hindi in Hindi script).
Rule: Hindi words in Devanagari; common English words also written in Devanagari (डॉक्टर, प्रोटीन);
Roman only for names, handles, sources (WHO, AAP, ICMR-NIN), units (ml, °C) and the logo wordmark.
Reuses the helpers and layouts of posts/mb-week-2026-12-21/build.py."""
import os, re, sys, asyncio
R='/home/claude/marketingguru-reels/posts/'
src=open(R+'mb-week-2026-12-21/build.py').read()
exec(src[:src.index('\nS={}\n')])
OUT="/home/claude/mbc/wk21hi/out"; os.makedirs(OUT,exist_ok=True)

FONTCSS=("@font-face{font-family:Outfit;src:url(file:///home/claude/fonts/Outfit.ttf);font-weight:100 900}"
         "@font-face{font-family:NotoDeva;src:url(file:///home/claude/fonts/NotoSansDevanagari.ttf);font-weight:100 900}"
         "body{margin:0}*{box-sizing:border-box;letter-spacing:0!important}")
def wrap(body,bg):
    return f'''<!doctype html><html lang="hi"><head><meta charset="utf-8"><style>{FONTCSS}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:{bg};font-family:Outfit,NotoDeva,sans-serif;position:relative;overflow:hidden;display:flex;flex-direction:column;padding:72px 80px 64px">{body}</div></body></html>'''
def doc(inner):
    return f'''<!doctype html><html lang="hi"><head><meta charset="utf-8"><style>{FONTCSS}</style></head><body>
<div style="width:1080px;height:1350px;font-family:Outfit,NotoDeva,sans-serif;position:relative;overflow:hidden;background:{PLUM}">{inner}</div></body></html>'''
DR="अपने डॉक्टर से सलाह ज़रूर लें।"

def mythslide(cnt,myth,fact,detail,src):
    return wrap(f'''{header(False,counter=cnt)}
<div style="margin-top:60px">{tag("अब बदल गया है",False)}</div>
<div style="margin-top:48px;background:#FFFFFF;border-radius:32px;padding:40px 48px"><div style="font-size:32px;font-weight:700;color:{GREY}">दादी कहती थीं</div><div style="margin-top:14px;font-size:56px;line-height:1.3;font-weight:700;color:{GREY}">&#8220;{myth}&#8221;</div></div>
<div style="margin-top:30px;background:{PLUM};border-radius:32px;padding:40px 48px"><div style="font-size:32px;font-weight:700;color:{GOLD}">आज डॉक्टर कहते हैं</div><div style="margin-top:14px;font-size:56px;line-height:1.3;font-weight:700;color:#FFFFFF">{fact}</div><div style="margin-top:20px;font-size:36px;line-height:1.5;color:#F3DCE7">{detail}</div></div>
{footer(False,right=src)}''',BLUSH)

S={}
# ================= TUE 22 Dec: Kitna aur Kab – paani (Nisha) =================
k="2026-12-22_2030_paani-kitna-kab"
S[k+"-1"]=cover_c("कितना और कब",ICONS["glass"],"पानी का उम्र-चार्ट","सर्दी में<br><span style='color:#F2A33A'>पानी कितना?</span>","ठंड में प्यास कम लगती है। बच्चे को पानी कब से, और कितना।","सेव करें, काम आएगा")
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:50px">{tag("पानी का चार्ट",False)}</div>
<div style="margin-top:40px;display:flex;flex-direction:column;gap:20px">
{agerow("0&#8211;6 महीने","सिर्फ़ माँ का दूध","ऊपर से पानी नहीं। सर्दी हो या गर्मी।")}
{agerow("6&#8211;12 महीने","थोड़ा-थोड़ा पानी","दिन भर में &#189; से 1 कप (लगभग 120&#8211;240 ml), खाने के साथ।",True)}
{agerow("1&#8211;2 साल","1 से 4 कप","दिन भर में लगभग 240&#8211;950 ml।")}
{agerow("2&#8211;5 साल","1 से 5 कप","दिन भर में लगभग 240 ml से 1.2 लीटर।")}
</div>
<div style="margin-top:26px;font-size:31px;color:{INK};line-height:1.45;background:#FFFFFF;border-radius:24px;padding:20px 30px"><b style="color:{PLUM}">1 कप = लगभग 240 ml।</b> माँ का दूध 2 साल या उससे आगे तक जारी रखिए।</div>
{footer(False,right="स्रोत: AAP (HealthyChildren.org), WHO")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("सर्दी में पानी कैसे दें",True)}</div>
{stack([checkrow("कप से, घूँट-घूँट","हर खाने के साथ कप पास रखिए। ठंडा न पिए तो हल्का गुनगुना।",True,CHECK),
        checkrow("जूस नहीं, साबुत फल","1 साल से पहले जूस बिल्कुल नहीं। बाद में भी साबुत फल बेहतर।",True,CHECK),
        checkrow("शरबत, कोल्ड ड्रिंक नहीं","मीठा ड्रिंक पानी की जगह नहीं ले सकता।",True,CROSS)],44,56)}
<div style="margin-top:40px;font-size:31px;color:#F3DCE7;line-height:1.5">पेशाब कम हो, होंठ सूखे हों, या बच्चा बहुत सुस्त लगे, तो डॉक्टर को दिखाएँ।</div>
{footer(True,right="स्रोत: AAP (HealthyChildren.org)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ को भेजिए जो सर्दी में बच्चे को पानी देना भूल जाती है।","ठंड में भी शरीर को पानी चाहिए।","कमेंट कीजिए: आपका बच्चा दिन में <b style='color:#6D1B4F'>कितने कप</b> पानी पीता है?","nisha","स्रोत: AAP, WHO",False,"heart","t4")

# ================= WED 23 Dec: Dadi vs Doctor (Prerna) =================
k="2026-12-23_2030_dadi-doctor-shahad"
S[k+"-1"]=wrap(f'''{header(True,pill="दादी बनाम डॉक्टर")}
<div style="margin-top:90px;font-size:34px;font-weight:600;color:{GOLD}">हर घर की 3 बातें</div>
<h1 style="margin:18px 0 0;font-size:118px;line-height:1.2;font-weight:700;color:#FFFFFF">दादी का प्यार।<br><span style="color:{GOLD}">डॉक्टर की साइंस।</span></h1>
<p style="margin:36px 0 0;font-size:46px;line-height:1.4;color:#F3DCE7">शहद, गोल-मटोल बच्चा, और घर का खाना। एक बात में दादी बिल्कुल सही हैं।</p>
<div style="margin-top:60px;display:flex;gap:28px">
<div style="flex:1;border:4px solid {GOLD};border-radius:32px;padding:32px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{GOLD};line-height:1">2</div><div style="font-size:38px;font-weight:600;color:#FFFFFF;line-height:1.3">अब बदल<br>गई हैं</div></div>
<div style="flex:1;background:{GOLD};border-radius:32px;padding:36px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{PLUM};line-height:1">1</div><div style="font-size:38px;font-weight:600;color:{PLUM};line-height:1.3">सही थीं<br>दादी</div></div></div>
{swipe("प्यार से, इज़्ज़त से")}''',PLUM)
S[k+"-2"]=mythslide("2/5","जन्म के बाद शहद चटाओ, मीठा बोलेगा।","1 साल से पहले शहद बिल्कुल नहीं।","शहद में एक बैक्टीरिया के स्पोर हो सकते हैं, जो छोटे बच्चे में बोटुलिज़्म नाम की गंभीर बीमारी कर सकते हैं। घुट्टी में भी नहीं।","स्रोत: AAP (HealthyChildren.org, Botulism)")
S[k+"-3"]=mythslide("3/5","गोल-मटोल बच्चा ही स्वस्थ बच्चा।","मोटा नहीं, सही रफ़्तार से बढ़ना।","डॉक्टर हर विज़िट पर वज़न और लंबाई ग्रोथ चार्ट पर देखते हैं। चार्ट पर अपनी लाइन पर बढ़ना ही असली सेहत है।","स्रोत: WHO Child Growth Standards")
S[k+"-4"]=wrap(f'''{header(True,counter="4/5")}
<div style="margin-top:70px">{tag("सही थीं दादी",True)}</div>
<div style="margin-top:56px">{ICONS["bowl"]}</div>
<h2 style="margin:46px 0 0;font-size:84px;line-height:1.25;font-weight:700;color:#FFFFFF">&#8220;घर का ताज़ा खाना ही दो। पैकेट वाला नहीं।&#8221;</h2>
<p style="margin:30px 0 0;font-size:40px;line-height:1.45;color:#F3DCE7">ICMR-NIN की 2024 गाइडलाइंस भी यही कहती हैं: <span style="color:{GOLD};font-weight:600">घर का बना, कम नमक-चीनी</span> वाला खाना। पैकेट वाले अल्ट्रा-प्रोसेस्ड खाने से दूर।</p>
{footer(True,right="स्रोत: ICMR-NIN Dietary Guidelines (2024)")}''',PLUM)
S[k+"-5"]=share_slide("5/5","यह पोस्ट फ़ैमिली ग्रुप में भेजिए।","दादी भी समझेंगी, माँ भी।","कमेंट कीजिए: दादी की कौन-सी बात आपके घर में <b style='color:#6D1B4F'>आज भी</b> चलती है?","prerna","स्रोत: AAP, WHO, ICMR-NIN",False,"heart","w5")

# ================= THU 24 Dec: Maa Ki Thaali Part 3 (Vijaylaxmi) =================
k="2026-12-24_2030_maa-ki-thaali-3"
S[k+"-1"]=photo_hook("vijaylaxmi.jpg","center 18%","Dt. Vijaylaxmi","माँ की थाली &#183; पार्ट 3",f"सबको गरम खिलाती हैं।<br><span style='color:{GOLD}'>और आप, माँ?</span>","दूध पिलाने वाली माँ के लिए सर्दी की 3 आदतें।",size=72)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:60px">{tag("माँ की थाली &#183; पार्ट 3",False)}</div>
{h1("आपकी थाली भी उतनी ही ज़रूरी है।",PLUM,76,36)}
{sub("दूध पिलाने वाली माँ को घर का बना, प्रोटीन वाला खाना और मौसम की सब्ज़ी-फल चाहिए।",GREY,38)}
<div style="margin-top:40px;display:flex;flex-direction:column;gap:20px">
<div style="background:#FFFFFF;border-radius:28px;padding:26px 36px"><div style="font-size:30px;font-weight:700;color:{GOLD}">प्रोटीन</div><div style="margin-top:6px;font-size:40px;line-height:1.4;color:{INK};font-weight:600">दाल, चना, राजमा, पनीर, दही, अंडा</div></div>
<div style="background:{PLUM};border-radius:28px;padding:26px 36px"><div style="font-size:30px;font-weight:700;color:{GOLD}">सर्दी की सब्ज़ी-फल</div><div style="margin-top:6px;font-size:40px;line-height:1.4;color:#FFFFFF;font-weight:600">गाजर, पालक, मेथी, मटर, अमरूद, संतरा</div></div>
<div style="background:#FFFFFF;border-radius:28px;padding:26px 36px"><div style="font-size:30px;font-weight:700;color:{GOLD}">अनाज</div><div style="margin-top:6px;font-size:40px;line-height:1.4;color:{INK};font-weight:600">रोटी, चावल, बाजरा, रागी, ज्वार</div></div></div>
{footer(False,right="स्रोत: UNICEF (breastfeeding diet), ICMR-NIN (2024)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("सर्दी की 3 आदतें",True)}</div>
{stack([checkrow("प्यास न लगे, फिर भी पानी","दूध पिलाने वाली माँ को दिन में 8&#8211;10 गिलास पानी चाहिए। हर फ़ीड के साथ एक गिलास।",True,CHECK),
        checkrow("रात की फ़ीड के लिए स्नैक पास","भुना चना, मूँगफली, मखाना या एक फल। भूखे पेट रात न निकले।",True,CHECK),
        checkrow("मदद माँगिए","घर के काम और बेबी में फ़ैमिली का हाथ। आपका आराम भी ज़रूरी है।",True,CHECK)],44,56)}
{footer(True,right="स्रोत: UNICEF (breastfeeding: things to do)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ को भेजिए जो सबको गरम खिलाती है, ख़ुद ठंडा खाती है।","आज उसकी थाली भी गरम हो।","कमेंट कीजिए <b style='color:#6D1B4F'>थाली</b>, हम आपको माँ की थाली का चार्ट मैसेज करेंगे।","vijaylaxmi","स्रोत: UNICEF, ICMR-NIN",False,"heart","m4")

# ================= FRI 25 Dec: Ek Maa Ki Diary – pehla daant (Prerna tip) =================
k="2026-12-25_2030_diary-pehla-daant"
S[k+"-1"]=wrap(f'''{header(True,pill="एक माँ की डायरी")}
<div style="display:flex;justify-content:center;margin-top:70px">{MAA(400,"heart","d1")}</div>
<h1 style="margin:56px 0 0;font-size:112px;line-height:1.2;font-weight:700;color:#FFFFFF;text-align:center">उसका पहला दाँत।</h1>
<p style="margin:30px auto 0;max-width:860px;font-size:44px;line-height:1.4;color:#F3DCE7;text-align:center">और एक बात जो हमारे घर में <span style="color:{GOLD};font-weight:600">सब मानते थे</span>।</p>
{swipe("एक छोटी-सी सीख")}''',PLUM)
dia=[("रात 2 बजे","moon","वह बार-बार उठ जाता।","मेरी उँगली चबाता, लार टपकती, और रोता।"),
     ("अगली सुबह","thermo","फिर बुख़ार और दस्त।","सबने कहा: दाँत निकल रहा है, इसी से है। मैं भी मान गई।"),
     ("क्लिनिक में","hand","डॉक्टर ने प्यार से समझाया।","दाँत से तेज़ बुख़ार या दस्त नहीं होता। वजह कुछ और थी। अच्छा हुआ हम वक़्त पर आए।")]
for i,(lab,ic,big,s2) in enumerate(dia,start=2):
    S[f"{k}-{i}"]=wrap(f'''{header(False,counter=f"{i}/6")}
<div style="margin-top:90px">{tag(lab,False)}</div>
<div style="margin-top:50px">{ICONS[ic]}</div>
<h2 style="margin:46px 0 0;font-size:90px;line-height:1.25;font-weight:700;color:{PLUM}">{big}</h2>
<p style="margin:24px 0 0;font-size:50px;line-height:1.4;color:{GREY}">{s2}</p>
{footer(False,right="एक माँ की डायरी")}''',BLUSH)
f,n,q,h,pos=EXP["prerna"]
S[k+"-5"]=wrap(f'''{header(True,counter="5/6")}
<div style="margin-top:56px">{tag("आज की साइंस",True)}</div>
{h1("लार, चिड़चिड़ापन, चबाना: दाँत निकलते समय नॉर्मल।",'#FFFFFF',70,36)}
{sub(f"पर <span style='color:{GOLD};font-weight:600'>तेज़ बुख़ार, दस्त या बहुत ज़्यादा रोना</span> दाँत से नहीं होता। ऐसा हो तो डॉक्टर को दिखाएँ।","#F3DCE7",38,22)}
<div style="margin-top:34px;background:#FFFFFF;border-radius:28px;padding:28px 36px;display:flex;gap:24px;align-items:flex-start"><img src="{IMG}{f}" style="flex:none;width:96px;height:96px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}"><div><div style="font-size:26px;font-weight:700;color:{PLUM}">Dt. Prerna Sharma की टिप &#183; MSc Food &amp; Nutrition</div><div style="margin-top:8px;font-size:31px;line-height:1.5;color:{INK}">साफ़ हाथ से मसूड़ों पर हल्की मालिश। साफ़ गीला कपड़ा ठंडा करके चबाने दें (जमा हुआ नहीं)। दाँत के लिए गले में माला नहीं।</div></div></div>
<div style="margin-top:26px;font-size:30px;color:#F3DCE7;line-height:1.4">{DR}</div>
{footer(True,right="स्रोत: AAP (HealthyChildren.org, Teething Pain)")}''',PLUM)
S[k+"-6"]=share_slide("6/6","उस माँ को भेजिए जिसके बच्चे के दाँत आ रहे हैं।","रातें लंबी हैं, पर गुज़र जाएँगी।","कमेंट में लिखिए: आपके बच्चे का पहला दाँत <b style='color:#6D1B4F'>कितने महीने</b> में आया?","prerna","स्रोत: AAP",False,"heart","d6")

# ================= SAT 26 Dec: Warning Signs – newborn in winter (Nisha) =================
k="2026-12-26_2030_newborn-sardi-warning"
S[k+"-1"]=wrap(f'''{header(True,pill="ख़तरे के संकेत")}
<div style="margin-top:70px">{ICONS["thermo"]}</div>
<h1 style="margin:46px 0 0;font-size:88px;line-height:1.22;font-weight:700;color:#FFFFFF">सर्दी में नवजात:<br><span style="color:{GOLD}">ये 6 संकेत दिखें तो तुरंत डॉक्टर।</span></h1>
<p style="margin:30px 0 0;font-size:42px;line-height:1.45;color:#F3DCE7">पहले 2 महीने का बेबी जल्दी ठंडा हो जाता है। संकेत पहचानिए, देर मत कीजिए।</p>
{swipe("सेव करें, ज़रूरत पर काम आएगा")}''',PLUM)
signs=["दूध ठीक से नहीं पी रहा","बहुत सुस्त: सिर्फ़ छूने पर हिलता है, या बिल्कुल नहीं","गरम करने के बाद भी बदन ठंडा (35.5&#176;C से कम)","बुख़ार: 37.5&#176;C या उससे ज़्यादा","साँस तेज़ (1 मिनट में 60 या ज़्यादा) या पसली अंदर धँस रही","झटके (दौरा) आना"]
rows="".join(f'<div style="display:flex;gap:26px;align-items:center;background:#FFFFFF;border-radius:24px;padding:18px 30px"><div style="flex:none">{ALERT}</div><div style="font-size:34px;line-height:1.35;font-weight:600;color:{INK}">{a}</div></div>' for a in signs)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:50px">{tag("तुरंत डॉक्टर / अस्पताल",False)}</div>
<div style="margin-top:38px;display:flex;flex-direction:column;gap:16px">{rows}</div>
{footer(False,right="स्रोत: WHO IMNCI (young infant danger signs)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("बेबी ठंडा लगे तो",True)}</div>
{stack([checkrow("माँ के सीने से लगाइए","स्किन-टू-स्किन: बेबी को माँ की छाती से लगाकर ऊपर से कंबल, सिर ढकिए।",True,CHECK),
        checkrow("दूध पिलाते रहिए","माँ का दूध गर्मी और ताक़त दोनों देता है।",True,CHECK),
        checkrow("कमरा गरम, ठंडी हवा बंद","खिड़की-दरवाज़े से आती ठंडी हवा रोकिए। गीले कपड़े तुरंत बदलें।",True,CHECK)],44,56)}
<div style="margin-top:40px;font-size:31px;color:#F3DCE7;line-height:1.5">पसीना आए तो एक परत कम करें। सुधार न हो तो तुरंत अस्पताल।</div>
{footer(True,right="स्रोत: ICMR newborn thermal care, WHO")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस नई माँ को भेजिए जिसका बेबी इस सर्दी में आया है।","पहली सर्दी, पहली फ़िक्र। आप अकेली नहीं।","कमेंट कीजिए: आप बेबी को <b style='color:#6D1B4F'>गरम कैसे</b> रखती हैं?","nisha","स्रोत: WHO, ICMR",False,"heart","s4")

# ================= SUN 27 Dec: quote carousel – aapka waqt =================
k="2026-12-27_2030_quote-aapka-waqt"
S[k+"-1"]=wrap(f'''{header(True,counter="1/4")}
<div style="margin-top:110px;font-size:80px;line-height:1.3;font-weight:600;color:#F3DCE7">बच्चे को सबसे अच्छा गिफ़्ट?</div>
<div style="margin-top:30px;font-size:160px;line-height:1.2;font-weight:700;color:{GOLD}">आपका वक़्त।</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div style="font-size:34px;font-weight:600;color:{GOLD}">स्वाइप करें &#8594;</div>{MAA(300,"heart","q1")}</div>''',PLUM)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:90px">{tag("आज सिर्फ़ 10 मिनट",False)}</div>
<div style="margin-top:50px">{ICONS["gift"]}</div>
<h2 style="margin:46px 0 0;font-size:96px;line-height:1.22;font-weight:700;color:{PLUM}">फ़ोन दूर।<br>सिर्फ़ आप और वह।</h2>
<p style="margin:26px 0 0;font-size:46px;line-height:1.4;color:{GREY}">न कोई काम, न कोई स्क्रीन। बस उसकी आँखों में देखिए, और उसकी बात सुनिए।</p>
{footer(False,right="माँ की गोद से सपनों तक")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:64px">{tag("10 मिनट में क्या करें",True)}</div>
{stack([checkrow("एक गाना, उसके लिए","लोरी हो या कोई भी गाना। आवाज़ आपकी होनी चाहिए।",True,CHECK),
        checkrow("साथ बैठकर खाना","एक निवाला आप, एक वह। हँसी भी, गंदगी भी।",True,CHECK),
        checkrow("गोद में बातें","वह जवाब न दे, फिर भी बात कीजिए। वह सब सुन रहा है।",True,CHECK)],52,64)}
{footer(True,right="माँ की गोद से सपनों तक")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ-पापा को भेजिए जो साल भर दौड़े। अब एक पल रुक जाएँ।","साल का आख़िरी संडे, सबसे क़ीमती गिफ़्ट।","कमेंट कीजिए: इस साल आपके बच्चे के साथ <b style='color:#6D1B4F'>सबसे प्यारा पल</b> कौन-सा था?",None,"माँ की गोद से सपनों तक",False,"heart","q4")

# ---- shared labels from the helpers -> Devanagari; lift tight line-heights so matras never clip ----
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
            hp=f"/home/claude/mbc/wk21hi/{name}.html"; open(hp,"w").write(fix(html))
            await pg.goto("file://"+hp); await pg.wait_for_timeout(300)
            ov=await pg.evaluate("""()=>{const c=document.body.firstElementChild;const r=c.getBoundingClientRect();let bad=[];c.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width>0&&(q.bottom>r.bottom-40||q.right>r.right-40))bad.push(e.tagName+':'+(e.textContent||'').slice(0,30))});return bad.slice(0,3)}""")
            if ov: print("OVERFLOW",name,ov)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else None))
print(len(S),"slides")
