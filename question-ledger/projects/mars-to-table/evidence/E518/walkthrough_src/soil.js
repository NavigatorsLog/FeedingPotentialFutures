// How the soil sits on the rooms: D-802 (E-499 to E-501, DR-202). Beds 6 m wide; on the Moon a deck on 0.15 m posts keeps the bags off the foil blanket.
// Bags are drawn at their planned size (E-512). AI safety gate not yet passed; human review required (DR-25).
import { T, mats, tag, shadow, noiseTex, rng, PHONE } from "./kit.js";
import { G } from "./room.js";
export const GY = -(G.R - G.AXIS);   // ground, with y = 0 at the room floors
export const VES = [["C1", 4.35, -10.08, 12.67], ["G2", 13.05, -10.58, 13.667], ["G4", 21.75, -10.58, 13.667], ["G1", 4.35, 10.58, 13.667], ["G3", 13.05, 10.58, 13.667]];
export const SR = 1.72, POST = .15, HOOP = .04, WAVE = .025, CLEAR = POST + HOOP + WAVE, BEDW = 6.0, THICK = .5;   // m, D-802
const V = (...a) => new T.Vector3(...a), A = G.AXIS, R = G.R, HD = G.HEAD;
// where the bags go (D-802, E-512): one course of bags 1.0 x 0.5 x 0.5 m over the top, long side round the room, and a wall of them from the ground up below the widest line. x1: end of the corridor
export const BAG = [1, .5, .5];
export function bagList(q, moon, VS, x1) {
  const d = moon ? CLEAR : 0, out = [], r = rng(41), OFF = THICK / 2 + (moon ? CLEAR + .01 : .08), NC = 8, hp = (A - GY) / NC;   // OFF: centre of a bag off the shell; NC courses in a wall
  const near = (v, x, y, z, k) => { const dz = Math.max(0, Math.abs(z - v[2]) - v[3] / 2); if (dz) k += .09; return ((x - v[1]) / (R + k)) ** 2 + (Math.max(0, y - A) / (R + k)) ** 2 + (dz / (HD + k)) ** 2 < 1; };
  // is a point too close to another room (v) or, for a room's bags, to the corridor?
  const ins = (x, y, z, own, wall) => { const k = OFF + (own ? .045 : -.005), me = own ? VS.indexOf(own) : 99; if (VS.some((v, i) => v !== own && near(v, x, y, z, wall && i < me ? OFF + .3 : k))) return true; return !!own && x > -.4 - d && x < x1 + .4 + d && Math.abs(z) < SR + k && y < A + Math.sqrt(Math.max(0, (SR + k) ** 2 - z * z)); };
  const eye = (x, y, z) => z < -16.6 && Math.abs(x - 4.35) < 1.5 && y > A - 1.6;   // the Lookout's window looks out here
  // the long side of a bag: round the room on top, level along a wall
  const along = (n, wall, sp) => { const u = wall ? [n[2], 0, -n[0]] : sp ? [0, n[2], -n[1]] : [n[1], -n[0], 0], h = Math.hypot(...u) || 1; return h === 1 && !u.some(Boolean) ? [1, 0, 0] : u.map(e => e / h); };
  // a bag that does not fit whole is cut in halves, then quarters, as a crew would use short bags
  let id = ""; const add = (x, y, z, nx, ny, nz, own, wall, s) => { const u = along([nx, ny, nz], wall, !own), P = e => [x + u[0] * e * s, y + u[1] * e * s, z + u[2] * e * s], bad = [-.46, 0, .46].some(e => { const p = P(e); return eye(...p) || ins(...p, own, wall); }); if (bad) { if (s > .3) for (const e of [-.25, .25]) add(...P(e), nx, ny, nz, own, wall, s / 2); return; } out.push([x, y, z, nx, ny, nz, s, 1, id, wall, u, hp / .5]); };
  // a row of bags along a length: whole bags, or every second row with a half bag at each end, so that joints don't line up
  const row = (len, odd, f) => { const n = Math.max(1, Math.round(len)), p = len / n; if (!odd || n < 2) for (let i = 0; i < n; i++) f((i + .5) * p, p); else { f(p / 4, p / 2); for (let i = 1; i < n; i++) f(i * p, p); f(len - p / 4, p / 2); } };
  // the line o metres off a domed end, cut in equal steps: distance out, distance along, and the direction it faces
  const dome = o => { const at = p => { const c = Math.cos(p) / R, a = Math.sin(p) / HD, k = Math.hypot(c, a); return [R * Math.cos(p) + o * c / k, HD * Math.sin(p) + o * a / k, c / k, a / k]; }, N = 300, t = [0]; let b = at(0); for (let i = 1; i <= N; i++) { const e = at(Math.PI / 2 * i / N); t.push(t[i - 1] + Math.hypot(e[0] - b[0], e[1] - b[1])); b = e; } const S = t[N]; return { S, at: m => { m = Math.max(0, Math.min(S, m)); let i = t.findIndex(e => e >= m); return at(Math.PI / 2 * i / N); } }; };
  const D = dome(OFF);
  for (const v of VS) { id = v[0]; const L2 = v[3] / 2, rr = R + OFF, nz = Math.round(v[3] / .5), top = Math.PI * rr;
    for (let k = 0; k < nz; k++) row(top, k % 2, (m, s) => { const t = m / rr - Math.PI / 2; add(v[1] + rr * Math.sin(t), A + rr * Math.cos(t), v[2] - L2 + (k + .5) * v[3] / nz, Math.sin(t), Math.cos(t), 0, v, 0, s); });
    for (const e of [-1, 1]) { const nr = Math.round(D.S / .5); for (let j = 0; j < nr; j++) { const [cr, cz, a, b] = D.at((j + .5) * D.S / nr); row(Math.PI * cr, j % 2, (m, s) => { const t = m / cr - Math.PI / 2; add(v[1] + cr * Math.sin(t), A + cr * Math.cos(t), v[2] + e * (L2 + cz), Math.sin(t) * a, Math.cos(t) * a, e * b, v, 0, s); }); } }
    for (let c = 0; c < NC; c++) { const y = GY + (c + .5) * hp - (c ? 0 : .05); for (const e of [-1, 1]) { row(v[3], c % 2, (m, s) => add(v[1] + e * rr, y, v[2] - L2 + m, e, 0, 0, v, 1, s)); row(2 * D.S, c % 2, (m, s) => { const g = m > D.S ? -1 : 1, [wr, wz, a, b] = D.at(g > 0 ? m : 2 * D.S - m); add(v[1] + g * wr, y, v[2] + e * (L2 + wz), g * a, 0, e * b, v, 1, s); }); } } }
  id = "SP"; { const rr = SR + OFF, nx = Math.round(x1 / .5); for (let k = 0; k < nx; k++) row(Math.PI * rr, k % 2, (m, s) => { const t = m / rr - Math.PI / 2; add((k + .5) * x1 / nx, A + rr * Math.cos(t), rr * Math.sin(t), 0, Math.cos(t), Math.sin(t), null, 0, s); });
    for (let c = 0; c < NC; c++) for (const e of [-1, 1]) row(x1, c % 2, (m, s) => add(m, GY + (c + .5) * hp - (c ? 0 : .05), e * rr, 0, 0, e, null, 1, s));
    for (let c = 0; GY + (c + .5) * hp < A + rr; c++) { const y = GY + (c + .5) * hp - (c ? 0 : .05), w = Math.sqrt(Math.max(.2, (rr + .2) ** 2 - Math.max(0, y - A) ** 2)); row(2 * w, c % 2, (m, s) => add(x1 + OFF, y, m - w, 1, 0, 0, null, 1, s)); } }
  return out.sort((a, b) => a[1] - b[1]);
}
// bags in groups, so that part of the soil can be taken away. pick(bag) gives the name of the group it belongs to
export function bagField(L, sc, pick) {
  const bm = new T.MeshStandardMaterial({ map: noiseTex(.6, .6, sc[0], sc[1], 14), roughness: 1 }), O = new T.Object3D(), c0 = new T.Color(), r = rng(9), out = {}, m4 = new T.Matrix4();
  const geo = new T.BoxGeometry(...BAG, PHONE.on ? 2 : 4, 1, PHONE.on ? 1 : 2); { const p = geo.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i) * 2, y = p.getY(i) * 4, z = p.getZ(i) * 4, k = 1 - .05 * x * x * z * z, h = 1 - .085 * Math.max(x ** 8, PHONE.on ? .4 * z * z : z * z); p.setXYZ(i, x / 2 * .985 * k, y * .25 * h, z * .245 * k); } geo.computeVertexNormals(); }
  { const f = geo.groups[3], ix = Array.from(geo.index.array); ix.splice(f.start, f.count); geo.setIndex(ix); geo.clearGroups(); }   // nobody sees the underside of a bag
  const by = {}; for (const e of L) (by[pick(e)] ||= []).push(e);
  for (const n in by) { const l = by[n], bag = new T.InstancedMesh(geo, bm, l.length); l.forEach(([x, y, z, nx, ny, nz, s, , , wall, u, hs], i) => { const X = V(...u), Y = wall ? V(0, 1, 0) : V(nx, ny, nz).normalize(), Z = X.clone().cross(Y); m4.makeBasis(X, Y, Z); O.position.set(x, y, z); O.quaternion.setFromRotationMatrix(m4); O.scale.set(s, wall ? hs : 1, 1); O.updateMatrix(); bag.setMatrixAt(i, O.matrix); bag.setColorAt(i, c0.setScalar(.80 + r() * .28)); }); bag.castShadow = bag.receiveShadow = true; bag.computeBoundingSphere(); (out[n] ||= []).push([bag, l.map(e => e[1])]); }
  return out;
}
// the bed under a room, or half of it (half: +1, -1, or 0 for all): 6 m wide, shaped to what rests on it
export function bed(L, half, moon, mt) { const o = moon ? CLEAR : .075, r = R + o, h = u => R - Math.sqrt(r * r - u * u), s = new T.Shape(), w = BEDW / 2; s.moveTo(-w - .75, 0); for (let i = 0; i <= 24; i++) { const u = -w + BEDW * i / 24; s.lineTo(u, h(u)); } s.lineTo(w + .75, 0); const e = new T.Mesh(new T.ExtrudeGeometry(s, { depth: half ? L / 2 : L, bevelEnabled: false }), mt); e.position.set(0, GY - .02, half > 0 ? 0 : -L / 2); return shadow(e); }
// the Moon's deck: waved sheet on hoops on posts over the top half, and the plate on posts under the room
export function deck(L, half, room, r0 = R, far = false) {   // far: seen from outside, where the sheet hides the hoops and posts; a phone leaves them out
  const M = mats(), g = new T.Group(), z0 = half > 0 ? 0 : -L / 2, len = half ? L / 2 : L, sheet = M.deck ||= new T.MeshStandardMaterial({ color: 0xc9d2da, metalness: .55, roughness: .38, side: T.DoubleSide }), post = M.gpost ||= new T.MeshStandardMaterial({ color: 0x8fd0c4, roughness: .55 }), rs = r0 + POST + HOOP + WAVE / 2, pts = [], hoops = [];
  const arc = (a0, a1, rad, wave, n, zz, ln) => { const e = new T.CylinderGeometry(rad, rad, ln, n, 1, true, a0, a1 - a0), p = e.attributes.position; if (wave) for (let i = 0; i < p.count; i++) { const k = (i % (n + 1)) % 2 ? 1 : -1, f = (rad + k * wave / 2) / rad; p.setX(i, p.getX(i) * f); p.setZ(i, p.getZ(i) * f); } e.rotateX(Math.PI / 2); e.translate(0, A, zz + ln / 2); if (wave) e.computeVertexNormals(); return e; };
  // CylinderGeometry: angle 0 at +z; after the turn about x, z becomes -y, so the crown is at angle PI
  g.add(shadow(new T.Mesh(arc(Math.PI / 2, 3 * Math.PI / 2, rs, WAVE, Math.round(Math.PI * rs / (PHONE.on ? .18 : .06)) * 2, z0, len), sheet)));
  const nz = Math.round(len), nt = Math.round(Math.PI * r0); for (let k = 0; k <= nz; k++) { const z = z0 + (k + (half ? 0 : 0)) * len / nz; hoops.push([z, r0 + POST + HOOP / 2]); for (let i = 0; i <= nt; i++) { const t = -Math.PI / 2 + Math.PI * i / nt; pts.push([t, z]); } }
  const hg = new T.TorusGeometry(r0 + POST + HOOP / 2, HOOP / 2, PHONE.on ? 3 : 4, PHONE.on ? 14 : 40, Math.PI), hm = new T.InstancedMesh(hg, M.alu, hoops.length); hoops.forEach(([z], i) => hm.setMatrixAt(i, new T.Matrix4().makeTranslation(0, A, z))); hm.computeBoundingSphere(); hm.castShadow = true; const bare = far && PHONE.on; if (!bare) g.add(hm);
  if (room) { const ab = Math.asin(BEDW / 2 / (r0 + CLEAR)); g.add(shadow(new T.Mesh(arc(-ab, ab, rs, WAVE, Math.round(2 * ab * rs / (PHONE.on ? .18 : .06)) * 2, z0, len), sheet))); const nb = Math.round(2 * ab * r0); for (let k = 0; k <= nz; k++) for (let i = 0; i <= nb; i++) pts.push([Math.PI - ab + 2 * ab * i / nb, z0 + k * len / nz]);
    for (const s of half ? [half] : [-1, 1]) { const h = new T.SphereGeometry(rs, PHONE.on ? 20 : 60, PHONE.on ? 5 : 16, s > 0 ? Math.PI : 0, Math.PI, 0, Math.PI / 2); h.scale(1, (HD + rs - r0) / rs, 1); h.rotateX(s * Math.PI / 2); h.translate(0, A, s * L / 2); g.add(shadow(new T.Mesh(h, sheet))); } }
  const pg = new T.CylinderGeometry(.0275, .0275, POST, PHONE.on ? 3 : 6, 1, true), im = new T.InstancedMesh(pg, post, pts.length), O = new T.Object3D(); pts.forEach(([t, z], i) => { const c = r0 + POST / 2; O.position.set(c * Math.sin(t), A + c * Math.cos(t), z); O.rotation.set(0, 0, -t); O.updateMatrix(); im.setMatrixAt(i, O.matrix); }); im.computeBoundingSphere(); im.userData.posts = true; if (!bare) g.add(im);
  return tag(g, "DECK");
}
