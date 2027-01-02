"""LinkedIn week 4-10 Jan 2027 builder (Pop Formula look, English only).
python3 build.py [OUTDIR]   (default: this folder). Needs playwright + the woff2 fonts and cut/ PNGs in this folder."""
import asyncio, math, os, sys
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
LIME, PINK, ORANGE, BLUE, HOT = '#E2E520', '#EE1E96', '#B85422', '#2B3FD6', '#D60078'

CSS = """
@font-face{font-family:Bowl;src:url(BowlbyOne.woff2)}
@font-face{font-family:Kalam;src:url(Kalam-Bold.woff2)}
@font-face{font-family:Baloo;src:url(baloo-2-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:Baloo;src:url(baloo-2-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Baloo;src:url(baloo-2-latin-800-normal.woff2);font-weight:800}
html,body{margin:0}
.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--bg)}
.grain{position:absolute;inset:0;background:url(grain.png) repeat;z-index:50;pointer-events:none}
.logo{position:absolute;left:56px;top:40px;width:100px;z-index:40}
.pg{position:absolute;right:52px;top:44px;font-family:Kalam;font-size:38px;color:var(--ink);z-index:40}
.foot{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-family:Baloo;font-weight:600;font-size:27px;color:var(--ink);z-index:40}
.hand{font-family:Kalam;font-size:46px;line-height:1.25;color:var(--ink)}
.hand.pk{color:#D60078}
.big{font-family:Bowl;line-height:1.02;color:var(--ink);letter-spacing:-1px}
.pop{color:var(--pop);-webkit-text-stroke:3px #111;text-shadow:3px 3px 0 #111,6px 6px 0 #111,9px 9px 0 #111}
.wpop{color:#fff;-webkit-text-stroke:3px #111;text-shadow:3px 3px 0 #111,6px 6px 0 #111,9px 9px 0 #111}
.num{font-family:Bowl;line-height:1;color:var(--numc);-webkit-text-stroke:4px #111;text-shadow:4px 4px 0 #111,8px 8px 0 #111,12px 12px 0 #111}
.txt{position:absolute;left:62px;z-index:20}
.strip{position:absolute;left:-20px;right:-20px;bottom:110px;min-height:120px;background:#121212;z-index:30;display:flex;align-items:center;justify-content:center;padding:18px 90px;box-sizing:border-box;
 clip-path:polygon(0 12%,6% 4%,14% 10%,23% 2%,33% 9%,44% 3%,55% 10%,66% 2%,77% 9%,88% 3%,100% 10%,100% 90%,92% 97%,81% 90%,70% 98%,59% 91%,47% 97%,36% 90%,25% 98%,13% 91%,4% 97%,0 90%)}
.strip span{font-family:Baloo;font-weight:800;font-size:50px;line-height:1.1;color:var(--stripc);text-align:center}
.strip span.k{font-family:Kalam;font-weight:700;font-size:46px;color:#fff}
.photo{position:absolute;z-index:25;filter:drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 10px 18px rgba(0,0,0,.25))}
.wave{display:block;margin:6px 0 14px}
.burst{position:absolute;z-index:-1}
.box{background:#fff;border:4px solid #111;border-radius:22px;box-shadow:10px 10px 0 #111;padding:28px 34px;font-family:Baloo;font-weight:600;font-size:36px;line-height:1.32;color:#111}
.box .lab{font-family:Bowl;font-size:30px;color:#D60078;letter-spacing:1px;margin-bottom:8px}
.row{display:flex;align-items:center;gap:26px;margin:0 0 22px}
.row .n{font-family:Bowl;font-size:54px;color:#D60078;-webkit-text-stroke:2px #111;width:80px}
.row .t{font-family:Baloo;font-weight:800;font-size:46px;color:#111;line-height:1.1}
.row .t small{display:block;font-weight:600;font-size:30px;color:#333}
.src{font-family:Baloo;font-weight:500;font-size:24px;color:var(--ink);opacity:.9;line-height:1.3}
.doodle{position:absolute;z-index:15}
"""


