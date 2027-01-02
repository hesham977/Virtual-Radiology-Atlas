/* Three planes at once with one shared position mark, and the volume view (ray casting in WebGL 2).
   The slices, windows and colours come from the viewer in rad.js; nothing leaves the browser. */
import { radMulti, radPane, radNow, radMove, radWin, radSelect, radPlaneSet } from './rad.js?v=r19';
import { t, dn } from './i18n.js?v=r19';

const $ = (s) => document.querySelector(s), P3 = ['ax', 'cor', 'sag'], COL = { ax: '#5ad1ff', cor: '#7ee081', sag: '#ff9d6b' }, NM = { ax: 'c_tra', cor: 'c_cor', sag: 'c_sag' };
const M = { mode: 1, z: 1, c: null, built: false, W: {}, drag: null, play: 0, dir: 1 };
let root = null;
const svg = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;

/* ---------------------------------------------------------------- frame */
export function planesInit() {
  const bar = document.createElement('div'); bar.id = 'plBar'; bar.setAttribute('role', 'group');
  bar.innerHTML = `<button data-n="1">${svg('M5 5h14v14H5z')}<span></span></button><button data-n="3">${svg('M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z')}<span></span></button><button data-n="4">${svg('M12 3l8 4.500v9L12 21l-8-4.500v-9zM12 12l8-4.500M12 12v9M12 12L4 7.500')}<span></span></button><button data-n="0" id="plPlay">${svg('M8 5l11 7-11 7z')}<span></span></button>`;
  $('#radView').appendChild(bar);
  root = document.createElement('div'); root.id = 'plBox'; root.hidden = true; root.dir = 'ltr';
  root.innerHTML = P3.map(p => `<div class="pp" data-p="${p}"><canvas role="img"></canvas><b style="color:${COL[p]}"></b><i class="o n"></i><i class="o s"></i><i class="o w"></i><i class="o e"></i></div>`).join('')
    + '<div class="pp" data-p="v"><canvas role="img"></canvas><b></b><div class="vc"></div><small class="vn"></small></div><div id="plTip" hidden></div>';
  $('#radView').appendChild(root);
  for (const b of bar.children) b.onclick = () => (b.dataset.n === '0' ? play() : setMode(+b.dataset.n));
  for (const p of P3) pane(p);
  volPane();
  new ResizeObserver(() => { if (M.mode > 1) draw(); }).observe(root);
  radMulti(false, (single) => { if (single) { bars(); return; } draw(); });
  planesLang();
}
export function planesLang() {
  if (!root) return; const n = { 1: 'pl_one', 3: 'pl_three', 4: 'pl_vol' };
  for (const b of $('#plBar').children) { const k = b.dataset.n === '0' ? (M.play ? 'pl_stop' : 'pl_play') : n[b.dataset.n]; b.lastChild.textContent = t(k); b.setAttribute('aria-label', t(k)); b.title = t(k); }
  $('#plBar').setAttribute('aria-label', t('view_h')); bars(); if (M.mode > 1) { chips(); draw(); }
}
function bars() {
  const x = radNow(); $('#plBar').hidden = !x.J || x.mod === 'xr'; if (x.mod === 'xr' && M.mode > 1) setMode(1);
  for (const b of $('#plBar').children) if (b.dataset.n !== '0') { b.classList.toggle('on', +b.dataset.n === M.mode); b.setAttribute('aria-pressed', +b.dataset.n === M.mode); }
}
export function setMode(n) {
  M.mode = n; M.z = 1; M.c = null; root.hidden = n === 1; root.dataset.n = n; if (n === 4 && M.play) play();
  $('#plPlay').hidden = n === 4; bars(); chips(); radMulti(n > 1);
}
export const planesMode = () => M.mode;
// the slices run by themselves, like a film
function play() {
  if (M.play) { clearInterval(M.play); M.play = 0; } else M.play = setInterval(() => {
    const { J, mod, quiz } = radNow(); if (!J || mod === 'xr' || quiz || document.hidden || document.body.classList.contains('film')) return;
    const p = M.last || J.plane || 'ax', cur = document.querySelector('#radPlane .on')?.dataset.p, q = M.mode === 1 ? cur || p : p, n = { ax: J.dim[2], cor: J.dim[1], sag: J.dim[0] }[q];
    if (J.idx[q] >= n - 1) M.dir = -1; else if (J.idx[q] <= 0) M.dir = 1; radMove({ [q]: J.idx[q] + M.dir });
  }, 90);
  $('#plPlay').classList.toggle('on', !!M.play); $('#plPlay').firstChild.innerHTML = `<path d="${M.play ? 'M7 5h4v14H7zM13 5h4v14h-4z' : 'M8 5l11 7-11 7z'}"/>`; planesLang();
}

