// E-558 (sheet D-423): what holds the corridor's pipes, ducts and cables; the bellows at the inner walls; the small dampers of the corridor's own air (E-556). Every piece was judged against this model by judge558.py. AI safety gate not yet passed; human review required (DR-25).
import { T, PHONE } from "./kit.js";
import L from "./supports.json";
const k = .001, UP = new T.Vector3(0, 1, 0), MAT = ["steel", "steel", "alu", "dark", "steel", "red"], PART = ["CLP-SP", "CLP-SP", "CLP-SP", "AO-SP", "WM-SP", "WM-SP"];
export function supports(b) {
  for (const [c, d, r, w, bel] of L.rings) {
    const seg = PHONE.on ? 8 : 16, n = bel && !PHONE.on ? 6 : 1, q = new T.Quaternion().setFromUnitVectors(UP, new T.Vector3(...d).normalize()), D = new T.Vector3(...d).normalize();
    for (let i = 0; i < n; i++) { const g = new T.CylinderGeometry(r * k, r * k, w * k / n * (bel ? .62 : 1), seg); g.applyQuaternion(q); const o = (i - (n - 1) / 2) * w * k / n; b.geo(g, bel ? "steel" : "alu", "CLP-SP", c[0] * k + D.x * o, c[1] * k + D.y * o, c[2] * k + D.z * o); }
  }
  for (const [c, h, a, role] of L.boxes) {
    const g = new T.BoxGeometry(2 * h[0] * k, 2 * h[1] * k, 2 * h[2] * k);
    if (a) { const x = new T.Vector3(a[0], a[1], a[2]).normalize(), y = new T.Vector3(a[3], a[4], a[5]).normalize(), z = new T.Vector3().crossVectors(x, y); g.applyMatrix4(new T.Matrix4().makeBasis(x, y, z)); }
    b.geo(g, MAT[role], PART[role], c[0] * k, c[1] * k, c[2] * k);
  }
}
