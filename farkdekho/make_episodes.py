"""Writes episodes.json – FARK DEKHO, 30 episodes, 1-30 Jan 2027, 7:30 PM IST."""
import json, datetime, os

PAL = ['slate', 'navy', 'teal', 'plum', 'brown']
T = 'team'; S = 'solo'
E = [
 # n, slug, bad, good, beats, end_bad, end_good, share, question
 ('boss-vs-leader', 'BOSS', 'LEADER', [('rocks', 'PRESSURE'), ('gap', 'CRISIS'), ('gate', 'DEADLINE'), ('boulder', 'TARGET'), ('door', 'SUCCESS')],
  ['Boss kehta hai: *JAO.*'], ['Leader kehta hai: *CHALO.*'], 'Ye reel apne manager ko bhejo', 'Aapko kaun mila – Boss ya Leader?'),
 ('excuses-vs-results', 'EXCUSES', 'RESULTS', [('s_wall', 'REJECTION'), ('s_rocks', 'PRESSURE'), ('s_gap', 'FAILURE'), ('s_phone', 'DISTRACTION'), ('s_goal', 'RESULT')],
  ['Bahaane *aaram* dete hain.'], ['Kaam *izzat* deta hai.'], 'Us dost ko bhejo jo roz naya bahaana laata hai', 'Aapka sabse bada bahaana kya hai?'),
 ('motivation-vs-discipline', 'MOTIVATION', 'DISCIPLINE', [('s_weight', 'REPS'), ('s_rocks', 'BAD DAYS'), ('s_phone', 'DISTRACTION'), ('s_stairs', 'DAY')],
  ['Motivation *shuru* karwata hai.'], ['Discipline *poora* karwata hai.'], 'Us dost ko bhejo jo har Monday naya plan banata hai', 'Aap kis cheez mein roz discipline rakhte ho?'),
 ('average-vs-top-salesman', 'AVERAGE SALESMAN', 'TOP SALESMAN', [('s_wall', 'REJECTION'), ('s_phone', 'DISTRACTION'), ('s_gap', 'TARGET'), ('s_doors', 'ORDER')],
  ['Average salesman', '*pehle NO* pe ruk jaata hai.'], ['Top salesman', '*agle darwaze* pe jaata hai.'], 'Apni sales team ko bhejo', 'Ek order ke liye aapne sabse zyada kitne NO sune?'),
 ('manager-vs-leader', 'MANAGER', 'LEADER', [('mistake', 'MISTAKE'), ('wall', 'COMPETITION'), ('gate', 'DEADLINE'), ('credit', 'SUCCESS'), ('door', 'GOAL')],
  ['Manager *galti* dhoondhta hai.'], ['Leader *haath* badhata hai.'], 'Ye reel apni team ko bhejo', 'Galti hone par aapke manager kya karte hain?'),
 ('talker-vs-doer', 'TALKER', 'DOER', [('s_weight', 'REPS'), ('s_wall', 'REJECTION'), ('s_phone', 'DISTRACTION'), ('s_stairs', 'DAY')],
  ['Baatein *sab* karte hain.'], ['Kaam *koi-koi* karta hai.'], 'Us dost ko bhejo jo sirf plan banata hai', 'Is hafte aap kaunsa ek kaam pakka karoge?'),
 ('fear-vs-courage', 'FEAR', 'COURAGE', [('s_gap', 'RISK'), ('s_rocks', 'PRESSURE'), ('s_wall', 'REJECTION'), ('s_doors', 'YES')],
  ['Darr *wahin* rok deta hai.'], ['Himmat *raasta* bana deti hai.'], 'Us dost ko bhejo jise aaj himmat chahiye', 'Aap kis cheez se sabse zyada darte ho?'),
 ('boss-vs-leader-2', 'BOSS', 'LEADER', [('mistake', 'MISTAKE'), ('boulder', 'TARGET'), ('wall', 'COMPETITION'), ('credit', 'SUCCESS'), ('door', 'GOAL')],
  ['Boss *credit* leta hai.'], ['Leader *credit* deta hai.'], 'Ye reel apne boss ko bhejo (agar himmat hai)', 'Aapke best boss ki ek aadat kya thi?'),
 ('lazy-vs-consistent', 'LAZY', 'CONSISTENT', [('s_phone', 'DISTRACTION'), ('s_weight', 'REPS'), ('s_rocks', 'BAD DAYS'), ('s_stairs', 'DAY')],
  ['Lazy *aaj* aaram karta hai.'], ['Consistent *kal* raaj karta hai.'], 'Us dost ko bhejo jo kal se shuru karega', 'Aap kitne din se ek aadat bina rukke chala rahe ho?'),
 ('give-up-vs-keep-going', 'GIVE UP', 'KEEP GOING', [('s_wall', 'REJECTION'), ('s_gap', 'FAILURE'), ('s_rocks', 'PRESSURE'), ('s_doors', 'YES')],
  ['Haar *rukne* se hoti hai.'], ['Jeet *chalte rehne* se.'], 'Us dost ko bhejo jo aaj haar maanne wala hai', 'Kab aap haar maanne wale the, par ruke nahi?'),
 ('order-taker-vs-order-maker', 'ORDER TAKER', 'ORDER MAKER', [('s_phone', 'WAITING'), ('s_wall', 'NO BUDGET'), ('s_gap', 'COMPETITION'), ('s_doors', 'ORDER')],
  ['Order taker', '*order ka intezaar* karta hai.'], ['Order maker', '*order bana* leta hai.'], 'Apni field team ko bhejo', 'Aap order taker ho ya order maker?'),
 ('bad-senior-vs-good-senior', 'BAD SENIOR', 'GOOD SENIOR', [('mistake', 'FIRST MISTAKE'), ('gap', 'TARGET'), ('wall', 'COMPETITION'), ('gate', 'DEADLINE'), ('door', 'PROMOTION')],
  ['Bura senior *darata* hai.'], ['Achha senior *sikhaata* hai.'], 'Ye reel apne junior ko bhejo', 'Aapke career ka best senior kaun tha?'),
 ('blame-vs-responsibility', 'BLAME', 'RESPONSIBILITY', [('s_rocks', 'PROBLEMS'), ('s_wall', 'REJECTION'), ('s_gap', 'LOSS'), ('s_goal', 'GROWTH')],
  ['Blame *dusron* pe ungli uthata hai.'], ['Responsibility *khud* aage aati hai.'], 'Us dost ko bhejo jo har baar kismat ko dosh deta hai', 'Aakhri baar aapne galti kab khud maani?'),
 ('comfort-zone-vs-growth', 'COMFORT ZONE', 'GROWTH', [('s_phone', 'COMFORT'), ('s_gap', 'RISK'), ('s_wall', 'CHALLENGE'), ('s_stairs', 'LEVEL')],
  ['Comfort zone *aaram* deta hai.'], ['Growth *pehchaan* deti hai.'], 'Us dost ko bhejo jo 5 saal se wahin hai', '2027 mein aap kaunsa naya risk loge?'),
 ('boss-vs-leader-3', 'BOSS', 'LEADER', [('wall', 'COMPETITION'), ('rocks', 'PRESSURE'), ('gap', 'LOSS'), ('credit', 'SUCCESS'), ('door', 'GOAL')],
  ['Boss *peeche* se dhakelta hai.'], ['Leader *aage* se raasta banata hai.'], 'Ye reel apne manager ko bhejo', 'Leader ki kaunsi baat aapko sabse achhi lagti hai?'),
 ('overthinker-vs-action-taker', 'OVERTHINKER', 'ACTION TAKER', [('s_gap', 'RISK'), ('s_phone', 'WHAT IF?'), ('s_wall', 'REJECTION'), ('s_doors', 'YES')],
  ['Overthinker *sochta* reh jaata hai.'], ['Action taker *pahunch* jaata hai.'], 'Us dost ko bhejo jo sochta bahut hai', 'Kaunsa kaam aap sirf soch rahe ho?'),
 ('distracted-vs-focused', 'DISTRACTED', 'FOCUSED', [('s_phone', 'DISTRACTION'), ('s_weight', 'REPS'), ('s_rocks', 'NOISE'), ('s_stairs', 'DAY')],
  ['Phone *time* khaata hai.'], ['Focus *future* banata hai.'], 'Us dost ko bhejo jo din bhar reels dekhta hai', 'Aapka screen time kitna hai? Sach batana.'),
 ('fixed-vs-growth-mindset', 'FIXED MINDSET', 'GROWTH MINDSET', [('s_wall', 'FAILURE'), ('s_weight', 'LEARNING'), ('s_gap', 'CHANGE'), ('s_goal', 'SUCCESS')],
  ['Fixed mindset: *"Mujhse nahi hoga."*'], ['Growth mindset: *"Main seekh lunga."*'], 'Us dost ko bhejo jo kehta hai "mujhse nahi hoga"', 'Is saal aap kya naya seekh rahe ho?'),
 ('control-vs-trust', 'CONTROL', 'TRUST', [('gate', 'DEADLINE'), ('mistake', 'MISTAKE'), ('boulder', 'TARGET'), ('credit', 'SUCCESS'), ('door', 'GROWTH')],
  ['Control se team *darti* hai.'], ['Trust se team *udti* hai.'], 'Ye reel har team leader ko bhejo', 'Aap apni team pe kitna bharosa karte ho?'),
 ('ego-vs-learning', 'EGO', 'LEARNING', [('s_wall', 'FEEDBACK'), ('s_weight', 'PRACTICE'), ('s_gap', 'MISTAKE'), ('s_doors', 'YES')],
  ['Ego: *"Mujhe sab aata hai."*'], ['Learning: *"Aur sikhao."*'], 'Us dost ko bhejo jo feedback se chidta hai', 'Aapko mila sabse kaam ka feedback kya tha?'),
 ('shortcut-vs-hard-work', 'SHORTCUT', 'HARD WORK', [('s_gap', 'SHORTCUT'), ('s_rocks', 'PRESSURE'), ('s_weight', 'PRACTICE'), ('s_stairs', 'DAY')],
  ['Shortcut *jaldi* girata hai.'], ['Mehnat *der se*, par pakka uthati hai.'], 'Us dost ko bhejo jo shortcut dhoondhta hai', 'Kaunsa shortcut aapko mehenga pada?'),
 ('boss-vs-leader-4', 'BOSS', 'LEADER', [('gate', 'DEADLINE'), ('rocks', 'CRITICISM'), ('mistake', 'MISTAKE'), ('boulder', 'TARGET'), ('door', 'SUCCESS')],
  ['Boss *darr* paida karta hai.'], ['Leader *bharosa* paida karta hai.'], 'Ye reel apni poori team ko bhejo', 'Aapki team aapse darti hai ya aap pe bharosa karti hai?'),
 ('complainer-vs-problem-solver', 'COMPLAINER', 'PROBLEM SOLVER', [('s_rocks', 'PROBLEMS'), ('s_wall', 'NO BUDGET'), ('s_gap', 'LOSS'), ('s_goal', 'SOLUTION')],
  ['Complainer *problem* ginta hai.'], ['Problem solver *solution* dhoondhta hai.'], 'Us colleague ko bhejo jo roz shikayat karta hai', 'Aaj kaunsi problem ko aap solve karoge?'),
 ('wisher-vs-worker', 'WISHER', 'WORKER', [('s_phone', 'DREAMS'), ('s_weight', 'PRACTICE'), ('s_wall', 'REJECTION'), ('s_stairs', 'DAY')],
  ['Wisher *sapne* dekhta hai.'], ['Worker *sapne poore* karta hai.'], 'Us dost ko bhejo jiske sapne bade hain', 'Aapka 2027 ka sabse bada sapna kya hai?'),
 ('1-call-vs-100-calls', '1 CALL', '100 CALLS', [('s_wall', 'REJECTION'), ('s_phone', 'DISTRACTION'), ('s_stairs', 'CALL'), ('s_doors', 'ORDER')],
  ['Ek NO pe ruke to *haar*.'], ['Sau calls ke baad *YES* bhi aata hai.'], 'Apni sales team ko bhejo', 'Aap roz kitni calls karte ho?'),
 ('commander-vs-coach', 'COMMANDER', 'COACH', [('mistake', 'MISTAKE'), ('wall', 'COMPETITION'), ('gap', 'CRISIS'), ('credit', 'SUCCESS'), ('door', 'GOAL')],
  ['Commander *order* deta hai.'], ['Coach *taiyaar* karta hai.'], 'Ye reel apne sales manager ko bhejo', 'Aapko kisne sabse achha coach kiya?'),
 ('quitter-vs-fighter', 'QUITTER', 'FIGHTER', [('s_gap', 'FAILURE'), ('s_rocks', 'PRESSURE'), ('s_wall', 'REJECTION'), ('s_doors', 'YES')],
  ['Quitter *pehli chot* pe baith jaata hai.'], ['Fighter *har chot* ke baad uthta hai.'], 'Us dost ko bhejo jo abhi mushkil mein hai', 'Aapki zindagi ki sabse badi comeback kahani kya hai?'),
 ('kal-vs-aaj', 'KAL KARUNGA', 'AAJ SE', [('s_phone', 'DISTRACTION'), ('s_gap', 'FIRST STEP'), ('s_weight', 'PRACTICE'), ('s_stairs', 'DAY')],
  ['"Kal" kabhi *aata* nahi.'], ['"Aaj" se hi *shuru* hota hai.'], 'Us dost ko bhejo jo kehta hai "kal se pakka"', 'Kaunsa kaam aap aaj se shuru kar rahe ho?'),
 ('boss-vs-leader-5', 'BOSS', 'LEADER', [('boulder', 'TARGET'), ('gap', 'CRISIS'), ('rocks', 'PRESSURE'), ('gate', 'DEADLINE'), ('door', 'SUCCESS')],
  ['Boss ki team *kaam* karti hai.'], ['Leader ki team *dil se* kaam karti hai.'], 'Ye reel apne manager ko bhejo', 'Is mahine aapne kis leader se kya seekha?'),
 ('old-me-vs-new-me', 'OLD ME', 'NEW ME', [('s_phone', 'DISTRACTION'), ('s_weight', 'PRACTICE'), ('s_wall', 'REJECTION'), ('s_stairs', 'DAY')],
  ['30 din pehle *sochta* tha.'], ['Aaj *kar raha* hoon.'], 'Us dost ko bhejo jo aapke saath shuru karega', '30 din mein aapne kya badla?'),
]

