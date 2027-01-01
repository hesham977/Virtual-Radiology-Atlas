/* Lectures, question bank and clinical cases: every topic, question and case opens its own view in the imaging viewer. */
import { radShow, radReveal, radLeave, radStudy, radPick, radNames, radNamesOn } from './rad.js?v=r18';
import { solidOpen, solidClose } from './solid.js?v=r18';
import { dn, lang, t as tr } from './i18n.js?v=r18';
import { graded, due } from './shared/review.js';
const $ = (s) => document.querySelector(s);
let X = null, mode = '', wasOpen = false, tok = 0;
let Y = null, H = null;                                  // scenes, learning path of each lecture
/* progress stays in this browser only: answers of questions and cases, topics that were opened */
const KEY = 'vra.progress', load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } }, G = Object.assign({ q: {}, c: {}, l: {}, o: [] }, load());
const keep = () => { try { localStorage.setItem(KEY, JSON.stringify(G)); } catch { /* storage blocked */ } };
const P = { L: [0, 0], Q: ['', 0, '', ''], C: [0, ''], S: [0, 0] }, order = {}, done = new Map();
const AR = {"Due today": "مراجعة اليوم", "Goals and learning path": "الأهداف ومسار التعلم", "Topics read": "موضوعات مقروءة", "Scenes": "مشاهد", "Real films and ultrasound": "أشعة وموجات صوتية حقيقية", "Questions": "أسئلة", "Cases": "حالات", "done": "تم", "right": "صحيح", "Correct.": "إجابة صحيحة.", "Not correct.": "إجابة خاطئة.", "Why not the others": "لماذا الاختيارات الأخرى خاطئة", "Show the answer": "أظهر الإجابة", "All questions": "كل الأسئلة", "All": "الكل", "Direct": "مباشر", "Picture": "صورة", "Clinical": "إكلينيكي", "Advanced": "متقدم", "Not answered": "لم تتم الإجابة", "My mistakes": "أخطائي", "No question fits this choice.": "لا يوجد سؤال بهذا الاختيار.", "Start again": "ابدأ من جديد", "Press again to delete my answers": "اضغط مرة أخرى لمسح إجاباتي", "OSPE result": "نتيجة OSPE", "OSPE: 10 stations": "OSPE: ‏10 محطات", "New round": "جولة جديدة", "Question bank": "بنك الأسئلة", "See the picture": "اعرض الصورة", "All cases": "كل الحالات", "Thorax": "الصدر", "Abdomen": "البطن", "Pelvis": "الحوض", "Head": "الرأس", "Neck": "الرقبة", "Spine": "العمود الفقري", "Limbs": "الأطراف", "Children": "الأطفال", "Vessels": "الأوعية", "Skip": "تخطَّ", "Open in the film viewer": "افتح في عارض الأفلام", "‹ Previous": "السابق", "Next ›": "التالي", "Found.": "صحيح.", "Not there.": "ليس هنا."};
/* words of the window in Arabic when the page is in Arabic; lectures and questions stay in English, the language of teaching */
const u = (x) => (lang() === 'ar' && AR[x]) || x;
const TY = { d: 'Direct', i: 'Picture', c: 'Clinical', a: 'Advanced' };
const teach = () => document.body.classList.contains('teach');
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const md = (x) => esc(x).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
const small = () => innerWidth < 761 || innerHeight < 481;
const mix = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

