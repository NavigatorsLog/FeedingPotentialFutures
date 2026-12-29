// Crop shapes: one geometry per crop filling one 0.55 x 0.60 m tray (E-478). Illustrations, not measurements [CL].
import { T, mergeGeometries, rng } from "./kit.js";
const C = h => new T.Color(h);
function leaf(L, W, bend, col, tip, seg = 3, curl = 0) {   // a bent blade along +z from the origin
  const p = [], c = [], ix = [], a = C(col), b = C(tip); for (let i = 0; i <= seg; i++) { const t = i / seg, w = W * Math.sin(Math.PI * Math.min(1, .12 + t * .88)) * (t === 1 ? .1 : 1), y = bend * Math.sin(t * Math.PI * .62) * L - t * t * L * .28 * (1 + bend), z = t * L; const k = a.clone().lerp(b, t); p.push(-w / 2, y + curl * w, z, w / 2, y + curl * w, z); c.push(k.r, k.g, k.b, k.r, k.g, k.b); if (i < seg) { const n = i * 2; ix.push(n, n + 2, n + 1, n + 1, n + 2, n + 3); } }
  const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(p, 3)); g.setAttribute("color", new T.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals(); return g;
}
function stem(r, h, col, seg = 5) { const g = new T.CylinderGeometry(r * .7, r, h, seg, 1, true); g.translate(0, h / 2, 0); g.deleteAttribute("uv"); return paint(g, col); }
function paint(g, col, col2) { const n = g.attributes.position.count, a = new Float32Array(n * 3), k = C(col); if (g.attributes.uv) g.deleteAttribute("uv"); for (let i = 0; i < n; i++) a.set([k.r, k.g, k.b], i * 3); g.setAttribute("color", new T.BufferAttribute(a, 3)); return g; }
const ball = (r, col, sy = 1, d = 0) => { const g = new T.IcosahedronGeometry(r, d + 1); const i = g.index ? g : (() => { const n = g.attributes.position.count, ix = [...Array(n).keys()]; g.setIndex(ix); return g; })(); i.scale(1, sy, 1); return paint(i, col); };
const put = (g, x, y, z, ry = 0, rx = 0, s = 1) => { const m = new T.Matrix4().compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, 0, "YXZ")), new T.Vector3(s, s, s)); return g.clone().applyMatrix4(m); };
const X = .24, Z = .27;
export const HEIGHT = { wheat: .48, white_potato: .55, sweet_potato: .35, dry_bean: .60, peanut: .5, lettuce: .18, kale: .36, pepper: .52 };
export function cropGeo(kind, q = 1) {   // q: detail, 1 on a desktop, about 0.45 on a phone
  const r = rng(kind.length * 97 + 11), out = [], N = n => Math.max(2, Math.round(n * q)), rx = s => (r() * 2 - 1) * s;
  if (kind === "wheat") {
    const b = [0, 1, 2].map(i => leaf(.3 + i * .05, .016, .8, "#5f8f3a", "#a9b85a", 3)), h = put(paint(new T.CylinderGeometry(.006, .010, .085, 5), "#cda94e"), 0, .042, 0), aw = paint(new T.ConeGeometry(.013, .07, 4, 1, true), "#d9bd6c"); aw.translate(0, .11, 0);
    for (let i = 0; i < N(46); i++) { const x = rx(X), z = rx(Z), H = .34 + r() * .06; out.push(put(stem(.0022, H, "#93a24a", 3), x, 0, z, 0, rx(.08))); const a = r() * 6.28; out.push(put(h, x, H - .005, z, a, .18 + r() * .2), put(aw, x, H - .005, z, a, .18 + r() * .2)); }
    for (let i = 0; i < N(120); i++) out.push(put(b[i % 3], rx(X), r() * .12, rx(Z), r() * 6.28, -1.05 + r() * .35));
  } else if (kind === "white_potato") {
    const l = leaf(.115, .075, .35, "#2f6b2c", "#5b9a44", 3), d = ball(.012, "#efeaf6");
    for (let i = 0; i < N(14); i++) { const x = rx(X), z = rx(Z), H = .34 + r() * .14, t = rx(.22), u = rx(.22); out.push(put(stem(.005, H, "#4f7f3a", 4), x, 0, z, 0, 0)); for (let k = 0; k < N(20); k++) { const y = .1 + (k / N(20)) * (H - .06); out.push(put(l, x + t * y + rx(.05), y, z + u * y + rx(.05), r() * 6.28, -.25 + r() * .75, .7 + r() * .6)); } if (i % 5 === 0) out.push(put(d, x, H + .03, z)); }
  } else if (kind === "sweet_potato") {
    const l = leaf(.10, .10, .3, "#3c7a34", "#79a84c", 3), v = leaf(.10, .10, .3, "#5a3f55", "#6f8a4c", 3);
    for (let i = 0; i < N(150); i++) { const x = rx(X + .07), z = rx(Z + .07), e = Math.max(Math.abs(x) / X, Math.abs(z) / Z), y = .06 + r() * .24 * (e > 1 ? .2 : 1) - (e > 1.1 ? .12 : 0); out.push(put(i % 6 ? l : v, x, y, z, r() * 6.28, -.5 + r() * .9, .7 + r() * .6)); }
    for (let i = 0; i < N(18); i++) out.push(put(stem(.004, .22 + r() * .12, "#6b7f43", 3), rx(X * .8), 0, rx(Z * .8), r() * 6.28, rx(.8)));
  } else if (kind === "dry_bean") {
    const l = leaf(.10, .072, .3, "#3f7f36", "#86b45a", 3), p = leaf(.10, .012, -.3, "#c9b765", "#e0d08a", 2);
    for (let i = 0; i < N(12); i++) { const x = rx(X), z = rx(Z), H = .38 + r() * .12; out.push(put(stem(.004, H, "#6a8f45", 4), x, 0, z)); for (let k = 0; k < N(9); k++) { const y = .12 + k / N(9) * (H - .1), a = r() * 6.28; for (const o of [-.7, 0, .7]) out.push(put(l, x + Math.sin(a) * .05, y + .02, z + Math.cos(a) * .05, a + o, -.1 + r() * .4, .8 + r() * .4)); } for (let k = 0; k < N(5); k++) out.push(put(p, x, .1 + r() * .2, z, r() * 6.28, .9)); }
  } else if (kind === "peanut") {
    const l = leaf(.05, .03, .25, "#3f7d3a", "#7fae55", 2), y1 = ball(.010, "#f0b429");
    for (let i = 0; i < N(14); i++) { const x = rx(X), z = rx(Z), H = .26 + r() * .14; out.push(put(stem(.004, H, "#7a8b48", 4), x, 0, z, r() * 6.28, rx(.25))); for (let k = 0; k < N(14); k++) { const a = r() * 6.28, y = .05 + k / N(14) * H, u = x + rx(.07), w = z + rx(.07); for (const o of [-.5, .5, 2.6, 3.7]) out.push(put(l, u, y, w, a + o, -.2 + r() * .3)); } if (i % 3 === 0) out.push(put(y1, x + rx(.05), .06, z + rx(.05))); }
  } else if (kind === "lettuce") {
    const a = leaf(.14, .11, .75, "#d6e6a0", "#6fa93f", 4, .12), b = leaf(.14, .11, .75, "#cfd98f", "#8b3a3f", 4, .12);
    [[-.13, -.17], [.13, -.17], [0, 0], [-.13, .17], [.13, .17]].forEach(([x, z], i) => { for (let k = 0; k < N(26); k++) { const t = k / N(26); out.push(put(i % 2 ? b : a, x, .012 + t * .035, z, k * 2.4, -1.15 * t - .05, 1.05 - t * .5)); } });
  } else if (kind === "kale") {
    const l = leaf(.24, .10, .6, "#7f9b76", "#3c6654", 5, .22); [[-.13, -.14], [.13, -.14], [-.13, .15], [.13, .15]].forEach(([x, z]) => { out.push(put(stem(.009, .16, "#9db38a", 5), x, 0, z)); for (let k = 0; k < N(18); k++) { const t = k / N(18); out.push(put(l, x, .07 + t * .11, z, k * 2.4, -.35 - t * .8, 1.05 - t * .4)); } });
  } else if (kind === "pepper") {
    const l = leaf(.10, .055, .3, "#2c6a2f", "#58a04a", 3), f = [ball(.034, "#c4211d", 1.15), ball(.034, "#e8a41c", 1.15), ball(.030, "#4f9a37", 1.15)];
    [[-.12, -.14], [.12, .14], [.12, -.15], [-.12, .15]].forEach(([x, z], i) => { out.push(put(stem(.007, .42, "#5d7d3e", 5), x, 0, z)); for (let k = 0; k < N(34); k++) { const a = r() * 6.28, R = r() * .12; out.push(put(l, x + Math.sin(a) * R, .16 + r() * .32, z + Math.cos(a) * R, a, -.1 + r() * .7, .7 + r() * .6)); } for (let k = 0; k < 5; k++) { const a = r() * 6.28; out.push(put(f[(k + i) % 3], x + Math.sin(a) * .1, .17 + r() * .17, z + Math.cos(a) * .1)); } });
  }
  const g = mergeGeometries(out.map(e => { const n = e.index ? e : e; if (!n.attributes.normal) n.computeVertexNormals(); return n; })); g.computeBoundingBox(); g.scale(1, HEIGHT[kind] / g.boundingBox.max.y, 1); g.computeBoundingSphere(); g.computeBoundingBox(); return g;
}
export const wind = { value: 0 }, breeze = { value: 1 };
export function plantMat() {
  const m = new T.MeshStandardMaterial({ vertexColors: true, side: T.DoubleSide, roughness: .78, metalness: 0, emissive: 0x1a2410, emissiveIntensity: .35 });
  m.onBeforeCompile = s => { s.uniforms.uT = wind; s.uniforms.uB = breeze; s.vertexShader = "uniform float uT; uniform float uB;\n" + s.vertexShader.replace("#include <begin_vertex>", `#include <begin_vertex>
    #ifdef USE_INSTANCING
      float ph = instanceMatrix[3].x * 2.1 + instanceMatrix[3].z * 3.3; float k = position.y * position.y * uB;
      transformed.x += sin(uT * 1.7 + ph + position.z * 9.0) * k * .10; transformed.z += cos(uT * 1.3 + ph + position.x * 8.0) * k * .07;
    #endif`); };
  return m;
}