def tag(x): return '#' + ''.join(w.capitalize() for w in x.replace('-', ' ').split())

def hashtags(bad, good, fam):
    topic = '#BossVsLeader' if bad == 'BOSS' else tag(bad + ' vs ' + good)
    rest = ['#LeadershipHindi', '#HindiMotivation', '#SalesMotivation'] if fam == 'team' else ['#HindiMotivation', '#SalesMotivation', '#SuccessMindset']
    return ' '.join(['#FarkDekho', topic] + rest)

def caption(n, bad, good, share, q, nxt, fam):
    title = f"{bad.title()} vs {good.title()}"
    follow = f"➕ Follow @marketingguru_vp – roz shaam 7:30 baje naya FARK. 30 din, 30 sabak."
    tomorrow = f"Kal #{n + 1}: {nxt}." if nxt else "Season 2 February mein aa raha hai."
    return (f"{title} – Hindi motivation, fark dekho aakhir tak 👀 (Fark Dekho #{n}/30)\n\n"
            f"{q} Comment mein batao 👇\n\n"
            f"{share} 🔁\n\n"
            f"{follow}\n{tomorrow}\n\n"
            f"25 saal field ka sach. Roz ek sabak.\n\n"
            f"{hashtags(bad, good, fam)}")

out = []
start = datetime.date(2027, 1, 1)
for i, (slug, bad, good, beats, eb, eg, share, q) in enumerate(E):
    n = i + 1; d = start + datetime.timedelta(days=i)
    fam = 'team' if beats[0][0] in ('rocks', 'gap', 'gate', 'boulder', 'wall', 'mistake', 'credit', 'door') else 'solo'
    nxt = ('%s vs %s' % (E[i + 1][1].title(), E[i + 1][2].title())) if i + 1 < len(E) else None
    ep = dict(n=n, date=d.isoformat(), day=d.strftime('%a'), slug=slug, bad=bad, good=good, family=fam, palette=PAL[i % 5],
              beats=[list(b) for b in beats], end=[eb, eg], share=share, question=q,
              caption=caption(n, bad, good, share, q, nxt, fam),
              first_comment=(f"Kal shaam 7:30 – Fark Dekho #{n + 1}: {nxt}. Follow kar lo taaki miss na ho 🔔" if nxt
                             else "Season 2 February mein. Follow kar lo taaki miss na ho 🔔"),
              yt_title=f"{bad.title()} vs {good.title()} 🔥 Fark Dekho #{n}/30 | Hindi Motivation #shorts",
              yt_tags=[(bad + ' vs ' + good).lower(), 'hindi motivation', 'leadership hindi', 'sales motivation hindi', 'fark dekho', 'motivational shorts'],
              cover_t=3.4)
    if slug == 'old-me-vs-new-me': ep['count_to'] = 30
    out.append(ep)

