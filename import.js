// Reads an old CV (PDF, Word or text) inside the browser. The file is never sent anywhere.
(() => {
const load = src => new Promise((r, j) => { if (document.querySelector(`script[src="${src}"]`)) return r(); const s = document.createElement('script'); s.src = src; s.onload = r; s.onerror = () => { s.remove(); j(new Error('The reader could not load. Check your internet and try again.')); }; document.head.append(s); });
const fail = (m, code) => Object.assign(new Error(m), { code });
const BUL = /^\s*(?:[•●○▪▫■□◆◇➢➤►▸‣⁃∙·✓✔*\uf0b7\uf0a7\uf0d8\uf076\uf0fc]|[-–—](?=\s)|o(?=\s+[A-Z])|\(?\d{1,2}[.)](?=\s+[A-Z]))\s*/;
const clean = s => s.replace(/[\u200b\u00ad\ufeff]/g, '').replace(/ﬁ/g, 'fi').replace(/ﬂ/g, 'fl').replace(/[ \u00a0]+/g, ' ').replace(/ *\t+ */g, '\t').trim();

/* ---------- files to lines: { t, b: bullet, z: size, bold } ---------- */
async function fromPdf(buf) {
  await load('pdf.min.js'); const L = window.pdfjsLib; L.GlobalWorkerOptions.workerSrc = 'pdf.worker.min.js';
  let pdf; try { pdf = await L.getDocument({ data: buf, isEvalSupported: false, disableFontFace: true }).promise; } catch (e) { throw e.name === 'PasswordException' ? fail('This PDF has a password. Save a copy without the password and try again.') : fail('This PDF could not be opened. Try the Word version or paste the text.'); }
  const out = [];
  for (let n = 1; n <= Math.min(pdf.numPages, 12); n++) {
    const pg = await pdf.getPage(n), W = pg.view[2] - pg.view[0], c = await pg.getTextContent();
    const it = c.items.filter(i => i.str && i.str.trim()).map(i => ({ s: i.str, x: i.transform[4], y: i.transform[5], w: i.width, z: Math.hypot(i.transform[2], i.transform[3]) || 10, f: i.fontName })).sort((a, b) => b.y - a.y || a.x - b.x);
    const rows = [];
    for (const i of it) { const r = rows.find(r => Math.abs(r.y - i.y) < Math.max(2, Math.min(r.z, i.z) * .35)); r ? r.i.push(i) : rows.push({ y: i.y, z: i.z, i: [i] }); }
    let segs = [];
    rows.sort((a, b) => b.y - a.y).forEach((r, ri) => { let g = null; r.i.sort((a, b) => a.x - b.x).forEach(i => { const gap = g ? i.x - g.x2 : 0; if (!g || gap > i.z * 1.25 && !BUL.test(g.t + ' ') || gap > i.z * 5) { g = { t: i.s, x: i.x, x2: i.x + i.w, y: r.y, z: i.z, r: ri }; segs.push(g); } else { g.t += (gap > i.z * .14 && !/\s$/.test(g.t) && !/^\s/.test(i.s) ? ' ' : '') + i.s; g.x2 = i.x + i.w; g.z = Math.max(g.z, i.z); } }); });
    const ls = order(segs, W); ['L', 'R'].forEach(c => { const x = ls.filter(l => l.c === c); if (x.length && !x.some(l => kind(clean(l.t)))) x.forEach(l => l.c = 'F'); }); const lo = {}; ls.forEach(l => lo[l.c] = Math.min(lo[l.c] ?? 1e4, l.x)); ls.forEach(l => { l.lo = lo[l.c]; }); out.push(...ls);
  }
  if (out.map(l => l.t).join('').replace(/\W/g, '').length < 60 && !/[\u0900-\u0dff]{20}/.test(out.map(l => l.t).join(''))) throw fail('This file has no readable text. It may be a photo or scan of a CV. Paste the text instead, or make a new CV.', 'scan');
  return wrap(out);
}
function order(segs, W) {
  const DATE = /^\W*(?:[A-Za-z]{3,9}\.?\s*)?\(?(?:19|20)\d\d|^\W*\d{1,2}[/.-](?:19|20)?\d\d/;
  let best = null;
  for (let g = W * .22; g < W * .78; g += 4) {
    const cross = segs.filter(s => s.x < g - 3 && s.x2 > g + 3), L = segs.filter(s => s.x2 <= g + 3), R = segs.filter(s => s.x >= g - 3);
    if (cross.length > segs.length * .14 || L.length < 5 || R.length < 6) continue;
    if (L.filter(s => kind(s.t)).length > L.length * .55) continue;
    const mode = {}; R.forEach(s => { const k = Math.round(s.x / 6); mode[k] = (mode[k] || 0) + 1; });
    if (Math.max(...Object.values(mode)) < R.length * .3) continue;
    if (L.filter(s => DATE.test(s.t)).length > L.length * .5 || R.filter(s => DATE.test(s.t)).length > R.length * .4) continue;
    const solo = R.filter(s => !L.some(l => l.r === s.r)).length + L.filter(s => !R.some(l => l.r === s.r)).length;
    const score = -cross.length * 3 + Math.min(L.length, R.length) + solo * .2 - Math.abs(Math.min(...R.map(s => s.x)) - g) * .02;
    if (solo > segs.length * .2 && (!best || score > best.score)) best = { g, score };
  }
  const flat = (a, c = 'F') => { const o = []; a.forEach(s => { s.c = c; const p = o.at(-1); if (p && p.r === s.r && !kind(p.t)) { p.t += '\t' + s.t; p.x2 = s.x2; p.z = Math.max(p.z, s.z); } else o.push({ ...s }); }); const r = Math.max(0, ...o.map(s => s.x2)); o.forEach(s => s.edge = r); return o; };
  if (!best) return flat(segs);
  const out = [], l = [], r = []; const flush = () => { out.push(...flat(l.splice(0), 'L'), ...flat(r.splice(0), 'R')); };
  segs.forEach(s => { if (s.x < best.g - 3 && s.x2 > best.g + 3) { flush(); out.push({ ...s, c: 'F', edge: s.x2 }); } else (s.x2 <= best.g + 3 ? l : r).push(s); }); flush(); return out;
}
/* joins lines that were only broken by the page width */
function wrap(a) {
  const o = [];
  for (const s of a) {
    const t = clean(s.t), real = BUL.test(t), q = o.at(-1), step = s.x - s.lo > 12 && s.x - s.lo < 60 && !kind(t) && q && q.c === s.c && (Math.abs(q.z - s.z) < 1 || kind(q.t)) && (q.ind ? Math.abs(q.x - s.x) < 2 : !q.b && q.x - s.lo < 3 && !(q.x2 > q.edge - 30)), cont = step && q.ind && !real && q.x2 > q.edge - Math.max(40, (q.edge - q.x) * .16) && !/^[A-Z]/.test(t), b = real || step && !cont, v = real ? t.replace(BUL, '') : t;
    if (cont) { q.t += ' ' + v; q.x2 = s.x2; q.y = s.y; continue; } if (/^page \d+( of \d+)?$/i.test(t)) continue;
    const p = o.at(-1), full = p && p.x2 > p.edge - Math.max(40, (p.edge - p.x) * .16), near = p && p.y - s.y > 0 && p.y - s.y < s.z * 2.1, same = p && Math.abs(p.z - s.z) < 1;
    if (!v) { o.push({ ...s, t: '', b: true, open: true }); continue; }
    if (p?.open && !b) { Object.assign(p, { t: v, x2: s.x2, open: false, edge: s.edge }); continue; }
    if (p && !b && near && same && !kind(v) && !range(v) && !range(p.t) && !v.includes('\t') && !p.t.includes('\t') && p.t && (p.b ? s.x > p.x + 2 && (full || /^[a-z(]/.test(v)) : full && !/[.:]$/.test(p.t) && p.t.length > 45 || /^[a-z]/.test(v) && p.t.length > 45)) { p.t += (/[a-z]-$/.test(p.t) && /^[a-z]/.test(v) ? '' : ' ') + v; p.x2 = s.x2; p.y = s.y; continue; }
    o.push({ ...s, t: v, b, ind: step });
  }
  return o.filter(l => l.t);
}
async function fromDocx(buf) {
  await load('fflate.js'); let z, sum = 0, cnt = 0;
  try { z = window.fflate.unzipSync(new Uint8Array(buf), { filter: f => { if (!/^word\/(document|header\d*)\.xml$/.test(f.name)) return false; if ((sum += f.originalSize) > 2e7 || ++cnt > 12) throw 0; return true; } }); } catch { throw fail('This Word file could not be opened. Save it again as .docx or PDF and try once more.'); }
  if (!z['word/document.xml']) throw fail('This is not a Word CV that we can read. Save it as .docx or PDF and try again.');
  const out = [], own = (p, tag) => [...p.getElementsByTagName(tag)].filter(x => { let q = x.parentNode; while (q && q.nodeName !== 'w:p') q = q.parentNode; return q === p; });
  const para = p => {
    let t = '', bold = 0, z = 0; own(p, 'w:r').forEach(r => { let s = ''; [...r.childNodes].forEach(c => { if (c.nodeName === 'w:t') s += c.textContent; if (c.nodeName === 'w:tab') s += '\t'; if (c.nodeName === 'w:br' || c.nodeName === 'w:cr') s += '\n'; }); const pr = [...r.childNodes].find(c => c.nodeName === 'w:rPr'), sz = pr?.getElementsByTagName('w:sz')[0]; if (sz && s.trim()) z = Math.max(z, +sz.getAttribute('w:val') / 2); if (pr?.getElementsByTagName('w:b').length) bold += s.length; t += s; });
    const li = own(p, 'w:numPr').length > 0 || /list/i.test(own(p, 'w:pStyle')[0]?.getAttribute('w:val') || '');
    return t.split('\n').map(clean).filter(Boolean).map(s => ({ t: BUL.test(s) ? s.replace(BUL, '') : s, b: li || BUL.test(s), z, bold: bold > t.length * .6 })).filter(l => l.t);
  };
  const walk = n => [...n.childNodes].forEach(c => {
    if (c.nodeName === 'mc:Fallback') return;
    if (c.nodeName === 'w:tr') { const cells = [...c.childNodes].filter(x => x.nodeName === 'w:tc').map(x => [...x.getElementsByTagName('w:p')].flatMap(para)); if (cells.length > 1 && cells.every(x => x.length < 2)) { const t = cells.flat().map(x => x.t).join('\t'); if (t) out.push({ t, b: false, z: 0 }); return; } }
    if (c.nodeName === 'w:p') { [...c.getElementsByTagName('w:txbxContent')].filter(x => { let q = x.parentNode; while (q !== c) { if (q.nodeName === 'mc:Fallback' || q.nodeName === 'w:txbxContent') return false; q = q.parentNode; } return true; }).forEach(walk); out.push(...para(c)); return; }
    walk(c);
  });
  Object.keys(z).sort((a, b) => /document/.test(a) - /document/.test(b)).forEach(k => { const x = new DOMParser().parseFromString(new TextDecoder().decode(z[k]), 'application/xml'); if (x.getElementsByTagName('parsererror').length) { if (/document/.test(k)) throw fail('This Word file is damaged. Save it again as .docx or PDF, or paste the text.'); return; } walk(x); });
  if (out.map(l => l.t).join('').length < 40) throw fail('This Word file has no readable text. It may contain only a picture. Paste the text instead.', 'scan');
  return out;
}
const fromText = s => s.split(/\r?\n/).map(clean).filter(Boolean).map(t => ({ t: BUL.test(t) ? t.replace(BUL, '') : t, b: BUL.test(t), z: 0 })).filter(l => l.t);

/* ---------- lines to CV sections ---------- */
const H = [
  ['skip', /^(curriculum vitae|resume|résumé|cv|bio ?data)$/],
  ['sum', /^((professional|career|personal|executive|profile|work|brief) )?(summary|profile|objective|overview|statement)( statement)?$|^about( me)?$|^(career )?objectives?$|^summary of qualifications$/],
  ['exp', /^((work|professional|employment|relevant|career|job|industry|organi[sz]ational|previous|current|working|teaching|clinical) )?(experience|history)( details| summary)?$|^employment( details| record)?$|^(internships?|work experience and internships?|experience and internships?|career progression|professional background|internship experience)$/],
  ['edu', /^(education|academics?|qualifications?)( and training)?$|^(education|educational|academic|scholastic) (background|qualifications?|details|credentials|record|profile|history)( and training)?$|^professional (qualifications?|credentials)$|^education and (training|qualifications?|certifications?)$/],
  ['skl', /^((top|key|core|technical|professional|computer|it|soft|main|relevant|functional|other|personal|clinical|additional) )*(skills?|competenc(y|ies)|strengths?|expertise|proficienc(y|ies))( and .{3,25}| set| summary)?$|^areas? of (expertise|strength)$|^(tools|technologies|tools and technologies|skill ?set|it knowledge|computer knowledge)$/],
  ['crt', /^(professional |training and |courses and |licen[cs]es and )?(certifications?|certificates?|licen[cs]es|trainings?|courses|courses and certifications|certifications and (trainings?|courses|licen[cs]es)|trainings? and certifications?)$/],
  ['lng', /^(languages?|languages? (known|skills|proficiency)|linguistic skills)$/],
  ['ach', /^((key|major|academic|personal|professional|notable|selected) )?(achievements?|awards?|accomplishments?|honou?rs|projects?|publications?|volunteering|volunteer (work|experience)|extra ?curricular( activities)?|activities|recognitions?|awards? and .{3,25}|achievements? and .{3,25}|honou?rs and awards|leadership( experience)?|positions? of responsibility)$/],
  ['ref', /^references?$/], ['per', /^personal (details?|information|data|info|dossier|particulars)$/], ['con', /^contacts?( (details?|information|info|me|us))?$/], ['oth', /^(declaration|hobbies|interests|hobbies and interests|interests and hobbies|personal interests)$/]
];
const norm = t => t.toLowerCase().replace(/&/g, ' and ').replace(/[^\p{L} ]/gu, ' ').replace(/\s+/g, ' ').trim();
function kind(t) { if (t.length > 48 || /\t/.test(t.trim())) return null; let n = norm(t); if (!n) return null; if (/^(\p{L} ){3,}\p{L}$/u.test(n)) n = n.replace(/ /g, ''); return H.find(([, r]) => r.test(n))?.[0] || null; }
const MON = '(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)';
const PT = `(?:(?:\\d{1,2}(?:st|nd|rd|th)?[\\s-]+)?${MON}\\.?[\\s,'’-]*(?:(?:19|20)\\d\\d|\\d\\d)(?!\\d)|(?:\\d{1,2}[/.-]){1,2}(?:19|20)\\d\\d|(?:19|20)\\d\\d)`, NOW = '(?:present|current(?:ly)?(?: working)?|till (?:date|now)|to date|date|now|today|ongoing|continuing|till today)';
const RNG = new RegExp(`\\(?\\s*(?:from\\s+)?(${PT})\\s*(?:-|–|—|\\bto\\b|\\btill\\b|\\buntil\\b|~)+\\s*(${PT}|${NOW}|(?:\\d\\d)(?!\\d))\\s*\\)?`, 'i'), SINCE = new RegExp(`\\(?\\s*(?:since|from)\\s+(${PT})(?:\\s*(?:onwards?|till))?\\s*\\)?`, 'i'), ONE = new RegExp(`\\(?\\s*(${PT})\\s*\\)?`, 'i');
const nice = s => s.replace(/\s+/g, ' ').replace(/\b[a-z]/g, c => c.toUpperCase()).replace(/\b([A-Z]{3,})\b/g, w => w[0] + w.slice(1).toLowerCase()).trim();
const DUR = /\(?\s*\b\d+\+? ?(?:years?|yrs?)(?:,? ?(?:and )?\d+ ?(?:months?|mos?))?\s*\)?|\(?\s*\b\d+ ?(?:months?|mos)\s*\)?/i;
function range(t) { let m = t.match(RNG); if (m) { let to = new RegExp('^' + NOW + '$', 'i').test(m[2]) ? '' : nice(m[2]); if (/^\d\d$/.test(to)) to = m[1].match(/(19|20)\d\d/)?.[0].slice(0, 2) + to; return { from: nice(m[1]), to, rest: t.replace(m[0], '\t').replace(DUR, '\t') }; } m = t.match(SINCE); return m ? { from: nice(m[1]), to: '', rest: t.replace(m[0], '\t') } : null; }
const ORG = /\b(ltd|limited|pvt|private|inc|llp|llc|plc|gmbh|corp(oration)?|company|co\.|bank|hospitals?|school|college|university|group|industries|solutions|technologies|services|pharma(ceuticals?)?|institute|clinic|labs?|laboratories|foundation|hotels?|systems|enterprises|biotech|healthcare|sciences|academy|trust|agency|motors|foods|insurance|finance|telecom|retail|stores?|restaurant|associates|international|consultancy|infotech|builders|constructions?|logistics|airlines|ministry|department|society|ngo)\b/i;
const ROLE = /\b(manager|engineer|executive|officer|assistant|analyst|developer|nurse|teacher|lecturer|professor|director|head|lead(er)?|intern|trainee|consultant|specialist|representative|supervisor|coordinator|accountant|clerk|designer|driver|technician|administrator|operator|associate|president|ceo|cfo|cto|founder|owner|advisor|adviser|architect|chef|cook|waiter|receptionist|cashier|secretary|editor|writer|journalist|lawyer|advocate|doctor|physician|pharmacist|therapist|dietitian|dietician|scientist|researcher|programmer|tester|planner|buyer|agent|guard|electrician|plumber|welder|fitter|mechanic|worker|helper|partner|principal|tutor|instructor|trainer|counsellor|auditor|staff|apprentice|foreman|machinist|surveyor|inspector|steward|captain|pilot|mr|bde|tl|asm|rsm|fellow|volunteer|freelancer?)\b/i;
const DEG = /\b(b\.? ?(tech|sc|com|a|e|ed|pharm(a|acy)?|arch|b\.?a|c\.?a|h\.?m|des|p\.?t)|m\.? ?(tech|sc|com|a|e|ed|pharm(a)?|b\.?a|c\.?a|d|s|phil|des)|bachelors?|masters?|diploma|ph\.? ?d|doctorate|x(ii|i)?(th)?|10th|12th|10 ?\+ ?2|hsc|ssc|sslc|puc|intermediate|(senior|higher)? ?secondary|high school|matric(ulation)?|degree|pg ?dm?|pgdca|post ?graduat\w+|graduat\w+|ll\.?[bm]|mbbs|bds|gnm|anm|iti|a[- ]levels?|gcses?|associate of|certificate)\b\.?/i;
const EDO = /\b(university|college|school|institute|icai|icsi|icmai|iit|nit|iim|board|cbse|icse|isc|academy|vidyalaya|vidyapeeth|polytechnic|ignou|aktu|faculty|univ|campus|convent)\b/i;
const PLACE = /^[A-Z][\p{L} .'-]{1,30}(, ?[A-Z][\p{L} .'-]{1,30}){1,2}$/u, EMAIL = /[\w.+-]+@[\w-]+(?:\.[\w-]+)+/, PHONE = /(?:\+|\b00)?\(?\d[\d\s()./-]{7,17}\d/, LINK = /(?:https?:\/\/)?(?:www\.)?(?:linkedin\.com\/[\w/%.-]+|github\.com\/[\w/.-]+|behance\.net\/[\w/.-]+|[\w-]+\.(?:com|in|io|me|dev|net|org)(?:\/[\w/%.-]*)?)/i;
const short = l => !l.b && l.t.length < 95 && !/[.;]$/.test(l.t.replace(/\b(ltd|inc|co|pvt)\.$/i, '')) && l.t.split(' ').length < 14;
const trimS = s => s.replace(/^[\s,|•·–—:;()-]+|[\s,|•·–—:;(-]+$/g, '').replace(/\(\s*\)/g, '').trim();
const parts = t => t.split(/\t|\s*[|•·]\s*|\s+[–—-]\s+|\s+(?:at|@)\s+(?=[A-Z])/).map(trimS).filter(Boolean);

function parse(L) {
  L.forEach((l, i) => { const n = L[i + 1]; if (n && /linkedin\.com\/\S*$/i.test(l.t) && /^\S+ \(linkedin\)$/i.test(n.t)) { l.t += n.t; n.t = ''; } l.t = l.t.replace(/\s*\((linkedin|mobile|work|home|personal|portfolio|company|other)\)$/i, ''); }); L = L.filter(l => l.t);
  const d = { name: '', role: '', email: '', phone: '', city: '', link: '', summary: '', exp: [], edu: [], skills: '', certs: '', langs: '', ach: '', dob: '', nat: '', visa: '', refs: '' }, S = { top: [], sum: [], exp: [], edu: [], skl: [], crt: [], lng: [], ach: [], ref: [], per: [], con: [], oth: [] }, spare = [];
  let cur = 'top', hz = 0, col = ''; const last = {};
  L.forEach(l => {
    if (l.c && l.c !== col) { if (l.c !== 'F' && (col || l.c === 'R')) cur = last[l.c] || 'top'; col = l.c; }
    const k = kind(l.t), sub = cur === 'exp' && k === 'ach' && (/:$/.test(l.t) || l.b || hz && l.z && l.z < hz - .8);
    if (k === 'skip') return; if (cur === 'exp' && /^(key |main |major )?(roles?|responsibilit|duties|job (profile|description|responsib)|roles? and)/i.test(l.t) && l.t.length < 42 && /(responsibilities|duties|profile|description|roles?)\s*:?-?$/i.test(l.t)) return; if (sub) return;
    if (k && !l.b) { cur = k; last[l.c] = k; hz ||= l.z; return; }
    const m = l.t.match(/^([^:\t]{4,34}):\s*(.+)$/), k2 = m && cur !== 'exp' && kind(m[1]); if (k2 && ['sum', 'skl', 'lng', 'crt'].includes(k2) && !(cur === 'skl' && k2 === 'lng')) { S[k2].push({ ...l, t: m[2], b: true }); if (!l.b) cur = cur === 'per' || cur === 'skl' ? cur : k2; return; }
    S[cur].push(l);
  });
  /* contact details */
  const heads = [...S.top, ...S.con, ...S.per], all = L.map(l => l.t).join('\n'), grab = r => { for (const l of heads) { const m = l.t.match(r); if (m) { l.t = l.t.replace(m[0], '\t'); return m[0].trim(); } } return ''; };
  d.email = grab(EMAIL) || all.match(EMAIL)?.[0] || '';
  const li = heads.find(l => /linkedin\.com/i.test(l.t)); d.link = li ? li.t.match(LINK)[0] : grab(LINK); if (li) li.t = li.t.replace(d.link, '\t'); d.link = d.link.replace(/^https?:\/\/(www\.)?/, '');
  heads.forEach(l => { const m = l.t.match(/(?:date of birth|d\.? ?o\.? ?b\.?|born)\s*[:\t-]*\s*([^\t|]{6,24})/i); if (m) { d.dob = trimS(m[1]); l.t = l.t.replace(m[0], ''); } const n = l.t.match(/nationality\s*[:\t-]*\s*([\p{L} ]{3,24})/iu); if (n) { d.nat = trimS(n[1]); l.t = l.t.replace(n[0], ''); } const g = l.t.match(/languages?(?: known)?\s*[:\t-]+\s*(.+)/i); if (g) { S.lng.push({ t: g[1] }); l.t = ''; } });
  for (const l of heads) { const m = l.t.match(PHONE); if (m && m[0].replace(/\D/g, '').length >= 9 && !RNG.test(m[0])) { if (!d.phone) d.phone = m[0].trim(); l.t = l.t.replace(m[0], '\t'); } }
  const lab = /^(e-?mail( id| address)?|(mobile|phone|tel(ephone)?|contact|mob|cell|ph)( ?(no|number|num))?\.?|linked ?in( profile| url)?|website|address|location|name|residence|current address|permanent address|city)\s*[:.\t-]*\s*/i;
  const bits = heads.flatMap(l => { const a = /^\W*(current |permanent )?address|^\W*location/i.test(l.t); return l.t.split(/\t|\s*[|•·]\s*|\s{3,}/).map(t => ({ t: trimS(trimS(t).replace(lab, '')), z: l.z || 0, a, top: S.top.includes(l) })); }).filter(x => x.t && !/^[\W\d]*$/.test(x.t));
  const isName = x => /^[\p{L}\p{M} .'’-]{3,42}$/u.test(x.t) && x.t.split(/\s+/).length < 6 && !kind(x.t) && !/^[a-z]/.test(x.t) && !ORG.test(x.t);
  const top = bits.filter(x => x.top && isName(x)), big = Math.max(0, ...top.map(x => x.z)), pick = (big && top.find(x => x.z === big)) || top.find(x => !ROLE.test(x.t)) || top[0];
  let nm = pick; if (big || !pick) { const c = L.slice(0, 80).filter(l => !kind(l.t) && isName(l) && !l.b && !ROLE.test(l.t)).sort((a, b) => (b.z || 0) - (a.z || 0))[0]; if (c?.z > big + 1) nm = c; }
  if (nm) { d.name = nm.t.replace(/^(mr|mrs|ms|dr)\.? /i, m => m); [...Object.values(S)].forEach(a => { const i = a.findIndex(l => l === nm); if (i > -1) a.splice(i, 1); }); if (/^[^a-z]+$/.test(d.name)) d.name = d.name.toLowerCase().replace(/(^|[\s.'’-])(\p{L})/gu, (m, a, b) => a + b.toUpperCase()); }
  const rest = bits.filter(x => x !== nm && x !== pick), take = fn => { const i = rest.findIndex(fn); return i < 0 ? '' : rest.splice(i, 1)[0].t; };
  d.role = take(x => x.top && x.t.length < 70 && !/\d{3}/.test(x.t) && ROLE.test(x.t) && !/[.]$/.test(x.t) && x.t.split(' ').length < 10); d.city = take(x => x.a) || take(x => PLACE.test(x.t.replace(/[\s,-]*\d{5,6}$/, ''))) || take(x => /\b\d{6}\b/.test(x.t)) || take(x => x.top && /^[A-Z][\p{L}.'-]+( [A-Z][\p{L}.'-]+){0,2}$/u.test(x.t) && !ROLE.test(x.t));
  const sum = S.sum.map(l => l.t.replace(/\t/g, ' ')); if (!sum.length) for (let t; (t = take(x => x.t.length > 90));) sum.push(t);
  d.summary = sum.join(' '); spare.push(...rest.map(x => x.t));

  /* jobs */
  const X = S.exp, at = X.map((l, i) => l.t.length < 150 && !(l.b && l.t.length > 100) && range(l.t) ? i : -1).filter(i => i > -1);
  const job = () => ({ role: '', org: '', loc: '', from: '', to: '', p: [] });
  if (!at.length) { let j = null; X.forEach((l, i) => { if (short(l) && (!j || j.p.length) && (ROLE.test(l.t) || ORG.test(l.t) || l.bold) && !/\bexperience\b|^\d/i.test(l.t) && X[i + 1]) { j = job(); d.exp.push(j); name(j, parts(l.t)); } else { if (!j) { j = job(); d.exp.push(j); } if (!j.p.length && short(l) && !j.org && ORG.test(l.t)) name(j, parts(l.t), true); else j.p.push(l.t); } }); }
  else {
    const off = Math.min(at[0], 2), used = new Set(), jobs = at.map((i, n) => {
      const r = range(X[i].t), j = Object.assign(job(), { from: r.from, to: r.to, i, a: i }), own = parts(r.rest), prev = n ? at[n - 1] : -1; used.add(i); let h = [...own];
      const LB = /^(designation|position|role|job title|title|company|company name|organi[sz]ation|employer|name of company|location|department)\s*[:-]\s*\S/i, lb = X.map((x, k) => k).filter(k => LB.test(X[k].t) && !used.has(k)); let k1 = i - 1, k2 = i + 1; while (lb.includes(k1)) { used.add(k1); j.a = k1; h.unshift(X[k1--].t); } while (lb.includes(k2) && (!at.includes(k2))) { if (k1 < i - 1) break; used.add(k2); h.push(X[k2++].t); }
      const lone = own.length < 2 && !(own[0] && ORG.test(own[0]) && ROLE.test(own[0]));
      if (lone && h.length === own.length && at[0] > 0) for (let k = i - 1, c = 0; k > prev && c < off && h.length < 3; k--, c++) { if (!short(X[k]) || used.has(k)) break; used.add(k); j.a = k; h = [...parts(X[k].t), ...h]; }
      if (h.length < 2) for (let k = i + 1, c = own.length ? 1 : 2; k < X.length && c > 0; k++, c--) { if (!short(X[k]) || at.includes(k) || /:$/.test(X[k].t)) break; used.add(k); h.push(...parts(X[k].t)); }
      name(j, h); return j;
    });
    X.forEach((l, i) => { if (used.has(i)) return; const j = [...jobs].reverse().find(j => j.a <= i); j ? j.p.push(l.t) : spare.push(l.t); }); d.exp = jobs;
  }
  function name(j, h, add) {
    h = h.flatMap(x => { const m = x.match(/^(?:designation|position|role|job title|title)\s*[:-]\s*(.+)/i), o = x.match(/^(?:company|organi[sz]ation|employer|company name|name of company)\s*[:-]\s*(.+)/i); if (m) { j.role = m[1]; return []; } if (o) { j.org = o[1]; return []; } const lc = x.match(/^location\s*[:-]\s*(.+)/i); if (lc) { j.loc = lc[1]; return []; } return /^(duration|period|tenure|from|dates?)\s*:?$/i.test(x) ? [] : [x.replace(/^(duration|period|tenure)\s*:\s*/i, '')]; });
    if (h.length === 1 && h[0].includes(',') && ROLE.test(h[0])) { const c = h[0].split(/,\s*/), i = c.findIndex((x, n) => n && !ROLE.test(x)); if (i > 0) h = [c.slice(0, i).join(', '), c.slice(i).join(', ')]; }
    const get = fn => { const i = h.findIndex(fn); return i < 0 ? '' : h.splice(i, 1)[0]; };
    j.org ||= get(x => ORG.test(x) && !(ROLE.test(x) && h.length > 1 && !/\b(ltd|limited|pvt|inc|llp|llc)\b/i.test(x))); if (!add) { j.role ||= get(x => ROLE.test(x)) || (j.org ? get(x => !PLACE.test(x)) : h.shift()) || ''; j.org ||= get(x => !PLACE.test(x)) || h.shift() || ''; }
    const m = j.org.match(/^(.*?\b(?:ltd|limited|inc|llp|llc)\b\.?)\s*[,(]\s*([^)]+)\)?$/i); const c = j.org.indexOf(','), tail = j.org.slice(c + 1).trim(); if (m) { j.org = m[1]; j.loc = m[2]; } else if (c > 0 && !ORG.test(tail) && /^[A-Z][\p{L} .'-]+(, ?[A-Z][\p{L} .'-]+){0,2}$/u.test(tail)) { j.org = j.org.slice(0, c); j.loc ||= tail; } if (h.length) { const x = h.shift(); if (!j.loc && x.length < 45) j.loc = x; else j.p.push(x); } j.p.push(...h);
  }
  d.exp.forEach(j => { if (!j.loc && j.org && j.p.length > 1 && /^[A-Z][\p{L} .'-]{2,24}(, ?[A-Z][\p{L} .'-]{2,24}){0,2}$/u.test(j.p[0]) && j.p[0].split(' ').length < 6 && !/[.]$/.test(j.p[0]) && X.some(l => l.t === j.p[0] && !l.b)) j.loc = j.p.shift(); });
  d.exp = d.exp.map(j => ({ role: j.role, org: j.org, loc: j.loc, from: j.from, to: j.to, pts: j.p.map(t => t.replace(/\t/g, ' ')).join('\n') })).filter(j => j.role || j.org || j.pts);

  /* education */
  const HEAD = /^(qualifications?|degree|course|exam(ination)?|board|university|institut(e|ion)|school|college|year|passing|of|percentage|marks|cgpa|division|class|s\.?no\.?|sr\.?|name|and|stream|%|\/|grade|specialization)+$/i; let e = null; const ed = () => (e = { deg: '', org: '', from: '', to: '', x: [] }, d.edu.push(e), e);
  S.edu.forEach(l => {
    if (l.t.split(/[\s\t/]+/).every(w => HEAD.test(w))) return; let t = l.t, r = range(t), y = null; if (r) t = r.rest; else if ((y = t.match(ONE))) t = t.replace(y[0], '\t'); t = t.replace(/\s+(in|in the year|year)\s*(?=\t|$)/i, '').replace(/\s+(passed|completed)\b/i, '');
    let p = parts(t).flatMap(x => { if (!(DEG.test(x) && EDO.test(x))) return [x]; const c = x.split(/,\s*|\s+from\s+/), i = c.findIndex((q, n) => n && EDO.test(q)); return i > 0 ? [c.slice(0, i).join(', '), c.slice(i).join(', ')] : [x]; });
    const deg = p.findIndex(x => DEG.test(x) && !(EDO.test(x) && !/bachelor|master|diploma|b\.|m\.|high school|secondary/i.test(x))), org = p.findIndex((x, i) => i !== deg && EDO.test(x));
    if (!e || deg > -1 && e.deg || org > -1 && e.org || (r || y) && e.to && (deg > -1 || org > -1)) ed();
    if (deg > -1) e.deg = p[deg]; if (org > -1) e.org = p[org]; if (r) { e.from ||= r.from; e.to ||= r.to || 'Present'; } else if (y) e.to ||= nice(y[1]);
    p.filter((x, i) => i !== deg && i !== org).forEach(x => { if (!e.deg && !/\d/.test(x) && x.length < 80) e.deg = x; else if (!e.org && !/^\W*[\d.]+ ?(%|cgpa|gpa)?|percent|cgpa|gpa|grade|marks|division/i.test(x) && x.length < 80) e.org = x; else e.x.push(x); });
  });
  d.edu = d.edu.map(({ x, ...e }) => ({ ...e, deg: [e.deg, ...x].filter(Boolean).join(', ') }));

  /* lists */
  const uniq = a => [...new Map(a.map(x => [x.toLowerCase(), x])).values()], split = a => uniq(a.flatMap(l => l.t.replace(/^[^:,\t]{3,30}:\s*/, '').split(/\t|[,;|•·●]\s*|\s{3,}/)).map(s => trimS(s).replace(/\.$/, '')).filter(Boolean));
  const sk = []; S.skl.forEach(l => { const p = sk.at(-1); p && !l.b && !p.b && /[,;|•]/.test(p.t) && !/^[^:,]{3,30}:/.test(l.t) ? p.t += ' ' + l.t : sk.push({ ...l }); }); d.skills = split(sk).join(', '); d.langs = split(S.lng).join('\n'); d.certs = S.crt.map(l => l.t.replace(/\t/g, ', ')).join('\n'); d.ach = S.ach.map(l => l.t.replace(/\t/g, ', ')).join('\n'); d.refs = S.ref.map(l => l.t.replace(/\t/g, ', ')).join('\n'); spare.push(...S.oth.map(l => l.t));
  return { d, spare: uniq(spare.map(s => s.replace(/\t/g, ' ').trim()).filter(s => s.length > 2 && !lab.test(s + ':') )).join('\n') };
}
/* best matching field, from skills and job titles that appear in the CV */
function field(d, IND) {
  const t = ' ' + [d.role, d.role, d.skills, d.summary, ...d.exp.flatMap(e => [e.role, e.role, e.org, e.pts]), ...d.edu.map(e => e.deg)].join(' ').toLowerCase().replace(/[^\p{L}\p{N}+#]+/gu, ' ') + ' ', stop = new Set('and management senior manager lead head team associate assistant professional officer executive specialist customer service services communication reporting planning support work development quality control training general operations business'.split(' '));
  const has = w => w.length > 2 && t.includes(' ' + w + ' '), w = s => s.toLowerCase().split(/[^\p{L}\p{N}+#]+/u).filter(Boolean);
  const r = IND.map(i => { let n = 0; i.skills.forEach(s => { if (has(w(s).join(' '))) n += 3; }); new Set([...w(i.name), ...w([].concat([i.role, i.prev]).join(' '))]).forEach(x => { if (!stop.has(x) && has(x)) n += 2; }); return [n, i.id]; }).sort((a, b) => b[0] - a[0]); return r[0][0] >= 4 ? r[0][1] : '';
}
window.CVREAD = {
  parse, fromText, field, fromPdf,
  async file(f) {
    if (f.size > 15e6) throw fail('This file is larger than 15 MB. Save a smaller copy and try again.'); const n = f.name.toLowerCase(), b = await f.arrayBuffer(), h = String.fromCharCode(...new Uint8Array(b.slice(0, 5)));
    if (h.startsWith('%PDF') || n.endsWith('.pdf')) return parse(await Promise.race([fromPdf(b), new Promise((_, j) => setTimeout(() => j(fail('This PDF is taking too long to read. Try the Word version or paste the text.')), 45000))])); if (h.startsWith('PK')) return parse(await fromDocx(b));
    if (n.endsWith('.txt') || f.type === 'text/plain') return parse(fromText(new TextDecoder().decode(b)));
    if (n.endsWith('.doc') || h.startsWith('\u00d0\u00cf')) throw fail('This is an old Word file (.doc). Open it in Word, save it as .docx or PDF, then try again.');
    if (/^image\//.test(f.type)) throw fail('This is a picture. Choose the PDF or Word file of your CV, or paste the text.', 'scan'); throw fail('Choose a PDF or Word (.docx) file.');
  }
};
})();
