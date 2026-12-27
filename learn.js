/* Lectures, question bank and clinical cases: every topic, question and case opens its own view in the imaging viewer. */
import { radShow, radReveal, radLeave, radStudy, radPick, radNames, radNamesOn } from './rad.js?v=r13';
import { solidOpen, solidClose } from './solid.js?v=r13';
import { dn, t as tr } from './i18n.js?v=r13';
const $ = (s) => document.querySelector(s);
let X = null, mode = '', wasOpen = false, tok = 0;
let Y = null;
const P = { L: [0, 0], Q: ['', 0], C: [0], S: [0, 0] }, order = {}, score = [0, 0], done = new Map();
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const md = (x) => esc(x).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
const small = () => innerWidth < 761 || innerHeight < 481;
const mix = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

function shell(selects, body, pos, last, move) {
  const el = $('#learn');
  el.innerHTML = `<div class="lnh">${selects}<button class="lnx" aria-label="Close">&times;</button></div><div class="lnb">${body}</div>`
    + `<div class="lnf"><button class="lnp"${pos <= 1 ? ' disabled' : ''}>&#8249; Previous</button><span>${pos} / ${last}</span><button class="lnn"${pos >= last ? ' disabled' : ''}>Next &#8250;</button></div>`;
  $('#learn .lnx').onclick = learnClose; $('#learn .lnp').onclick = () => move(-1); $('#learn .lnn').onclick = () => move(1);
}
const opts = (a, v) => a.map(([k, n]) => `<option value="${esc(k)}"${String(k) === String(v) ? ' selected' : ''}>${esc(n)}</option>`).join('');

function lecture() {
  const [i, j] = P.L, L = X.L[i], T = L.T[j];
  let h = `<h3>${esc(T.t)}</h3>`;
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
}
function choices(q, id, after) {
  const box = $('#learn .os'), ord = order[id] || (order[id] = mix(q.o.map((_, k) => k)));
  const show = (pick, first) => {
    for (const b of box.children) { b.disabled = true; const k = +b.dataset.k; if (k === q.a) b.classList.add('ok'); else if (k === pick) b.classList.add('bad'); }
    const f = $('#learn .fb'); f.innerHTML = `<p class="cl">${md(q.x)}</p>`; if (first) f.scrollIntoView({ block: 'nearest' }); after();
  };
  for (const k of ord) { const b = document.createElement('button'); b.className = 'opt'; b.dataset.k = k; b.textContent = q.o[k]; b.onclick = () => { if (done.has(id)) return; done.set(id, k); if (id[0] === 'Q') { score[1]++; if (k === q.a) score[0]++; } show(k, true); }; box.appendChild(b); }
  if (done.has(id)) show(done.get(id), false);
}
function question() {
  const list = X.Q.map((q, k) => k).filter(k => !P.Q[0] || X.Q[k].s === P.Q[0]), k = list[P.Q[1]], q = X.Q[k], id = 'Q' + k, t = ++tok;
  shell(`<select class="s1" aria-label="Topic">${opts([['', `All questions (${X.Q.length})`], ...X.sets.map(([a, n]) => [a, `${n} (${X.Q.filter(z => z.s === a).length})`])], P.Q[0])}</select>`,
    `<h3>${esc(q.q)}</h3><div class="os"></div><div class="fb"></div><p class="sc"></p>`, P.Q[1] + 1, list.length, (d) => { P.Q[1] += d; question(); });
  $('#learn .s1').onchange = (e) => { P.Q = [e.target.value, 0]; question(); };
  const sc = () => { $('#learn .sc').textContent = score[1] ? `Score ${score[0]} / ${score[1]}` : ''; };
  sc();
  const hid = !!q.h && !done.has(id); const ready = q.v ? radShow(q.v, hid) : (radReveal({}), null);
  choices(q, id, () => { sc(); if (hid && ready) ready.then(() => { if (t === tok && mode === 'Q') radReveal(q.v); }); });
}
function caseStudy() {
  const k = P.C[0], q = X.C[k]; tok++;
  shell(`<select class="s1" aria-label="Case">${opts(X.C.map((c, n) => [n, `${n + 1}. ${c.t}`]), k)}</select>`,
    `<h3>${esc(q.t)}</h3><p>${md(q.h)}</p><p><b>${esc(q.q)}</b></p><div class="os"></div><div class="fb"></div>`, k + 1, X.C.length, (d) => { P.C[0] += d; caseStudy(); });
  $('#learn .s1').onchange = (e) => { P.C[0] = +e.target.value; caseStudy(); };
  if (q.v) radShow(q.v);
  choices(q, 'C' + k, () => {});
}
// ready-made scenes: a few planes of one region with the structures in colour, a list to click and a turning solid view
function scene() {
  const [i, j] = P.S, q = Y[i], v = q.st[j], regs = [...new Set(Y.map(s => s.reg))]; tok++; solidClose();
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
export function learnLang() { if (mode === 'S') scene(); }
export async function learnOpen(m) {
  if (mode === m) { learnClose(); return; }
  if (m === 'S') { if (!Y) { const r = await fetch('data/scenes.json?v=r13'); if (!r.ok) return; Y = await r.json(); } P.S[0] = Math.min(P.S[0], Y.length - 1); if (!Y[P.S[0]].st[P.S[1]]) P.S[1] = 0; } else if (!X) { const r = await fetch('data/learn.json?v=r13'); if (!r.ok) return; X = await r.json(); }
  if (!mode) { wasOpen = !$('#side').classList.contains('closed'); if (innerWidth < 1500) $('#side').classList.add('closed'); }
  solidClose(); if (mode === 'S') radLeave();
  mode = m; document.body.classList.add('learn'); $('#learn').hidden = false;
  for (const b of document.querySelectorAll('#modTop [data-l]')) b.classList.toggle('on', b.dataset.l === m);
  ({ L: lecture, Q: question, C: caseStudy, S: scene })[m]();
  $('#learn .lnb').scrollTop = 0;
}
export function learnClose() {
  if (!mode) return; mode = ''; tok++; solidClose();
  document.body.classList.remove('learn'); $('#learn').hidden = true;
  for (const b of document.querySelectorAll('#modTop [data-l]')) b.classList.remove('on');
  if (wasOpen && !small()) $('#side').classList.remove('closed');
  radLeave();
}
