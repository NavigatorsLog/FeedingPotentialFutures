// E-564 (sheet D-427): the cooling water of the lamps, from the jets under the floor to the end of every lamp. Every piece was judged against this model by judge564.py. AI safety gate not yet passed; human review required (DR-25).
import { T, PHONE } from "./kit.js";
import L from "./lampwater.json";
const k = .001, UP = new T.Vector3(0, 1, 0), V = p => new T.Vector3(...p).multiplyScalar(k);
export function lampwater(name, b) {
  const bit = 1 << (+name[1] - 1), rod = (r, l, d, o, mat, part, seg) => { const g = new T.CylinderGeometry(r, r, l, seg); g.applyQuaternion(new T.Quaternion().setFromUnitVectors(UP, d)); b.geo(g, mat, part, o.x, o.y, o.z); };
  for (const [m, part, mat, r, P] of L.pipes) if (m & bit) b.pipe(P.map(p => p.map(q => q * k)), r * k, mat, part, Math.max(.018, 2.2 * r * k));
  for (const [m, part, mat, c, h] of L.boxes) if (m & bit) b.box(2 * h[0] * k, 2 * h[1] * k, 2 * h[2] * k, mat, part, c[0] * k, c[1] * k, c[2] * k);
  for (const [m, part, mat, r, p, q] of L.rods) if (m & bit) { const A = V(p), C = V(q), d = C.clone().sub(A), l = d.length(); rod(r * k, l, d.normalize(), A.add(C).multiplyScalar(.5), mat, part, PHONE.on ? 8 : 16); }
  for (const [m, part, c, a, r, l] of L.unions) if (m & bit) rod(r * k, l * k, new T.Vector3(...a), V(c), "steel", part, 6);   // a six-sided union at each pipe end of a lamp
}
