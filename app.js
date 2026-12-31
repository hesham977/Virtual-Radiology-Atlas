/* Virtual Radiology Atlas: page shell (language, theme, modality buttons) around the imaging viewer in rad.js. */
import { LANGS, loadNames, loadAr, initialLang, setLangCode, lang, applyStatic } from './i18n.js?v=r18';
import { openRad, radLang } from './rad.js?v=r18';
import { filmOpen, filmClose, filmLang, filmHash } from './film.js?v=r18';
import { planesInit, planesLang } from './planes.js?v=r18';
import { findInit, findLang, findHash } from './find.js?v=r18';
import { learnOpen, learnClose, sceneHash, learnLang } from './learn.js?v=r18';
const $ = (s) => document.querySelector(s);
const FLAGS = {
  en: '<svg viewBox="0 0 60 40"><rect width="60" height="40" fill="#012169"/><path d="M0 0l60 40M60 0 0 40" stroke="#fff" stroke-width="8"/><path d="M0 0l60 40M60 0 0 40" stroke="#C8102E" stroke-width="3"/><path d="M30 0v40M0 20h60" stroke="#fff" stroke-width="12"/><path d="M30 0v40M0 20h60" stroke="#C8102E" stroke-width="7"/></svg>',
  fr: '<svg viewBox="0 0 3 2"><rect width="1" height="2" fill="#002395"/><rect x="1" width="1" height="2" fill="#fff"/><rect x="2" width="1" height="2" fill="#ED2939"/></svg>',
  es: '<svg viewBox="0 0 3 2"><rect width="3" height="2" fill="#AA151B"/><rect y=".5" width="3" height="1" fill="#F1BF00"/></svg>',
  pt: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#009C3B"/><path d="M15 3 27 10 15 17 3 10z" fill="#FFDF00"/><circle cx="15" cy="10" r="4.2" fill="#002776"/></svg>',
  de: '<svg viewBox="0 0 5 3"><rect width="5" height="1" fill="#000"/><rect y="1" width="5" height="1" fill="#DD0000"/><rect y="2" width="5" height="1" fill="#FFCE00"/></svg>',
  ar: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#1d1f24"/><rect x=".75" y=".75" width="28.5" height="18.5" rx="2" fill="none" stroke="#c99a4e" stroke-width="1.5"/><text x="15" y="15" font-size="13" text-anchor="middle" fill="#e4c07e" font-family="Tahoma,Arial">ع</text></svg>',
  zh: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#EE1C25"/><path d="M5 2.5l1.1 3.3H9.6L6.8 7.8 7.9 11 5 9 2.1 11l1.1-3.2L.4 5.8h3.5z" fill="#FFFF00"/></svg>',
  ja: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#fff"/><circle cx="15" cy="10" r="6" fill="#BC002D"/></svg>',
  ko: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#fff"/><circle cx="15" cy="10" r="5" fill="#CD2E3A"/><path d="M10 10a5 5 0 0 0 10 0a2.5 2.5 0 0 0-5 0a2.5 2.5 0 0 1-5 0z" fill="#0047A0"/><g stroke="#000" stroke-width="1.1"><path d="M4 4.5l3-2M4.8 5.7l3-2M5.6 6.9l3-2M22.4 13.1l3-2M23.2 14.3l3-2M24 15.5l3-2M4 15.5l3 2M22.4 6.9l3 -2M24 4.5l3 2"/></g></svg>',
  hi: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#fff"/><rect width="30" height="6.67" fill="#FF9933"/><rect y="13.33" width="30" height="6.67" fill="#138808"/><circle cx="15" cy="10" r="2.6" fill="none" stroke="#000080" stroke-width=".8"/></svg>',
  la: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#1d1f24"/><rect x=".75" y=".75" width="28.5" height="18.5" rx="2" fill="none" stroke="#c99a4e" stroke-width="1.5"/><text x="15" y="14" font-size="9" font-weight="700" text-anchor="middle" fill="#e4c07e" font-family="Georgia,serif">LA</text></svg>',
};
function buildLangMenu() {
  const ul = $('#langMenu'); ul.innerHTML = '';
  for (const L of LANGS) {
    const li = document.createElement('li'); li.dir = L.rtl ? 'rtl' : 'ltr'; li.className = L.id === lang() ? 'on' : '';
    li.innerHTML = `<span class="flag">${FLAGS[L.id]}</span><span></span>`; li.lastChild.textContent = L.name;
    li.onclick = async () => { ul.hidden = true; if (L.id === 'ar') await loadAr(); setLangCode(L.id); applyStatic(); buildLangMenu(); radLang(); planesLang(); filmLang(); learnLang(); findLang(); bodyMod?.then((m) => m.langChanged()); };
    ul.appendChild(li);
  }
  $('#langFlag').innerHTML = FLAGS[lang()];
}
$('#langBtn').onclick = (e) => { e.stopPropagation(); $('#langMenu').hidden = !$('#langMenu').hidden; };
addEventListener('click', (e) => { if (!e.target.closest('.lang')) $('#langMenu').hidden = true; });
$('#themeBtn').onclick = () => {
  const next = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
  document.documentElement.dataset.theme = next; try { localStorage.setItem('atlas.theme', next); } catch { /* storage blocked */ }
  dispatchEvent(new Event('resize'));
};
$('#menuBtn').onclick = () => $('#side').classList.toggle('closed');
new MutationObserver(() => { document.body.classList.toggle('panelClosed', $('#side').classList.contains('closed')); dispatchEvent(new Event('resize')); }).observe($('#side'), { attributes: true, attributeFilter: ['class'] });      // the picture moves to the middle when the panel is closed
// the three large buttons drive the viewer's own modality switch, so both always agree
// the CT of the whole body opens in its own window (bodyct.js, loaded on first use)
let bodyMod = null; const bodyErr = (e) => { bodyMod = null; console.error(e); }, bodyLoad = () => (bodyMod ??= import('./bodyct.js?v=r18').then((m) => { m.init({ error: bodyErr }); return m; })), bodyHash = async () => { if (/^#body\b/.test(location.hash)) { const m = await bodyLoad(); if (/^#body$/.test(location.hash)) await m.show(); else m.fromHash(); } else if (bodyMod && location.hash) { const m = await bodyMod; if (m.isOpen()) m.close(); } };
const modBtn = (m) => $(`#radMod button[data-m="${m}"]`);
$('#modTop').onclick = (e) => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.w) { bodyLoad().then((m) => m.show()).catch(bodyErr); return; } if (b.dataset.f) { learnClose(); filmOpen(b.dataset.f); return; } filmClose(); if (b.dataset.l) learnOpen(b.dataset.l); else { learnClose(); modBtn(b.dataset.m).click(); } };
new MutationObserver(() => { for (const b of $('#modTop').querySelectorAll('[data-m]')) { const on = modBtn(b.dataset.m).classList.contains('on'); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); } })
  .observe($('#radMod'), { subtree: true, attributes: true, attributeFilter: ['class'] });
new ResizeObserver(() => document.documentElement.style.setProperty('--top', $('#top').offsetHeight + 'px')).observe($('#top'));
(async () => {
  setLangCode(initialLang()); applyStatic(); buildLangMenu(); document.documentElement.style.setProperty('--top', $('#top').offsetHeight + 'px'); setTimeout(() => { document.body.dataset.ui = 1; }, 0);
  if (innerWidth < 760 || innerHeight < 481) $('#side').classList.add('closed');
  try { await loadNames('data/names.json?v=r18'); applyStatic(); planesInit(); await openRad(); findInit(); document.body.dataset.ready = '1'; const hash = async () => { if (/^#(lecture|question|case|scene)=/.test(location.hash)) filmClose(); else if (location.hash.startsWith('#film=')) learnClose(); await filmHash(); await sceneHash(); await findHash(); await bodyHash().catch(bodyErr); }; addEventListener('hashchange', hash); await hash(); }
  catch (e) { const f = $('#fatal'); f.hidden = false; f.textContent = 'Could not load the imaging data. Please reload the page. ' + e.message; }
})();
