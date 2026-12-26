"""Mera Bachcha 28 Dec 2026 - 3 Jan 2027 (Devanagari). Template: posts/mb-week-2026-12-21-hi/build.py
(which reuses the helpers of posts/mb-week-2026-12-21/build.py)."""
import os, re, sys, asyncio
R='/home/claude/marketingguru-reels/posts/'
src=open(R+'mb-week-2026-12-21-hi/build.py').read()
exec(src[:src.index('\nS={}\n')])
OUT="/home/claude/mbc/wk28/out"; os.makedirs(OUT,exist_ok=True)

def crow(t,s,onplum=True,icon=None,ts=46,ss=33):
    tc="#FFFFFF" if onplum else PLUM; sc="#F3DCE7" if onplum else GREY
    ic=icon or CHECK
    return f'<div style="display:flex;gap:26px;align-items:flex-start"><div style="flex:none;margin-top:6px">{ic}</div><div><div style="font-size:{ts}px;font-weight:700;color:{tc};line-height:1.25">{t}</div><div style="margin-top:8px;font-size:{ss}px;color:{sc};line-height:1.45">{s}</div></div></div>'
def alerts(items,fs=34):
    return "".join(f'<div style="display:flex;gap:26px;align-items:center;background:#FFFFFF;border-radius:24px;padding:18px 30px"><div style="flex:none">{ALERT}</div><div style="font-size:{fs}px;line-height:1.35;font-weight:600;color:{INK}">{a}</div></div>' for a in items)
def tipcard(k,label,text,onplum=True):
    f,n,q,h,pos=EXP[k]
    return f'<div style="margin-top:34px;background:#FFFFFF;border-radius:28px;padding:28px 36px;display:flex;gap:24px;align-items:flex-start"><img src="{IMG}{f}" style="flex:none;width:96px;height:96px;border-radius:999px;object-fit:cover;object-position:{pos};border:4px solid {GOLD}"><div><div style="font-size:26px;font-weight:700;color:{PLUM}">{n} {label} &#183; MSc Food &amp; Nutrition</div><div style="margin-top:8px;font-size:31px;line-height:1.5;color:{INK}">{text}</div></div></div>'