/* ---------------------------------------------------------------- the three slices */
const at = (J, p) => (p === 'ax' ? [J.idx.sag, J.idx.cor] : p === 'cor' ? [J.idx.sag, J.idx.ax] : [J.idx.cor, J.idx.ax]);      // column and row of the shared point
const two = { ax: ['sag', 'cor'], cor: ['sag', 'ax'], sag: ['cor', 'ax'] };
function pane(p) {
  const box = root.querySelector(`[data-p=${p}]`), cv = box.firstChild, off = document.createElement('canvas'), w = M.W[p] = { box, cv, g: cv.getContext('2d'), off, og: off.getContext('2d'), f: null, v: null };
  const cell = (e) => { const f = w.f, v = w.v; return f && [Math.floor((e.offsetX - f.x) / f.dw * v.w), Math.floor((e.offsetY - f.y) / f.dh * v.h)]; };
  const go = (e) => { const c = cell(e); if (c) radMove({ [two[p][0]]: c[0], [two[p][1]]: c[1] }); };
  cv.addEventListener('contextmenu', (e) => e.preventDefault());
  cv.addEventListener('pointerdown', (e) => { M.last = p; cv.setPointerCapture(e.pointerId); $('#plTip').hidden = true; if (e.button === 2 || e.shiftKey) M.drag = { p, wl: (radNow().win || [128, 256]).slice(), x: e.clientX, y: e.clientY }; else { M.drag = { p, x: e.clientX, y: e.clientY, m: 0 }; go(e); } });
  cv.addEventListener('pointermove', (e) => {
    const d = M.drag; if (!d || d.p !== p) { if (e.pointerType === 'mouse') tip(w, cell(e), e); return; }
    if (d.wl) { const k = radNow().mod === 'ct' ? 4 : 1; radWin([d.wl[0] - (e.clientY - d.y) * k, Math.max(4, d.wl[1] + (e.clientX - d.x) * k)]); } else { d.m = Math.max(d.m, Math.abs(e.clientX - d.x) + Math.abs(e.clientY - d.y)); go(e); }
  });
  const up = (e) => { const d = M.drag; M.drag = null; if (d && !d.wl && d.m < 5 && e.type === 'pointerup') { const c = cell(e), v = w.v; if (c && c[0] >= 0 && c[1] >= 0 && c[0] < v.w && c[1] < v.h) { const l = v.lab[v.base + c[0] * v.sc + c[1] * v.sr]; if (l && l !== radNow().sel) radSelect(l); else if (!l && radNow().sel) radSelect(0); if (e.pointerType !== 'mouse') tip(w, c, e); } } if (M.z > 1) { M.c = null; draw(); } };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up); cv.addEventListener('pointerleave', () => { $('#plTip').hidden = true; });
  cv.addEventListener('wheel', (e) => { e.preventDefault(); M.last = p; if (e.ctrlKey || e.metaKey) { M.z = Math.max(1, Math.min(6, M.z * Math.exp(-e.deltaY * 0.0015))); M.c = null; draw(); } else radMove({ [p]: radNow().J.idx[p] + Math.sign(e.deltaY) * (e.shiftKey ? 5 : 1) }); }, { passive: false });
  cv.addEventListener('dblclick', () => { radPlaneSet(p); setMode(1); });
}
function tip(w, c, e) {
  const el = $('#plTip'), v = w.v, x = radNow(); if (!c || !v || x.quiz || c[0] < 0 || c[1] < 0 || c[0] >= v.w || c[1] >= v.h) { el.hidden = true; return; }
  const s = v.base + c[0] * v.sc + c[1] * v.sr, l = v.lab[s], a = []; if (l) a.push(dn(x.J.byId.get(l).n)); if (x.mod === 'ct' && !x.J.cb) a.push(`${Math.round(x.J.lut[v.img[s]])} HU`);
  if (!a.length) { el.hidden = true; return; }
  el.textContent = a.join(' · '); el.hidden = false; const r = root.getBoundingClientRect(), q = w.cv.getBoundingClientRect(); el.style.left = `${Math.min(q.left - r.left + e.offsetX + 14, r.width - el.offsetWidth - 6)}px`; el.style.top = `${q.top - r.top + e.offsetY + 14}px`;
}
function draw() {
  if (M.mode === 1) return; const x = radNow(), J = x.J; if (!J || x.mod === 'xr') return; bars();
  if (M.mode === 3) {
    M.c ||= [J.idx.sag, J.idx.cor, J.idx.ax];
    // one scale for the three pictures, so that a structure has the same size in all of them
    const mm = [J.dim[0] * J.sp[0], J.dim[1] * J.sp[1], J.dim[2] * J.sp[2]], dpr = Math.min(2, devicePixelRatio || 1); let sc = 1e9;
    for (const p of P3) { const c = M.W[p].cv, [a, b] = p === 'ax' ? [0, 1] : p === 'cor' ? [0, 2] : [1, 2]; sc = Math.min(sc, (c.clientWidth - 8) / mm[a], (c.clientHeight - 30) / mm[b]); }
    if (!(sc > 0)) return;
    for (const p of P3) {
      const w = M.W[p], W = w.cv.clientWidth, H = w.cv.clientHeight, g = w.g; if (w.cv.width !== Math.round(W * dpr) || w.cv.height !== Math.round(H * dpr)) { w.cv.width = Math.round(W * dpr); w.cv.height = Math.round(H * dpr); }
      const v = w.v = radPane(p, w.off, w.og), dw = v.w * v.pw * sc * M.z, dh = v.h * v.ph * sc * M.z, [cc, cr] = at(J, p); let fx = (W - dw) / 2, fy = (H - dh) / 2 + 8;
      if (M.z > 1) { const m = p === 'ax' ? [M.c[0], M.c[1]] : p === 'cor' ? [M.c[0], M.c[2]] : [M.c[1], M.c[2]]; fx = W / 2 - (m[0] + .5) / v.w * dw; fy = H / 2 - (m[1] + .5) / v.h * dh; }
      w.f = { x: fx, y: fy, dw, dh }; g.setTransform(dpr, 0, 0, dpr, 0, 0); g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(w.off, fx, fy, dw, dh);
      const px = fx + (cc + .5) / v.w * dw, py = fy + (cr + .5) / v.h * dh, gap = 9; g.lineWidth = 1; g.globalAlpha = .85;
      for (const [col, a] of [[COL[two[p][0]], [[px, 0, px, py - gap], [px, py + gap, px, H]]], [COL[two[p][1]], [[0, py, px - gap, py], [px + gap, py, W, py]]]]) { g.strokeStyle = col; g.beginPath(); for (const q of a) { g.moveTo(q[0], q[1]); g.lineTo(q[2], q[3]); } g.stroke(); } g.globalAlpha = 1;
      w.box.querySelector('b').textContent = `${t(NM[p])} ${v.k + 1}/${v.n}`; const o = w.box.querySelectorAll('.o'); v.o.forEach((l, i) => { o[i].textContent = l; });
      w.cv.setAttribute('aria-label', `${t(NM[p])} ${v.k + 1} / ${v.n}`);
    }
  }
  volDraw();
}

