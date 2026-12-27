// Template engine: 10 layouts x 10 styles = 100 templates for each industry.
(() => {
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const LAYOUTS = [
  ['Classic', 1], ['Modern', 1], ['Banner', 1], ['Side tint', 2], ['Side bold', 2],
  ['Right rail', 2], ['Margin', 1], ['Timeline', 1], ['Executive', 1], ['Monogram', 1]
].map(([name, cols]) => ({ name, cols }));
// body font, heading font, colour slot, heading look, skills look
const STYLES = [
  ['Oxford', 'SourceSans3', 'SourceSans3', 0, 'rule', 'list'],
  ['Geneva', 'WorkSans', 'WorkSans', 1, 'plain', 'chips'],
  ['Boston', 'PTSerif', 'PTSerif', 2, 'rule', 'dots'],
  ['Tokyo', 'IBMPlexSans', 'IBMPlexSans', 0, 'bar', 'chips'],
  ['Milan', 'NunitoSans', 'Montserrat', 1, 'fill', 'chips'],
  ['Vienna', 'EBGaramond', 'EBGaramond', 3, 'both', 'dots'],
  ['Dubai', 'SourceSans3', 'Merriweather', 4, 'rule', 'grid'],
  ['Oslo', 'NunitoSans', 'NunitoSans', 2, 'tint', 'grid'],
  ['Sydney', 'WorkSans', 'Montserrat', 0, 'short', 'outline'],
  ['Zurich', 'IBMPlexSans', 'Merriweather', 1, 'both', 'list']
].map(([name, body, head, color, h, sk]) => ({ name, body, head, color, h, sk }));
const FONTS = { SourceSans3: 'Source Sans', WorkSans: 'Work Sans', PTSerif: 'PT Serif', IBMPlexSans: 'IBM Plex', NunitoSans: 'Nunito Sans', EBGaramond: 'EB Garamond', Merriweather: 'Merriweather', Montserrat: 'Montserrat' };
const REGIONS = {
  US: { name: 'USA & Canada', page: 'letter', word: 'Resume', photo: 0, fields: [], tip: 'One or two pages, no photo, no date of birth.' },
  UK: { name: 'United Kingdom & Ireland', page: 'a4', word: 'CV', photo: 0, fields: ['refs'], tip: 'Up to two A4 pages, no photo or date of birth.' },
  EU: { name: 'Europe', page: 'a4', word: 'CV', photo: 1, fields: ['nat'], tip: 'A photo is optional in many countries. Languages matter.' },
  DE: { name: 'Germany, Austria & Switzerland', page: 'a4', word: 'CV', photo: 1, fields: ['dob', 'nat'], tip: 'A photo and personal details are common but optional.' },
  IN: { name: 'India & South Asia', page: 'a4', word: 'Resume', photo: 0, fields: ['dob'], tip: 'Two A4 pages. Add personal details only when asked.' },
  ME: { name: 'Gulf & Middle East', page: 'a4', word: 'CV', photo: 1, fields: ['nat', 'visa', 'dob'], tip: 'Employers often ask for nationality, visa status and a photo.' },
  AP: { name: 'Southeast & East Asia', page: 'a4', word: 'Resume', photo: 1, fields: ['nat'], tip: 'Photos are common in several countries. Check the job advert.' },
  AU: { name: 'Australia & New Zealand', page: 'a4', word: 'Resume', photo: 0, fields: ['visa', 'refs'], tip: 'Two to three pages, work rights and referees help.' },
  AF: { name: 'Africa', page: 'a4', word: 'CV', photo: 0, fields: ['nat', 'refs'], tip: 'Two A4 pages. Referees are often expected.' },
  LA: { name: 'Latin America', page: 'a4', word: 'CV', photo: 1, fields: ['nat'], tip: 'One or two pages. A photo is optional.' }
};
const K = 'summary,exp,edu,skills,certs,langs,ach,personal,refs,contact,present,dob,nat,visa'.split(',');
const LANGS = Object.fromEntries(Object.entries({
  en: 'English|Profile,Experience,Education,Skills,Certifications,Languages,Achievements,Personal details,References,Contact,Present,Date of birth,Nationality,Visa status',
  es: 'Español|Perfil,Experiencia,Formación,Habilidades,Certificaciones,Idiomas,Logros,Datos personales,Referencias,Contacto,Actualidad,Fecha de nacimiento,Nacionalidad,Visado',
  fr: 'Français|Profil,Expérience,Formation,Compétences,Certifications,Langues,Réalisations,Informations personnelles,Références,Contact,Aujourd’hui,Date de naissance,Nationalité,Visa',
  de: 'Deutsch|Profil,Berufserfahrung,Ausbildung,Kenntnisse,Zertifikate,Sprachen,Erfolge,Persönliche Daten,Referenzen,Kontakt,Heute,Geburtsdatum,Staatsangehörigkeit,Visum',
  pt: 'Português|Perfil,Experiência,Formação,Competências,Certificações,Idiomas,Conquistas,Dados pessoais,Referências,Contato,Atual,Data de nascimento,Nacionalidade,Visto',
  it: 'Italiano|Profilo,Esperienza,Istruzione,Competenze,Certificazioni,Lingue,Risultati,Dati personali,Referenze,Contatti,Oggi,Data di nascita,Nazionalità,Visto'
}).map(([k, v]) => { const [name, w] = v.split('|'); return [k, { name, ...Object.fromEntries(w.split(',').map((x, i) => [K[i], x])) }]; }));

const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (h, p) => { const c = rgb(h); return `rgb(${c.map(v => Math.round(v * p + 255 * (1 - p))).join(',')})`; };
const palette = ind => [...ind.colors, '#1f3a5f', '#333333', '#6b2737'];
const SHEET = { a4: [794, 1123], letter: [816, 1056] };

function sample(ind, n = 0) {
  const name = PEOPLE[n % 10], y = new Date().getFullYear(), city = CITIES[n % 10];
  const lead = ind.id === 'fresher' ? `Motivated graduate with a strong base in ${ind.skills.slice(0, 3).join(', ').toLowerCase()}. Quick to learn, dependable and ready to contribute from the first week.`
    : `${ind.role} with 9 years of experience in ${ind.skills[0]}, ${ind.skills[1]} and ${ind.skills[2]}. Known for clear communication, steady delivery and results that can be measured.`;
  const f = ind.id === 'fresher';
  return {
    name, role: ind.role, email: name.toLowerCase().replace(/ /g, '.') + '@example.com', phone: '+00 555 0142', city, link: 'linkedin.com/in/example', summary: lead,
    exp: f ? [{ role: ind.prev, org: 'Example Industries', loc: city, from: 'May ' + (y - 1), to: 'Jul ' + (y - 1), pts: ind.points.slice(0, 1).concat(ind.points[2]).join('\n') }, { role: 'Student Volunteer', org: 'City Learning Centre', loc: city, from: String(y - 2), to: String(y - 1), pts: [ind.points[1], ind.points[3]].join('\n') }]
      : [{ role: ind.role, org: 'Northline Group', loc: city, from: 'Apr ' + (y - 4), to: '', pts: ind.points.slice(0, 3).join('\n') }, { role: ind.prev, org: 'Eastbridge & Co.', loc: city, from: 'Jun ' + (y - 9), to: 'Mar ' + (y - 4), pts: ind.points[3] + '\nPromoted after consistently strong yearly reviews' }],
    edu: [{ deg: ind.degree, org: 'Example University', from: String(f ? y - 3 : y - 12), to: String(f ? y : y - 9) }],
    skills: ind.skills.join(', '), certs: ind.certs.join('\n'), langs: 'English – Fluent\nSpanish – Working level', ach: '',
    dob: '', nat: '', visa: '', refs: 'Available on request'
  };
}

const lines = s => String(s || '').split('\n').map(x => x.trim()).filter(Boolean);
const commas = s => String(s || '').split(/[,\n]/).map(x => x.trim()).filter(Boolean);

function html(o) { // o: {d, ind, layout, style, region, lang, accent, font, dens, photo, showPhoto, letter}
  const L = o.layout, S = STYLES[o.style], R = REGIONS[o.region] || REGIONS.US, W = LANGS[o.lang] || LANGS.en, d = o.d;
  const ac = o.accent || palette(o.ind)[S.color], body = FONTS[o.font] ? o.font : S.body, head = FONTS[o.font] ? o.font : S.head;
  const [w, h] = SHEET[o.page || R.page], dark = L === 4;
  const dates = (a, b, edu) => esc([a, b || (a && !edu ? W.present : '')].filter(Boolean).join(' – '));
  const sec = (k, inner, side) => inner ? `<section class="s s-${k}"><h2 class="k"><span>${esc(W[k])}</span><i></i></h2><div class="c">${inner}</div></section>` : '';
  const ul = a => a.length ? `<ul>${a.map(p => `<li class="k"><b>•</b><span>${esc(p)}</span></li>`).join('')}</ul>` : '';
  const exp = d.exp.filter(e => e.role || e.org || lines(e.pts).length).map(e => `<div class="it">${e.role || e.from ? `<div class="hd k"><u></u><h3>${esc(e.role)}</h3><em>${dates(e.from, e.to)}</em></div>` : ''}${e.org || e.loc ? `<p class="o k">${esc([e.org, e.loc].filter(Boolean).join(', '))}</p>` : ''}${ul(lines(e.pts))}</div>`).join('');
  const edu = d.edu.filter(e => e.deg || e.org).map(e => `<div class="it k"><div class="hd"><u></u><h3>${esc(e.deg)}</h3><em>${dates(e.from, e.to, 1)}</em></div><p class="o">${esc(e.org)}</p></div>`).join('');
  const sk = commas(d.skills), skl = sk.length ? (S.sk === 'dots' ? `<p class="k">${sk.map(esc).join(' &nbsp;•&nbsp; ')}</p>` : S.sk === 'list' ? `<p class="k">${sk.map(esc).join(', ')}</p>` : `<div class="sk ${S.sk}">${sk.map(x => `<span class="k">${esc(x)}</span>`).join(' ')}</div>`) : '';
  const per = ['dob', 'nat', 'visa'].filter(k => d[k]).map(k => `<p class="k"><strong>${esc(W[k])}:</strong> ${esc(d[k])}</p>`).join('');
  const P = { summary: sec('summary', d.summary && `<p class="k">${esc(d.summary)}</p>`), exp: sec('exp', exp), edu: sec('edu', edu), skills: sec('skills', skl), certs: sec('certs', ul(lines(d.certs))), langs: sec('langs', lines(d.langs).map(x => `<p class="k">${esc(x)}</p>`).join('')), ach: sec('ach', ul(lines(d.ach))), personal: sec('personal', per), refs: sec('refs', R.fields.includes('refs') && lines(d.refs).map(x => `<p class="k">${esc(x)}</p>`).join('')) };
  const contact = [d.email, d.phone, d.city, d.link].filter(Boolean);
  const two = LAYOUTS[L].cols === 2, pic = o.showPhoto ? (o.photo ? `<img class="ph" alt="" src="${o.photo}">` : `<div class="ph none"><span>Photo</span></div>`) : '';
  const cl = contact.map(c => `<span>${esc(c)}</span>`).join('<s>|</s>');
  let inner;
  if (o.letter) {
    const t = o.letter;
    inner = `<header class="top"><div class="nm"><h1>${esc(d.name)}</h1><p class="r">${esc(d.role)}</p><p class="ct">${cl}</p></div></header><main class="lt"><p class="k">${esc(t.date)}</p><p class="k">${lines(t.to).map(esc).join('<br>')}</p>${String(t.body).split(/\n\s*\n/).map(p => `<p class="k">${lines(p).map(esc).join('<br>')}</p>`).join('')}</main>`;
  } else {
    const first = { exp: ['summary', 'exp', 'edu', 'skills', 'certs'], skill: ['summary', 'skills', 'exp', 'edu', 'certs'], cert: ['summary', 'certs', 'exp', 'skills', 'edu'], edu: ['summary', 'edu', 'exp', 'skills', 'certs'] }[o.ind.first];
    if (two) {
      const main = [...first.filter(k => !['skills', 'certs'].includes(k)), 'ach', 'refs'], side = [...(o.ind.first === 'cert' ? ['certs', 'skills'] : ['skills', 'certs']), 'langs', 'personal'];
      const nm = `<div class="nm"><h1>${esc(d.name)}</h1><p class="r">${esc(d.role)}</p></div>`;
      inner = `<main>${nm}${main.map(k => P[k]).join('')}</main><aside>${pic}${sec('contact', contact.map(c => `<p class="k" style="font-size:${Math.max(.62, Math.min(1, 185 / (c.length * .68 * .95 * { s: 12.6, m: 13.6, l: 14.8 }[o.dens || 'm']))).toFixed(2)}em">${esc(c)}</p>`).join(''))}${side.map(k => P[k]).join('')}</aside>`;
    } else {
      const mono = L === 9 ? `<div class="mg"><span>${esc(d.name.split(/\s+/).map(x => x[0] || '').slice(0, 2).join(''))}</span></div>` : '';
      inner = `<header class="top">${pic || mono}<div class="nm"><h1>${esc(d.name)}</h1><p class="r">${esc(d.role)}</p>${L === 9 ? '' : `<p class="ct">${cl}</p>`}</div>${L === 9 ? `<p class="ct">${contact.map(c => `<span>${esc(c)}</span>`).join('<br>')}</p>` : ''}</header><main>${[...first, 'ach', 'langs', 'personal', 'refs'].map(k => P[k]).join('')}</main>`;
    }
  }
  const v = `--ac:${ac};--t1:${mix(ac, .1)};--t2:${mix(ac, .3)};--fb:${body};--fh:${head};--fs:${{ s: 12.6, m: 13.6, l: 14.8 }[o.dens || 'm'] * (body === 'EBGaramond' ? 1.12 : 1)}px;--gap:${{ s: 12, m: 17, l: 21 }[o.dens || 'm']}px;width:${w}px;min-height:${h}px`;
  return `<div class="rz L${o.letter && two ? 1 : L} H-${S.h}${o.letter ? ' letter' : two ? ' two' : ''}" data-h="${h}" lang="${o.lang || 'en'}" style="${v}">${inner}</div>`;
}

// Push any line that would cross a page edge to the next page.
function paginate(el) {
  const H = +el.dataset.h, M = 46, top = el.getBoundingClientRect().top;
  el.querySelectorAll('.k').forEach(k => {
    if (k.parentElement.closest('.k')) return;
    let r = k.getBoundingClientRect(), y = r.top - top, bot = r.bottom - top;
    const fst = k.tagName === 'H2' && k.parentElement.querySelector('.c .k'), next = k.tagName === 'H2' ? Math.max(46, fst ? Math.min(160, fst.getBoundingClientRect().bottom - r.bottom + (fst.matches('.hd') ? 66 : 2)) : 0) : k.matches('.hd') ? (k.nextElementSibling?.matches('.o') ? 66 : 46) : k.matches('.o') ? 46 : 0; // keep headings with what follows
    const pg = Math.floor(y / H), lim = (pg + 1) * H - M;
    if (bot + next > lim && r.height < H - 2 * M) {
      const want = (pg + 1) * H + M, t = k.tagName === 'H2' && getComputedStyle(k.parentElement).display === 'grid' ? k.parentElement : k; // side headings move with their section, skill chips move one row at a time
      const ty = t.getBoundingClientRect().top - top;
      if (ty < want) t.style.marginTop = (parseFloat(getComputedStyle(t).marginTop) + want - ty) + 'px';
    }
  });
  const pages = Math.max(1, Math.ceil((el.scrollHeight - 2) / H));
  el.style.minHeight = pages * H + 'px';
  return pages;
}

const need = (src, ok) => ok() ? Promise.resolve() : new Promise((r, j) => { const s = document.createElement('script'); s.src = src; s.onload = r; s.onerror = () => j(new Error('Could not load the export tool. Check your connection.')); document.head.append(s); });
const cache = {};
const b64 = async f => cache[f] ??= await fetch('fonts/' + f).then(r => { if (!r.ok) throw new Error('Font file missing: ' + f); return r.arrayBuffer(); }).then(b => { let s = '', u = new Uint8Array(b); for (let i = 0; i < u.length; i += 8192) s += String.fromCharCode(...u.subarray(i, i + 8192)); return btoa(s); });

// Reads the finished page and writes real, selectable text into a PDF.
async function pdf(o) {
  const tidy = s => s.replace(/^[ \t]*[●•▪■◆✔✓✅➤►★☆➢‣◦*-]+[ \t]*/gmu, '').replace(/[ \t]*(→|➜|➔|=>)[ \t]*/gu, ' to ').replace(/[\u{1f000}-\u{1faff}\u{2600}-\u{27bf}\u{fe0f}\u{200d}●▪■◆►]/gu, '').replace(/[ \t]{2,}/g, ' '), walkText = v => typeof v === 'string' ? tidy(v) : Array.isArray(v) ? v.map(walkText) : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, walkText(x)])) : v;
  o = { ...o, d: walkText(o.d), letter: o.letter && walkText(o.letter) };
  const each0 = v => typeof v === 'string' ? v.normalize('NFC') : Array.isArray(v) ? v.map(each0) : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, each0(x)])) : v;
  o.d = each0(o.d); if (o.letter) o.letter = each0(o.letter);
  const odd = JSON.stringify([o.d, o.letter]).match(/[^\s\u0020-\u007e\u00a0-\u00ac\u00ae-\u0109\u010c-\u0113\u0116-\u011f\u0122-\u0127\u012a-\u012b\u012e-\u0131\u0134-\u0137\u0139-\u013e\u0141-\u0148\u014c-\u014d\u0150-\u0165\u016a-\u0173\u0178-\u017e\u0192\u0218-\u021b\u0237\u2013-\u2014\u2018-\u201a\u201c-\u201e\u2020-\u2022\u2026\u20ac\u20b9\u2122\u2212]/u);
  if (odd) throw Object.assign(new Error(`PDF works with English letters only, and your CV has “${odd[0]}”.`), { script: true });
  await need('jspdf.umd.min.js', () => window.jspdf);
  const box = document.createElement('div'); box.style.cssText = 'position:absolute;left:0;top:0;visibility:hidden;pointer-events:none;width:0;height:0;overflow:hidden';
  box.innerHTML = html(o); document.body.append(box);
  try {
    const el = box.firstChild, used = [...new Set([getComputedStyle(el).fontFamily, getComputedStyle(el.querySelector('h1')).fontFamily])].map(f => f.split(',')[0].replace(/["' ]/g, ''));
    await Promise.all(used.flatMap(f => [400, 700].map(x => document.fonts.load(`${x} 14px ${f}`))));
    await Promise.all([...el.querySelectorAll('img')].map(i => i.decode().catch(() => 0)));
    const pages = paginate(el), H = +el.dataset.h, W = el.offsetWidth, k = .75, base = el.getBoundingClientRect();
    const doc = new jspdf.jsPDF({ unit: 'pt', format: [W * k, H * k], compress: true });
    doc.setProperties({ title: `${o.d.name} – ${o.d.role}`, author: o.d.name });
    for (const f of used) for (const [s, n] of [['normal', 'Regular'], ['bold', 'Bold']]) { const fn = `${f}-${n}.ttf`; doc.addFileToVFS(fn, await b64(fn)); doc.addFont(fn, f, s); }
    for (let p = 1; p < pages; p++) doc.addPage([W * k, H * k]);
    const col = c => { const m = c.match(/[\d.]+/g).map(Number); return m.length > 3 && m[3] === 0 ? null : m.slice(0, 3); };
    const each = (t, b, f) => { for (let p = Math.max(0, Math.floor(t / H)); p < pages && p * H < b; p++) { doc.setPage(p + 1); f(-p * H); } };
    const box2 = (x, y, w, h, c, r) => { if (c && w > .1 && h > .1) each(y, y + h, dy => { doc.setFillColor(...c); r ? doc.roundedRect(x * k, (y + dy) * k, w * k, h * k, r * k, r * k, 'F') : doc.rect(x * k, (y + dy) * k, w * k, h * k, 'F'); }); };
    const cv = document.createElement('canvas').getContext('2d'), range = document.createRange();
    const walk = n => {
      if (n.nodeType === 3) {
        if (!n.data.trim()) return;
        const cs = getComputedStyle(n.parentElement), fs = parseFloat(cs.fontSize), fam = cs.fontFamily.split(',')[0].replace(/["' ]/g, ''), bold = +cs.fontWeight >= 600;
        cv.font = `${bold ? 700 : 400} ${fs}px ${fam}`; const m = cv.measureText('x'), asc = m.fontBoundingBoxAscent / (m.fontBoundingBoxAscent + m.fontBoundingBoxDescent);
        const runs = []; const re = /\S+\s*/g; let q;
        while (q = re.exec(n.data)) { range.setStart(n, q.index); range.setEnd(n, q.index + q[0].trimEnd().length); const rs = range.getClientRects(); if (!rs.length) continue; const r = rs[0], last = runs.at(-1);
          if (rs.length > 1) { let a = null; for (let i = q.index; i < q.index + q[0].trimEnd().length; i++) { range.setStart(n, i); range.setEnd(n, i + 1); const c = range.getBoundingClientRect(); if (a && Math.abs(a.y - c.top) < 3) { a.t += n.data[i]; a.x2 = c.right; } else runs.push(a = { t: n.data[i], x: c.left, x2: c.right, y: c.top, h: c.height }); } continue; }
          if (last && Math.abs(last.y - r.top) < 3) { last.t += ' ' + q[0].trimEnd(); last.x2 = r.right; } else runs.push({ t: q[0].trimEnd(), x: r.left, x2: r.right, y: r.top, h: r.height }); }
        for (const r of runs) {
          const t = cs.textTransform === 'uppercase' ? r.t.toUpperCase() : r.t, y = r.y - base.top, by = y + r.h * asc;
          each(y + r.h / 2, y + r.h / 2 + .1, dy => { doc.setFont(fam, bold ? 'bold' : 'normal'); doc.setFontSize(fs * k); doc.setTextColor(...col(cs.color)); const cs0 = ((r.x2 - r.x) * k - doc.getStringUnitWidth(t) * fs * k) / t.length; doc.text(t, (r.x - base.left) * k, (by + dy) * k, { charSpace: Math.abs(cs0) < .002 ? 0 : cs0 }); });
        }
        return;
      }
      if (n.nodeType !== 1) return;
      const cs = getComputedStyle(n), r = n.getBoundingClientRect(), x = r.left - base.left, y = r.top - base.top; if (cs.display === 'none') return;
      const rad = Math.min(parseFloat(cs.borderTopLeftRadius) || 0, r.height / 2), bw = ['Top', 'Right', 'Bottom', 'Left'].map(s => parseFloat(cs[`border${s}Width`])), bc = col(cs.borderBottomColor);
      if (rad && bw.every(b => b > 0)) { box2(x, y, r.width, r.height, bc, rad); box2(x + bw[0], y + bw[0], r.width - 2 * bw[0], r.height - 2 * bw[0], col(cs.backgroundColor) || [255, 255, 255], rad - bw[0]); }
      else { box2(x, y, r.width, r.height, col(cs.backgroundColor), rad); box2(x, y, r.width, bw[0], col(cs.borderTopColor)); box2(x, y + r.height - bw[2], r.width, bw[2], bc); box2(x, y, bw[3], r.height, col(cs.borderLeftColor)); box2(x + r.width - bw[1], y, bw[1], r.height, col(cs.borderRightColor)); }
      if (n.tagName === 'IMG') { each(y, y + r.height, dy => doc.addImage(n.src, 'JPEG', x * k, (y + dy) * k, r.width * k, r.height * k)); return; }
      n.childNodes.forEach(walk);
    };
    walk(el);
    return doc.output('blob');
  } finally { box.remove(); }
}

// Editable Word file: one plain column, which application systems read most easily.
async function word(o) {
  await need('docx.umd.js', () => window.docx);
  const D = docx, W = LANGS[o.lang] || LANGS.en, R = REGIONS[o.region], S = STYLES[o.style], ac = (o.accent || palette(o.ind)[S.color]).slice(1), d = o.d;
  const T = (t, x = {}) => new D.TextRun({ text: t, ...x }), P = (c, x = {}) => new D.Paragraph({ children: c, spacing: { after: 60 }, ...x });
  const H = k => new D.Paragraph({ heading: D.HeadingLevel.HEADING_1, children: [T(W[k], { bold: true, color: ac, size: 26 })], spacing: { before: 240, after: 80 }, keepNext: true, border: { bottom: { style: D.BorderStyle.SINGLE, size: 6, color: ac, space: 2 } } });
  const B = t => new D.Paragraph({ children: [T(t)], bullet: { level: 0 }, spacing: { after: 30 } });
  const wide = R.page === 'letter' ? 12240 : 11906, tab = [{ type: D.TabStopType.RIGHT, position: wide - 2160 }];
  const pic = o.showPhoto && o.photo && !o.letter ? [new D.Paragraph({ alignment: D.AlignmentType.RIGHT, children: [new D.ImageRun({ data: Uint8Array.from(atob(o.photo.split(',')[1]), x => x.charCodeAt(0)), transformation: { width: 84, height: 100 } })] })] : [];
  const c = [...pic, P([T(d.name, { bold: true, size: 44, color: ac })], { heading: D.HeadingLevel.TITLE }), P([T(d.role, { size: 25 })]), P([T([d.email, d.phone, d.city, d.link].filter(Boolean).join('  |  '))])];
  if (o.letter) { c.push(P([T(o.letter.date)], { spacing: { before: 300, after: 200 } }), ...lines(o.letter.to).map(x => P([T(x)])), ...String(o.letter.body).split(/\n\s*\n/).map(p => P(lines(p).map((x, i) => T(x, i ? { break: 1 } : {})), { spacing: { before: 160 } }))); }
  else {
    const head = (a, f, t, edu) => P([T(a, { bold: true }), T('\t' + [f, t || (f && !edu ? W.present : '')].filter(Boolean).join(' – '), { color: '555555' })], { tabStops: tab, keepNext: true, spacing: { before: 120, after: 20 } });
    const X = { summary: () => [P([T(d.summary)])], exp: () => d.exp.filter(e => e.role || e.org || lines(e.pts).length).flatMap(e => [...(e.role || e.from ? [head(e.role, e.from, e.to)] : []), ...(e.org || e.loc ? [P([T([e.org, e.loc].filter(Boolean).join(', '), { color: ac })], { keepNext: true })] : []), ...lines(e.pts).map(B)]), edu: () => d.edu.filter(e => e.deg || e.org).flatMap(e => [head(e.deg, e.from, e.to, 1), P([T(e.org)])]), skills: () => [P([T(commas(d.skills).join(', '))])], certs: () => lines(d.certs).map(B), ach: () => lines(d.ach).map(B), langs: () => lines(d.langs).map(x => P([T(x)])), personal: () => ['dob', 'nat', 'visa'].filter(k => d[k]).map(k => P([T(W[k] + ': ', { bold: true }), T(d[k])])), refs: () => R.fields.includes('refs') ? lines(d.refs).map(x => P([T(x)])) : [] };
    const has = { summary: d.summary, exp: d.exp.some(e => e.role || e.org || lines(e.pts).length), edu: d.edu.some(e => e.deg || e.org), skills: d.skills, certs: d.certs, ach: d.ach, langs: d.langs, personal: d.dob || d.nat || d.visa, refs: d.refs && R.fields.includes('refs') };
    for (const k of [...{ exp: ['summary', 'exp', 'edu', 'skills', 'certs'], skill: ['summary', 'skills', 'exp', 'edu', 'certs'], cert: ['summary', 'certs', 'exp', 'skills', 'edu'], edu: ['summary', 'edu', 'exp', 'skills', 'certs'] }[o.ind.first], 'ach', 'langs', 'personal', 'refs']) if (has[k]) c.push(H(k), ...X[k]());
  }
  return D.Packer.toBlob(new D.Document({ creator: d.name, title: d.name, styles: { default: { document: { run: { font: 'Calibri', size: 21 } } } }, sections: [{ properties: { page: { size: { width: wide, height: R.page === 'letter' ? 15840 : 16838 }, margin: { top: 1000, bottom: 1000, left: 1080, right: 1080 } } }, children: c }] }));
}

// Hindi and other Indian scripts: lay the pages out here, then let the browser make the PDF, because it joins the letters correctly.
async function print(o) {
  document.getElementById('prn')?.remove();
  const box = document.createElement('div'); box.style.cssText = 'position:absolute;left:0;top:0;visibility:hidden'; box.innerHTML = html(o); document.body.append(box);
  const el = box.firstChild, t = JSON.stringify([o.d, o.letter]);
  const fam = [...new Set([el, el.querySelector('h1')].map(x => getComputedStyle(x).fontFamily.split(',')[0]))];
  await Promise.all([...fam, 'NotoDeva'].flatMap(f => [400, 700].map(w => document.fonts.load(`${w} 14px ${f}`, t).catch(() => 0))));
  await Promise.all([...el.querySelectorAll('img')].map(i => i.decode().catch(() => 0)));
  const n = paginate(el), H = +el.dataset.h, W = el.offsetWidth, letter = REGIONS[o.region].page === 'letter', p = document.createElement('div');
  p.id = 'prn'; p.setAttribute('aria-hidden', 'true'); p.innerHTML = `<style>@media print{@page{size:${letter ? 'letter' : 'A4'};margin:0}}</style>`;
  for (let i = 0; i < n; i++) { const g = document.createElement('div'), k = el.cloneNode(true); g.className = 'pp'; g.style.cssText = `width:${W}px;height:${H - 1}px`; k.style.top = -i * H + 'px'; g.append(k); p.append(g); }
  box.remove(); document.body.append(p); document.documentElement.classList.add('prn');
  const was = document.title; document.title = `${o.d.name || 'My'} ${o.letter ? 'cover letter' : REGIONS[o.region].word}`; setTimeout(() => document.title = was, 60000);
  window.print();
}

window.RZ = { print, esc, LAYOUTS, STYLES, FONTS, REGIONS, LANGS, SHEET, palette, sample, html, paginate, pdf, word, lines, commas };
})();