def wave(color, w=520):
    pts = ' '.join(f'Q{x+12},{2 if (x//24)%2==0 else 22} {x+24},12' for x in range(0, w, 24))
    return f'<svg class="wave" width="{w}" height="24"><path d="M0,12 {pts}" fill="none" stroke="{color}" stroke-width="5"/></svg>'


def burst(x, y, r, color=BLUE):
    p = []
    for i in range(32):
        rr = r if i % 2 == 0 else r * 0.62
        a = math.pi * 2 * i / 32
        p.append(f'{r+rr*math.cos(a):.0f},{r+rr*math.sin(a):.0f}')
    return f'<svg class="burst" style="left:{x}px;top:{y}px" width="{2*r}" height="{2*r}"><polygon points="{" ".join(p)}" fill="{color}"/></svg>'


CAPSULE = '<svg class="doodle" style="right:150px;top:190px;transform:rotate(28deg)" width="170" height="80"><rect x="4" y="4" width="162" height="72" rx="36" fill="#fff" stroke="#111" stroke-width="6"/><path d="M4,40 a36,36 0 0 1 36,-36 h45 v72 h-45 a36,36 0 0 1 -36,-36z" fill="#EE1E96" stroke="#111" stroke-width="6"/></svg>'
STAR = '<svg class="doodle" style="left:70px;bottom:270px" width="60" height="60"><g stroke="#111" stroke-width="7" stroke-linecap="round"><line x1="30" y1="4" x2="30" y2="56"/><line x1="4" y1="30" x2="56" y2="30"/><line x1="11" y1="11" x2="49" y2="49"/><line x1="49" y1="11" x2="11" y2="49"/></g></svg>'


def photo(name, left, bottom, width):
    # whole cut-out inside the slide; waist edge hidden behind the strip (bottom >= 150)
    return f'<img class="photo" src="cut/{name}.png" style="left:{left}px;bottom:{bottom}px;width:{width}px">'


def page(inner, i, n, bg=LIME, ink='#111', stripc=LIME, pop=PINK, numc=LIME, hc='#111'):
    pg = f'<div class=pg>{i}/{n}</div>' if n > 1 else ''
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class=c style="--bg:{bg};--ink:{ink};--stripc:{stripc};--pop:{pop};--numc:{numc};--hc:{hc}">
<img class=logo src="vp_logo.png">{pg}{inner}
<div class=foot>Vinay Pandey &nbsp;&bull;&nbsp; The Marketing Guru</div><div class=grain></div></div></body></html>"""


def strip(t, k=False):
    return f'<div class=strip><span class="{"k" if k else ""}">{t}</span></div>'


def cover(hand, l1, l2, s, ph, fs1=110, fs2=120, top=200, burst_at=None, hand2='', w=640):
    b = burst(*burst_at) if burst_at else ''
    return f"""<div class=txt style="top:{top}px;width:{w}px">
<div class=hand>{hand}</div>
<div class=big style="font-size:{fs1}px;margin-top:14px">{l1}</div>
<div style="position:relative"><div class="big pop" style="font-size:{fs2}px;margin-top:8px">{l2}</div>{b}</div>
{wave('#111')}
<div class="hand pk" style="font-size:42px;position:relative;z-index:3;margin-top:6px;max-width:520px">{hand2}</div></div>{STAR}{ph}{strip(s)}"""


def point(num, hand, big, s, fs=118, nfs=250):
    numdiv = f'<div class=num style="font-size:{nfs}px">{num}</div>' if num else ''
    return f"""{CAPSULE}<div class=txt style="top:310px;width:950px">
{numdiv}
<div class=hand style="margin-top:40px;font-size:56px;color:var(--hc);max-width:920px">{hand}</div>
<div class="big wpop" style="font-size:{fs}px;margin-top:34px">{big}</div>
{wave('#fff', 940)}</div>{strip(s, k=True)}"""


def prompt(num, big, lab, text, s, fs=84, tfs=44):
    return f"""<div class=txt style="top:220px;width:950px">
