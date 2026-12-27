/* Turning solid view of the coloured structures of a scene: the outer voxels of every structure, drawn with their own depth and shading. */
const $ = (s) => document.querySelector(s);
let P = null, raf = 0, cv, g, buf = null, pick = null, spin = true, R = [1, 0, 0, 0, 1, 0, 0, 0, 1], Z = 1, names = null, seq = 0;
const mul = (a, b) => { const o = []; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o.push(a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j]); return o; };
const ry = (t) => { const c = Math.cos(t), s = Math.sin(t); return [c, 0, s, 0, 1, 0, -s, 0, c]; }, rx = (t) => { const c = Math.cos(t), s = Math.sin(t); return [1, 0, 0, 0, c, -s, 0, s, c]; };

// outer voxels: x to the right of the picture (patient's left), y upwards (head), z towards the viewer (front)
function surface(J, H) {
  const [nx, ny, nz] = J.dim, [sx, sy, sz] = J.sp, L = J.lab, ids = Object.keys(H).map(Number); let n = 0, st = 1;
  const B = ids.map(i => J.byId.get(i).b), vol = B.reduce((a, b) => a + (b[3] - b[0]) * (b[4] - b[1]) * (b[5] - b[2]), 0); if (vol > 9e6) st = 2;
  const pos = [], nor = [], col = [], own = [];
  ids.forEach((id, q) => {
    const b = B[q], c = [1, 3, 5].map(k => parseInt(H[id].slice(k, k + 2), 16));
    for (let z = b[2]; z <= b[5]; z += st) for (let y = b[1]; y <= b[4]; y += st) {
      let o = (z * ny + y) * nx + b[0];
      for (let x = b[0]; x <= b[3]; x += st, o += st) {
        if (L[o] !== id) continue;
        if (x > 0 && x < nx - 1 && y > 0 && y < ny - 1 && z > 0 && z < nz - 1 && L[o - 1] === id && L[o + 1] === id && L[o - nx] === id && L[o + nx] === id && L[o - nx * ny] === id && L[o + nx * ny] === id) continue;
        let gx = 0, gy = 0, gz = 0;
        for (let k = -2; k <= 2; k++) for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) {
          const X = x + i, Y = y + j, W = z + k; if (X >= 0 && Y >= 0 && W >= 0 && X < nx && Y < ny && W < nz && L[(W * ny + Y) * nx + X] === id) { gx -= i; gy -= j; gz -= k; }
        }
        gx /= sx; gy /= sy; gz /= sz; const m = Math.hypot(gx, gy, gz) || 1;
        pos.push(x * sx, -z * sz, -y * sy); nor.push(gx / m, -gz / m, -gy / m); col.push(...c); own.push(id); n++;
      }
    }
  });
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < pos.length; i++) { const k = i % 3; if (pos[i] < lo[k]) lo[k] = pos[i]; if (pos[i] > hi[k]) hi[k] = pos[i]; }
  const mid = lo.map((v, k) => (v + hi[k]) / 2), rad = Math.hypot(...lo.map((v, k) => hi[k] - v)) / 2 || 1; for (let i = 0; i < pos.length; i++) pos[i] -= mid[i % 3];
  return { n, pos: new Float32Array(pos), nor: new Float32Array(nor), col: new Uint8Array(col), own: new Uint8Array(own), rad, step: Math.max(sx, sy, sz) * st };
}
function draw() {
  raf = 0; if (!P || cv.hidden) return;
  const F = $('#radCv'), W = F.clientWidth, H = F.clientHeight; if (!W || !H) return;
  cv.style.cssText = `left:${F.offsetLeft}px;top:${F.offsetTop}px;width:${W}px;height:${H}px`;      // the same place as the slices
  const k = Math.min(1, 1100 / Math.max(W, H)) * Math.min(devicePixelRatio || 1, 1.5), w = Math.round(W * k), h = Math.round(H * k);
  if (cv.width !== w || cv.height !== h || !buf) { cv.width = w; cv.height = h; buf = { im: g.createImageData(w, h), z: new Float32Array(w * h) }; pick = new Uint8Array(w * h); }
  if (spin) R = mul(ry(0.012), R);
  const { pos, nor, col, own, n } = P, D = buf.im.data, zb = buf.z, s = Math.min(w, h) / 2 / P.rad * 1.2 * Z, q = Math.max(1, Math.ceil(P.step * s * 1.25)), a = q >> 1;
  D.fill(0); zb.fill(-1e9); pick.fill(0);
  for (let i = 0, j = 0; i < n; i++, j += 3) {
    const x = pos[j], y = pos[j + 1], z = pos[j + 2], Q = R[6] * x + R[7] * y + R[8] * z, X = Math.round(w / 2 + (R[0] * x + R[1] * y + R[2] * z) * s) - a, Y = Math.round(h / 2 - (R[3] * x + R[4] * y + R[5] * z) * s) - a;
    if (X < 0 || Y < 0 || X + q >= w || Y + q >= h) continue;
    const u = nor[j], v = nor[j + 1], t = nor[j + 2], nx = R[0] * u + R[1] * v + R[2] * t, ny = R[3] * u + R[4] * v + R[5] * t, nz = R[6] * u + R[7] * v + R[8] * t; if (nz < -0.35) continue;
    const l = 0.32 + 0.68 * Math.max(0, nx * -0.3 + ny * 0.45 + nz * 0.84), r = col[j] * l, G = col[j + 1] * l, b = col[j + 2] * l;
    for (let yy = 0; yy < q; yy++) for (let o = (Y + yy) * w + X, e = o + q; o < e; o++) if (zb[o] < Q) { zb[o] = Q; const p = o * 4; D[p] = r; D[p + 1] = G; D[p + 2] = b; D[p + 3] = 255; pick[o] = own[i]; }
  }
  g.putImageData(buf.im, 0, 0);
  if (spin) again();
}
const again = () => { if (!raf) raf = requestAnimationFrame(draw); };
export function solidOpen(J, H, dn) {
  if (!cv) {
    cv = $('#radSolid'); g = cv.getContext('2d'); let d = null; const T = new Map(); let pin = 0;
    cv.addEventListener('pointerdown', (e) => { cv.setPointerCapture(e.pointerId); T.set(e.pointerId, [e.offsetX, e.offsetY]); d = [e.clientX, e.clientY]; spin = false; if (T.size === 2) { const [a, b] = [...T.values()]; pin = Math.hypot(a[0] - b[0], a[1] - b[1]) / Z; } tip(e); });
    cv.addEventListener('pointermove', (e) => {
      if (!d) { tip(e); return; } T.set(e.pointerId, [e.offsetX, e.offsetY]);
      if (T.size === 2) { const [a, b] = [...T.values()]; Z = Math.max(0.5, Math.min(8, Math.hypot(a[0] - b[0], a[1] - b[1]) / pin)); again(); return; }
      R = mul(mul(ry((e.clientX - d[0]) * 0.008), rx((e.clientY - d[1]) * 0.008)), R); d = [e.clientX, e.clientY]; $('#radTip').hidden = true; again();
    });
    const up = (e) => { T.delete(e.pointerId); if (!T.size) d = null; }; cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    cv.addEventListener('wheel', (e) => { e.preventDefault(); Z = Math.max(0.5, Math.min(8, Z * Math.exp(-e.deltaY * 0.0014))); again(); }, { passive: false });
    cv.addEventListener('dblclick', () => { R = ry(0); Z = 1; spin = false; again(); });
    new ResizeObserver(again).observe($('#radCv'));
  }
  cv.hidden = false; document.body.classList.add('solid'); names = (id) => dn(J.byId.get(id).n); const t = ++seq; P = null; spin = true; R = ry(-0.5); Z = 1; g.clearRect(0, 0, cv.width, cv.height);
  setTimeout(() => { if (t !== seq) return; P = surface(J, H); again(); }, 30);
}
function tip(e) {
  const T = $('#radTip'), k = cv.width / cv.clientWidth, id = pick ? pick[Math.floor(e.offsetY * k) * cv.width + Math.floor(e.offsetX * k)] : 0;
  if (!id) { T.hidden = true; return; } T.textContent = names(id); T.hidden = false; T.style.left = `${e.offsetX + 16}px`; T.style.top = `${e.offsetY + 14}px`;
}
export function solidClose() { seq++; P = null; if (cv) cv.hidden = true; document.body.classList.remove('solid'); $('#radTip').hidden = true; }
