"""LinkedIn week builder (Pop Formula look). python3 build.py OUTDIR"""
import asyncio, os, sys
from PIL import Image
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
LIME, PINK, ORANGE, BLUE = '#E2E520', '#EE1E96', '#B85422', '#2B3FD6'

CSS = """
@font-face{font-family:Bowl;src:url(BowlbyOne-Regular.ttf)}
@font-face{font-family:Kalam;src:url(Kalam-Bold.ttf)}
@font-face{font-family:Baloo;src:url(Baloo2.ttf);font-weight:400 800}
html,body{margin:0}
.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--bg)}
.grain{position:absolute;inset:0;background:url(grain.png);z-index:50;pointer-events:none}
.logo{position:absolute;left:56px;top:40px;width:100px;z-index:40}
.pg{position:absolute;right:52px;top:44px;font-family:Kalam;font-size:38px;color:var(--ink);z-index:40}
.foot{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-family:Baloo;font-weight:600;font-size:27px;color:var(--ink);z-index:40}
.hand{font-family:Kalam;font-size:46px;line-height:1.25;color:var(--ink)}
.hand.pk{color:#D60078}
.big{font-family:Bowl;line-height:1.02;color:var(--ink);letter-spacing:-1px}
.pop{color:var(--pop);-webkit-text-stroke:3px #111;text-shadow:3px 3px 0 #111,6px 6px 0 #111,9px 9px 0 #111}
.wpop{color:#fff;-webkit-text-stroke:3px #111;text-shadow:3px 3px 0 #111,6px 6px 0 #111,9px 9px 0 #111}
.num{font-family:Bowl;font-size:190px;line-height:1;color:var(--numc);-webkit-text-stroke:4px #111;text-shadow:4px 4px 0 #111,8px 8px 0 #111,12px 12px 0 #111}
.txt{position:absolute;left:62px;z-index:20}
.strip{position:absolute;left:-20px;right:-20px;bottom:110px;min-height:120px;background:#121212;z-index:30;display:flex;align-items:center;justify-content:center;padding:18px 90px;box-sizing:border-box;
 clip-path:polygon(0 12%,6% 4%,14% 10%,23% 2%,33% 9%,44% 3%,55% 10%,66% 2%,77% 9%,88% 3%,100% 10%,100% 90%,92% 97%,81% 90%,70% 98%,59% 91%,47% 97%,36% 90%,25% 98%,13% 91%,4% 97%,0 90%)}
.strip span{font-family:Baloo;font-weight:800;font-size:50px;line-height:1.1;color:var(--stripc);text-align:center}
.strip span.k{font-family:Kalam;font-weight:700;font-size:46px;color:#fff}
.photo{position:absolute;z-index:25;filter:drop-shadow(0 10px 18px rgba(0,0,0,.25))}
.wave{display:block;margin:6px 0 14px}
.burst{position:absolute;z-index:-1}
.box{background:#fff;border:4px solid #111;border-radius:22px;box-shadow:10px 10px 0 #111;padding:28px 34px;font-family:Baloo;font-weight:600;font-size:36px;line-height:1.32;color:#111}
.box .lab{font-family:Bowl;font-size:30px;color:#D60078;letter-spacing:1px;margin-bottom:8px}
.src{font-family:Baloo;font-weight:500;font-size:24px;color:var(--ink);opacity:.85}
.doodle{position:absolute;z-index:15}
"""

def wave(color, w=520):
    pts = ' '.join(f'Q{x+12},{2 if (x//24)%2==0 else 22} {x+24},12' for x in range(0, w, 24))
    return f'<svg class="wave" width="{w}" height="24"><path d="M0,12 {pts}" fill="none" stroke="{color}" stroke-width="5"/></svg>'

def burst(x, y, r, color=BLUE):
    import math
    p = []
    for i in range(32):
        rr = r if i % 2 == 0 else r * 0.62
        a = math.pi * 2 * i / 32
        p.append(f'{r+rr*math.cos(a):.0f},{r+rr*math.sin(a):.0f}')
    return f'<svg class="burst" style="left:{x}px;top:{y}px" width="{2*r}" height="{2*r}"><polygon points="{" ".join(p)}" fill="{color}"/></svg>'

