/* Real radiographs, contrast studies and ultrasound pictures with named points, findings and a test.
   Texts and named points: original, written for this atlas (data-film/index.json). Pictures: open licences, credit under each one. */
import { t, dn, lang } from './i18n.js?v=r18';

const $ = (s) => document.querySelector(s), VER = 'f6', DIR = 'data-film/';
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const mix = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
/* names stay hidden until the pointer touches a structure; the choice of the reader is kept and is shared by the four atlases */
const allNames = () => { try { return localStorage.getItem('atlas.names') === 'all'; } catch { return false; } }, keepNames = (on) => { try { localStorage.setItem('atlas.names', on ? 'all' : 'hover'); } catch { /* storage blocked */ } };
const ti = (x) => (lang() === 'ar' && x.ar) || x.t;
const V = { hv: -1, m: '', cur: -1, names: allNames(), inv: false, test: false, z: 1, x: 0, y: 0, sc: [0, 0], ord: [], sel: -1, ask: -1, done: false };
let D = null, root = null, raf = 0;
const list = () => D.items.map((x, i) => i).filter(i => D.items[i].m === V.m);
const I = () => D.items[V.cur], kindName = () => t(V.m === 'x' ? 'f_x' : V.m === 'b' ? 'f_b' : V.m === 'c' ? 'f_c' : 'm_us');