<div style="display:flex;align-items:center;gap:30px"><div class=num style="font-size:180px">{num}</div>
<div class="big wpop" style="font-size:{fs}px">{big}</div></div>
<div class=box style="margin-top:70px;width:860px;font-size:{tfs}px;padding:40px 44px"><div class=lab>{lab}</div>{text}</div>
<div class=hand style="margin-top:50px;font-size:46px;color:#fff">Paste it. Read it. Say it in your own words.</div></div>{strip(s, k=True)}"""


def summary(hand, title, rows, s):
    r = ''.join(f'<div class=row><div class=n>{i}</div><div class=t>{a}<small>{b}</small></div></div>' for i, (a, b) in enumerate(rows, 1))
    return f"""<div class=txt style="top:190px;width:960px">
<div class=hand>{hand}</div>
<div class="big pop" style="font-size:96px;margin:10px 0 34px">{title}</div>
<div class=box style="width:860px;padding:38px 44px 20px">{r}</div></div>{strip(s)}"""


def cta(hand, l1, l2, q, ph, fs1=92, fs2=100, signoff=True):
    s = 'INDIA CAN. INDIA WILL WIN.' if signoff else 'FOLLOW FOR MORE FIELD LESSONS'
    return f"""<div class=txt style="top:190px;width:620px">
