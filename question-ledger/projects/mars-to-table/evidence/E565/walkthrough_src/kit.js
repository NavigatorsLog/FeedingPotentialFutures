// Materials, textures and small shape helpers for the detailed walkthrough (E-478). Colours are for viewing only [CL].
import * as T from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
export { T, mergeGeometries };
export const PHONE = { on: false };   // fewer faces on a phone
const cv = (w, h) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return [c, c.getContext("2d")]; };
const tex = (c, rx, ry, srgb = true) => { const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(rx, ry); if (srgb) t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t; };
export function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// equilateral-triangle liner pattern (DR-45), as colour and as height
export function triTex(rx, ry) {
  const S = 512, H = Math.round(S * Math.sqrt(3) / 2 * 2 / 2) * 1, [c, g] = cv(S, 444), [b, k] = cv(S, 444);
  g.fillStyle = "#d9dcdc"; g.fillRect(0, 0, S, 444); k.fillStyle = "#777"; k.fillRect(0, 0, S, 444);
  const lines = (ctx, w, col) => { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.beginPath(); const a = 128, h = 111;
    for (let y = 0; y <= 444; y += h) { ctx.moveTo(0, y); ctx.lineTo(S, y); }
    for (let x = -S; x <= S * 2; x += a) { ctx.moveTo(x, 0); ctx.lineTo(x + 256, 444); ctx.moveTo(x, 0); ctx.lineTo(x - 256, 444); } ctx.stroke(); };
  lines(g, 10, "#c3c8c9"); lines(g, 3, "#eef0ef"); lines(k, 12, "#bbb"); lines(k, 5, "#fff");
  return { map: tex(c, rx, ry), bumpMap: tex(b, rx, ry, false) };
}
export function plateTex(rx, ry, base = "#5d656c", dot = "#7b848b") {
  const [c, g] = cv(256, 256); g.fillStyle = base; g.fillRect(0, 0, 256, 256); g.fillStyle = dot;
  for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { g.save(); g.translate(16 + x * 32, 16 + y * 32); g.rotate((x + y) % 2 ? .785 : -.785); g.fillRect(-9, -2, 18, 4); g.restore(); }
  g.strokeStyle = "rgba(0,0,0,.35)"; g.lineWidth = 3; g.strokeRect(0, 0, 256, 256); return tex(c, rx, ry);
}
export function noiseTex(rx, ry, a, b, seed = 5) {
  const n = 256, [c, g] = cv(n, n), r = rng(seed), im = g.createImageData(n, n), A = new T.Color(a), B = new T.Color(b), G = [];
  for (const s of [8, 16, 32, 64]) { const q = new Float32Array(s * s); for (let i = 0; i < q.length; i++) q[i] = r(); G.push([s, q]); }
  const at = (s, q, x, y) => { const u = x / n * s, v = y / n * s, i = Math.floor(u), j = Math.floor(v), f = u - i, h = v - j, p = (a, b) => q[(b % s) * s + (a % s)], S = t => t * t * (3 - 2 * t), F = S(f), H = S(h); return (p(i, j) * (1 - F) + p(i + 1, j) * F) * (1 - H) + (p(i, j + 1) * (1 - F) + p(i + 1, j + 1) * F) * H; };
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { let v = 0, w = .5; for (const [s, q] of G) { v += at(s, q, x, y) * w; w *= .55; } v = Math.min(1, v * .95 + r() * .12); const k = (y * n + x) * 4; for (const [o, ch] of [[0, "r"], [1, "g"], [2, "b"]]) im.data[k + o] = 255 * Math.pow(A[ch] * (1 - v) + B[ch] * v, 1 / 2.2); im.data[k + 3] = 255; }
  g.putImageData(im, 0, 0); return tex(c, rx, ry);
}
export function textTex(lines, o = {}) {
  const w = o.w || 512, h = o.h || 128, [c, g] = cv(w, h); g.fillStyle = o.bg || "#f0ede4"; g.fillRect(0, 0, w, h); g.fillStyle = o.fg || "#14202b"; g.textAlign = "center"; g.textBaseline = "middle";
  lines.forEach((l, i) => { g.font = `600 ${Math.round(h / (lines.length + .6) * (i ? .62 : .9))}px Inter, system-ui, sans-serif`; g.fillText(l, w / 2, h * (i + .8) / (lines.length + .6), w * .92); });
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t;
}
const M = {}, std = (o) => new T.MeshStandardMaterial(o);
export function mats() {
  if (M.steel) return M;
  Object.assign(M, {
    steel: std({ color: 0xc7ced3, metalness: .85, roughness: .34 }), alu: std({ color: 0xaeb7be, metalness: .75, roughness: .42 }), dark: std({ color: 0x2b333b, metalness: .4, roughness: .55 }), black: std({ color: 0x15191d, metalness: .2, roughness: .6 }),
    white: std({ color: 0xe9ebe8, metalness: .05, roughness: .5 }), cream: std({ color: 0xe7dfcf, roughness: .7 }), wood: std({ color: 0xb58a5c, roughness: .55 }), hdpe: std({ color: 0xdfeaf0, roughness: .45, transparent: true, opacity: .82 }), tray: std({ color: 0xf1f3f1, roughness: .55 }), media: std({ color: 0x4a3b30, roughness: .95 }),
    blue: std({ color: 0x2d74b8, metalness: .25, roughness: .4 }), moss: std({ color: 0x1f5a3a, metalness: .2, roughness: .5 }), green: std({ color: 0x2f8f57, metalness: .2, roughness: .45 }), orange: std({ color: 0xd9772b, metalness: .2, roughness: .45 }), red: std({ color: 0xc0342b, metalness: .15, roughness: .45 }), yellow: std({ color: 0xe5b72f, metalness: .1, roughness: .5 }), purple: std({ color: 0x74599e, metalness: .2, roughness: .45 }), teal: std({ color: 0x1f8c93, metalness: .25, roughness: .42 }),
    duct: std({ color: 0xb9c2c8, metalness: .55, roughness: .45 }), glass: new T.MeshPhysicalMaterial({ color: 0xcfe6f2, metalness: 0, roughness: .06, transparent: true, opacity: .22, side: T.DoubleSide }), water: std({ color: 0x3f9bd6, roughness: .12, transparent: true, opacity: .7 }),
    led: std({ color: 0xffffff, emissive: 0xffecdf, emissiveIntensity: 2.6 }), lamp: std({ color: 0xffffff, emissive: 0xffd9a8, emissiveIntensity: 2.2 }), screen: std({ color: 0x0a141c, emissive: 0x3cc4d8, emissiveIntensity: .9 }), green_led: std({ color: 0x0a2a12, emissive: 0x3cff7a, emissiveIntensity: 2 }), amber_led: std({ color: 0x2a1a05, emissive: 0xffa83c, emissiveIntensity: 2 }),
    skin: std({ color: 0xb98264, roughness: .8 }), visor: std({ color: 0xc08a2c, roughness: .12, metalness: .9 }), suit: std({ color: 0x3e566e, roughness: .85 }), suit2: std({ color: 0x64785a, roughness: .85 }), hair: std({ color: 0x2a211c, roughness: .9 }), cloth: std({ color: 0x5b7a6b, roughness: .95 }), box: std({ color: 0xc8b391, roughness: .85 }), foam: std({ color: 0xe8dcc6, roughness: .95 })
  });
  const p = plateTex(1, 1); M.floor = std({ map: p, metalness: .45, roughness: .55 });
  M.liner = std({ ...triTex(14, 7), bumpScale: 1.6, metalness: .1, roughness: .62, side: T.BackSide }); M.linerCap = std({ ...triTex(8, 3), bumpScale: 1.6, metalness: .1, roughness: .62, side: T.BackSide });
  M.hull = std({ color: 0x9aa4ac, metalness: .7, roughness: .4 }); M.dull = std({ color: 0x8d9390, metalness: .1, roughness: .95, side: T.BackSide }); M.hullIn = std({ color: 0x525b63, metalness: .6, roughness: .55, side: T.BackSide });
  return M;
}
// shapes
export const box = (w, h, d, m, x = 0, y = 0, z = 0) => { const e = new T.Mesh(new T.BoxGeometry(w, h, d), m); e.position.set(x, y, z); return shadow(e); };
export function rbox(w, h, d, r, m, x = 0, y = 0, z = 0) {   // box with softened vertical edges
  const s = new T.Shape(), a = w / 2 - r, b = d / 2 - r; s.absarc(a, b, r, 0, Math.PI / 2); s.absarc(-a, b, r, Math.PI / 2, Math.PI); s.absarc(-a, -b, r, Math.PI, Math.PI * 1.5); s.absarc(a, -b, r, Math.PI * 1.5, Math.PI * 2);
  const g = new T.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: 4 }); g.rotateX(-Math.PI / 2); g.translate(0, -h / 2, 0); const e = new T.Mesh(g, m); e.position.set(x, y, z); return shadow(e);
}
export const cyl = (r, h, m, x = 0, y = 0, z = 0, axis = "y", seg = 28, r2 = r) => { const g = new T.CylinderGeometry(r2, r, h, seg); if (axis === "x") g.rotateZ(Math.PI / 2); if (axis === "z") g.rotateX(Math.PI / 2); const e = new T.Mesh(g, m); e.position.set(x, y, z); return shadow(e); };
export const shadow = e => { e.castShadow = e.receiveShadow = true; return e; };
export const tag = (o, id) => { o.traverse(e => { e.userData.part ||= id; }); o.userData.part = id; return o; };
export const grp = (...k) => { const g = new T.Group(); for (const e of k) if (e) g.add(e); return g; };
export function pipe(pts, r, m, radius = .12) {
  const c = new T.CurvePath(), v = pts.map(p => new T.Vector3(...p));
  let a = v[0]; for (let i = 1; i < v.length - 1; i++) { const p = v[i], q = v[i + 1], d1 = p.clone().sub(a), d2 = q.clone().sub(p), k = Math.min(radius, d1.length() * .45, d2.length() * .45), s = p.clone().sub(d1.normalize().multiplyScalar(k)), e = p.clone().add(d2.normalize().multiplyScalar(k)); c.add(new T.LineCurve3(a, s)); c.add(new T.QuadraticBezierCurve3(s, p, e)); a = e; }
  c.add(new T.LineCurve3(a, v[v.length - 1])); const q = []; for (const k of c.curves) { const n = k.isLineCurve3 ? 1 : PHONE.on ? 3 : 6; for (let i = q.length ? 1 : 0; i <= n; i++) q.push(k.getPoint(i / n)); }   // E-525: rings only at the bends and ends, so bends are round and straight runs cost nothing
  const t = q.map((_, i) => q[Math.min(i + 1, q.length - 1)].clone().sub(q[Math.max(i - 1, 0)]).normalize()), n = q.length - 1, w = new T.Curve(); { const d = c.curves; t[0] = d[0].getTangent(0); t[n] = d[d.length - 1].getTangent(1); } w.getPointAt = u => q[Math.round(u * n)].clone(); w.getTangentAt = u => t[Math.round(u * n)].clone(); const e = shadow(new T.Mesh(new T.TubeGeometry(w, n, r, PHONE.on ? 6 : 10, false), m)); e.userData.rings = q; return e;
}
export function inst(geo, mat, list, colors) {   // list of [x,y,z,ry,sx,sy,sz]
  const m = new T.InstancedMesh(geo, mat, list.length), o = new T.Object3D(); list.forEach((q, i) => { o.position.set(q[0], q[1], q[2]); o.rotation.set(0, q[3] || 0, 0); o.scale.set(q[4] ?? 1, q[5] ?? q[4] ?? 1, q[6] ?? q[4] ?? 1); o.updateMatrix(); m.setMatrixAt(i, o.matrix); if (colors) m.setColorAt(i, colors[i]); });
  m.instanceMatrix.needsUpdate = true; m.computeBoundingSphere(); return shadow(m);
}
// Join the meshes of a small group that never moves inside itself, one mesh for each material
export function flat(g) {
  g.updateMatrixWorld(true); const inv = g.matrixWorld.clone().invert(), by = new Map(), out = new T.Group(); out.position.copy(g.position); out.quaternion.copy(g.quaternion); out.scale.copy(g.scale);
  g.traverse(e => { if (!e.isMesh || e.isInstancedMesh) return; const n = e.geometry.index ? e.geometry.toNonIndexed() : e.geometry.clone(); for (const k of Object.keys(n.attributes)) if (!["position", "normal", "uv"].includes(k)) n.deleteAttribute(k); n.applyMatrix4(inv.clone().multiply(e.matrixWorld)); const k = e.material.uuid + e.castShadow; if (!by.has(k)) by.set(k, [e.material, e.castShadow, []]); by.get(k)[2].push(n); });
  for (const [m, c, l] of by.values()) { const e = shadow(new T.Mesh(mergeGeometries(l), m)); e.castShadow = c; out.add(e); } return out;
}
let np = 0; const SKIN = [0xb98264, 0x7a4e36, 0xd9a583, 0x9a6748, 0xe2b896, 0x5c3a28], HAIR = [0x2a211c, 0x15100d, 0x6b4a2c, 0x1d1815, 0x8d8a86, 0x120e0c];
export function person(suit = "suit", pose = "stand") {   // 1.75 m tall, for scale
  const sg = k => PHONE.on ? Math.max(6, Math.round(k * .55)) : k, m = mats(), g = grp(), s = m[suit], n = np++ % 6, sk = new T.MeshStandardMaterial({ color: SKIN[n], roughness: .7 }), ha = new T.MeshStandardMaterial({ color: HAIR[n], roughness: .95 }), sit = pose === "sit", push = pose === "push", work = pose === "work" || push, to = pose.to, hip = sit ? .50 : .90;
  const add = (geo, mt, x, y, z, sx = 1, sy = 1, sz = 1) => { const e = shadow(new T.Mesh(geo, mt)); e.position.set(x, y, z); e.scale.set(sx, sy, sz); g.add(e); return e; };
  const limb = (a, b, r0, r1, mt) => { const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), l = d.length(), e = shadow(new T.Mesh(new T.CylinderGeometry(r1, r0, l, sg(14)), mt)); e.position.copy(A).addScaledVector(d, .5); e.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); g.add(e); add(new T.SphereGeometry(r1, sg(12), sg(10)), mt, ...b); return e; };
  const pr = [[0, -.05], [.12, -.045], [.158, .02], [.152, .10], [.134, .20], [.150, .32], [.172, .42], [.170, .48], [.13, .535], [.066, .565], [.052, .575]].map(v => new T.Vector2(...v)); add(new T.LatheGeometry(pr, sg(24)), s, 0, hip, 0, 1, 1, .66); add(new T.CylinderGeometry(.153, .158, .035, sg(24)), m.black, 0, hip + .09, 0, 1, 1, .67);
  add(new T.CylinderGeometry(.045, .05, .09, sg(14)), sk, 0, hip + .60, .005); add(new T.SphereGeometry(.098, sg(20), sg(16)), sk, 0, hip + .72, .012, .86, 1.17, 1); add(new T.SphereGeometry(.104, sg(20), sg(14), 0, 7, 0, 1.72), ha, 0, hip + .735, -.006, .90, 1.12, 1).rotation.x = -.38;
  const legs = []; for (const k of [-1, 1]) { const n0 = g.children.length, x = k * .085, sh = [k * .172, hip + .475, 0]; if (sit) { limb([x, hip + .02, 0], [x * 1.15, hip, .40], .085, .062, s); limb([x * 1.15, hip, .40], [x * 1.15, .09, .42], .062, .048, s); add(new T.BoxGeometry(.085, .08, .25), m.black, x * 1.15, .04, .46); } else { limb([x, hip, 0], [x * 1.05, .48, .01], .088, .062, s); limb([x * 1.05, .48, .01], [x * 1.05, .09, 0], .062, .046, s); add(new T.BoxGeometry(.085, .09, .26), m.black, x * 1.05, .045, .035); } if (push) { const l = grp(); l.position.set(x, hip, 0); for (const e of g.children.slice(n0)) { e.position.x -= x; e.position.y -= hip; l.add(e); } legs.push(l); }
    const AR = to && (() => { const q = to[k < 0 ? 0 : 1], a = new T.Vector3(k * .172, hip + .475, 0), h = new T.Vector3(q[0] + (pose.wide ? k * .05 : 0), q[1], q[2]).sub(a), l = Math.min(h.length() - .04, .60), d = h.normalize(), e = a.clone().addScaledVector(d, l * .5).add(new T.Vector3(k * .05, -.03, -.01)), w = a.addScaledVector(d, l); return [e.toArray(), w.toArray()]; })(), el = AR ? AR[0] : work ? [k * .225, hip + .24, .10] : sit ? [k * .225, hip + .23, .07] : [k * .222, hip + .20, -.02], ha2 = AR ? AR[1] : work ? [k * .15, hip + .27, .36] : sit ? [k * .14, hip + .25, .31] : [k * .235, hip - .04, .05]; add(new T.SphereGeometry(.057, sg(14), sg(10)), s, sh[0] * .97, sh[1], sh[2]); limb(sh, el, .056, .044, s); limb(el, ha2, .044, .034, s); add(new T.SphereGeometry(.042, sg(12), sg(10)), sk, ha2[0], ha2[1] - (work || sit ? 0 : AR ? -.03 : .04), ha2[2] + (work || sit ? .04 : .01), .8, work || sit ? .7 : 1.25, 1.1); }
  const o = tag(flat(g), "CREW"); if (push) { const L = legs.map(l => { const f = flat(l); f.position.copy(l.position); return tag(f, "CREW"); }); o.add(...L); o.userData.legs = L; } o.scale.setScalar(.983); return o;
}
// Batch: collects many small shapes and turns them into one mesh for each material and part, so the page stays quick
export class Batch {
  constructor() { this.b = new Map(); this.solids = []; this.lines = []; }
  geo(g, mat, part, x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0) { const m = new T.Matrix4().compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz)), new T.Vector3(1, 1, 1)); const n = (g.index ? g.toNonIndexed() : g.clone()).applyMatrix4(m); for (const k of Object.keys(n.attributes)) if (!["position", "normal", "uv"].includes(k)) n.deleteAttribute(k); const k = mat + "|" + part; if (!this.b.has(k)) this.b.set(k, []); this.b.get(k).push(n); return this; }
  box(w, h, d, mat, part, x, y, z, ry = 0) { return this.geo(new T.BoxGeometry(w, h, d), mat, part, x, y, z, ry); }
  cyl(r, h, mat, part, x, y, z, axis = "y", seg = 24, r2 = r) { if (Math.max(r, r2) <= .06 && h >= .2) { const a = [x, y, z], c = [x, y, z], i = "xyz".indexOf(axis); a[i] -= h / 2; c[i] += h / 2; this.lines.push([part, mat, r, 0, [a, c]]); } return this.geo(new T.CylinderGeometry(r2, r, h, seg), mat, part, x, y, z, 0, axis === "z" ? Math.PI / 2 : 0, axis === "x" ? Math.PI / 2 : 0); }
  ball(r, mat, part, x, y, z) { return this.geo(new T.SphereGeometry(r, 18, 12), mat, part, x, y, z); }
  pipe(pts, r, mat, part, bend) { const p = pipe(pts, r, null, bend); this.lines.push([part, mat, r, 1, p.userData.rings.map(v => v.toArray())]); return this.geo(p.geometry, mat, part); }
  // stretch everything drawn for one part so that its outline is exactly the footprint on the sheet (x and z, in metres)
  fit(part, x, z, w, d) { const B = new T.Box3(), L = []; for (const [k, l] of this.b) if (k.split("|")[1] === part) for (const g of l) { g.computeBoundingBox(); B.union(g.boundingBox); L.push(g); } const s = B.getSize(new T.Vector3()), c = B.getCenter(new T.Vector3()); for (const g of L) { g.translate(-c.x, 0, -c.z); g.scale(w / s.x, 1, d / s.z); g.translate(x, 0, z); } return this; }
  // a solid used by the fit check: name, centre, size
  solid(name, x, y, z, w, h, d, note = "") { this.solids.push({ name, x, y, z, w, h, d, note }); return this; }
  build(g = new T.Group(), M = mats()) { for (const [k, list] of this.b) { const [m, part0] = k.split("|"), part = part0.split("#")[0], e = shadow(new T.Mesh(mergeGeometries(list), M[m])); e.userData.part = part; if (["led", "lamp", "screen", "glass", "water"].includes(m)) e.castShadow = false; g.add(e); } g.userData.solids = this.solids; g.userData.lines = this.lines; return g; }   // lines: every pipe and rod, so that a check can ask where each one ends (E-525)
}
