// E-319 walkthrough module 1. Every part and pipe comes from module1.js (built from E-318 records and the Rev EG drawing).
// Heights per part type are for viewing only [CL]; the drawing gives plan positions.
import * as THREE from "three";
import { OrbitControls } from "./vendor/OrbitControls.js";
const MOD = new URLSearchParams(location.search).get("m") === "2" ? "2" : "1";
const D = (await import(`./data/module${MOD}.js`)).default;

const COLOR = { W: 0x1f4e79, NS: 0x1e8449, CD: 0x3a8fd0, SOL: 0x7b3f00, WW: 0x6c3483, PC: 0x333333, A: 0x8a8f2a, CW: 0x117a8b, CO2: 0x9b2d30 };
const NAME = { W: "Water", NS: "Nutrient solution", CD: "Condensate", SOL: "Solids (residue, bran)", WW: "Waste water", PC: "Instrument taps and room sensors", A: "Air", CW: "Coolant", CO2: "Carbon dioxide" };
const STATUS = D.status;
const XS = D.nodes.map(n => n.x), YS = D.nodes.map(n => n.y);
const CX = (Math.min(...XS) + Math.max(...XS)) / 2, CY = (Math.min(...YS) + Math.max(...YS)) / 2;
const X = x => x - CX, Z = y => -(y - CY);
const SPAN = Math.max(Math.max(...XS) - Math.min(...XS), 8);
const MODNAME = MOD === "1" ? "a growth module's water, nutrient and condensate loops" : "the same module's air loop, coil coolant and CO2 supply";
document.querySelector("header h1").textContent = "Walkthrough, module " + MOD + ": " + MODNAME;
document.title = "Walkthrough module " + MOD + ": " + (MOD === "1" ? "water side (D-300)" : "air and heat (D-310, D-320)");
document.getElementById("status").textContent = D.status;
document.getElementById("lead").textContent = D.layout;
document.getElementById("srcs").innerHTML = MOD === "1" ? 'Source drawing: <a href="../drawings.html">D-300</a>. How this was built: <a href="../reports/E-318.html">E-318</a>, <a href="../reports/E-319.html">E-319</a>. Data: <a href="data/module1.json">module1.json</a>.' : 'Source drawings: <a href="../drawings.html">D-310 (left) and D-320 (right)</a>. How this was built: <a href="../reports/E-320.html">E-320</a>, <a href="../reports/E-321.html">E-321</a>. Data: <a href="data/module2.json">module2.json</a>.';
for (const a of document.querySelectorAll("#mods a")) a.setAttribute("aria-current", a.dataset.m === MOD ? "page" : "false");

const view = document.getElementById("view");
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.domElement.setAttribute("role", "img");
renderer.domElement.setAttribute("aria-label", "3D schematic of walkthrough module " + MOD + "; use the part list and the connections table for the same information as text");
view.appendChild(renderer.domElement);
const scene = new THREE.Scene(); scene.background = new THREE.Color(0xeef2f4);
const camera = new THREE.PerspectiveCamera(45, 1, 0.05, 200);
camera.position.set(0.5, SPAN * 0.5, SPAN * 0.55);
const controls = new OrbitControls(camera, renderer.domElement); controls.target.set(0, 0, 0); controls.enableDamping = true;
scene.add(new THREE.HemisphereLight(0xffffff, 0x8899aa, 2.2));
const sun = new THREE.DirectionalLight(0xffffff, 1.6); sun.position.set(4, 10, 6); scene.add(sun);
const floor = new THREE.Mesh(new THREE.PlaneGeometry(SPAN + 4, 9), new THREE.MeshStandardMaterial({ color: 0xdfe5e9 }));
floor.rotation.x = -Math.PI / 2; floor.position.y = -0.01; scene.add(floor);
scene.add(new THREE.GridHelper(SPAN + 4, Math.round((SPAN + 4) * 2), 0xc4ccd2, 0xd3d9de));