<div class=hand>{hand}</div>
<div class=big style="font-size:{fs1}px;margin-top:10px">{l1}</div>
<div class="big pop" style="font-size:{fs2}px;margin-top:6px">{l2}</div>
{wave('#111')}
<div class="hand pk" style="font-size:44px">{q}</div>
<div class=hand style="font-size:36px;margin-top:18px">Follow Vinay Pandey for more.</div></div>{ph}{strip(s)}"""


OR = dict(bg=ORANGE, ink='#fff', stripc=LIME, numc=LIME, hc='#fff')
PK = dict(bg=HOT, ink='#fff', stripc=LIME, numc=LIME, hc='#fff')

POSTS = {
 # MON 4 Jan - leadership lesson, PDF carousel (9)
 'mon_remote': [
  (cover('Many cities. Hundreds of km. One team.', 'LEAD THE TEAM', "YOU CAN'T SEE.", '5 RULES FOR FIELD LEADERS',
         photo('grey_full', 640, 150, 380), fs1=100, fs2=100, burst_at=(-40, -30, 120), hand2='What 25 years of distance taught me.', w=600), {}),
  (point('', 'The real risk is not distance.', 'IT IS<br>SILENCE.', 'Silence is where problems grow.', fs=150), PK),
  (point('01', 'Same day. Same time. Every week.', 'FIX THE<br>RHYTHM.', 'Predictable beats frequent.'), OR),
  (point('02', '"What do you need from me?" comes before "What is your number?"', 'ASK BEFORE<br>YOU CHECK.', 'Questions build ownership.', fs=104), PK),
  (point('03', 'Visit to learn, not to inspect.', 'TRAVEL WITH<br>PURPOSE.', 'Leave every visit with one lesson.', fs=104), OR),
  (point('04', 'A 30-second message. Sent the same day.', 'PRAISE IN<br>PUBLIC.', 'Correct in private. Always.'), PK),
  (point('05', 'One person cracks it in one town. Everyone knows by evening.', 'SHARE WINS<br>FAST.', 'One win copied is ten wins.'), OR),
  (summary('Save this for your next team call:', 'THE 5 RULES', [
      ('Fix the rhythm', 'Same day, same time, every week'),
      ('Ask before you check', 'Needs first, numbers second'),
      ('Travel with purpose', 'Learn, do not inspect'),
      ('Praise in public', 'Correct in private'),
      ('Share wins fast', 'Copy what works, the same day')], 'DISTANCE IS GEOGRAPHY.'), {}),
  (cta('Remember:', 'DISTANCE IS GEOGRAPHY.', 'CONNECTION IS LEADERSHIP.', 'Which rule does your team need most?',
       photo('grey_smile', 600, 150, 440), fs1=70, fs2=80), {}),
 ],
 # TUE 5 Jan - field story, single image
 'tue_fog': [
  (cover('One foggy January morning, a chemist told me:', '"NOBODY COMES', 'ON DAYS<br>LIKE THIS."', 'BAD WEATHER DAYS ARE LOYALTY DAYS.',
         photo('arms_crossed', 560, 150, 410), fs1=84, fs2=104, burst_at=(-40, -20, 110), hand2='The visit that won a customer for years.', w=600), {}),
 ],
 # WED 6 Jan - AI for sales teams, PDF carousel (9)
 'wed_ai_drill': [
  (cover('AI for sales teams. One practical use:', 'TRAIN NEW REPS', 'IN 10 MINUTES<br>A DAY.', 'A DAILY QUIZ WITH ANY AI TOOL',
         photo('grey_smile', 560, 150, 470), fs1=84, fs2=92, burst_at=(-40, -30, 120), hand2='5 steps. The prompts are inside.', w=600), {}),
  (point('', 'Training happens once a quarter.', 'FORGETTING<br>HAPPENS DAILY.', 'Practice is the missing piece.', fs=108), PK),
  (point('01', 'Approved training material or public guidelines only.', 'PICK ONE<br>TOPIC.', 'One topic. One week.'), OR),
  (prompt('02', 'MAKE A<br>5-QUESTION QUIZ.', 'TRY THIS PROMPT',
          '"Here is our approved training note on [topic]. Make 5 multiple-choice questions for a new medical representative. Use only this note. Put the answers at the end."',
          'Only approved material goes in.', fs=76), PK),
  (prompt('03', 'TURN IT INTO<br>A ROLE-PLAY.', 'TRY THIS PROMPT',
          '"Now act as a busy doctor. Ask me 3 of these questions in a short conversation. Then tell me which of my answers were unclear."',
          'Rehearse the talk, not just the facts.', fs=76), OR),
  (point('04', '5 questions on the team group at 9 AM. Discuss on the weekly call.', 'MAKE IT<br>DAILY.', '10 minutes a day beats 1 day a quarter.'), PK),
  (point('05', 'AI can sound sure and still be wrong. A trainer or manager checks every quiz.', 'CHECK BEFORE<br>YOU SEND.', 'No patient data. No unapproved claims.', fs=100), OR),
  (summary('The 10-minute drill:', 'TOPIC TO HABIT', [
      ('Pick one topic', 'Approved material only'),
      ('Make a 5-question quiz', 'From that material only'),
      ('Turn it into a role-play', 'AI plays the doctor'),
      ('Make it daily', '9 AM on the team group'),
      ('Check before you send', 'A human approves every quiz')], 'PRACTICE, EVERY DAY.'), {}),
  (cta('The lesson:', "AI WON'T TRAIN YOUR TEAM.", 'IT MAKES PRACTICE EASY.', 'How do you train new reps today?',
       photo('sitting', 640, 150, 330), fs1=72, fs2=80, signoff=False), {}),
 ],
 # THU 7 Jan - Indian pharma market insight, single image
 'thu_market': [
  (f"""<div class=txt style="top:170px;width:960px">