CAPSULE = '<svg class="doodle" style="right:150px;top:190px;transform:rotate(28deg)" width="170" height="80"><rect x="4" y="4" width="162" height="72" rx="36" fill="#fff" stroke="#111" stroke-width="6"/><path d="M4,40 a36,36 0 0 1 36,-36 h45 v72 h-45 a36,36 0 0 1 -36,-36z" fill="#EE1E96" stroke="#111" stroke-width="6"/></svg>'
STAR = '<svg class="doodle" style="left:70px;bottom:270px" width="60" height="60"><g stroke="#111" stroke-width="7" stroke-linecap="round"><line x1="30" y1="4" x2="30" y2="56"/><line x1="4" y1="30" x2="56" y2="30"/><line x1="11" y1="11" x2="49" y2="49"/><line x1="49" y1="11" x2="11" y2="49"/></g></svg>'

def photo(name, left, bottom, width):
    return f'<img class="photo" src="cut/{name}.png" style="left:{left}px;bottom:{bottom}px;width:{width}px">'

def page(inner, i, n, bg=LIME, ink='#111', stripc=LIME, pop=PINK, numc=LIME):
    pg = f'<div class=pg>{i}/{n}</div>' if n > 1 else ''
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class=c style="--bg:{bg};--ink:{ink};--stripc:{stripc};--pop:{pop};--numc:{numc}">
<img class=logo src="vp_logo.png">{pg}{inner}
<div class=foot>Vinay Pandey &nbsp;•&nbsp; The Marketing Guru</div><div class=grain></div></div></body></html>"""

def strip(t, k=False):
    return f'<div class=strip><span class="{"k" if k else ""}">{t}</span></div>'

# ---------- slide makers ----------
def cover(hand, l1, l2, s, ph, fs1=110, fs2=120, top=200, burst_at=None, hand2='', l1pop=False):
    b = burst(*burst_at) if burst_at else ''
    inner = f"""<div class=txt style="top:{top}px;width:640px">
<div class=hand>{hand}</div>
<div class="big {'pop' if l1pop else ''}" style="font-size:{fs1}px;margin-top:14px">{l1}</div>
<div style="position:relative"><div class="big pop" style="font-size:{fs2}px;margin-top:8px">{l2}</div>{b}</div>
{wave('#111')}
<div class="hand pk" style="font-size:42px;position:relative;z-index:3;margin-top:6px;max-width:500px">{hand2}</div></div>{STAR}{ph}{strip(s)}"""
    return inner

def point(num, hand, big, s, fs=118, extra=''):
    inner = f"""{CAPSULE}<div class=txt style="top:310px;width:950px">
<div class=num style="font-size:250px">{num}</div>
<div class=hand style="margin-top:40px;font-size:56px;color:var(--hc);max-width:920px">{hand}</div>
<div class="big wpop" style="font-size:{fs}px;margin-top:34px">{big}</div>
{wave('#fff', 940)}{extra}</div>{strip(s, k=True)}"""
    return inner

def prompt(num, big, lab, text, s, fs=84):
    inner = f"""<div class=txt style="top:230px;width:950px">
<div style="display:flex;align-items:center;gap:30px"><div class=num style="font-size:180px">{num}</div>
<div class="big wpop" style="font-size:{fs}px">{big}</div></div>
<div class=box style="margin-top:80px;width:860px;font-size:46px;padding:40px 44px"><div class=lab>{lab}</div>{text}</div><div class=hand style="margin-top:56px;font-size:48px;color:#fff">Paste it. Read it. Say it in your own words.</div></div>{strip(s, k=True)}"""
    return inner

def cta(hand, l1, l2, q, ph, fs1=92, fs2=100):
    inner = f"""<div class=txt style="top:190px;width:620px">
