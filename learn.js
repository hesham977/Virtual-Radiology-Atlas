/* Lectures, question bank and clinical cases: every topic, question and case opens its own view in the imaging viewer. */
import { radShow, radReveal, radLeave } from './rad.js?v=r12';
const $ = (s) => document.querySelector(s);
let X = null, mode = '', wasOpen = false, tok = 0;
const P = { L: [0, 0], Q: ['', 0], C: [0] }, order = {}, score = [0, 0], done = new Map();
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
export async function learnOpen(m) {
  if (mode === m) { learnClose(); return; }
  if (!X) { const r = await fetch('data/learn.json?v=r12'); if (!r.ok) return; X = await r.json(); }
  if (!mode) { wasOpen = !$('#side').classList.contains('closed'); if (innerWidth < 1500) $('#side').classList.add('closed'); }
  mode = m; document.body.classList.add('learn'); $('#learn').hidden = false;
  for (const b of document.querySelectorAll('#modTop [data-l]')) b.classList.toggle('on', b.dataset.l === m);
  ({ L: lecture, Q: question, C: caseStudy })[m]();
  $('#learn .lnb').scrollTop = 0;
}
export function learnClose() {
  if (!mode) return; mode = ''; tok++;
  document.body.classList.remove('learn'); $('#learn').hidden = true;
  for (const b of document.querySelectorAll('#modTop [data-l]')) b.classList.remove('on');
  if (wasOpen && !small()) $('#side').classList.remove('closed');
  radLeave();
}