/* a real film or ultrasound picture in the place of the viewer; at = the point to find */
let F = null;
// a single CT or MR slice with one structure outlined (data/q): size from learn.json, source from the name of the study
const BY4 = ['CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/'], SRC = { ct: ['TotalSegmentator CT dataset, Wasserthal J et al., University Hospital Basel', ...BY4], mr_hvsmr27: ['HVSMR-2.0, Pace DF et al. 2024', ...BY4], mr_spd190: ['SPIDER, van der Graaf JW et al. 2024', ...BY4], mr_t17t: ['Lüsebrink F et al. 2021', 'CC0', 'https://creativecommons.org/publicdomain/zero/1.0/'], mr_kn: ['Open Knee, Erdemir A, Sibole S et al., Cleveland Clinic', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/'] };
function slicePic(k) { const z = X.pics?.[k]; if (!z) return null; const [by, lic, lu] = SRC[Object.keys(SRC).find(a => k.startsWith(a))]; return { id: k, src: `data/q/${k}.webp`, w: z[0], h: z[1], t: 'CT or MR slice with one structure outlined', by, lic, lu, pts: [] }; }
async function film(id, o = {}) {
  const box = $('#lnFilm'); if (!id) { box.hidden = true; box.innerHTML = ''; return; }
  F ||= await fetch('data-film/index.json?v=f6').then(r => r.json()); const x = id.startsWith('q:') ? slicePic(id.slice(2)) : F.items.find(y => y.id === id); if (!x) return;
  box.hidden = false; box.innerHTML = `<div class="fp"><img alt="${esc(o.name ? x.t : 'Radiological picture for this question')}" src="${x.src || `data-film/img/${x.id}.webp?v=f6`}" width="${x.w}" height="${x.h}"></div><small>${esc(x.by)} · ${x.lu ? `<a href="${esc(x.lu)}" target="_blank" rel="noopener">${esc(x.lic)}</a>` : esc(x.lic)}${o.name && !x.src ? ` · <a href="#film=${x.id}">${u('Open in the film viewer')}</a>` : ''}</small>`;
  const fp = box.firstChild, im = fp.firstChild, size = () => { const k = Math.min(box.clientWidth / x.w, (box.clientHeight - 30) / x.h); fp.style.width = `${x.w * k}px`; fp.style.height = `${x.h * k}px`; }; size(); film.size = size;
  const mark = (c) => { const q = x.pts[0]; if (!q || x.m === 'c') return; const i = document.createElement('i'); i.className = c; i.style.left = `${q[1] / 10}%`; i.style.top = `${q[2] / 10}%`; fp.appendChild(i); };
  if (o.find) { im.style.cursor = 'crosshair'; im.onclick = (e) => { const r = im.getBoundingClientRect(), dx = (e.clientX - r.left) / r.width - x.pts[0][1] / 1000, dy = (e.clientY - r.top) / r.height - x.pts[0][2] / 1000, ok = Math.hypot(dx, dy * x.h / x.w) < .13; if (!fp.querySelector('i')) mark(ok ? 'ok' : 'no'); im.onclick = null; im.style.cursor = ''; o.find(ok, x.pts[0][0]); }; }
  film.show = () => { if (!fp.querySelector('i')) mark('ok'); };
}
addEventListener('resize', () => { if (!$('#lnFilm').hidden) film.size?.(); });
const leaveFilm = () => film('');

function shell(selects, body, pos, last, move) {
  const el = $('#learn');
  el.innerHTML = `<div class="lnh">${selects}<button class="lnx" aria-label="Close">&times;</button></div><div class="lnb">${body}</div>`
    + `<div class="lnf"><button class="lnp"${pos <= 1 ? ' disabled' : ''}>${u('‹ Previous')}</button><span>${pos} / ${last}</span><button class="lnn"${pos >= last ? ' disabled' : ''}>${u('Next ›')}</button></div>`;
  $('#learn .lnx').onclick = learnClose; $('#learn .lnp').onclick = () => move(-1); $('#learn .lnn').onclick = () => move(1);
}
const opts = (a, v) => a.map(([k, n]) => `<option value="${esc(k)}"${String(k) === String(v) ? ' selected' : ''}>${esc(n)}</option>`).join('');

function lecture() {
  const [i, j] = P.L, L = X.L[i], T = L.T[j];
  G.l[`${i}.${j}`] = 1; keep(); leaveFilm();
  let h = (j === 0 ? path(i) : '') + `<h3>${esc(T.t)}</h3>`;
  if (T.n) h += `<ul>${T.n.map(x => `<li>${md(x)}</li>`).join('')}</ul>`;
  if (T.tb) h += `<table>${T.tb.map((r, k) => `<tr>${r.map(c => k ? `<td>${md(c)}</td>` : `<th>${md(c)}</th>`).join('')}</tr>`).join('')}</table>`;
  for (const c of T.cl || []) h += `<p class="cl">${md(c)}</p>`;
  shell(`<select class="s1" aria-label="Lecture">${opts(X.L.map((l, k) => [k, `${k + 1}. ${l.t}`]), i)}</select><select class="s2" aria-label="Topic">${opts(L.T.map((q, k) => [k, `${k + 1}. ${q.t}`]), j)}</select>`,
    h, j + 1, L.T.length, (d) => { P.L[1] += d; lecture(); });
  // the last topic of a lecture leads to the next lecture
  const n = $('#learn .lnn'); if (j === L.T.length - 1 && i < X.L.length - 1) { n.disabled = false; n.innerHTML = 'Next lecture &#8250;'; n.onclick = () => { P.L = [i + 1, 0]; lecture(); }; }
  $('#learn .s1').onchange = (e) => { P.L = [+e.target.value, 0]; lecture(); };
  $('#learn .s2').onchange = (e) => { P.L[1] = +e.target.value; lecture(); };
  if (T.v) radShow(T.v);
  for (const b of document.querySelectorAll('#learn .pth button')) b.onclick = () => { const [k, v] = b.dataset.g.split(':'); if (k === 'Q') { P.Q = [v, 0, '', '']; go('Q'); } else if (k === 'C') { P.C = [0, v]; go('C'); } else if (k === 'S') { P.S = [+v - 1, 0]; go('S'); } else location.hash = `film=${v}`; };
}
// goals of the lecture and the way through scenes, films, questions and cases
function path(i) {
  const h = H?.[i]; if (!h) return ''; const n = X.L[i].T.length, seen = X.L[i].T.filter((_, k) => G.l[`${i}.${k}`]).length, qs = X.Q.map((q, k) => k).filter(k => X.Q[k].s === h.q), qd = qs.filter(k => G.q[k] != null).length, qr = qs.filter(k => G.q[k] === X.Q[k].a).length, cs = X.C.map((c, k) => k).filter(k => h.c.includes(X.C[k].g)), cd = cs.filter(k => G.c[k] != null).length;
  const fl = (F?.items || []).filter(x => h.f.includes(x.r)), sc = Y ? Y.map((s, k) => k + 1).filter(k => h.s.includes(Y[k - 1].reg)) : [];
  const st = (d, a, t) => `<button data-g="${d}"><b>${a}</b>${t}</button>`;
  return `<details class="pth" open><summary>${u('Goals and learning path')}</summary><ol>${h.g.map(x => `<li>${esc(x)}</li>`).join('')}</ol><div class="stp"><span class="on"><b>1</b>${u('Topics read')}: ${seen} / ${n}</span>${sc.length ? st('S:' + sc[0], 2, `${u('Scenes')}: ${sc.length}`) : ''}${fl.length ? st('F:' + fl[0].id, 3, `${u('Real films and ultrasound')}: ${fl.length}`) : ''}${st('Q:' + h.q, 4, `${u('Questions')}: ${qd} / ${qs.length} ${u('done')}, ${qr} ${u('right')}`)}${cs.length ? st('C:' + h.c[0], 5, `${u('Cases')}: ${cd} / ${cs.length} ${u('done')}`) : ''}</div></details>`;
}
const store = (id) => (id[0] === 'Q' ? G.q : G.c), num = (id) => id.slice(1);
/* the answer: why it is right, and why each of the other three is not */
function why(q, pick) {
  const L = q.o.map((o, k) => k).filter(k => k !== q.a && q.w?.[k]).sort((a, b) => (b === pick) - (a === pick));
  return `<p class="cl${pick === q.a ? ' y' : ''}">${pick == null ? '' : `<b>${u(pick === q.a ? 'Correct.' : 'Not correct.')}</b> `}${md(q.x)}</p>${L.length ? `<p class="wh">${u('Why not the others')}</p><ul class="wn">${L.map(k => `<li${k === pick ? ' class="me"' : ''}><b>${esc(q.o[k])}:</b> ${md(q.w[k])}</li>`).join('')}</ul>` : ''}`;
}
function choices(q, id, after) {
  const box = $('#learn .os'), ord = order[id] || (order[id] = mix(q.o.map((_, k) => k)));
  const show = (pick, first) => {
    for (const b of box.children) { b.disabled = true; const k = +b.dataset.k; if (k === q.a) b.classList.add('ok'); else if (k === pick) b.classList.add('bad'); }
    const f = $('#learn .fb'); f.innerHTML = why(q, pick); if (first) f.scrollIntoView({ block: 'nearest' }); $('#learn .rv')?.remove(); after(pick);
  };
  for (const k of ord) { const b = document.createElement('button'); b.className = 'opt'; b.dataset.k = k; b.textContent = q.o[k]; b.onclick = () => { if (done.has(id)) return; done.set(id, k); store(id)[num(id)] = k; keep(); graded(id[0] === 'Q' ? id : null, id[0] === 'Q' ? q.s : q.g, k === q.a); show(k, true); }; box.appendChild(b); }
  if (done.has(id)) show(done.get(id), false);
  else if (teach()) { const r = document.createElement('button'); r.className = 'rv'; r.textContent = u('Show the answer'); r.onclick = () => { done.set(id, null); show(null, true); }; box.after(r); }
}
let DUE = new Set();      // spaced review: the questions whose day has come when the button is pressed
function qlist() {
  const [s, , ty, st] = P.Q; return X.Q.map((q, k) => k).filter(k => (!s || X.Q[k].s === s) && (!ty || X.Q[k].t === ty) && (!st || (st === 'due' ? DUE.has('Q' + k) : st === 'new' ? G.q[k] == null || done.has('Q' + k) : G.q[k] != null && G.q[k] !== X.Q[k].a)));
}
function question() {
  const list = qlist(), t = ++tok, all = Object.keys(G.q).length, right = Object.entries(G.q).filter(([k, v]) => X.Q[k]?.a === v).length;
  P.Q[1] = Math.max(0, Math.min(P.Q[1], list.length - 1)); const k = list[P.Q[1]], q = X.Q[k], id = 'Q' + k, cnt = (f) => X.Q.filter(f).length;
  const bar = `<div class="flt" role="group" aria-label="Kind of question">${[['', 'All'], ...Object.entries(TY)].map(([a, n]) => `<button data-t="${a}" aria-pressed="${P.Q[2] === a}"${P.Q[2] === a ? ' class="on"' : ''}>${u(n)} <small>${cnt(z => (!a || z.t === a) && (!P.Q[0] || z.s === P.Q[0]))}</small></button>`).join('')}</div><div class="flt b" role="group" aria-label="Progress">${[['', 'All'], ['new', 'Not answered'], ['bad', 'My mistakes'], ['due', 'Due today']].map(([a, n]) => `<button data-s="${a}" aria-pressed="${P.Q[3] === a}"${P.Q[3] === a ? ' class="on"' : ''}>${u(n)}</button>`).join('')}<button data-o="1" class="os1">OSPE</button></div>`;
  shell(`<select class="s1" aria-label="Topic">${opts([['', `${u('All questions')} (${X.Q.length})`], ...X.sets.map(([a, n]) => [a, `${n} (${cnt(z => z.s === a)})`])], P.Q[0])}</select>`,
    bar + (q ? `<h3>${esc(q.q)}</h3><div class="os"></div><div class="fb"></div>` : '<p>' + u('No question fits this choice.') + '</p>') + `<p class="sc">Saved in this browser: ${right} right of ${all} answered, ${X.Q.length} in the bank.${all ? ` <button class="link rst">${u('Start again')}</button>` : ''}</p>`, list.length ? P.Q[1] + 1 : 0, list.length, (d) => { P.Q[1] += d; question(); });
  $('#learn .s1').onchange = (e) => { P.Q[0] = e.target.value; P.Q[1] = 0; question(); };
  for (const b of document.querySelectorAll('#learn .flt button')) b.onclick = () => { if (b.dataset.o) { ospe(); return; } if (b.dataset.t != null) P.Q[2] = b.dataset.t; else { P.Q[3] = b.dataset.s; if (P.Q[3] === 'due') { DUE = new Set(due()); for (const x of DUE) done.delete(x); } } P.Q[1] = 0; question(); };
  const rs = $('#learn .rst'); if (rs) rs.onclick = () => { if (rs.dataset.y) { G.q = {}; done.clear(); keep(); question(); } else { rs.dataset.y = 1; rs.textContent = u('Press again to delete my answers'); } };
  if (!q) { leaveFilm(); return; }
  if (q.f) { radReveal({}); film(q.f, { name: !q.h || done.has(id) }); } else leaveFilm();
  const hid = !!q.h && !done.has(id) && !q.f, ready = q.v ? radShow(q.v, hid) : (q.f ? null : (radReveal({}), null));
  choices(q, id, () => { if (q.f && q.h) film(q.f, { name: true }).then(() => film.show()); if (hid && ready) ready.then(() => { if (t === tok && mode === 'Q') radReveal(q.v); }); });
}
/* OSPE: ten stations with a picture, one minute each, answers with explanation at the end */
let clock = 0;
function ospe() {
  const pool = X.Q.map((q, k) => k).filter(k => X.Q[k].t === 'i' && (!P.Q[0] || X.Q[k].s === P.Q[0])), A = mix((pool.length < 10 ? X.Q.map((q, k) => k).filter(k => X.Q[k].t === 'i') : pool).slice()).slice(0, 10), R = [];
  const end = () => {
    clearInterval(clock); leaveFilm(); radReveal({}); const n = R.filter((r, i) => r === X.Q[A[i]].a).length; G.o.push([new Date().toISOString().slice(0, 10), n]); G.o = G.o.slice(-20); keep();
    shell(`<b class="ttl">${u('OSPE result')}</b>`, `<h3>${n} / 10</h3><p>Earlier rounds in this browser: ${G.o.slice(0, -1).map(x => `${x[1]}/10`).join(', ') || 'none'}.</p>${A.map((k, i) => { const q = X.Q[k]; return `<details class="ost ${R[i] === q.a ? 'ok' : 'no'}"><summary>Station ${i + 1}: ${esc(q.o[q.a])}</summary><p>${esc(q.q)} Your answer: ${R[i] == null ? 'none' : esc(q.o[R[i]])}.</p>${why(q, R[i])}<button class="see" data-k="${k}">${u('See the picture')}</button></details>`; }).join('')}`, 1, 1, () => {});
    const b = $('#learn .lnn'); b.disabled = false; b.textContent = u('New round'); b.onclick = ospe; const p = $('#learn .lnp'); p.disabled = false; p.textContent = u('Question bank'); p.onclick = question;
    for (const x of document.querySelectorAll('#learn .see')) x.onclick = () => { const q = X.Q[+x.dataset.k]; if (q.f) film(q.f, { name: true }).then(() => film.show()); else { leaveFilm(); radShow(q.v); } };
  };
  const station = (i) => {
    clearInterval(clock); if (i > 9) { end(); return; } const q = X.Q[A[i]], t = ++tok; let left = 60;
    shell(`<b class="ttl">${u('OSPE: 10 stations')}</b><span class="clk" role="timer">60 s</span>`, `<h3>${esc(q.q)}</h3><div class="os"></div><p class="sc">Station ${i + 1} of 10. The answers come at the end.</p>`, i + 1, 10, () => {});
    $('#learn .lnp').disabled = true; const nx = $('#learn .lnn'); nx.disabled = false; nx.onclick = () => { R[i] ??= null; station(i + 1); };
    for (const k of mix(q.o.map((_, z) => z))) { const b = document.createElement('button'); b.className = 'opt'; b.textContent = q.o[k]; b.onclick = () => { R[i] = k; station(i + 1); }; $('#learn .os').appendChild(b); }
    if (q.f) { radReveal({}); film(q.f); } else { leaveFilm(); radShow(q.v, true); }
    clock = setInterval(() => { if (t !== tok || mode !== 'Q') { clearInterval(clock); return; } left--; const c = $('#learn .clk'); if (c) c.textContent = `${left} s`; if (left <= 0) { R[i] = null; station(i + 1); } }, 1000);
  };
  station(0);
}
const CG = [['', 'All cases'], ['thorax', 'Thorax'], ['abdomen', 'Abdomen'], ['pelvis', 'Pelvis'], ['head', 'Head'], ['neck', 'Neck'], ['spine', 'Spine'], ['limbs', 'Limbs'], ['child', 'Children'], ['vessels', 'Vessels']];
function caseStudy() {
  const list = X.C.map((c, k) => k).filter(k => !P.C[1] || X.C[k].g === P.C[1]); P.C[0] = Math.max(0, Math.min(P.C[0], list.length - 1)); const k = list[P.C[0]], q = X.C[k], id = 'C' + k; tok++;
  const n = Object.keys(G.c).length, r = Object.entries(G.c).filter(([a, v]) => X.C[a]?.a === v).length, look = q.f && !done.has(id);
  shell(`<select class="s2" aria-label="Region">${opts(CG.map(([a, b]) => [a, `${u(b)} (${a ? X.C.filter(c => c.g === a).length : X.C.length})`]), P.C[1])}</select><select class="s1" aria-label="Case">${opts(list.map((z, i) => [i, `${i + 1}. ${X.C[z].t}${G.c[z] == null ? '' : G.c[z] === X.C[z].a ? ' ✓' : ' ✗'}`]), P.C[0])}</select>`,
    `<h3>${esc(q.t)}</h3><p>${md(q.h)}</p>${look ? `<p class="fnd"><b>Step 1.</b> Touch the abnormal place on the picture. <button class="link skip">${u('Skip')}</button></p>` : ''}<div class="s2b"${look ? ' hidden' : ''}><p><b>${esc(q.q)}</b></p><div class="os"></div><div class="fb"></div></div><p class="sc">Saved in this browser: ${r} right of ${n} cases answered.</p>`, P.C[0] + 1, list.length, (d) => { P.C[0] += d; caseStudy(); });
  $('#learn .s1').onchange = (e) => { P.C[0] = +e.target.value; caseStudy(); }; $('#learn .s2').onchange = (e) => { P.C = [0, e.target.value]; caseStudy(); };
  const open = (txt) => { $('#learn .s2b').hidden = false; const p = $('#learn .fnd'); if (p) p.innerHTML = txt; };
  if (q.f) { radReveal({}); film(q.f, { name: !look, find: look ? (ok, nm) => open(`<b>${u(ok ? 'Found.' : 'Not there.')}</b> The mark shows: ${esc(nm)}.`) : null }).then(() => { if (!look) film.show(); }); const s = $('#learn .skip'); if (s) s.onclick = () => { film.show(); open('<b>Step 2.</b>'); }; } else { leaveFilm(); if (q.v) radShow(q.v); }
  choices(q, id, () => { if (q.f) film(q.f, { name: true }).then(() => film.show()); });
}
// ready-made scenes: a few planes of one region with the structures in colour, a list to click and a turning solid view
function scene() {
  const [i, j] = P.S, q = (leaveFilm(), Y[i]), v = q.st[j], regs = [...new Set(Y.map(s => s.reg))]; tok++; solidClose();
  const sel = regs.map(r => `<optgroup label="${esc(r)}">${Y.map((s, k) => (s.reg === r ? `<option value="${k}"${k === i ? ' selected' : ''}>${k + 1}. ${esc(s.t)}</option>` : '')).join('')}</optgroup>`).join('');
  shell(`<select class="s1" aria-label="Scene">${sel}</select>`,
    `<h3>${esc(q.t)}</h3><div class="stp">${q.st.map((s, k) => `<button data-k="${k}"${k === j ? ' class="on"' : ''}><b>${k + 1}</b>${esc(s.c)}</button>`).join('')}</div><div class="row3"><button class="sn"></button><button class="sd">3D</button></div><div class="lg"></div><ul>${q.n.map(x => `<li>${md(x)}</li>`).join('')}</ul><p class="cl"><b>Clinical.</b> ${md(q.cl)}</p>`,
    i + 1, Y.length, (d) => { P.S = [i + d, 0]; scene(); $('#learn .lnb').scrollTop = 0; });
  $('#learn .s1').onchange = (e) => { P.S = [+e.target.value, 0]; scene(); };
  for (const b of document.querySelectorAll('#learn .stp button')) b.onclick = () => { P.S[1] = +b.dataset.k; const y = $('#learn .lnb').scrollTop; scene(); $('#learn .lnb').scrollTop = y; };
  const nb = $('#learn .sn'), db = $('#learn .sd'), lg = $('#learn .lg'), lab = () => { nb.textContent = tr('rad_names'); nb.classList.toggle('on', radNamesOn()); };
  nb.onclick = () => { radNames(); lab(); };
  const t = tok;
  radShow({ ...v, n: true }).then(() => {
    if (t !== tok || mode !== 'S') return; lab(); const J = radStudy(); if (!J) return;
    const add = (c, n, f) => { const b = document.createElement('button'); b.innerHTML = `<i style="background:${c}"></i><span></span>`; b.lastChild.textContent = dn(n); b.onclick = () => { const on = b.classList.contains('on'); for (const x of lg.children) x.classList.remove('on'); b.classList.toggle('on', !on); f(); }; lg.appendChild(b); };
    for (const [id, c] of Object.entries(v.h)) add(c, J.byId.get(+id).n, () => radPick(+id));
    for (const p of v.q || []) add('#fff', p[0], () => radPick(0, p[0]));
    db.hidden = Math.max(...J.sp) > 2.5 * Math.min(...J.sp);      // thick slices give no smooth solid
    db.onclick = () => { if (db.classList.toggle('on')) { const H = {}; for (const s of q.st) if (s.s === v.s) Object.assign(H, s.h); solidOpen(J, H, dn); } else solidClose(); };
  });
}
export async function sceneHash() {
  const h = /^#scene=(\d+)(?:\.(\d+))?$/.exec(location.hash); if (!h) return;
  P.S = [Math.max(0, +h[1] - 1), Math.max(0, +(h[2] || 1) - 1)]; if (mode === 'S') { P.S[0] = Math.min(P.S[0], Y.length - 1); scene(); } else await learnOpen('S');
}
export const learnAgain = () => { if (mode) ({ L: lecture, Q: question, C: caseStudy, S: scene })[mode](); };
export const learnLang = learnAgain;
const go = (m) => { mode = ''; learnOpen(m); };
/* a direct address: #lecture=2.3, #question=17, #case=5 */
export async function learnHash() {
  const h = /^#(lecture|question|case)=(\d+)(?:\.(\d+))?$/.exec(location.hash); if (!h) return; const n = +h[2] - 1; await need();
  if (h[1] === 'lecture') { P.L = [Math.min(n, X.L.length - 1), 0]; P.L[1] = Math.min(+(h[3] || 1) - 1, X.L[P.L[0]].T.length - 1); go('L'); } else if (h[1] === 'question') { P.Q = ['', Math.min(n, X.Q.length - 1), '', '']; go('Q'); } else { P.C = [Math.min(n, X.C.length - 1), '']; go('C'); }
}
const js = (u) => fetch(u).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
async function need() { [X, H, Y, F] = await Promise.all([X || js('data/learn.json?v=r18'), H || js('data/path.json?v=r18'), Y || js('data/scenes.json?v=r18'), F || js('data-film/index.json?v=f6')]); }
export async function learnOpen(m) {
  if (mode === m) { learnClose(); return; }
  await need(); if (m === 'S') { P.S[0] = Math.min(P.S[0], Y.length - 1); if (!Y[P.S[0]].st[P.S[1]]) P.S[1] = 0; }
  if (!mode) { wasOpen = !$('#side').classList.contains('closed'); if (innerWidth < 1500) $('#side').classList.add('closed'); }
  solidClose(); if (mode === 'S') radLeave();
  mode = m; document.body.classList.add('learn'); $('#learn').hidden = false;
  for (const b of document.querySelectorAll('#modTop [data-l]')) b.classList.toggle('on', b.dataset.l === m);
  ({ L: lecture, Q: question, C: caseStudy, S: scene })[m]();
  $('#learn .lnb').scrollTop = 0;
}
export function learnClose() {
  if (!mode) return; mode = ''; tok++; clearInterval(clock); leaveFilm(); solidClose();
  document.body.classList.remove('learn'); $('#learn').hidden = true;
  for (const b of document.querySelectorAll('#modTop [data-l]')) b.classList.remove('on');
  if (wasOpen && !small()) $('#side').classList.remove('closed');
  radLeave();
}