<div class=hand>{hand}</div>
<div class=big style="font-size:{fs1}px;margin-top:10px">{l1}</div>
<div class="big pop" style="font-size:{fs2}px;margin-top:6px">{l2}</div>
{wave('#111')}
<div class="hand pk" style="font-size:44px">{q}</div>
<div class=hand style="font-size:36px;margin-top:18px">Follow Vinay Pandey for more.</div></div>{ph}{strip('INDIA CAN. इंडिया जीतेगा.')}"""
    return inner

OR = dict(bg=ORANGE, ink='#fff', stripc=LIME, numc=LIME)
PK = dict(bg='#D60078', ink='#fff', stripc=LIME, numc=LIME)

POSTS = {
 # MON 28 Dec – leadership carousel
 'mon_clarity': [
  (cover('Before you hand out 2027 targets:', 'CLARITY', 'BEATS<br>PRESSURE.', '4 LEADERSHIP MOVES FOR JANUARY',
         photo('grey_full', 590, 150, 440), fs1=120, fs2=104, burst_at=(-40, -30, 120), hand2='25 years. Same target, different leaders.'), {}),
  (point('01', 'Not ten KPIs.', 'ONE NUMBER<br>PER PERSON.', 'If everything matters, nothing moves.'), OR),
  (point('02', 'A number without a reason feels like a punishment.', 'SAY THE WHY.', 'People chase purpose, not spreadsheets.'), PK),
  (point('03', 'Small. Early. Visible.', 'PLAN A WIN<br>IN WEEK ONE.', 'Confidence is built in the first 7 days.'), OR),
  (point('04', 'Surprises on the 30th are a leadership failure.', 'REVIEW WEEKLY.<br>NOT MONTH-END.', 'Short check-ins. No shocks.', fs=92), PK),
  (cta('Remember this in January:', 'PRESSURE CREATES NOISE.', 'CLARITY CREATES NUMBERS.', 'Which move will you start with?',
       photo('stage_mic', 590, 150, 450), fs1=76, fs2=84), {}),
 ],
 # TUE 29 Dec – field story single image
 'tue_story': [
  (cover('One senior doctor. Every visit, the same line:', '"ABHI TIME', 'NAHI HAI."', 'ONE QUESTION. EVERY VISIT.',
         photo('grey_smile', 470, 150, 560), fs1=104, fs2=118, burst_at=(-40, -30, 115), hand2='What changed it in 6 weeks:', l1pop=False), {}),
 ],
 # WED 30 Dec – AI carousel
 'wed_ai': [
  (cover('AI for sales teams. One practical use:', '5-MINUTE', 'CALL PREP', 'WITH ANY AI ASSISTANT',
         photo('arms_crossed', 520, 150, 470), fs1=116, fs2=120, burst_at=(-40, -30, 120), hand2='4 steps. Swipe for the prompts.'), {}),
  (point('01', 'Speciality, city type, last visit notes. In your own words.', 'GIVE CONTEXT,<br>NOT DATA.', 'Never paste patient or confidential data.', fs=100), OR),
  (prompt('02', 'ASK FOR<br>3 QUESTIONS.', 'TRY THIS PROMPT',
          '"I am meeting a general physician in a tier-2 city. Last visit he said he is too busy. Suggest 3 short questions about his practice that I can ask in 2 minutes. No product pitch."',
          'Questions open doors. Pitches close them.'), PK),
  (prompt('03', 'PRACTISE THE<br>OBJECTION.', 'TRY THIS PROMPT',
          '"Act as a busy doctor who says: I already prescribe another brand. Push back twice. Then give me feedback on my answers."',
          'Rehearse in the car, not in the cabin.'), OR),
  (point('04', 'AI can sound confident and still be wrong.', 'CHECK EVERY<br>CLAIM.', 'Only approved, verified claims reach a doctor.'), PK),
  (cta('The lesson:', "AI WON'T MAKE THE CALL.", 'IT MAKES YOU READY.', 'Which tool does your team use?',
       photo('grey_smile', 560, 150, 480), fs1=76, fs2=86), {}),
 ],
 # THU 31 Dec – market insight single image
 'thu_market': [
  (f"""<div class=txt style="top:190px;width:960px">