ICONS["bubble"]=ICONS["bubble"].replace('font-family="Outfit, sans-serif" font-size="36" font-weight="700" fill="'+GOLD+'">Maa!','font-family="NotoDeva, sans-serif" font-size="40" font-weight="700" fill="'+GOLD+'">माँ!')
assert 'माँ!' in ICONS['bubble']
S={}
# ================= MON 28 Dec: Parvarish Lab – kam khana (Prerna) =================
k="2026-12-28_2030_parvarish-kam-khana"
f,n,q,h,pos=EXP["prerna"]
S[k+"-1"]=wrap(f'''<div style="display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:14px">{MARK(PLUM)}<div style="font-size:36px;font-weight:500;color:{PLUM};letter-spacing:-1px">mera bachcha</div></div><div style="background:{PLUM};color:{GOLD};border-radius:999px;padding:12px 28px;font-size:28px;font-weight:700">परवरिश लैब &#183; सवाल</div></div>
<div style="margin-top:50px;font-size:34px;font-weight:700;color:{PLUM}">एक माँ ने पूछा</div>
<h1 style="margin:14px 0 0;font-size:70px;line-height:1.3;font-weight:700;color:{PLUM}">&#8220;मेरी डेढ़ साल की बेटी आजकल बहुत कम खाती है।<br><span style="background:{PLUM};color:{GOLD};padding:0 14px;border-radius:12px">क्या ज़बरदस्ती खिलाऊँ?&#8221;</span></h1>
<div style="margin-top:auto;position:relative;height:560px;display:flex;justify-content:flex-end;align-items:flex-end">
<div style="width:470px;height:550px;border-radius:235px 235px 40px 40px;background:{CREAM};overflow:hidden;border:8px solid #FFFFFF;box-sizing:border-box"><img src="{IMG}{f}" style="width:100%;height:100%;object-fit:cover;object-position:center top;display:block"></div>
<div style="position:absolute;left:0;bottom:150px;background:#FFFFFF;border-radius:20px;padding:22px 30px;box-shadow:0 8px 30px rgba(109,27,79,0.15)"><div style="font-size:26px;color:{GREY}">जवाब दें</div><div style="font-size:38px;font-weight:700;color:{PLUM}">{n}</div><div style="font-size:24px;color:{GREY}">{q}</div><div style="margin-top:4px;font-size:24px;font-weight:600;color:{PLUM}">{h}</div></div>
<div style="position:absolute;left:0;bottom:30px;font-size:34px;font-weight:600;color:{PLUM}">स्वाइप करें &#8594;</div>
</div>''',GOLD)
S[k+"-2"]=wrap(f'''{header(False,counter="2/5")}
<div style="margin-top:56px">{tag("जवाब",False)}</div>
{h1("ज़बरदस्ती नहीं। 1 साल के बाद भूख कम होना नॉर्मल है।",PLUM,72,36)}
{sub("पहले साल के बाद बढ़ने की रफ़्तार धीमी हो जाती है, इसलिए बच्चे को पहले जितना खाना नहीं चाहिए। आज कम, कल ज़्यादा: यह भी नॉर्मल है।",GREY,38)}
<div style="margin-top:40px;background:{PLUM};border-radius:32px;padding:34px 42px"><div style="font-size:32px;font-weight:700;color:{GOLD}">ज़बरदस्ती से क्या होता है?</div><div style="margin-top:12px;font-size:38px;line-height:1.45;color:#FFFFFF">दबाव या डाँट से बच्चा उन चीज़ों से भी <b style="color:{GOLD}">चिढ़ने लगता है</b> जो उसे पसंद आ सकती थीं।</div></div>
{footer(False,right="स्रोत: AAP (HealthyChildren.org)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/5")}
<div style="margin-top:56px">{tag("क्या करें: 4 आसान तरीक़े",True)}</div>
{stack([crow("तय समय पर खाना","दिन में 3 खाने और 2 नाश्ते। बीच-बीच में कुछ न कुछ नहीं।",True,None,52,37),
        crow("थोड़ा परोसिए","छोटा हिस्सा दीजिए। और माँगे, तो फिर दीजिए।",True,None,52,37),
        crow("नई चीज़, बार-बार","कोई चीज़ 10 या ज़्यादा बार चखने के बाद पसंद आती है।",True,None,52,37),
        crow("साथ बैठकर, फ़ोन-टीवी बंद","परिवार के साथ खाना देखकर बच्चा भी खाना सीखता है।",True,None,52,37)],52,60)}
{footer(True,right="स्रोत: AAP (HealthyChildren.org)")}''',PLUM)
S[k+"-4"]=wrap(f'''{header(True,counter="4/5")}
<div style="margin-top:56px">{tag("Dt. Prerna की टिप",True)}</div>
{h1("एक दिन नहीं, पूरा हफ़्ता देखिए।",'#FFFFFF',76,36)}
{sub(f"अलग-अलग घर का खाना मिलता रहे, तो बच्चे का खाना <span style='color:{GOLD};font-weight:600'>कुछ दिनों में अपने आप संतुलित</span> हो जाता है।","#F3DCE7",38,22)}
{tipcard("prerna","की टिप","भूख और पेट भरने के इशारे पढ़िए। मुँह फेरना, प्लेट धकेलना, होंठ बंद करना: मतलब बस। फिर एक निवाला और नहीं।")}
<div style="margin-top:28px;font-size:31px;color:#F3DCE7;line-height:1.5">वज़न न बढ़े या बच्चा बीमार लगे, तो डॉक्टर को दिखाएँ।<br>{DR}</div>
{footer(True,right="स्रोत: AAP, WHO (responsive feeding)")}''',PLUM)
S[k+"-5"]=share_slide("5/5","उस माँ को भेजिए जो हर निवाले के पीछे भागती है।","थोड़ा भरोसा, थोड़ा सब्र।","कमेंट कीजिए: आपका बच्चा कौन-सी चीज़ <b style='color:#6D1B4F'>सबसे प्यार से</b> खाता है?","prerna","स्रोत: AAP, WHO",False,"spoon","p5")