// parts
const pick = [], nodeMesh = {}, H = 0.16;
function shapeFor(n) {
  const m = new THREE.MeshStandardMaterial({ color: 0xf7f9fa, roughness: 0.6 });
  const w = Math.max(n.w || 0.2, 0.12), d = Math.max(n.h || 0.2, 0.12);
  let g, y = H;
  switch (n.kind) {
    case "tank": g = new THREE.CylinderGeometry(Math.min(w, d) / 2, Math.min(w, d) / 2, 0.7, 32); y = 0.35; break;
    case "stock": g = new THREE.CylinderGeometry(Math.min(w, d) / 2, Math.min(w, d) / 2, 0.5, 24); y = 0.25; break;
    case "pump": g = new THREE.SphereGeometry(0.17, 24, 16); y = 0.17; break;
    case "valve": case "check_valve": case "control_valve": case "fpv": case "bfp": g = new THREE.OctahedronGeometry(0.12); y = H; break;
    case "filter": g = new THREE.OctahedronGeometry(0.16); y = H; break;
    case "instrument": g = new THREE.CylinderGeometry(0.17, 0.17, 0.06, 24); y = 0.5; break;
    case "offsheet": g = new THREE.ConeGeometry(0.14, 0.32, 16); g.rotateZ(-Math.PI / 2); y = H; m.color.set(0xffe9b3); break;
    case "line point": g = new THREE.SphereGeometry(0.06, 12, 8); y = H; m.color.set(0x99a3ab); break;
    default: g = new THREE.BoxGeometry(w, 0.3, d); y = 0.15;
  }
  const mesh = new THREE.Mesh(g, m); mesh.position.set(X(n.x), y, Z(n.y));
  mesh.add(new THREE.LineSegments(new THREE.EdgesGeometry(g), new THREE.LineBasicMaterial({ color: 0x445058 })));
  mesh.userData = { type: "node", id: n.id }; return mesh;
}
for (const n of D.nodes) { const m = shapeFor(n); scene.add(m); pick.push(m); nodeMesh[n.id] = m; }
const EXC = {}; for (const e of (D.exceptions || [])) for (const p of e.parts) (EXC[p] ||= []).push(e);
const marked = [];
for (const id of Object.keys(EXC)) { const m = nodeMesh[id]; if (!m) continue; const ring = new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.025, 8, 32), new THREE.MeshBasicMaterial({ color: 0xc0392b })); ring.rotation.x = Math.PI / 2; ring.position.copy(m.position).setY(0.03); scene.add(ring); marked.push(id); }

// labels as sprites
function label(text, pos) {
  const c = document.createElement("canvas"), s = 3, ctx = c.getContext("2d"); ctx.font = `${12 * s}px system-ui, sans-serif`;
  c.width = Math.ceil(ctx.measureText(text).width) + 12 * s; c.height = 18 * s;
  const k = c.getContext("2d"); k.font = `${12 * s}px system-ui, sans-serif`; k.fillStyle = "rgba(255,255,255,0.85)"; k.fillRect(0, 0, c.width, c.height);
  k.fillStyle = "#16202a"; k.textBaseline = "middle"; k.fillText(text, 6 * s, c.height / 2);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false }));
  sp.scale.set(c.width / c.height * 0.16, 0.16, 1); sp.position.copy(pos); sp.renderOrder = 2; return sp;
}
const labels = [];
for (const n of D.nodes) if (n.kind !== "line point") { const m = nodeMesh[n.id]; const sp = label(n.id, m.position.clone().add(new THREE.Vector3(0, 0.45, 0))); scene.add(sp); labels.push(sp); }
for (const s of (D.sheets || [])) { const xs = D.nodes.filter(n => n.sheet === s).map(n => n.x); const sp = label(s, new THREE.Vector3(X((Math.min(...xs) + Math.max(...xs)) / 2), 0.9, Z(Math.max(...YS)) - 0.4)); sp.scale.multiplyScalar(2); scene.add(sp); }
document.getElementById("labels").onchange = e => { for (const sp of labels) sp.visible = e.target.checked; };

