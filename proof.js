// Proof engine: finds stock phrases, asks for facts, and prepares interview questions. No server or AI needed.
(() => {
const STOCK = ['results[- ]driven', 'result[- ]oriented', 'proven track record', 'team player', 'hard[- ]?working', 'self[- ]?(starter|motivated)', 'go[- ]getter', 'detail[- ]oriented', 'attention to detail', 'dynamic', 'passionate', 'motivated (professional|individual|graduate)', 'highly motivated', 'think(ing|er)? outside the box', 'synerg\\w+', 'leverag\\w+', 'spearhead\\w+', 'fast[- ]paced', 'excellent communication', 'strong communication', 'communication skills', 'seasoned', 'best[- ]in[- ]class', 'cutting[- ]edge', 'value[- ]add\\w*', 'go[- ]to person', 'strategic thinker', 'innovative', 'dedicated', 'quick learner', 'works? well under pressure', 'cross[- ]functional teams', 'drive (growth|results|success)', 'driving (growth|results|success)', 'various (tasks|duties|projects)', 'and more', 'transformative', 'seamless\\w*', 'robust', 'holistic', 'world[- ]class', 'wealth of experience', 'esteemed'];
const RE = new RegExp('\\b(' + STOCK.join('|') + ')\\b', 'gi');
const DUTY = /^(was |were )?(responsible for|duties includ\w+|in charge of|worked on|helped with|involved in|assisted with|tasked with|handled various)/i;
const nums = s => (String(s).match(/\d[\d,.]*/g) || []).map(x => x.replace(/[,.]+$/, '').replace(/,/g, ''));
const hasFact = s => nums(s).some(x => !/^(19|20)\d\d$/.test(x)) || /\b(two|three|four|five|six|seven|eight|nine|ten|twelve|dozen|hundred|thousand|half|third|double[d]?|first|only)\b/i.test(s);
function judge(s) {
  const hit = [...new Set((s.match(RE) || []).map(x => x.toLowerCase()))], duty = s.match(DUTY);
  if (/__/.test(s)) return { k: 'fact', why: 'A blank is waiting for your true number.', hit };
  if (hit.length) return { k: 'gen', why: `“${hit[0]}” could be on anyone’s CV. Say what you did instead.`, hit };
  if (duty) return { k: 'gen', why: `“${duty[0]}” lists a duty. Say what you did and what changed.`, hit: [duty[0].toLowerCase()] };
  if (!hasFact(s)) return { k: 'fact', why: 'Clear, but add one fact: how many, how much or how long.', hit };
  return { k: 'ok', why: 'Specific. A recruiter can ask about it.', hit };
}
const Q = [
  [/%|percent/i, 'How was that percentage measured, and compared with what?'],
  [/\b(led|managed|supervised|team|coached|headed)\b/i, 'Who was on the team, and what did you do when one person struggled?'],
  [/\b(cut|reduced|lowered|saved|shortened|halved)\b/i, 'What else could have caused that drop? How do you know it was your change?'],
  [/\b(grew|increased|raised|improved|lifted|boosted)\b/i, 'What was the starting point, and what did you change first?'],
  [/\b(trained|taught|mentored|onboarded)\b/i, 'How did you know the training worked?'],
  [/\b(built|designed|created|launched|developed|wrote)\b/i, 'Which part was yours, and what would you do differently now?'],
  [/[$£€₹]|\b(budget|revenue|sales|cost|lakh|crore|million)\b/i, 'Where does that money figure come from, and over what period?'],
  [/\b(audit|safety|compliance|quality|accreditation|incident)\b/i, 'Tell me about one problem you found, and how you closed it.']
];
const ask = s => { const a = Q.filter(([r]) => r.test(s)).map(x => x[1]).slice(0, 2); a.push(a.length ? 'What was the hardest moment, in one minute?' : 'What exactly was your part, and what did others do?'); return a; };
// What to count in each kind of work: ids | how big | what changed | who can confirm
const SETS = `
sales,realty,insurance,retail|customers, shops, territories or accounts|sales against target, new customers, repeat orders|monthly sales report, incentive letter, manager
health,nursing,beauty|patients or clients per shift, beds, wards, classes|waiting time, errors, satisfaction, audit result|audit report, duty roster, head nurse or manager
pharma,research|doctors met, districts, studies, samples|sales growth, approvals, papers, time saved|sales report, publication, supervisor
it,data,cyber|users, systems, records or requests|speed, cost, failures, hours saved|dashboard, release notes, repository, team lead
finance,account,legal|accounts, companies, files, contracts or budget|days to close, money saved, findings, cases settled|audit letter, closing report, partner or manager
eng,elec,manuf,auto,trades,oil,civil,arch|machines, sites, units per day, crew size|rework, downtime, days early, accidents avoided|job cards, site report, certificate, supervisor
logistics,aviation,hotel,food,security,agri|orders, rooms, covers, routes, guards or acres|delays, complaints, waste, on-time rate|shift log, guest reviews, dispatch report, manager
hr,admin,service,gov,ngo|people served, calls, files, events or villages|time taken, complaints, people reached, retention|monthly report, appreciation email, supervisor
edu|students, classes, subjects or batches|marks, attendance, admissions, results|result sheet, school report, principal
marketing,media,design|campaigns, projects, readers or clients|leads, orders, views, time saved|analytics screenshot, portfolio link, client
fresher|people in the team, weeks, customers, pages or guests|what was finished, learned, sold or fixed|certificate, professor, project link, internship mentor
exec|staff, countries, business size|margin, revenue, new markets, turnaround time|annual report, board paper, chairperson`.trim().split('\n').map(l => l.split('|'));
const guide = id => { const s = SETS.find(x => x[0].split(',').includes(id)) || SETS[7]; return { size: s[1], change: s[2], who: s[3] }; };
const cap = s => s ? s[0].toUpperCase() + s.slice(1) : s, trim = s => String(s || '').trim().replace(/[.;,]+$/, '');
const compose = (a, b, c) => { a = cap(trim(a)); b = trim(b); c = trim(c); return !a ? '' : a + (b ? ` (${b})` : '') + (c ? `; ${/^[A-Z][a-z]/.test(c) ? c[0].toLowerCase() + c.slice(1) : c}` : ''); };
// AI wording may never contain a number that the person did not give.
const honest = (out, src) => { const ok = new Set(nums(src)); return nums(out).every(n => ok.has(n)); };
const split = t => String(t).split(/\n+/).map(x => x.replace(/^[\s•●▪*–—-]+/, '').trim()).filter(x => x.split(/\s+/).length > 1 && !/\S@\S/.test(x)).slice(0, 40);
const mark = (s, esc) => { const j = judge(s); if (j.k === 'ok') return `<mark>${esc(s)}</mark>`; if (j.k === 'fact') return `<span class="nf">${esc(s)}</span>`; let h = esc(s); j.hit.forEach(x => h = h.replace(new RegExp(x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), m => `<del>${m}</del>`)); return h; };
window.PROOF = { judge, ask, guide, compose, honest, split, mark, nums };
})();