# ================= TUE 29 Dec: Kitna aur Kab – angithi/heater (Nisha) =================
k="2026-12-29_2030_angithi-heater-kab"
S[k+"-1"]=wrap(f'''{header(True,pill="कितना और कब")}
<div style="display:flex;justify-content:center;margin-top:60px;transform:scale(1.25);transform-origin:top center;margin-bottom:60px">{ICONS["flame"]}</div>
<div style="margin-top:40px;font-size:34px;font-weight:600;color:{GOLD};text-align:center">सर्दी की सेफ़्टी</div>
<h1 style="margin:16px 0 0;font-size:112px;line-height:1.22;font-weight:700;color:#FFFFFF;text-align:center">अंगीठी, हीटर<br><span style="color:{GOLD}">और बच्चा</span></h1>
<p style="margin:30px auto 0;max-width:880px;font-size:42px;line-height:1.45;color:#F3DCE7;text-align:center">गरमी ज़रूरी है, पर सही तरीक़े से। आज रात सोने से पहले यह पढ़ लीजिए।</p>
{swipe("सेव करें, काम आएगा")}''',PLUM)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:56px">{tag("बंद कमरा + अंगीठी = ख़तरा",False)}</div>
{h1("कोयला, लकड़ी या अंगीठी जलने से कार्बन मोनोऑक्साइड गैस बनती है।",PLUM,72,40)}
{sub("यह गैस न दिखती है, न इसकी गंध आती है। बंद कमरे में यह चुपचाप भर जाती है, और छोटे बच्चे पर इसका असर जल्दी होता है।",GREY,38)}
<div style="margin-top:56px;display:flex;flex-direction:column;gap:40px">
{crow("बंद कमरे में अंगीठी जलाकर कभी न सोएँ","सोने से पहले अंगीठी बुझाकर कमरे से बाहर रखिए।",False,CROSSP,46,36)}
{crow("गैस चूल्हा या गाड़ी, घर गरम करने के लिए नहीं","ये चीज़ें कमरा गरम करने के लिए बनी ही नहीं हैं।",False,CROSSP,46,36)}
</div>
{footer(False,right="स्रोत: AAP (HealthyChildren.org, Carbon Monoxide)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:56px">{tag("हीटर हो तो: कब और कैसे",True)}</div>
{stack([crow("बच्चे की पहुँच से दूर","हीटर या अंगीठी के आगे जाली लगाइए, ताकि बच्चा हाथ न लगा सके।",True,None,50,37),
        crow("गैस या केरोसिन हीटर: हवा का रास्ता खुला","ऐसे हीटर में धुआँ निकलने का सही इंतज़ाम ज़रूरी है।",True,None,50,37),
        crow("पास बैठकर, अकेला नहीं","हीटर जल रहा हो, तो बच्चे को कमरे में अकेला मत छोड़िए।",True,None,50,37)],52,64)}
<div style="margin-top:56px;font-size:35px;color:#F3DCE7;line-height:1.5">कमरे में किसी को अचानक चक्कर या बेचैनी हो, तो सबको तुरंत खुली हवा में ले जाइए और <b style="color:{GOLD}">112</b> पर कॉल कीजिए।</div>
{footer(True,right="स्रोत: AAP (HealthyChildren.org)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ को भेजिए जिसके घर इस सर्दी में अंगीठी जलती है।","गरमी भी, सेफ़्टी भी।","कमेंट कीजिए: आप बच्चे का कमरा <b style='color:#6D1B4F'>कैसे गरम</b> रखती हैं?","nisha","स्रोत: AAP",False,"heart","h4")

# ================= WED 30 Dec: Dadi vs Doctor – party (Priyanka) =================
k="2026-12-30_2030_dadi-doctor-party"
S[k+"-1"]=wrap(f'''{header(True,pill="दादी बनाम डॉक्टर")}
<div style="margin-top:80px;font-size:34px;font-weight:600;color:{GOLD}">नए साल की पार्टी की 3 बातें</div>
<h1 style="margin:18px 0 0;font-size:112px;line-height:1.22;font-weight:700;color:#FFFFFF">&#8220;थोड़ा सा चखा दो,<br><span style="color:{GOLD}">क्या होगा?&#8221;</span></h1>
<p style="margin:36px 0 0;font-size:44px;line-height:1.45;color:#F3DCE7">पार्टी में हर कोई बच्चे को कुछ खिलाना चाहता है। प्यार से, पर समझकर। एक बात में दादी बिल्कुल सही हैं।</p>
<div style="margin-top:56px;display:flex;gap:28px">
<div style="flex:1;border:4px solid {GOLD};border-radius:32px;padding:32px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{GOLD};line-height:1.2">2</div><div style="font-size:38px;font-weight:600;color:#FFFFFF;line-height:1.3">अब बदल<br>गई हैं</div></div>
<div style="flex:1;background:{GOLD};border-radius:32px;padding:36px;display:flex;align-items:center;gap:22px"><div style="font-size:96px;font-weight:800;color:{PLUM};line-height:1.2">1</div><div style="font-size:38px;font-weight:600;color:{PLUM};line-height:1.3">सही थीं<br>दादी</div></div></div>
{swipe("प्यार से, इज़्ज़त से")}''',PLUM)
S[k+"-2"]=mythslide("2/5","ठंड है, थोड़ी चाय पिला दो, गरमी आएगी।","छोटे बच्चे को चाय-कॉफ़ी नहीं।","इनमें कैफ़ीन होता है। इससे बच्चे की नींद ख़राब होती है, चिड़चिड़ापन और सिरदर्द हो सकता है।","स्रोत: AAP (HealthyChildren.org)")
S[k+"-3"]=mythslide("3/5","पार्टी है, एक घूँट कोल्ड ड्रिंक से क्या होगा?","2 साल से पहले ऊपर से चीनी बिल्कुल नहीं।","कोल्ड ड्रिंक, पैकेट जूस, मीठा शरबत: इनसे दाँत ख़राब होते हैं और आगे वज़न की दिक़्क़त बढ़ती है। पानी सबसे अच्छा।","स्रोत: AAP (HealthyChildren.org)")
S[k+"-4"]=wrap(f'''{header(True,counter="4/5")}
<div style="margin-top:64px">{tag("सही थीं दादी",True)}</div>
<div style="margin-top:50px">{ICONS["bowl"]}</div>
<h2 style="margin:44px 0 0;font-size:84px;line-height:1.25;font-weight:700;color:#FFFFFF">&#8220;मेवे पीसकर खिलाओ, साबुत नहीं।&#8221;</h2>
<p style="margin:30px 0 0;font-size:40px;line-height:1.45;color:#F3DCE7">साबुत मेवे छोटे बच्चे के गले में फँस सकते हैं। AAP कहता है: ऐसी चीज़ें <span style="color:{GOLD};font-weight:600">4 साल या उससे बड़ी उम्र तक</span> न दें। बारीक पिसे मेवे खाने में मिलाइए।</p>
{footer(True,right="स्रोत: AAP (HealthyChildren.org, Choking Prevention)")}''',PLUM)
S[k+"-5"]=share_slide("5/5","पार्टी से पहले यह पोस्ट फ़ैमिली ग्रुप में भेजिए।","प्यार भी, सेफ़्टी भी।","कमेंट कीजिए: पार्टी में आपके बच्चे को सबसे पहले <b style='color:#6D1B4F'>क्या चखाया</b> जाता है?","priyanka","स्रोत: AAP",False,"heart","w5")

# ================= THU 31 Dec: Maa ka Plate – Part 4 nashta (Vijaylaxmi) =================
k="2026-12-31_2030_maa-ki-thaali-4-nashta"
S[k+"-1"]=photo_hook("vijaylaxmi.jpg","center 18%","Dt. Vijaylaxmi","माँ की थाली &#183; पार्ट 4",f"सबका नाश्ता बना दिया।<br><span style='color:{GOLD}'>आपका, माँ?</span>","दूध पिलाने वाली माँ के लिए सर्दी के 3 गरम नाश्ते।",size=72)
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:56px">{tag("माँ की थाली &#183; पार्ट 4",False)}</div>
{h1("आपको थोड़ा ज़्यादा खाना चाहिए, कम नहीं।",PLUM,74,36)}
{sub("दूध पिलाने वाली माँ को पहले 6 महीने रोज़ लगभग <b style='color:#6D1B4F'>600 कैलोरी और 13.6 g प्रोटीन</b> ज़्यादा चाहिए। यह मिठाई से नहीं, पौष्टिक खाने से आए।",GREY,38)}
<div style="margin-top:40px;background:{PLUM};border-radius:32px;padding:34px 42px"><div style="font-size:32px;font-weight:700;color:{GOLD}">हर नाश्ते में 3 चीज़ें</div><div style="margin-top:12px;font-size:40px;line-height:1.45;color:#FFFFFF;font-weight:600">प्रोटीन + साबुत अनाज या मिलेट + सब्ज़ी या फल</div></div>
<div style="margin-top:26px;font-size:32px;color:{INK};line-height:1.45;background:#FFFFFF;border-radius:24px;padding:20px 30px">और भरपूर पानी: <b style="color:{PLUM}">दिन में 2 लीटर से ज़्यादा।</b></div>
{footer(False,right="स्रोत: ICMR-NIN Dietary Guidelines (2024)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:56px">{tag("सर्दी के 3 गरम नाश्ते",True)}</div>
{stack([crow("मूँग दाल या बेसन का चीला + दही","घोल में पालक या मेथी डालिए। प्रोटीन भी, हरी सब्ज़ी भी।",True,None,54,39),
        crow("सब्ज़ी वाला दलिया + भुनी मूँगफली","गाजर, मटर डालिए। देर तक पेट भरा रहेगा।",True,None,54,39),
        crow("रागी या बाजरे की रोटी + पनीर या अंडा","साथ में एक मौसमी फल: अमरूद या संतरा।",True,None,54,39)],60,70)}
<div style="margin-top:64px;font-size:36px;color:#F3DCE7;line-height:1.5">रात की फ़ीड के बाद सुबह भूखे पेट सिर्फ़ चाय नहीं। पहले कुछ खाइए।</div>
{footer(True,right="स्रोत: ICMR-NIN (2024), UNICEF")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ को भेजिए जो सबको नाश्ता कराकर ख़ुद भूखी रह जाती है।","नए साल का पहला वादा: माँ का नाश्ता भी।","कमेंट कीजिए: आपका सर्दी का <b style='color:#6D1B4F'>पसंदीदा नाश्ता</b> कौन-सा है?","vijaylaxmi","स्रोत: ICMR-NIN, UNICEF",False,"heart","m4")

# ================= FRI 1 Jan: Ek Maa Ki Diary – pehla saal (Priyanka tip) =================
k="2027-01-01_2030_diary-pehla-saal"
S[k+"-1"]=wrap(f'''{header(True,pill="एक माँ की डायरी")}
<div style="display:flex;justify-content:center;margin-top:60px">{MAA(380,"heart","d1")}</div>
<h1 style="margin:50px 0 0;font-size:100px;line-height:1.22;font-weight:700;color:#FFFFFF;text-align:center">नया साल।<br><span style="color:{GOLD}">उसका पहला जन्मदिन।</span></h1>
<p style="margin:28px auto 0;max-width:880px;font-size:42px;line-height:1.45;color:#F3DCE7;text-align:center">एक साल पहले वह मेरी गोद में आई थी। आज वह मेरी उँगली पकड़कर खड़ी है।</p>
{swipe("एक साल, एक डायरी")}''',PLUM)
dia=[("पहला महीना","moon","रातें जागती थीं।","हर दो घंटे में दूध। मैं थकी थी, पर उसकी छोटी-सी मुट्ठी मेरी उँगली नहीं छोड़ती थी।"),
     ("छठा महीना","bowl","पहला निवाला।","मसली हुई दाल। आधी मुँह में, आधी चेहरे पर। और हम सब हँसते रहे।"),
     ("आज","gift","वह हमारी थाली की ओर हाथ बढ़ाती है।","दादी बोलीं: अब यह भी हमारे साथ खाएगी। मैंने सोचा: क्या यह सही है?")]
for i,(lab,ic,big,s2) in enumerate(dia,start=2):
    S[f"{k}-{i}"]=wrap(f'''{header(False,counter=f"{i}/6")}
<div style="margin-top:90px">{tag(lab,False)}</div>
<div style="margin-top:50px">{ICONS[ic]}</div>
<h2 style="margin:46px 0 0;font-size:84px;line-height:1.25;font-weight:700;color:{PLUM}">{big}</h2>
<p style="margin:24px 0 0;font-size:48px;line-height:1.45;color:{GREY}">{s2}</p>
{footer(False,right="एक माँ की डायरी")}''',BLUSH)
S[k+"-5"]=wrap(f'''{header(True,counter="5/6")}
<div style="margin-top:56px">{tag("आज की साइंस",True)}</div>
{h1("1 साल के बाद: परिवार की थाली, बच्चे के हिसाब से।",'#FFFFFF',68,36)}
{sub(f"वही दाल, रोटी, सब्ज़ी। बस <span style='color:{GOLD};font-weight:600'>मसली हुई या छोटे नरम टुकड़ों</span> में, हल्के मसाले के साथ।","#F3DCE7",38,22)}
{tipcard("priyanka","की टिप","दिन में 3 खाने और 2 नाश्ते। साबुत अंगूर, साबुत मेवे जैसी गोल-सख़्त चीज़ें नहीं। माँ का दूध 2 साल या उससे आगे तक जारी रखिए।")}
<div style="margin-top:26px;font-size:30px;color:#F3DCE7;line-height:1.4">{DR}</div>
{footer(True,right="स्रोत: AAP (HealthyChildren.org), WHO")}''',PLUM)
S[k+"-6"]=share_slide("6/6","उस माँ को भेजिए जिसका बच्चा इस साल 1 साल का हुआ।","पहला साल पूरा। आप भी जीत गईं।","कमेंट कीजिए: आपके बच्चे के <b style='color:#6D1B4F'>पहले साल</b> की सबसे प्यारी याद?","priyanka","स्रोत: AAP, WHO",False,"heart","d6")

# ================= SAT 2 Jan: Warning Signs – newborn jaundice (Prerna) =================
k="2027-01-02_2030_peeliya-warning"
S[k+"-1"]=wrap(f'''{header(True,pill="ख़तरे के संकेत")}
<div style="margin-top:70px">{ICONS["eyes"]}</div>
<h1 style="margin:46px 0 0;font-size:88px;line-height:1.22;font-weight:700;color:#FFFFFF">नवजात में पीलिया:<br><span style="color:{GOLD}">ये संकेत दिखें तो तुरंत डॉक्टर।</span></h1>
<p style="margin:30px 0 0;font-size:42px;line-height:1.45;color:#F3DCE7">ज़्यादातर बच्चों में पहले कुछ दिनों में हल्का पीलिया होता है। पर कब देर नहीं करनी है, यह जानिए।</p>
{swipe("सेव करें, ज़रूरत पर काम आएगा")}''',PLUM)
signs=["पीलापन बढ़ता जा रहा है","पेट, बाँहें या पैर भी पीले दिख रहे हैं","आँखों का सफ़ेद हिस्सा पीला है","बेबी को जगाना मुश्किल, बहुत चिड़चिड़ा, या ठीक से दूध नहीं पी रहा","जन्म के पहले 24 घंटे में ही पीलिया दिखे","माँ का दूध पीने वाले बेबी में 4 हफ़्ते से ज़्यादा रहे"]
S[k+"-2"]=wrap(f'''{header(False,counter="2/4")}
<div style="margin-top:50px">{tag("तुरंत डॉक्टर को दिखाएँ",False)}</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:22px">{alerts(signs,40)}</div>
{footer(False,right="स्रोत: AAP (HealthyChildren.org, Jaundice)")}''',BLUSH)
S[k+"-3"]=wrap(f'''{header(True,counter="3/4")}
<div style="margin-top:56px">{tag("दादी कहती हैं: धूप में लिटा दो",True)}</div>
{stack([crow("धूप इलाज नहीं है","बेबी को धूप में लिटाना पीलिया का सुरक्षित इलाज नहीं। डॉक्टर ख़ून की जाँच से तय करते हैं।",True,CROSS,50,37),
        crow("बार-बार दूध पिलाइए","पहले कुछ दिन, दिन में कम से कम 8 से 12 बार माँ का दूध। इससे पीलिया कम रखने में मदद मिलती है।",True,None,50,37),
        crow("दिन की रोशनी में देखिए","पीलापन दिन की रोशनी में सबसे साफ़ दिखता है।",True,None,50,37)],50,60)}
<div style="margin-top:50px;font-size:35px;color:#F3DCE7;line-height:1.5">{DR}</div>
{footer(True,right="स्रोत: AAP (HealthyChildren.org, Jaundice)")}''',PLUM)
S[k+"-4"]=share_slide("4/4","उस माँ को भेजिए जिसके घर नन्हा मेहमान आने वाला है।","पहले हफ़्ते की सबसे ज़रूरी जानकारी।","कमेंट कीजिए: क्या आपके बेबी को भी <b style='color:#6D1B4F'>जन्म के बाद पीलिया</b> हुआ था?","prerna","स्रोत: AAP",False,"heart","j4")

# ================= SUN 3 Jan: quote – pehla school =================
k="2027-01-03_2030_quote-pehla-school"
S[k+"-1"]=wrap(f'''{header(True,counter="1/3")}
<div style="margin-top:80px">{tag("3 जनवरी &#183; सावित्रीबाई फुले जयंती",True)}</div>
<div style="margin-top:60px;font-size:96px;line-height:1.3;font-weight:600;color:#F3DCE7">माँ की गोद,</div>
<div style="margin-top:10px;font-size:124px;line-height:1.25;font-weight:700;color:{GOLD}">बच्चे का पहला स्कूल।</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div style="font-size:34px;font-weight:600;color:{GOLD}">स्वाइप करें &#8594;</div>{MAA(300,"heart","q1")}</div>''',PLUM)
S[k+"-2"]=wrap(f'''{header(False,counter="2/3")}
<div style="margin-top:90px">{tag("आज सिर्फ़ 10 मिनट",False)}</div>
<div style="margin-top:50px">{ICONS["bubble"]}</div>
<h2 style="margin:46px 0 0;font-size:88px;line-height:1.25;font-weight:700;color:{PLUM}">आज कोई किताब नहीं चाहिए।<br>बस आपकी आवाज़।</h2>
<p style="margin:26px 0 0;font-size:44px;line-height:1.45;color:{GREY}">चीज़ों के नाम बताइए, गिनती गाइए, और उसकी हर तोतली &#8220;बात&#8221; का जवाब दीजिए।</p>
{footer(False,right="माँ की गोद से सपनों तक")}''',BLUSH)
S[k+"-3"]=share_slide("3/3","उस माँ को भेजिए जो अपने बच्चे की पहली टीचर है।","नए साल का पहला संडे, पहली क्लास घर पर।","कमेंट कीजिए: आपके बच्चे ने <b style='color:#6D1B4F'>पहला शब्द</b> कौन-सा बोला था?",None,"माँ की गोद से सपनों तक",False,"heart","q3")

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
            hp=f"/home/claude/mbc/wk28/{name}.html"; open(hp,"w").write(fix(html))
            await pg.goto("file://"+hp); await pg.wait_for_timeout(300)
            ov=await pg.evaluate("""()=>{const c=document.body.firstElementChild;const r=c.getBoundingClientRect();let bad=[];c.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width>0&&(q.bottom>r.bottom-40||q.right>r.right-40))bad.push(e.tagName+':'+(e.textContent||'').slice(0,30))});return bad.slice(0,3)}""")
            if ov: print("OVERFLOW",name,ov)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
if __name__=="__main__" or True:
    asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else None))
    print(len(S),"slides")
