"""Bharat AI on-screen text: Hindi words in Devanagari, English words in English. HarfBuzz shaping for Skia."""
import functools, uharfbuzz as hb
D = {
'FARK DEKHO': 'फ़र्क देखो', 'SCHOOL': 'SCHOOL', 'COLLEGE': 'COLLEGE', 'NAUKRI': 'नौकरी', 'GHAR': 'घर',
'"MAINE SAB': '"मैंने सब', 'AKELE': 'अकेले', ' KIYA."': ' किया।"', 'SACH MEIN ': 'सच में ', 'AKELE?': 'अकेले?', '"SELF-MADE!"': '"SELF-MADE!"',
'RUKO.': 'रुको।', 'NEECHE DEKHO.': 'नीचे देखो।', 'HAR KADAM KE NEECHE': 'हर कदम के नीचे', 'PAPA THE.': 'पापा थे।', 'WOH THAK GAYE.': 'वो थक गए।', 'BATAYA NAHI.': 'बताया नहीं।',
'AB ': 'अब ', 'TUMHARI BAARI.': 'तुम्हारी बारी।', 'PAPA KO BHEJO. ABHI.': 'पापा को भेजो। अभी।',
'KAUN PEHLE': 'कौन पहले', 'PAHUNCHEGA?': 'पहुँचेगा?', 'LAAL': 'लाल', ' YA ': ' या ', 'SAFED?': 'सफ़ेद?', 'AB POORA DEKHO': 'अब पूरा देखो', 'BUSY THA.': 'BUSY था।', 'BADHA NAHI.': 'बढ़ा नहीं।',
'BHAAGNA ': 'भागना ', 'AUR ': 'और ', 'BADHNA': 'बढ़ना', 'EK BAAT NAHI HAI.': 'एक बात नहीं है।', 'US "BUSY" DOST KO BHEJO': 'उस "BUSY" दोस्त को भेजो',
'MAA ROZ EK': 'माँ रोज़ एक', 'JHOOTH ': 'झूठ ', 'BOLTI THI.': 'बोलती थी।', 'JHOOTH #1': 'झूठ #1', 'JHOOTH #2': 'झूठ #2', 'JHOOTH #3': 'झूठ #3',
'"Mujhe bhookh nahi hai."': '"मुझे भूख नहीं है।"', '"Mujhe thand nahi lagti."': '"मुझे ठंड नहीं लगती।"', '"Main thaki nahi hoon."': '"मैं थकी नहीं हूँ।"', 'SAALON BAAD...': 'सालों बाद...',
'WAHI JHOOTH': 'वही झूठ', 'AAJ BETI NE BOLA.': 'आज बेटी ने बोला।', '"Maa, mujhe bhookh nahi hai."': '"माँ, मुझे भूख नहीं है।"', 'MAA KA KARZ NAHI,': 'माँ का कर्ज़ नहीं,', 'PYAAR LAUTAO.': 'प्यार लौटाओ।', 'MAA KO BHEJO. BAS AISE HI.': 'माँ को भेजो। बस ऐसे ही।',
'NAHI HOGA': 'नहीं होगा', 'LOG HASENGE': 'लोग हँसेंगे', 'UMAR NIKAL GAYI': 'उम्र निकल गई', 'LADKI HO': 'लड़की हो', 'LOG KYA KAHENGE': 'लोग क्या कहेंगे',
'LOGON NE USPAR': 'लोगों ने उस पर', 'PATTHAR ': 'पत्थर ', 'PHENKE.': 'फेंके।', 'WOH RUKI NAHI.': 'वो रुकी नहीं।', 'AUR BADE ': 'और बड़े ', 'PATTHAR.': 'पत्थर।', 'PATTHAR UNKE.': 'पत्थर उनके।', 'SEEDHI USKI.': 'सीढ़ी उसकी।', 'AB USPE AUR BHI': 'अब उस पर और भी', 'CHADHENGE.': 'चढ़ेंगे।', 'JISSE LOG ROKTE HAIN, USE BHEJO': 'जिसे लोग रोकते हैं, उसे भेजो',
'GALTI MERI BHI THI': 'गलती मेरी भी थी', 'MERI BHI': 'मेरी भी', '"TUM HAMESHA...!"': '"तुम हमेशा...!"', '"TUM KABHI NAHI...!"': '"तुम कभी नहीं...!"', '"GALTI TUMHARI HAI!"': '"गलती तुम्हारी है!"', '"NAHI, TUMHARI!!"': '"नहीं, तुम्हारी!!"',
'JITNA ': 'जितना ', 'CHILLAYE': 'चिल्लाए', 'UTNA DOOR GAYE.': 'उतना दूर गए।', 'DOOR...': 'दूर...', 'EGO JEET GAYA.': 'EGO जीत गया।', 'RISHTA HAAR GAYA.': 'रिश्ता हार गया।', 'PHIR KISI NE': 'फिर किसी ने', 'PEHLE BOLA.': 'पहले बोला।', 'SORRY CHHOTA NAHI,': 'SORRY छोटा नहीं,', 'PUL ': 'पुल ', 'BANATA HAI.': 'बनाता है।', 'JISSE BAAT BAND HAI, USE BHEJO': 'जिससे बात बंद है, उसे भेजो',
'THODA ADJUST KARO': 'थोड़ा ADJUST करो', 'CHUP RAHO': 'चुप रहो', 'SAB KARTE HAIN': 'सब करते हैं', '"HAAN" BOL DO': '"हाँ" बोल दो', 'HAR "HAAN" PE': 'हर "हाँ" पे', 'THODA AUR JHUKE.': 'थोड़ा और झुके।', 'SABKO ': 'सबको ', 'KHUSH ': 'खुश ', 'RAKHA.': 'रखा।', 'KHUD ': 'खुद ', 'GAYAB': 'गायब', ' HO GAYE.': ' हो गए।', '"NAHI."': '"नहीं।"', 'NAHI BOLNA BADTAMEEZI NAHI,': 'नहीं बोलना बदतमीज़ी नहीं,', 'SELF-RESPECT HAI.': 'SELF-RESPECT है।', 'JO SABKO "HAAN" BOLTA HAI, USE BHEJO': 'जो सबको "हाँ" बोलता है, उसे भेजो',
}
MISS = set()
def tr(s):
    if s in D: return D[s]
    if s.startswith(('TEZ   ', 'SAHI   ')):
        for a, b in (('TEZ', 'तेज़'), ('SAHI', 'सही'), ('WAHIN KA WAHIN', 'वहीं का वहीं'), ('PAHUNCH GAYA', 'पहुँच गया')): s = s.replace(a, b)
        return s
    if s not in MISS and s != '@bharat_ai3110' and s != '3... 2... 1...' : MISS.add(s); print('UNTRANSLATED', repr(s))
    return s
@functools.lru_cache(None)
def _face(path): return hb.Face(hb.Blob.from_file_path(path))
@functools.lru_cache(8192)
def _sh(s, path):
    b = hb.Buffer(); b.add_str(s); b.guess_segment_properties(); return b
def shape(s, path, size):
    f = _face(path); u = size / f.upem; g = []; pos = []; x = 0
    import re   # split Devanagari and Latin runs so each is shaped in its own script
    for run in re.findall(r'[\u0900-\u097F\u200c\u200d]+|[^\u0900-\u097F\u200c\u200d]+', s):
        b = hb.Buffer(); b.add_str(run); b.guess_segment_properties(); hb.shape(hb.Font(f), b)
        for i, q in zip(b.glyph_infos, b.glyph_positions):
            g.append(i.codepoint); pos.append((x + q.x_offset * u, -q.y_offset * u)); x += q.x_advance * u
    return g, pos, x