// pipes follow the drawing's own lines
const pipesByCls = {}, flows = [];
for (const p of D.pipes) {
  const pts = p.pts.map(([x, y]) => new THREE.Vector3(X(x), p.cls === "PC" ? 0.3 : 0.08, Z(y)));
  const path = new THREE.CurvePath(); for (let i = 0; i < pts.length - 1; i++) path.add(new THREE.LineCurve3(pts[i], pts[i + 1]));
  const r = p.cls === "PC" ? 0.012 : 0.035;
  const tube = new THREE.Mesh(new THREE.TubeGeometry(path, Math.max(8, pts.length * 8), r, 8, false), new THREE.MeshStandardMaterial({ color: COLOR[p.cls] }));
  tube.userData = { type: "pipe", id: p.id }; scene.add(tube); pick.push(tube);
  (pipesByCls[p.cls] ||= []).push(tube);
  if (p.cls !== "PC") { const dot = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffffff })); scene.add(dot); flows.push({ dot, path, cls: p.cls, t: Math.random() }); }
}

// panel
const panel = document.getElementById("panel"), byId = Object.fromEntries(D.nodes.map(n => [n.id, n])), pipeById = Object.fromEntries(D.pipes.map(p => [p.id, p]));
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
let selected = null;
function highlight(mesh) {
  if (selected) selected.material.emissive?.set(0x000000);
  selected = mesh; if (mesh && mesh.material.emissive) mesh.material.emissive.set(0x996600);
}
function showNode(id) {
  const n = byId[id]; if (!n) return "";
  const links = D.links.filter(l => l.from === id || l.to === id);
  const li = links.map(l => `<li>${l.from === id ? "to" : "from"} <b>${esc(l.from === id ? l.to : l.from)}</b> on ${esc(l.line)} (${esc(NAME[l.cls])})${l.note ? `: ${esc(l.note)}` : ""}</li>`).join("");
  const oos = D.sources.out_of_scope[id];
  const ex = (EXC[id] || []).map(e => `<div class="ex"><b>Open drawing question</b> (${esc(e.item)}): ${esc(e.text)} <a href="${esc(e.link)}">${esc(e.oi)} in the library</a></div>`).join("");
  const xr = (D.xref || {})[id]; const xl = xr ? `<div><a class="xref" href="?m=${xr[0]}&sel=${encodeURIComponent(xr[1])}">Follow this line: open ${esc(xr[1])}${xr[0] !== MOD ? " in module " + xr[0] : ""}</a></div>` : "";
  const spec = (n.kind === "offsheet" || n.kind === "line point") ? "" : "<div>Ratings, size and material: not established in the reviewed records.</div>";
  const html = `<b>${esc(id)}</b> <span style="color:var(--muted)">(${esc(n.kind)})</span>${n.note ? `<div>${esc(n.note)}</div>` : ""}
    ${ex}${xl}${oos ? `<div>Not connected here: ${esc(oos)}</div>` : ""}
    ${links.length ? `<div>Connections (${links.length}):</div><ul>${li}</ul>` : ""}
    ${spec}<div>Source: ${esc(MOD === "1" ? "drawing D-300 Rev EG; connection records E-318" : "drawing " + (n.sheet || "") + " Rev EG; connection records E-320")}.</div><div class="st">${esc(STATUS)}</div>`;
  panel.innerHTML = html; highlight(nodeMesh[id]); return panel.textContent;
}
function showPipe(pid) {
  const p = pipeById[pid]; const links = D.links.filter(l => l.line === p.line || (l.line || "").split(", ").includes(p.line));
  panel.innerHTML = `<b>${esc(p.line)}</b> <span style="color:var(--muted)">(${esc(NAME[p.cls])})</span>
    <div>Follows ${esc(p.source)}.</div>${links.length ? `<div>Records on this line:</div><ul>${links.map(l => `<li>${esc(l.from)} to ${esc(l.to)}</li>`).join("")}</ul>` : ""}
    <div class="st">${esc(STATUS)}</div>`;
  return panel.textContent;
}
const sel = document.getElementById("pick");
for (const n of [...D.nodes].sort((a, b) => a.id.localeCompare(b.id))) sel.add(new Option(n.id, n.id));
sel.onchange = () => { if (sel.value) { showNode(sel.value); const m = nodeMesh[sel.value]; controls.target.copy(m.position); } };
document.getElementById("oos").textContent = "Control signals, power, heat trace, and the parts below are outside module " + MOD + ": " + Object.entries(D.sources.out_of_scope).map(([k, v]) => `${k} (${v})`).join("; ") + ".";