# New Year specials, 28-31 Dec 2026 (Vinay, 28 Dec: "Keep Fark Dekho type reel" for the empty evenings before the series)
SP = [
 ('2026-12-28', 'busy-vs-productive', 'BUSY', 'PRODUCTIVE', [('s_phone', 'SCROLLING'), ('s_rocks', 'NOISE'), ('s_weight', 'PRIORITY'), ('s_goal', 'RESULT')],
  ['Busy *thak* jaata hai.'], ['Productive *pahunch* jaata hai.'], 'Us dost ko bhejo jo hamesha "busy" rehta hai', 'Aaj ka aapka sabse zaroori kaam kya hai?', 'navy'),
 ('2026-12-29', 'resolution-vs-routine', 'RESOLUTION', 'ROUTINE', [('s_weight', 'DAY 1'), ('s_phone', 'DISTRACTION'), ('s_rocks', 'BAD DAYS'), ('s_stairs', 'DAY')],
  ['Resolution *January* mein toot jaata hai.'], ['Routine *December* tak chalta hai.'], 'Us dost ko bhejo jo har saal naya resolution leta hai', '2027 ke liye aapka ek routine kya hoga?', 'teal'),
 ('2026-12-30', 'pressure-vs-plan', 'PRESSURE', 'PLAN', [('rocks', 'PRESSURE'), ('gate', 'DEADLINE'), ('boulder', 'TARGET'), ('door', 'ACHIEVED')],
  ['Pressure se team *bhaagti* hai.'], ['Plan se team *jeetti* hai.'], 'Ye reel apne manager ko bhejo', 'January ka target aapki team kaise poora karegi?', 'plum'),
 ('2026-12-31', 'saal-badla-vs-main-badla', 'SIRF SAAL BADLA', 'MAIN BADLA', [('s_phone', 'PARTY'), ('s_gap', 'FIRST STEP'), ('s_weight', 'PRACTICE'), ('s_doors', '2027')],
  ['Sirf *saal* badalta hai.'], ['Aap badlo, to *zindagi* badalti hai.'], 'Us dost ko bhejo jiske saath 2027 jeetna hai', '2027 mein aap kya badloge?', 'brown'),
]
TOPIC = lambda b, g: '%s vs %s' % (b.title(), g.title())
for i, (d, slug, bad, good, beats, eb, eg, share, q, pal) in enumerate(SP):
    n = 91 + i; dd = datetime.date.fromisoformat(d)
    fam = 'team' if beats[0][0] in ('rocks', 'gap', 'gate', 'boulder', 'wall', 'mistake', 'credit', 'door') else 'solo'
    if i + 1 < len(SP):
        nxt_n, nxt = 92 + i, TOPIC(SP[i + 1][2], SP[i + 1][3]); kal = f"Kal shaam 7:30: {nxt}."
    else:
        nxt_n, nxt = 1, TOPIC(E[0][1], E[0][2]); kal = f"Kal 1 Jan se roz 7:30: Fark Dekho 30-din series. EP 1: {nxt}."
    title = TOPIC(bad, good)
    cap = (f"{title} – Hindi motivation, fark dekho aakhir tak 👀 (Fark Dekho New Year Special {i + 1}/4)\n\n"
           f"{q} Comment mein batao 👇\n\n{share} 🔁\n\n"
           f"➕ Follow @marketingguru_vp – roz shaam 7:30 baje naya FARK.\n{kal}\n\n"
           f"25 saal field ka sach. Roz ek sabak.\n\n{hashtags(bad, good, fam)}").replace("#SirfSaalBadlaVsMainBadla", "#NewYear2027")
    out.append(dict(n=n, special=i + 1, date=d, day=dd.strftime('%a'), slug=slug, bad=bad, good=good, family=fam, palette=pal,
        beats=[list(b) for b in beats], end=[eb, eg], share=share, question=q, caption=cap, next_n=nxt_n,
        label='FARK DEKHO  •  NEW YEAR SPECIAL %d/4  •  7:30 PM' % (i + 1),
        first_comment=(f"Kal shaam 7:30 – {nxt}. Follow kar lo taaki miss na ho 🔔" if i + 1 < len(SP)
                       else f"Kal 1 Jan se roz shaam 7:30 – Fark Dekho 30-din series. EP 1: {nxt}. Follow kar lo taaki miss na ho 🔔"),
        yt_title=f"{title} 🔥 Fark Dekho New Year Special | Hindi Motivation #shorts",
        yt_tags=[title.lower(), 'hindi motivation', 'new year motivation', 'sales motivation hindi', 'fark dekho', 'motivational shorts'],
        cover_t=3.4))
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes.json')
json.dump(out, open(P + '.tmp', 'w'), ensure_ascii=False, indent=1); os.replace(P + '.tmp', P)
print(len(out), 'episodes', out[0]['date'], '->', out[-1]['date'])