function build() {
  root = document.createElement('section'); root.id = 'fv'; root.hidden = true; root.dir = 'ltr'; document.body.appendChild(root);
  const ic = (id, d, n) => `<button id="${id}" class="icon" aria-label="${n}"><svg viewBox="0 0 24 24"><path d="${d}"/></svg></button>`;
  root.innerHTML = `<div id="fvBar">${ic('fvAll', 'M4 5h6v6H4zM14 5h6v6h-6zM4 15h6v6H4zM14 15h6v6h-6z', 'All')}<div id="fvT"></div><button id="fvNm"></button><button id="fvIn"></button><button id="fvQz"></button><span id="fvPos"></span><button id="fvPl" hidden></button>${ic('fvP', 'm15 6-6 6 6 6', 'Previous')}${ic('fvN', 'm9 6 6 6-6 6', 'Next')}<button id="fvX" class="icon" aria-label="Close">×</button></div>
    <div id="fvG"></div><div id="fvB"><div id="fvW"><img alt="" draggable="false"><video muted loop playsinline preload="metadata" hidden></video><svg></svg><div class="ly"></div></div><div id="fvS"></div></div>`;
  $('#fvAll').onclick = grid; $('#fvX').onclick = filmClose; $('#fvP').onclick = () => step(-1); $('#fvN').onclick = () => step(1);
  $('#fvPl').onclick = () => { const v = $('#fvW video'); if (v.paused) v.play(); else v.pause(); }; for (const q of ['play', 'pause']) $('#fvW video').addEventListener(q, play0);
  $('#fvNm').onclick = () => { V.names = !V.names; keepNames(V.names); V.sel = -1; bar(); lay(); };
  $('#fvIn').onclick = () => { V.inv = !V.inv; bar(); $('#fvW img').classList.toggle('inv', V.inv); };
  $('#fvQz').onclick = () => { V.test = !V.test; V.sc = [0, 0]; V.ord = V.test ? mix(list().filter(i => D.items[i].k === 'p' || D.items[i].pts.length > 2)) : []; show(V.test ? V.ord[0] : V.cur < 0 ? list()[0] : V.cur); };
  new ResizeObserver(() => { V.z = 1; V.x = V.y = 0; lay(); }).observe($('#fvW'));
  const w = $('#fvW'), P = new Map(); let pd = 0;
  const zoom = (f, cx, cy) => { const z = Math.max(1, Math.min(6, V.z * f)), q = z / V.z, r = w.getBoundingClientRect(), dx = cx - r.left - r.width / 2 - V.x, dy = cy - r.top - r.height / 2 - V.y; V.x -= dx * (q - 1); V.y -= dy * (q - 1); V.z = z; if (z === 1) V.x = V.y = 0; lay(); };
  w.addEventListener('wheel', (e) => { e.preventDefault(); zoom(e.deltaY < 0 ? 1.18 : 1 / 1.18, e.clientX, e.clientY); }, { passive: false });
  w.addEventListener('dblclick', () => { V.z = 1; V.x = V.y = 0; lay(); });
  w.addEventListener('pointerdown', (e) => { if (e.target.closest('button')) return; P.set(e.pointerId, [e.clientX, e.clientY]); w.setPointerCapture(e.pointerId); pd = 0; });
  w.addEventListener('pointermove', (e) => {
    const o = P.get(e.pointerId); if (!o) return; const n = [e.clientX, e.clientY]; P.set(e.pointerId, n);
    if (P.size === 1) { if (V.z > 1) { V.x += n[0] - o[0]; V.y += n[1] - o[1]; lay(); } }
    else { const [a, b] = [...P.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pd) zoom(d / pd, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); pd = d; }
  });
  const near = (e, r) => { const b = w.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top; let k = -1, m = r * r; for (const q of V.dots || []) { const d = (q.x - x) ** 2 + (q.y - y) ** 2; if (d < m) { m = d; k = q.i; } } return k; };
  w.addEventListener('pointermove', (e) => { if (P.size || V.names || V.test) return; const k = near(e, 20); w.style.cursor = k >= 0 ? 'pointer' : ''; if (k !== V.hv) { V.hv = k; lay(); } });
  w.addEventListener('pointerleave', () => { if (V.hv >= 0) { V.hv = -1; lay(); } });
  let p0 = null; w.addEventListener('pointerdown', (e) => { p0 = [e.clientX, e.clientY]; });
  for (const k of ['pointerup', 'pointercancel']) w.addEventListener(k, (e) => { if (k === 'pointerup' && !V.names && !V.test && p0 && Math.hypot(e.clientX - p0[0], e.clientY - p0[1]) < 6 && !e.target.closest('button')) { const n = near(e, 26); V.sel = n === V.sel ? -1 : n; V.hv = -1; lay(); } P.delete(e.pointerId); pd = 0; });
  document.addEventListener('keydown', (e) => {
    if (root.hidden || e.target.matches('input,textarea,select')) return;
    if (e.key === 'Escape') { if ($('#fvG').hidden) grid(); else filmClose(); } else if (e.key === 'ArrowRight') step(1); else if (e.key === 'ArrowLeft') step(-1); else return;
    e.stopImmediatePropagation(); e.preventDefault();
  }, true);
}
function play0() { const b = $('#fvPl'); b.textContent = t($('#fvW video').paused ? 'pl_play' : 'pl_stop'); }
export const filmLink = () => (V.cur >= 0 ? `#film=${I().id}` : '');
const lit = () => { for (const b of document.querySelectorAll('#modTop [data-f]')) b.classList.toggle('on', isFilm() && b.dataset.f === V.m); for (const b of document.querySelectorAll('#modTop [data-m]')) b.classList.toggle('on', !isFilm() && document.querySelector(`#radMod button[data-m="${b.dataset.m}"]`).classList.contains('on')); };
export const isFilm = () => !!root && !root.hidden;
export async function filmOpen(m, i) {
  if (!root) build();
  if (isFilm() && V.m === m && !(i >= 0)) { filmClose(); return; }
  D ||= await fetch(`${DIR}index.json?v=${VER}`).then(r => { if (!r.ok) throw new Error(`films: ${r.status}`); return r.json(); });
  V.m = m; root.hidden = false; document.body.classList.add('film'); lit();
  if (i >= 0) show(i); else grid();
}
export async function filmHash() { const h = /^#film=(\w+)$/.exec(location.hash); if (!h) return; D ||= await fetch(`${DIR}index.json?v=${VER}`).then(r => r.json()); const i = D.items.findIndex(x => x.id === h[1]); if (i >= 0) { if (isFilm()) { V.m = D.items[i].m; lit(); show(i); } else await filmOpen(D.items[i].m, i); } }
export function filmClose() { if (!isFilm()) return; root.hidden = true; V.test = false; V.cur = -1; $('#fvW video').pause(); document.body.classList.remove('film'); lit(); }
export function filmLang() { if (isFilm()) { if (V.cur < 0) grid(); else show(V.cur); } }
function step(d) { if (V.cur < 0) return; const L = V.test ? V.ord : list(), k = L.indexOf(V.cur); show(L[(k + d + L.length) % L.length]); }
function bar() {
  const n = $('#fvNm'), q = $('#fvQz'), v = $('#fvIn'); n.textContent = t('rad_names'); q.textContent = t('rad_quiz'); v.textContent = t('f_inv');
  n.classList.toggle('on', V.names); q.classList.toggle('on', V.test); v.classList.toggle('on', V.inv);
  for (const s of ['#fvAll', '#fvNm', '#fvIn', '#fvPos', '#fvP', '#fvN']) $(s).hidden = V.cur < 0;
}
function grid() {
  V.cur = -1; V.test = false; $('#fvW video').pause(); $('#fvPl').hidden = true; bar(); if (V.m === 'b' || V.m === 'c') V.k = ''; const L = list().filter(i => !V.k || (V.k === 'v' ? D.items[i].v : D.items[i].k === V.k)), all = list();
  $('#fvT').innerHTML = `<b>${esc(kindName())}</b><small>${esc(V.m === 'b' ? t('real_b') : V.m === 'c' ? t('real_c') : t('f_sub', all.length, all.filter(i => D.items[i].k === 'p').length))}</small>`;
  const g = $('#fvG'); g.hidden = false; $('#fvB').hidden = true; g.innerHTML = V.m === 'b' || V.m === 'c' ? '' : `<div class="chips fk" role="group">${['', 'n', 'p', ...(V.m === 'u' ? ['v'] : [])].map(k => `<button data-k="${k}" aria-pressed="${(V.k || '') === k}"${(V.k || '') === k ? ' class="on"' : ''}>${esc(k === 'v' ? 'Cine' : t('flt_' + (k || 'all')))} <small>${all.filter(i => !k || (k === 'v' ? D.items[i].v : D.items[i].k === k)).length}</small></button>`).join('')}</div>`; for (const b of g.querySelectorAll('.fk button')) b.onclick = () => { V.k = b.dataset.k; grid(); }; let last = '', box = null;
  for (const i of L) {
    const x = D.items[i];
    if (x.r !== last) { last = x.r; g.insertAdjacentHTML('beforeend', `<h3>${esc(t(x.r))}</h3>`); box = document.createElement('div'); box.className = 'fg'; g.appendChild(box); }
    const b = document.createElement('button'); b.className = 'ft'; b.innerHTML = `<i class="${x.k}${x.v ? ' v' : ''}" style="background-image:url(${DIR}thumb.webp?v=${VER});background-position:-${i % 10 * 150}px -${Math.floor(i / 10) * 118}px"></i><span>${esc(ti(x))}</span>`;
    b.onclick = () => show(i); box.appendChild(b);
  }
  g.scrollTop = 0;
}
function show(i) {
  V.cur = i; V.z = 1; V.x = V.y = 0; V.sel = V.ask = V.hv = -1; V.done = false; bar(); const x = I(), dx = V.test && x.k === 'p';
  $('#fvG').hidden = true; $('#fvB').hidden = false;
  const L = list(); $('#fvPos').textContent = V.test ? `${V.sc[0]} / ${V.sc[1]}` : `${L.indexOf(i) + 1} / ${L.length}`;
  $('#fvT').innerHTML = `<small>${esc(kindName())} › ${esc(t(x.r))}</small><b>${esc(dx ? t('p_diag') : ti(x))}</b>`;
  const im = $('#fvW img'); im.src = ''; im.src = `${DIR}img/${x.id}.webp?v=${VER}`;
  im.alt = dx ? '' : ti(x); const vd = $('#fvW video'); vd.pause(); vd.hidden = !x.v; im.hidden = !!x.v; if (x.v) { vd.poster = im.src; vd.src = `${DIR}img/${x.id}.mp4?v=${VER}`; vd.setAttribute('aria-label', ti(x)); if (!matchMedia('(prefers-reduced-motion:reduce)').matches) vd.play().catch(() => {}); } else vd.removeAttribute('src');
  $('#fvPl').hidden = !x.v; play0();
  if (V.test) quiz(x); else side(x, true);
  lay();
}
function side(x, full) {
  const S = $('#fvS');
  S.innerHTML = `<p class="kd r">${esc(t(x.v ? 'real_v' : x.m === 'x' ? 'real_x' : x.m === 'b' ? 'real_b' : x.m === 'c' ? 'real_c' : 'real_u'))}</p><p class="kd ${x.k}">${esc(t(x.k === 'p' ? 'p_path' : 'p_norm'))}</p><h3>${esc(ti(x))}</h3>${ti(x) === x.t ? '' : `<p class="en" dir="ltr" lang="en">${esc(x.t)}</p>`}<ul>${x.d.map(q => `<li>${esc(q)}</li>`).join('')}</ul>`
    + (full ? `<div class="ch">${x.pts.map((p, k) => `<button data-k="${k}">${esc(dn(p[0]))}</button>`).join('')}</div>` : '')
    + `<small class="cr">${esc(x.by)} · ${x.lu ? `<a href="${esc(x.lu)}" target="_blank" rel="noopener">${esc(x.lic)}</a>` : esc(x.lic)}${x.mod ? `, ${esc(t('h_adapted'))}` : ''} · <a href="${esc(x.link)}" target="_blank" rel="noopener">${esc(t('h_source'))}</a>${/pmc\.ncbi/.test(x.link) ? `<br>${esc(t('f_orig'))}: <a href="${esc(x.link)}" target="_blank" rel="noopener">${esc(x.link.split('/').at(-2))}</a>` : ''}<br>${x.w} × ${x.h} px</small>`;
  for (const b of S.querySelectorAll('.ch button')) b.onclick = () => { const k = +b.dataset.k; V.sel = V.sel === k ? -1 : k; lay(); };
  S.scrollTop = 0;
}
function quiz(x) {
  const S = $('#fvS'); let q, a, w;
  if (x.k === 'p') {
    q = t('p_diag'); a = ti(x); const o = D.items.filter(y => y.m === x.m && y.k === 'p' && ti(y) !== a && (!x.g || y.g !== x.g)), near = mix(o.filter(y => y.r === x.r)).map(y => ti(y)), far = mix(o.filter(y => y.r !== x.r)).map(y => ti(y));
    w = [...new Set([...near, ...far])].slice(0, 3);
  } else {
    const U = x.pts.map((p, k) => k).filter(k => x.pts.filter(p => p[0] === x.pts[k][0]).length === 1); V.ask = U[Math.floor(Math.random() * U.length)];
    q = t('rad_q'); a = dn(x.pts[V.ask][0]); w = [...new Set([...mix(x.pts.map(p => dn(p[0]))), ...mix(D.items.filter(y => y.m === x.m && y.r === x.r && y !== x).flatMap(y => y.pts.map(p => dn(p[0]))))])].filter(n => n !== a).slice(0, 3);
  }
  S.innerHTML = `<h3>${esc(q)}</h3><div class="os"></div><small class="cr">${x.lu ? `<a href="${esc(x.lu)}" target="_blank" rel="noopener">${esc(x.lic)}</a>` : esc(x.lic)}</small>`;
  for (const n of mix([a, ...w])) {
    const b = document.createElement('button'); b.textContent = n; S.querySelector('.os').appendChild(b);
    b.onclick = () => {
      const ok = n === a; V.sc[1]++; if (ok) V.sc[0]++; V.done = true; side(x, false);
      S.insertAdjacentHTML('afterbegin', `<p class="${ok ? 'ok' : 'no'}">${esc(ok ? t('correct') : t('qb_wrong', a))}</p>`);
      const nx = document.createElement('button'); nx.className = 'nx'; nx.textContent = t('next'); nx.onclick = () => step(1); S.insertBefore(nx, S.children[1]);
      $('#fvT b').textContent = ti(x); $('#fvPos').textContent = `${V.sc[0]} / ${V.sc[1]}`; if (V.ask >= 0) V.sel = V.ask; lay();
    };
  }
}
const lay = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(draw); };
// the picture in the middle, the names in a column on each side with a line to the point
function draw() {
  if (!isFilm() || V.cur < 0) return;
  const w = $('#fvW'), W = w.clientWidth, H = w.clientHeight, x = I(); if (!W || !H) return;
  const small = W < 520, nw = small ? 84 : W < 760 ? 118 : x.m === 'c' && V.names && x.pts.length * 44 > 2 * H ? 212 : 158, on = V.test ? V.done : V.names, k = Math.min((W - (small ? nw * 1.2 : 2 * nw + 34)) / x.w, H / x.h) * V.z, dw = x.w * k, dh = x.h * k, fx = (W - dw) / 2 + V.x, fy = (H - dh) / 2 + V.y;
  const im = $(x.v ? '#fvW video' : '#fvW img'); im.style.cssText = `width:${dw}px;height:${dh}px;transform:translate(${fx}px,${fy}px)`;
  const sv = $('#fvW svg'), ly = $('#fvW .ly'); sv.setAttribute('viewBox', `0 0 ${W} ${H}`); let s = ''; ly.innerHTML = '';
  const A = x.pts.map((p, i) => ({ i, n: dn(p[0]), x: fx + p[1] / 1000 * dw, y: fy + p[2] / 1000 * dh })).filter(e => e.x > 2 && e.y > 2 && e.x < W - 2 && e.y < H - 2);
  if (V.test && !V.done) { for (const e of A) if (e.i === V.ask) s += `<circle class="ask" cx="${e.x}" cy="${e.y}" r="13"/><circle class="pt on" cx="${e.x}" cy="${e.y}" r="4.5"/>`; sv.innerHTML = s; return; }
  V.dots = on ? [] : A; if (!on) for (const e of A) if (e.i !== V.sel && e.i !== V.hv) s += `<circle class="pt" cx="${e.x}" cy="${e.y}" r="4"/>`;
  const ln = x.pts.map((p, i) => p[4] && (on || i === V.sel || i === V.hv) ? `<polyline class="bd" points="${p[4].map(q => `${fx + q[0] / 100 * dw},${fy + q[1] / 100 * dh}`).join(' ')}"/>` : '').join(''); s = ln + s;
  const B = on ? A : A.filter(e => e.i === V.sel || e.i === V.hv), mid = x.m === 'c' && A.length ? (Math.min(...A.map(e => e.x)) + Math.max(...A.map(e => e.x))) / 2 : Math.max(20, Math.min(W - 20, fx + dw / 2)), side = [[], []], use = [0, 0];
  const tight = B.length * (x.m === 'c' ? 44 : 27) > 2 * H; ly.classList.toggle('tight', tight);
  for (const e of B) { const b = document.createElement('button'); b.textContent = e.n; b.style.maxWidth = `${tight && !small && x.m !== 'c' ? nw * 1.5 : nw}px`; b.className = e.i === V.sel ? 'on' : ''; b.onclick = () => { V.sel = V.sel === e.i ? -1 : e.i; lay(); }; ly.appendChild(b); e.b = b; }
  if (tight) B.sort((a, b) => a.x - b.x);
  for (const e of B) { e.w = e.b.offsetWidth; e.h = e.b.offsetHeight + (tight ? 1 : 3); let q = tight && x.m !== 'c' ? (B.indexOf(e) < B.length / 2 ? 0 : 1) : e.x < mid ? 0 : 1; if (use[q] + e.h > H - 8) q = 1 - q; use[q] += e.h; side[q].push(e); }
  const col = [Math.max(nw + 3, fx - 12), Math.min(W - nw - 3, fx + dw + 12)];
  for (const q of [0, 1]) {
    const Z = side[q].sort((a, b) => a.y - b.y); let y = 4; for (const e of Z) { e.t = Math.max(y, e.y - e.h / 2); y = e.t + e.h; }
    y = H - 4; for (let j = Z.length - 1; j >= 0; j--) { Z[j].t = Math.min(Z[j].t, y - Z[j].h); y = Z[j].t; }
    for (const e of Z) { const cy = e.t + e.h / 2, X = col[q], d = q ? -1 : 1; e.b.style.left = `${q ? X : X - e.w}px`; e.b.style.top = `${e.t}px`; const c = e.i === V.sel ? ' on' : ''; s += `<path class="ln${c}" d="M${X} ${cy}L${X + d * 9} ${cy}L${e.x} ${e.y}"/><circle class="pt${c}" cx="${e.x}" cy="${e.y}" r="${c ? 4.5 : 3}"/>`; }
  }
  sv.innerHTML = s;
  for (const b of document.querySelectorAll('#fvS .ch button')) b.classList.toggle('on', +b.dataset.k === V.sel);
  const S = $('#fvS'), ch = S.querySelector('.ch'), tx = V.sel >= 0 && x.pts[V.sel]?.[3]; let ds = S.querySelector('.ds'); if (tx && ch) { if (!ds) { ds = document.createElement('p'); ds.className = 'ds'; ch.after(ds); } ds.innerHTML = `<b>${esc(dn(x.pts[V.sel][0]))}.</b> ${esc(tx)}`; } else ds?.remove();
}