/* ---------------------------------------------------------------- volume view */
const V = { gl: null, key: '', R: null, z: 1, pre: { ct: 'bone', mr: 'mip' }, cut: '', raf: 0, slow: 0, bad: false };
const I3 = () => [1, 0, 0, 0, 1, 0, 0, 0, 1], mul = (a, b) => { const o = []; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o.push(a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j]); return o; };
const RX = (a) => [1, 0, 0, 0, Math.cos(a), -Math.sin(a), 0, Math.sin(a), Math.cos(a)], RY = (a) => [Math.cos(a), 0, Math.sin(a), 0, 1, 0, -Math.sin(a), 0, Math.cos(a)];
// transfer functions: [HU, red, green, blue, opacity per millimetre]
const TF = {
  bone: [[-1024, 0, 0, 0, 0], [130, .55, .25, .18, 0], [220, .82, .60, .42, .06], [420, .95, .87, .74, .5], [1200, 1, .98, .93, 1], [2000, 1, 1, 1, 1]],
  vessel: [[-1024, 0, 0, 0, 0], [115, .5, .08, .05, 0], [180, .85, .16, .10, .12], [320, .95, .38, .22, .5], [600, 1, .86, .72, .7], [2000, 1, 1, 1, 1]],
  muscle: [[-1024, 0, 0, 0, 0], [-10, .5, .15, .12, 0], [30, .62, .20, .16, .10], [90, .80, .33, .25, .28], [220, .95, .78, .62, .6], [2000, 1, 1, 1, 1]],
  skin: [[-1024, 0, 0, 0, 0], [-420, .75, .52, .42, 0], [-250, .87, .66, .55, .6], [2000, .93, .76, .65, 1]],
  lung: [[-1024, 0, 0, 0, 0], [-930, .10, .25, .35, 0], [-860, .35, .60, .72, .012], [-720, .70, .82, .88, .03], [-500, .95, .75, .70, .10], [-250, .9, .5, .45, .02], [-100, 0, 0, 0, 0], [2000, 0, 0, 0, 0]],
};
const PRE = { ct: ['bone', 'vessel', 'muscle', 'skin', 'lung', 'struct', 'mip'], mr: ['mip', 'struct', 'soft'] };
const VS = '#version 300 es\nin vec2 p;out vec2 q;void main(){q=p;gl_Position=vec4(p,0.,1.);}';
const FS = `#version 300 es
precision highp float;precision highp sampler3D;precision highp usampler3D;
uniform sampler3D V;uniform usampler3D L;uniform sampler2D T,C;uniform mat3 R;uniform vec3 S;uniform vec2 A;uniform float Z,N,O;uniform int M;uniform vec3 Q,K;
in vec2 q;out vec4 o;
float f(vec3 u){return texture(V,u).r;}
float on(vec3 u){uint l=texture(L,u).r;return l>0u&&texelFetch(C,ivec2(int(l),0),0).a>.02?1.:0.;}
void main(){
  float D=length(S);vec3 e=R*vec3((q+vec2(0.,O))*A*D*.5/Z,-D),d=R*vec3(0.,0.,1.);
  vec3 h=S*.5,i=(-h-e)/(d+1e-7),j=(h-e)/(d+1e-7),a=min(i,j),b=max(i,j);float t0=max(max(a.x,a.y),max(a.z,0.)),t1=min(min(b.x,b.y),b.z);
  o=vec4(0.,0.,0.,1.);if(t1<=t0)return;
  vec3 c=vec3(0.),px=1.2*N/S;float w=0.,m=0.;
  // the cut face carries the grey picture of the slice
  if(K.x+K.y+K.z>0.){float ax=dot(K,d),tp=(dot(K,(Q-.5)*S)-dot(K,e))/(abs(ax)<1e-5?1e-5:ax);if(ax>0.&&tp>t0&&tp<t1){t0=tp;vec3 u=(e+d*(tp+.01))/S+.5;float g=f(u);if(M!=1&&g>.045){o=vec4(vec3(texture(T,vec2(g*.99609+.00195,.75)).r),1.);return;}}}
  float dt=(t1-t0)/ceil((t1-t0)/N);t0+=dt*fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);
  for(int s=0;s<900;s++){float t=t0+float(s)*dt;if(t>t1||w>.985)break;
    vec3 u=(e+d*t)/S+.5;if((K.x>0.&&u.x<Q.x)||(K.y>0.&&u.y<Q.y)||(K.z>0.&&u.z<Q.z))continue;
    if(M==1){m=max(m,f(u));continue;}
    vec4 k;vec3 n;
    if(M==2){uint l=texture(L,u).r;if(l==0u)continue;vec4 z=texelFetch(C,ivec2(int(l),0),0);if(z.a<.02)continue;k=vec4(z.rgb,z.a>.9?1.:z.a*.12);vec3 g=2.*px;n=vec3(on(u+vec3(g.x,0,0))-on(u-vec3(g.x,0,0)),on(u+vec3(0,g.y,0))-on(u-vec3(0,g.y,0)),on(u+vec3(0,0,g.z))-on(u-vec3(0,0,g.z)))+vec3(on(u+vec3(g.x,g.y,0))-on(u-vec3(g.x,g.y,0)))*vec3(.5,.5,0)+vec3(on(u+vec3(0,g.y,g.z))-on(u-vec3(0,g.y,g.z)))*vec3(0,.5,.5);}
    else{k=texture(T,vec2(f(u)*.99609+.00195,.25));if(k.a<.002)continue;n=vec3(f(u+vec3(px.x,0,0))-f(u-vec3(px.x,0,0)),f(u+vec3(0,px.y,0))-f(u-vec3(0,px.y,0)),f(u+vec3(0,0,px.z))-f(u-vec3(0,0,px.z)));}
    float G=length(n);float b1=G>1e-4?abs(dot(n/G,d)):.6;vec3 r=k.rgb*(.34+.86*b1)+vec3(.25)*pow(b1,26.);
    float al=1.-pow(1.-min(k.a,.999),dt);c+=(1.-w)*al*r;w+=(1.-w)*al;}
  if(M==1){m=pow(clamp((m-.06)*1.06,0.,1.),1.7);o=vec4(vec3(m),1.);}else o=vec4(pow(c,vec3(.9)),1.);
}`;
function volPane() {
  const box = root.querySelector('[data-p=v]'), cv = V.cv = box.firstChild; V.R = I3(); let d = null; const pt = new Map(); let pd = 0;
  cv.addEventListener('pointerdown', (e) => { cv.setPointerCapture(e.pointerId); pt.set(e.pointerId, [e.clientX, e.clientY]); d = [e.clientX, e.clientY]; pd = 0; });
  cv.addEventListener('pointermove', (e) => {
    if (!pt.has(e.pointerId)) return; pt.set(e.pointerId, [e.clientX, e.clientY]);
    if (pt.size === 2) { const [a, b] = [...pt.values()], q = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pd) V.z = Math.max(.6, Math.min(6, V.z * q / pd)); pd = q; volDraw(true); return; }
    V.R = mul(V.R, mul(RY((e.clientX - d[0]) * .009), RX(-(e.clientY - d[1]) * .009))); d = [e.clientX, e.clientY]; volDraw(true);
  });
  for (const k of ['pointerup', 'pointercancel']) cv.addEventListener(k, (e) => { pt.delete(e.pointerId); pd = 0; const r = [...pt.values()][0]; if (r) d = r.slice(); volDraw(); });
  cv.addEventListener('wheel', (e) => { e.preventDefault(); V.z = Math.max(.6, Math.min(6, V.z * Math.exp(-e.deltaY * .0012))); volDraw(true); }, { passive: false });
  cv.addEventListener('webglcontextlost', (e) => { e.preventDefault(); V.gl = null; V.key = ''; });
  cv.tabIndex = 0; cv.addEventListener('keydown', (e) => { const k = { ArrowLeft: RY(-.12), ArrowRight: RY(.12), ArrowUp: RX(.12), ArrowDown: RX(-.12) }[e.key]; if (k) { V.R = mul(V.R, k); volDraw(); e.preventDefault(); e.stopPropagation(); } else if (e.key === '+' || e.key === '-') { V.z = Math.max(.6, Math.min(6, V.z * (e.key === '+' ? 1.2 : 1 / 1.2))); volDraw(); } });
}
function chips() {
  if (!root || M.mode === 1) return; const x = radNow(), m = x.mod === 'ct' ? 'ct' : 'mr', box = root.querySelector('.vc');
  box.innerHTML = `<div class="r1">${PRE[m].map(p => `<button data-v="${p}" aria-pressed="${V.pre[m] === p}"${V.pre[m] === p ? ' class="on"' : ''}>${t('v_' + p)}</button>`).join('')}</div><div class="r1 r2"><span>${t('v_cut')}</span>${['', ...P3].map(p => `<button data-c="${p}" aria-pressed="${V.cut === p}"${V.cut === p ? ' class="on"' : ''}>${p ? t(NM[p]) : t('v_nocut')}</button>`).join('')}<button data-r="1">${t('reset_view')}</button></div>`;
  box.onclick = (e) => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.v) V.pre[m] = b.dataset.v; else if (b.dataset.r) { V.R = I3(); V.z = 1; V.cut = ''; } else { V.cut = b.dataset.c; V.R = V.cut === 'sag' ? RY(1.15) : V.cut === 'ax' ? RX(-.95) : I3(); } chips(); volDraw(); };
  root.querySelector('[data-p=v] b').textContent = t('pl_vol'); V.cv.setAttribute('aria-label', t('pl_vol'));
}
function glInit() {
  const g = V.cv.getContext('webgl2', { antialias: false, powerPreference: 'high-performance', preserveDrawingBuffer: true }); if (!g) { V.bad = true; root.querySelector('.vn').textContent = t('v_nogl'); return false; }
  const sh = (k, s) => { const o = g.createShader(k); g.shaderSource(o, s); g.compileShader(o); if (!g.getShaderParameter(o, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(o)); return o; }, p = g.createProgram();
  g.attachShader(p, sh(g.VERTEX_SHADER, VS)); g.attachShader(p, sh(g.FRAGMENT_SHADER, FS)); g.linkProgram(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) throw new Error(g.getProgramInfoLog(p));
  g.useProgram(p); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); const a = g.getAttribLocation(p, 'p'); g.enableVertexAttribArray(a); g.vertexAttribPointer(a, 2, g.FLOAT, false, 0, 0);
  V.u = {}; for (const n of 'VLTCRSAZNOMQK') V.u[n] = g.getUniformLocation(p, n); V.x = [0, 1, 2, 3].map(() => g.createTexture()); [['V', 0], ['L', 1], ['T', 2], ['C', 3]].forEach(([n, i]) => g.uniform1i(V.u[n], i)); V.gl = g; return true;
}
// at most 256 points a side: enough for the screen and light for a phone
function upload(J) {
  const g = V.gl, max = innerWidth < 760 ? 160 : 256, [nx, ny, nz] = J.dim, f = [nx, ny, nz].map(n => Math.max(1, Math.ceil(n / max))), [mx, my, mz] = [Math.floor(nx / f[0]), Math.floor(ny / f[1]), Math.floor(nz / f[2])];
  let a = J.img, l = J.lab; if (f[0] * f[1] * f[2] > 1) {
    a = new Uint8Array(mx * my * mz); l = new Uint8Array(mx * my * mz); let o = 0; const n = f[0] * f[1] * f[2];
    for (let z = 0; z < mz; z++) for (let y = 0; y < my; y++) for (let x = 0; x < mx; x++, o++) { let s = 0; const b = ((z * f[2]) * ny + y * f[1]) * nx + x * f[0]; for (let k = 0; k < f[2]; k++) for (let j = 0; j < f[1]; j++) for (let i = 0; i < f[0]; i++) s += J.img[b + (k * ny + j) * nx + i]; a[o] = s / n; l[o] = J.lab[b + ((f[2] >> 1) * ny + (f[1] >> 1)) * nx + (f[0] >> 1)]; }
  }
  g.pixelStorei(g.UNPACK_ALIGNMENT, 1);
  const tex = (i, d, q, ifm, fm, ty, dat, w, h, dep) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(d, V.x[i]); for (const k of [g.TEXTURE_WRAP_S, g.TEXTURE_WRAP_T, g.TEXTURE_WRAP_R]) if (d === g.TEXTURE_3D || k !== g.TEXTURE_WRAP_R) g.texParameteri(d, k, g.CLAMP_TO_EDGE); g.texParameteri(d, g.TEXTURE_MIN_FILTER, q); g.texParameteri(d, g.TEXTURE_MAG_FILTER, q); if (d === g.TEXTURE_3D) g.texImage3D(d, 0, ifm, w, h, dep, 0, fm, ty, dat); else g.texImage2D(d, 0, ifm, w, h, 0, fm, ty, dat); };
  V.tex = tex; tex(0, g.TEXTURE_3D, g.LINEAR, g.R8, g.RED, g.UNSIGNED_BYTE, a, mx, my, mz); tex(1, g.TEXTURE_3D, g.NEAREST, g.R8UI, g.RED_INTEGER, g.UNSIGNED_BYTE, l, mx, my, mz);
  V.S = [mx * f[0] * J.sp[0], my * f[1] * J.sp[1], mz * f[2] * J.sp[2]]; V.step = Math.max(.7, Math.min(...J.sp.map((s, i) => s * f[i])));
}
function tables(x, pre) {
  const g = V.gl, J = x.J, T = new Uint8Array(2048), C = new Uint8Array(1024);
  if (x.mod === 'ct') { const P = TF[pre] || TF.bone; for (let i = 0; i < 256; i++) { const h = J.lut[i]; let k = 0; while (k < P.length - 2 && h > P[k + 1][0]) k++; const a = P[k], b = P[k + 1], u = Math.max(0, Math.min(1, (h - a[0]) / (b[0] - a[0]))); for (let c = 0; c < 4; c++) T[i * 4 + c] = 255 * (a[c + 1] + (b[c + 1] - a[c + 1]) * u); } }
  else for (let i = 0; i < 256; i++) { const u = i / 255; T[i * 4] = 255 * (.55 + .45 * u); T[i * 4 + 1] = 255 * (.42 + .5 * u); T[i * 4 + 2] = 255 * (.36 + .5 * u); T[i * 4 + 3] = u < .16 ? 0 : 255 * Math.min(.5, (u - .16) * .6); }
  { const [L, W] = x.win; for (let i = 0; i < 256; i++) { const u = Math.max(0, Math.min(255, ((x.mod === 'ct' ? J.lut[i] : i) - L + W / 2) / W * 255)); T.fill(u, 1024 + i * 4, 1027 + i * 4); T[1027 + i * 4] = 255; } }
  const big = new Set(['Skull', 'Brain']);
  for (const e of J.labels) { const H = x.scene, u = H ? H.c[e.id] : null, c = u || [J.rgb[e.id * 3], J.rgb[e.id * 3 + 1], J.rgb[e.id * 3 + 2]], sel = x.sel === e.id; C.set([...c, x.sel ? (sel ? 255 : 14) : H ? (u ? 255 : 0) : /muscle/.test(e.g) || big.has(e.n) ? 60 : 255], e.id * 4); }
  V.tex(2, g.TEXTURE_2D, g.LINEAR, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, T, 256, 2); V.tex(3, g.TEXTURE_2D, g.NEAREST, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, C, 256, 1);
}
function volDraw(fast) { if (M.mode === 1) return; V.fast = !!fast; if (!V.raf) V.raf = requestAnimationFrame(ray); }
function ray() {
  V.raf = 0; const x = radNow(), J = x.J; if (M.mode === 1 || !J || x.mod === 'xr' || V.bad) return; const W = V.cv.clientWidth, H = V.cv.clientHeight; if (!W || !H) return;
  if (!V.gl) { try { if (!glInit()) return; } catch (e) { V.bad = true; root.querySelector('.vn').textContent = t('v_nogl'); return; } }
  const g = V.gl, m = x.mod === 'ct' ? 'ct' : 'mr'; if (V.key !== x.key && m === 'mr') V.pre.mr = ['braincta', 'biliary'].includes(J.reg) ? 'mip' : J.labels.length > 4 ? 'struct' : 'soft'; const pre = V.pre[m]; if (V.key !== x.key) { upload(J); V.key = x.key; chips(); }
  tables(x, pre);
  const top = root.querySelector('.vc').offsetHeight, q = (V.fast ? .5 : 1) * Math.min(1.5, devicePixelRatio || 1) * (V.slow ? .6 : 1), w = Math.max(2, Math.round(W * q)), h = Math.max(2, Math.round(H * q)); if (V.cv.width !== w || V.cv.height !== h) { V.cv.width = w; V.cv.height = h; }
  g.viewport(0, 0, w, h); const R = V.R, S = V.S, D = Math.hypot(...S), fit = Math.min(W / S[0], (H - top - 60) / S[2]) * D / Math.min(W, H) * .96;
  // the front view: the ray runs from the front of the body backwards; screen x is the patient's left, screen up is the head
  const B = [1, 0, 0, 0, 0, 1, 0, -1, 0], Q = mul(B, R); g.uniformMatrix3fv(V.u.R, true, new Float32Array(Q));
  const s = Math.min(W, H); g.uniform3f(V.u.S, ...S); g.uniform2f(V.u.A, W / s, H / s); g.uniform1f(V.u.Z, fit * V.z); g.uniform1f(V.u.O, (top + 6) / H); g.uniform1f(V.u.N, V.step * (V.fast ? 1.7 : .8)); g.uniform1i(V.u.M, pre === 'mip' ? 1 : pre === 'struct' ? 2 : 0);
  g.uniform3f(V.u.Q, J.idx.sag / J.dim[0], J.idx.cor / J.dim[1], J.idx.ax / J.dim[2]); g.uniform3f(V.u.K, V.cut === 'sag' ? 1 : 0, V.cut === 'cor' ? 1 : 0, V.cut === 'ax' ? 1 : 0);
  const t0 = performance.now(); g.drawArrays(g.TRIANGLES, 0, 3); if (!V.timed) { g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, new Uint8Array(4)); if (performance.now() - t0 > 160) V.slow = 1; V.timed = 1; }
  root.querySelector('.vn').textContent = t(pre === 'mip' ? 'v_mipnote' : pre === 'struct' ? 'v_strnote' : 'v_note');
}