<div class=hand>2026 on the Indian stock market:</div>
<div style="position:relative;margin-top:10px"><div class="big pop" style="font-size:108px">PHARMA +39%</div>{burst(-50,-10,95)}</div>
<div class=big style="font-size:100px;margin-top:6px">NIFTY 50 &minus;3%</div>
{wave('#111', 600)}
<div class=box style="width:540px;margin-top:10px;font-size:33px"><div class=lab>WHAT A FIELD LEADER SEES</div>
1. Markets paid for steady growth.<br>2. India sales: chronic therapies, new launches.<br>3. Steady growth is built in the field.</div>
<div class=src style="margin-top:24px;width:560px">Nifty Pharma: best sectoral index of 2026, NSE data to 28 Dec. Sources: Business Standard (30 Dec 2026); ANI via Devdiscourse (29 Dec 2026); AIR News (31 Dec 2026).</div>
</div>{photo('saffron_close', 630, 150, 420)}{strip('STEADY BEATS SPIKES.')}""", {}),
 ],
 # FRI 8 Jan - framework: territory plan, PDF carousel (10)
 'fri_territory': [
  (cover('Q4 is here. January to March.', 'THE 90&#8209;DAY', 'TERRITORY<br>PLAN', '4 BUCKETS. 1 PAGE. EVERY REP.',
         photo('arms_crossed', 580, 150, 400), fs1=96, fs2=112, burst_at=(-40, -30, 120), hand2='The framework I use every Q4.', w=600), {}),
  (point('', 'Sort every customer into one of four buckets.', 'ONE PAGE.', "If it doesn't fit on one page, it won't happen.", fs=150), PK),
  (point('01', 'Your top customers. Fixed visit days. Never miss.', 'PROTECT.', 'Losing one costs more than winning two.', fs=140), OR),
  (point('02', 'Good relationship. Low business. Find the one gap.', 'GROW.', 'Ask: what would make you do more with us?', fs=140), PK),
  (point('03', 'Customers who stopped. One honest visit in week one.', 'WIN BACK.', 'Ask what went wrong. Then listen.', fs=140), OR),
  (point('04', 'New doctors, chemists, hospitals. A small number every month.', 'ADD NEW.', 'Small. Steady. Every month.', fs=140), PK),
  (point('', 'Split the target by bucket, then by month, then by week.', 'PUT NUMBERS<br>ON IT.', 'A plan without numbers is a wish.', fs=110), OR),
  (point('', '15 minutes every Monday. Move customers between buckets.', 'REVIEW<br>WEEKLY.', 'The plan lives or dies on Monday.', fs=130), PK),
  (summary('Your one-page Q4 plan:', '4 BUCKETS', [
      ('Protect', 'Top customers, fixed days'),
      ('Grow', 'Find the one gap'),
      ('Win back', 'One honest visit in week one'),
      ('Add new', 'A small number every month')], 'NUMBERS ON IT. REVIEW ON MONDAY.'), {}),
  (cta('Q4 lesson:', "DON'T PLAN THE QUARTER.", 'PLAN THE CUSTOMERS.', 'Which bucket needs most of your time?',
       photo('grey_full', 650, 150, 360), fs1=72, fs2=84), {}),
 ],
 # SAT 9 Jan - personal reflection, single image
 'sat_unlearn': [
  (cover('25 years in sales. My lesson for 2027:', "WHAT I'M", 'UNLEARNING.', 'ASK FIRST. SPEAK LAST.',
         photo('sitting', 690, 150, 320), fs1=112, fs2=84, burst_at=(-40, -40, 90), hand2='3 habits that felt like leadership. They were not.', w=600), {}),
 ],
 # SUN 10 Jan - one-line lesson
 'sun_line': [
  (cover('One line for Sunday:', 'INTENSITY<br>WINS A DAY.', 'CONSISTENCY<br>WINS THE YEAR.', 'INDIA CAN. INDIA WILL WIN.',
         photo('grey_smile', 600, 150, 440), fs1=88, fs2=76, top=210, burst_at=(-40, -20, 120), hand2='Week 1 recap in the post.', w=600), {}),
 ],
}


async def main():
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[2:] or list(POSTS)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for name in only:
            slides = POSTS[name]
            n = len(slides)
            for i, (inner, theme) in enumerate(slides, 1):
                html = page(inner, i, n, **theme)
                f = os.path.join(HERE, '_s.html'); open(f, 'w').write(html)
                await pg.goto('file://' + f); await pg.wait_for_timeout(300)
                outp = os.path.join(OUT, f'{name}_{i}.jpg') if n > 1 else os.path.join(OUT, f'{name}.jpg')
                await pg.screenshot(path=outp, type='jpeg', quality=90)
            print(name, n)
        os.remove(os.path.join(HERE, '_s.html'))
        await b.close()

asyncio.run(main())
