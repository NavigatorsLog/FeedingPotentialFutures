// E-562 (sheet D-425): what holds the pipes, gutters and ducts of a growth room. Every piece was judged against this model by judge562.py. AI safety gate not yet passed; human review required (DR-25).
import { T, PHONE } from "./kit.js";
import L from "./holds.json";
const k = .001, UP = new T.Vector3(0, 1, 0), MAT = ["alu", "steel", "steel"];
export function holds(name, b) {
  const bit = 1 << (+name[1] - 1);
  for (const [m, c, d, r, w, what] of L.rings) if (m & bit) { const g = new T.CylinderGeometry(r * k, r * k, w * k, PHONE.on ? 6 : 12, 1, PHONE.on); g.applyQuaternion(new T.Quaternion().setFromUnitVectors(UP, new T.Vector3(...d).normalize())); b.geo(g, ["alu", "dark", "steel"][what], "CLP-Gn", c[0] * k, c[1] * k, c[2] * k); }
  for (const [m, c, h, a, role] of L.boxes) if (m & bit) {
    const g = new T.BoxGeometry(2 * h[0] * k, 2 * h[1] * k, 2 * h[2] * k);
    if (a) { const x = new T.Vector3(a[0], a[1], a[2]).normalize(), y = new T.Vector3(a[3], a[4], a[5]).normalize(), z = new T.Vector3().crossVectors(x, y); g.applyMatrix4(new T.Matrix4().makeBasis(x, y, z)); }
    b.geo(g, MAT[role], "CLP-Gn", c[0] * k, c[1] * k, c[2] * k);
  }
}
