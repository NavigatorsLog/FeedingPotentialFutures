// E-560: what stands still, lies in one group and has the same material is drawn in one go. Every part stays in the scene, on layer 1: it can be tapped, named and measured, it is only not drawn by itself. AI safety gate not yet passed; human review required (DR-25).
import { T, mergeGeometries } from "./kit.js";
export const LITE = { on: true }; const L = [];
const still = e => e.position.lengthSq() === 0 && e.quaternion.w === 1 && e.scale.x === 1 && e.scale.y === 1 && e.scale.z === 1;
const todo = [];
export const lighten = root => { if (LITE.on && root) todo.push(root); };   // done just before the next picture, when the room stands as it will be seen
export function drop(root) { const s = new Set(); root.traverse(e => s.add(e)); for (let i = L.length; i--;) if (s.has(L[i].m)) { L[i].m.geometry.dispose(); L.splice(i, 1); } }
function join(root) {
  const G = []; root.traverse(g => { if (!g.userData.liteDone && g.children.length > 1) G.push(g); });
  for (const g of G) {
    g.userData.liteDone = true; const by = new Map();
    for (const e of g.children) { if (!e.isMesh || e.isInstancedMesh || Array.isArray(e.material) || e.material.transparent || e.material.isShaderMaterial || e.children.length || !e.visible || e.renderOrder || !e.frustumCulled || e.userData.lite || !still(e) || e.layers.mask !== 1) continue; const k = [e.material.uuid, e.castShadow, e.receiveShadow, !!e.geometry.index, Object.keys(e.geometry.attributes).sort()].join(); if (!by.has(k)) by.set(k, []); by.get(k).push(e); }
    for (const l of by.values()) { if (l.length < 2) continue; const q = mergeGeometries(l.map(e => e.geometry)); if (!q) continue; const m = new T.Mesh(q, l[0].material); m.castShadow = l[0].castShadow; m.receiveShadow = l[0].receiveShadow; m.raycast = () => { }; m.userData.lite = true; m.visible = false; g.add(m); L.push({ m, l, geo: l.map(e => e.geometry), on: false }); }
  }
}
// before every picture: one that was hidden, moved or painted anew is drawn by itself again, with its group
export function sync() {
  while (todo.length) join(todo.pop());
  for (const q of L) { const a = q.l[0].material; let ok = LITE.on && q.m.parent !== null; if (ok) for (let i = 0; i < q.l.length; i++) { const e = q.l[i]; if (!e.visible || e.material !== a || e.geometry !== q.geo[i] || e.parent !== q.m.parent || !still(e)) { ok = false; break; } } if (ok) q.m.material = a; q.m.visible = ok; if (ok !== q.on) { q.on = ok; for (const e of q.l) e.layers.set(ok ? 1 : 0); } }
}
export class Ray extends T.Raycaster { constructor(...a) { super(...a); this.layers.enable(1); } }
