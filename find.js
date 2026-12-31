/* Search over everything in the atlas (structures, studies, films, ultrasound, scenes, lectures, questions, cases),
   direct addresses for each result, links of a structure to the three other atlases, and the student and teaching modes. */
import { t, dn, lang, latinOf, allNames } from './i18n.js?v=r18';
import { radGoto, radLink, radCases, radNow } from './rad.js?v=r18';
import { learnClose, learnAgain, learnHash } from './learn.js?v=r18';
import { filmClose, filmLink } from './film.js?v=r18';

const $ = (s) => document.querySelector(s), HOST = 'https://hesham977.github.io/';
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const js = (u) => fetch(u).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u064b-\u0652]/g, '').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').replace(/oe/g, 'e').replace(/ae/g, 'e');
let D = null, wait = null, back = null;

const index = () => (wait ??= Promise.all([js('data/search.json?v=r18'), js('data-film/index.json?v=f6'), js('data/scenes.json?v=r18'), js('data/learn.json?v=r18')]).then(async ([S, F, Y, L]) => {
  const I = [], add = (k, n, h, x = '', s = '') => I.push({ k, n, h, s, x: norm(`${n} ${x}`) }), ar = lang() === 'ar', R = ar ? await js('data/names-ar.json?v=r18') : {}, C = radCases();
  for (const e of S.N) add('st', e.n, `#view=${e.s[0].join('.')}`, `${allNames(e.n)} ${e.t || ''} ${R[e.n] || ''}`);
  for (const m of ['ct', 'mr', 'xr']) for (const c of C[m]) { const l = `${t(m === 'ct' ? 'm_ct' : m === 'mr' ? 'm_mr' : 'm_xr')}: ${t('reg_' + c.reg)}${c.seq ? ` · ${t('seq_' + c.seq)}` : ''}${c.f ? ` · ${dn(c.f)}` : ''}`; add('sd', l, `#view=${m}_${c.id}`, `${c.id} ${c.f || ''} ${c.age ?? ''}`, c.age != null ? t('rad_age', Math.round(c.age)) : ''); }
  for (const x of F.items) add(x.m === 'x' ? 'fx' : x.m === 'b' ? 'fb' : x.m === 'c' ? 'fc' : 'fu', ar ? x.ar : x.t, `#film=${x.id}`, `${x.t} ${x.ar} ${x.pts.map(p => p[0]).join(' ')} ${t(x.r)}`, ar ? x.t : t(x.r));
  Y.forEach((s, i) => add('sc', s.t, `#scene=${i + 1}`, s.reg, s.reg));
  L.L.forEach((l, i) => l.T.forEach((q, j) => add('le', q.t, `#lecture=${i + 1}.${j + 1}`, l.t, l.t)));
  L.C.forEach((c, i) => add('ca', c.t, `#case=${i + 1}`, `${c.h} ${c.q}`));
  L.Q.forEach((q, i) => add('qu', q.q, `#question=${i + 1}`, q.h ? '' : `${q.o[q.a]} ${q.x}`));
  return { I, S };
}).catch(e => { wait = null; throw e; }));
const KD = () => [['st', t('find_st')], ['sd', t('find_sd')], ['fx', t('f_x')], ['fu', t('m_us')], ['fb', t('f_b')], ['fc', t('f_c')], ['sc', t('scenes')], ['le', t('lectures')], ['ca', t('mode_case')], ['qu', t('mode_mcq')]];

let box = null;
function build() {
  box = document.createElement('div'); box.id = 'find'; box.hidden = true; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true');
  box.innerHTML = '<div class="fb0"><div class="fi"><input id="findQ" type="search" autocomplete="off" spellcheck="false"><button class="lnx" id="findX" aria-label="Close">×</button></div><div id="findR" role="region" tabindex="0" aria-label="Results"></div></div>';
  document.body.appendChild(box); $('#findX').onclick = close; box.addEventListener('pointerdown', (e) => { if (e.target === box) close(); });
  $('#findQ').oninput = () => list(); box.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') { e.stopPropagation(); close(); return; }
    if (e.key === 'Tab') { const f = [...box.querySelectorAll('input,button,a')], i = f.indexOf(document.activeElement); if (e.shiftKey && i === 0) { f.at(-1).focus(); e.preventDefault(); } else if (!e.shiftKey && i === f.length - 1) { f[0].focus(); e.preventDefault(); } }
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return; const A = [...box.querySelectorAll('#findR a')]; if (!A.length) return; const i = A.indexOf(document.activeElement); e.preventDefault(); (A[e.key === 'ArrowDown' ? Math.min(A.length - 1, i + 1) : Math.max(0, i - 1)]).focus();
  });
}
export async function findOpen(q = '') {
  if (!box) build(); back = document.activeElement; box.hidden = false; const i = $('#findQ'); i.placeholder = t('find_ph'); i.setAttribute('aria-label', t('find_ph')); box.setAttribute('aria-label', t('find_b')); i.value = q; i.focus(); D ||= await index(); list();
}
function close() { box.hidden = true; back?.focus?.(); }
function list() {
  if (!D) return; const w = norm($('#findQ').value.trim()).split(/\s+/).filter(Boolean), R = $('#findR');
  if (!w.length) { R.innerHTML = `<p class="hint">${KD().map(([k, n]) => `${esc(n)}: ${D.I.filter(x => x.k === k).length}`).join(' · ')}</p>`; return; }
  const hit = D.I.filter(x => w.every(y => x.x.includes(y))); let h = '';
  for (const [k, n] of KD()) {
    const A = hit.filter(x => x.k === k).sort((a, b) => norm(b.n).startsWith(w[0]) - norm(a.n).startsWith(w[0]) || a.n.length - b.n.length); if (!A.length) continue;
    h += `<h4>${esc(n)} <small>${A.length}</small></h4>${A.slice(0, k === 'st' ? 10 : 7).map(x => `<a href="${x.h}" dir="auto"><b>${esc(k === 'st' ? dn(x.n) : x.n)}</b>${k === 'st' && latinOf(x.n) ? `<small>${esc(latinOf(x.n))}</small>` : x.s ? `<small>${esc(x.s)}</small>` : ''}</a>`).join('')}`;
  }
  R.innerHTML = h || `<p class="hint">${esc(t('find_none'))}</p>`; for (const a of R.querySelectorAll('a')) a.onclick = () => { close(); if (location.hash === a.getAttribute('href')) dispatchEvent(new Event('hashchange')); };
}