<div class=hand>November 2026. Two market audits.</div>
<div style="position:relative;margin-top:10px"><div class="big pop" style="font-size:112px">VALUE UP</div>{burst(-50,-10,95)}</div>
<div class=big style="font-size:120px;margin-top:4px">8.5–10.5%</div>
{wave('#111', 600)}
<div class=box style="width:520px;margin-top:10px;font-size:34px"><div class=lab>WHAT A FIELD LEADER SEES</div>
1. Chronic therapies lead.<br>2. Units grow slower than value.<br>3. Win share. Don't wait for the market.</div>
<div class=src style="margin-top:26px;width:560px">Sources: IQVIA via ICICIdirect Research (11 Dec 2026); Pharmarack via The Hindu BusinessLine / IntelliNews (7 Dec 2026).</div>
</div>{photo('saffron_close', 610, 150, 440)}{strip('GROW FASTER THAN YOUR MARKET.')}""", {}),
 ],
 # FRI 1 Jan – framework carousel
 'fri_review': [
  (cover('Your first review meeting of 2027:', 'THE 30-MINUTE', 'REVIEW', '5 BLOCKS. NO BLAME. ONE ACTION EACH.',
         photo('stage_mic', 590, 150, 470), fs1=96, fs2=140, burst_at=(-40, -30, 115), hand2='A framework from 25 years of reviews.'), {}),
  (point('0–5', 'Everyone sees the dashboard before the meeting.', 'NUMBERS.', "Discuss the numbers. Don't read them aloud."), OR),
  (point('5–10', 'What worked, and can someone else copy it?', 'ONE WIN EACH.', 'Wins are training material.'), PK),
  (point('10–20', 'The biggest gap only. Solve it together.', 'ONE PROBLEM.', 'One problem solved beats five listed.'), OR),
  (point('20–30', 'Owner + date. Written before anyone leaves.', 'ONE ACTION<br>PER PERSON.', 'After the call: coach one person, one to one.'), PK),
  (cta('Naya saal, nayi shuruaat:', 'SHORTER MEETINGS.', 'CLEARER ACTIONS.', 'How long is your review today?',
       photo('grey_full', 620, 150, 390), fs1=80, fs2=86), {}),
 ],
 # SAT 2 Jan – reflection single image
 'sat_student': [
  (cover('25 years in sales. Last month, a classroom again.', 'STAY A', 'STUDENT.', 'LEARNING IS THE REAL PROMOTION.',
         photo('reading', 600, 150, 400), fs1=120, fs2=104, burst_at=(-40, -40, 95), hand2='IIT Kanpur · Leadership with AI'), {}),
 ],
 # SUN 3 Jan – one-line lesson
 'sun_line': [
  (cover('One line for the first Sunday of 2027:', "TARGETS DON'T<br>MOVE PEOPLE.", 'CLARITY<br>DOES.', 'INDIA CAN. इंडिया जीतेगा.',
         photo('arms_crossed', 600, 150, 420), fs1=78, fs2=124, top=210, burst_at=(-40, -20, 125), hand2='Week 1 recap in the post.'), {}),
 ],
}

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for name, slides in POSTS.items():
            n = len(slides)
            for i, (inner, theme) in enumerate(slides, 1):
                html = page(inner, i, n, **theme)
                if theme.get('bg') in (ORANGE, '#D60078'):
                    html = html.replace('--numc:', '--hc:#fff;--numc:')
                f = os.path.join(HERE, '_s.html'); open(f, 'w').write(html)
                await pg.goto('file://' + f); await pg.wait_for_timeout(250)
                outp = os.path.join(OUT, f'{name}_{i}.jpg') if n > 1 else os.path.join(OUT, f'{name}.jpg')
                await pg.screenshot(path=outp, type='jpeg', quality=92)
            print(name, n)
        await b.close()

asyncio.run(main())