// toggles
const tg = document.getElementById("toggles");
for (const c of Object.keys(pipesByCls)) {
  const lab = document.createElement("label"); lab.innerHTML = `<input type="checkbox" checked data-c="${c}"> <span class="sw" style="background:#${COLOR[c].toString(16).padStart(6, "0")}"></span>${NAME[c]}`;
  tg.appendChild(lab);
  lab.querySelector("input").onchange = e => { for (const m of pipesByCls[c]) m.visible = e.target.checked; for (const f of flows) if (f.cls === c) f.dot.visible = e.target.checked && flowOn(); };
}
const flowBox = document.getElementById("flow"); const flowOn = () => flowBox.checked;
flowBox.onchange = () => { for (const f of flows) f.dot.visible = flowOn() && pipesByCls[f.cls][0].visible; };

// picking
const ray = new THREE.Raycaster(), mouse = new THREE.Vector2(); let down = null;
renderer.domElement.addEventListener("pointerdown", e => { down = [e.clientX, e.clientY]; });
renderer.domElement.addEventListener("pointerup", e => {
  if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 5) return;
  const r = renderer.domElement.getBoundingClientRect(); mouse.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(mouse, camera); const hit = ray.intersectObjects(pick.filter(m => m.visible), false)[0];
  if (!hit) return; const u = hit.object.userData;
  if (u.type === "node") { showNode(u.id); sel.value = u.id; } else { showPipe(u.id); highlight(hit.object); }
});

function resize() { const w = view.clientWidth, h = view.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
window.addEventListener("resize", resize); resize();
const clock = new THREE.Clock();
renderer.setAnimationLoop(() => {
  const dt = clock.getDelta();
  for (const f of flows) { if (!f.dot.visible) continue; f.t = (f.t + dt * 0.25) % 1; f.dot.position.copy(f.path.getPointAt(f.t)); }
  controls.update(); renderer.render(scene, camera);
});
// open drawing questions list, connections table, and ?sel= (E-322)
const ql = document.getElementById("questions");
ql.innerHTML = (D.exceptions || []).length ? (D.exceptions || []).map(e => `<li><button type="button" data-p="${esc(e.parts[0])}">${esc(e.item)}</button>: ${esc(e.text)} <span style="color:var(--muted)">Parts: ${esc(e.parts.join(", "))}</span></li>`).join("") : "<li>None recorded for this module.</li>";
for (const b of ql.querySelectorAll("button")) b.onclick = () => { showNode(b.dataset.p); sel.value = b.dataset.p; controls.target.copy(nodeMesh[b.dataset.p].position); };
const tb = document.getElementById("ctable");
tb.innerHTML = "<tr><th>From</th><th>To</th><th>Line</th><th>Kind</th><th>Note</th></tr>" + D.links.map(l => `<tr><td>${esc(l.from)}</td><td>${esc(l.to)}</td><td>${esc(l.line)}</td><td>${esc(NAME[l.cls] || l.cls)}</td><td>${esc(l.note || "")}</td></tr>`).join("");
document.getElementById("ccount").textContent = D.links.length;
const want = new URLSearchParams(location.search).get("sel");
if (want && nodeMesh[want]) { showNode(want); sel.value = want; controls.target.copy(nodeMesh[want].position); }
// test hook (E-319 acceptance checks)
window.__wt = { ready: true, exceptions: D.exceptions || [], marked, xref: D.xref || {}, parts: D.nodes.filter(n => n.kind !== "offsheet" && n.kind !== "line point").map(n => n.id), selected: () => sel.value, nodes: D.nodes.length, nodeMeshes: Object.keys(nodeMesh).length, pipes: D.pipes.length, links: D.links,
  pipeSources: D.pipes.map(p => p.source + " | " + p.line), showNode, showPipe, status: STATUS };