/* addresses: #view=ct_s0777.ax.200.12 and #structure=liver (the same names as in the embryology atlas) */
export async function viewHash() {
  let m = /^#structure=([\w-]+)$/.exec(location.hash);
  if (m) { D ||= await index(); const s = D.S.A.find(x => x.id === m[1]); const e = s && D.S.N.find(x => x.n === s.n); if (!e) return; filmClose(); learnClose(); await go(e.s[0]); return; }
  m = /^#view=((?:ct|mr|xr)_\w+)(?:\.(ax|cor|sag|ap|lat)(?:\.(\d+)(?:\.(\d+))?)?)?$/.exec(location.hash); if (!m) return; filmClose(); learnClose(); await go([m[1], m[2], m[3], m[4]]);
}
async function go([s, p, k, e]) { if (!radCases()[s.slice(0, 2)].some(c => c.id === s.slice(3))) return; await radGoto({ s, p: p || (s[0] === 'x' ? 'ap' : 'ax'), k: k != null ? +k : null, e: e ? +e : 0, first: !p }); }

/* under the card of a structure: this structure in the other atlases, and the address of this view */
async function sister() {
  const c = $('#radSel'), x = radNow(); if (c.hidden || !x.sel || !x.J || c.querySelector('.sis')) return; const n = x.J.byId.get(x.sel)?.n; if (!n) return; const d = document.createElement('div'); d.className = 'sis'; c.appendChild(d); D ||= await index();
  const id = D.S.N.find(e => e.n === n)?.a, s = D.S.A.find(e => e.id === id), L = [];
  if (s) { if (s.a) L.push([t('anat3d'), `${HOST}Anatomy-Atlas/#lecture=${s.a}`]); if (s.h) L.push([t('histo'), `${HOST}Virtual-Histology-Atlas/#lecture=${s.h}`]); L.push([t('embryo'), `${HOST}Virtual-Embryology-Atlas/#structure=${s.id}`]); }
  d.innerHTML = `${L.length ? `<small>${esc(t('sis_h'))}</small>${L.map(([a, u]) => `<a href="${u}" target="_blank" rel="noopener">${esc(a)}</a>`).join('')}` : ''}<button class="link cp">${esc(t('find_link'))}</button>`; d.querySelector('.cp').onclick = (e) => copy(e.target);
}
function copy(b) {
  const u = location.origin + location.pathname + (document.body.classList.contains('film') ? filmLink() : radLink()), ok = () => { b.textContent = t('find_ok'); setTimeout(() => { b.textContent = t('find_link'); }, 1500); };
  if (navigator.clipboard?.writeText) navigator.clipboard.writeText(u).then(ok, () => prompt('', u)); else prompt('', u);
}

/* student mode: all tools; teaching mode: large text, answers hidden until asked for, fewer tools */
const mode = () => (document.body.classList.contains('teach') ? 'tch' : 'stu');
function words() { const b = $('#modeBtn'), f = $('#findBtn'); b.lastElementChild.textContent = t('md_' + mode()); b.title = t('md_tip'); b.setAttribute('aria-label', `${t('md_' + mode())}. ${t('md_tip')}`); b.setAttribute('aria-pressed', mode() === 'tch'); f.title = t('find_b'); f.setAttribute('aria-label', t('find_b')); }
export function findInit() {
  let v = ''; try { v = localStorage.getItem('vra.mode'); } catch { /* storage blocked */ } document.body.classList.toggle('teach', v === 'tch');
  $('#findBtn').onclick = () => findOpen(); $('#modeBtn').onclick = () => { document.body.classList.toggle('teach'); try { localStorage.setItem('vra.mode', mode()); } catch { /* storage blocked */ } words(); learnAgain(); dispatchEvent(new Event('resize')); };
  addEventListener('keydown', (e) => { if ((e.key === '/' || (e.key === 'k' && (e.ctrlKey || e.metaKey))) && !e.target.matches('input,textarea,select')) { e.preventDefault(); findOpen(); } });
  new MutationObserver(() => sister().catch(() => { /* the card works without the links */ })).observe($('#radSel'), { childList: true, attributes: true, attributeFilter: ['hidden'] }); words();
}
export function findLang() { D = wait = null; words(); if (box && !box.hidden) findOpen($('#findQ').value); }
export async function findHash() { await viewHash(); await learnHash(); }
