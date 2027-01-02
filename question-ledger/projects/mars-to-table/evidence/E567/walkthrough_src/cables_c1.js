// E-567, sheet D-429: the cables of the commons and its cellar from the panel to every machine, lamp and sensor, with trays, channels, clips, sockets, sensor cases and lamps. Every piece was judged against this model by judge567.py. AI safety gate not yet passed; human review required (DR-25).
import { T, PHONE } from "./kit.js";
import L from "./cables_c1.json";
const k = .001, MAT = ["alu", "dark", "blue", "alu", "white", "white", "lamp", "steel"], PART = ["CBT-C1", "CBL-C1", "CBL-C1", "CBT-C1", "SNS-C1", "SKT-C1", "LT-C1", "CBT-C1"], UP = new T.Vector3(0, 1, 0);
export function cablesC1(b) {
  for (const [c, h, r, id] of L.boxes) {
    const p = r === 3 && /^LT/.test(id) ? "LT-C1" : r === 3 && /^(AT|PT|FS|TSH|TT|PDT|HS)-/.test(id) ? "SNS-C1" : id === "R-inverter" && r === 3 ? "INV-GAL-C1" : PART[r]; b.box(2 * h[0] * k, 2 * h[1] * k, 2 * h[2] * k, MAT[r], p, c[0] * k, c[1] * k, c[2] * k);
    if (r === 5 && id !== "BL-C1" && id !== "WT-C1") b.box(.004, .045, .045, "dark", p, (c[0] - h[0]) * k - .001, c[1] * k, c[2] * k);
  }
  for (const [id, P, r, role] of L.tubes) {
    const p = P.map(q => q.map(x => x * k)), R = r * k; b.pipe(p, R, ["dark", "blue", "orange"][role], "CBL-C1", Math.max(.02, 3 * R));
    if (PHONE.on) continue;
    const [q, e] = p.slice(-2).map(x => new T.Vector3(...x)), d = e.clone().sub(q).normalize(), o = e.clone().addScaledVector(d, -.012), g = new T.CylinderGeometry(R + .004, R + .004, .024, 8); g.applyQuaternion(new T.Quaternion().setFromUnitVectors(UP, d)); b.geo(g, "steel", "CBL-C1", o.x, o.y, o.z);   // the plug
  }
}
