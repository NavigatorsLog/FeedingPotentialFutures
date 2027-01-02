// E-561 (sheet D-424): every cable of a growth room from the two cabinets to lamp, pump, fan, sensor and harvest cell, with its trays and hangers. Every piece was judged against this model by judge561.py. AI safety gate not yet passed; human review required (DR-25).
import { T, PHONE } from "./kit.js";
import L from "./cables.json";
const k = .001, MAT = ["alu", "dark", "blue", "steel", "white"], PART = ["CBT-Gn", "CBL-Gn", "CBL-Gn", "CBT-Gn", "PNL-HV-Gn"], UP = new T.Vector3(0, 1, 0);
export function cables(b, name) {
  for (const [c, h, a, r] of L.boxes) {
    const g = new T.BoxGeometry(2 * h[0] * k, 2 * h[1] * k, 2 * h[2] * k);
    if (a) { const x = new T.Vector3(a[0], a[1], a[2]).normalize(), y = new T.Vector3(a[3], a[4], a[5]).normalize(), z = new T.Vector3().crossVectors(x, y); g.applyMatrix4(new T.Matrix4().makeBasis(x, y, z)); }
    b.geo(g, MAT[r], PART[r], c[0] * k, c[1] * k, c[2] * k);
    if (r === 4) { const [x, y, z] = c.map(q => q * k), X = x - h[0] * k - .004; b.box(.008, 2 * h[1] * k - .05, 2 * h[2] * k - .05, "alu", PART[r], X, y, z).box(.02, .09, .02, "orange", PART[r], X - .008, y, z + .12).box(.006, .03, .22, "yellow", PART[r], X - .006, y + .17, z - .03); }   // door, lockable switch, label
  }
  for (const [, P, r, role, only] of L.tubes) {
    if (only && name && !(only & 1 << (+name[1] - 1))) continue;   // the mist pipe comes in on the left in G1 and G3, on the right in G2 and G4 (E-563)
    const p = P.map(q => q.map(x => x * k)), R = r * k; b.pipe(p, R, MAT[role], "CBL-Gn", Math.max(.03, 4 * R));
    const [q, e] = p.slice(-2).map(x => new T.Vector3(...x)), d = e.clone().sub(q).normalize(), o = e.clone().addScaledVector(d, -.018), g = new T.CylinderGeometry(R + .005, R + .005, .036, PHONE.on ? 6 : 10); g.applyQuaternion(new T.Quaternion().setFromUnitVectors(UP, d)); b.geo(g, "steel", "CBL-Gn", o.x, o.y, o.z);   // the plug at the part (DR-219: every end can be taken off by hand)
  }
}
