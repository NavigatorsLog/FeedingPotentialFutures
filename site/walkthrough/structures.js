// E-324 Mars structures walkthrough. Every object comes from data/structures_mars.js, built only from E-323's reviewed records.
// Colours, the ground and camera views are for viewing only [CL]; status labels say what each placement rests on.
import * as THREE from "three";
import { OrbitControls } from "./vendor/OrbitControls.js";
const SITE = ["earth", "moon"].includes(new URLSearchParams(location.search).get("site")) ? new URLSearchParams(location.search).get("site") : "mars";
const D = (await import(`./data/structures_${SITE}.js`)).default;
const SCHEMA = "structures/2";   // E-329: the page refuses data written for another schema
if (D.schema !== SCHEMA) { document.getElementById("view").innerHTML = `<p style="padding:20px;color:#8e1f13">This data file is schema ${D.schema || "(none)"}, the page expects ${SCHEMA}. Nothing is drawn.</p>`; window.__st = { ready: true, refused: true, objects: [] }; throw new Error("schema mismatch"); }
if (D.title) { document.querySelector("header h1").textContent = "Walkthrough: " + D.title; document.title = "Walkthrough: " + D.title + ({ earth: " (D-402, D-407 to D-409)", moon: " (D-401, D-406)" }[SITE] || " (D-400, D-403)"); }
if (D.intro) document.getElementById("intro").innerHTML = D.intro.replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c])) + ' Every object comes from a reviewed record of the drawings; click one to see the record and how sure it is. How this was built: ' + (D.reports || ["E-325", "E-326"]).map(r => `<a href="../reports/${r}.html">${r}</a>`).join(", ") + `. Data: <a href="data/${D.data || "structures_earth.json"}">${D.data || "structures_earth.json"}</a>.` + ' Uses three.js (<a href="vendor/three-LICENSE.txt">MIT licence</a>).';
for (const a of document.querySelectorAll("#sites a")) a.setAttribute("aria-current", a.dataset.s === SITE ? "page" : "false");
if (D.inside_label) document.getElementById("vInside").textContent = D.inside_label;

const PLAIN = {
  "dimensioned": "Size printed on the drawing; drawn at that size.",
  "drawn, not dimensioned": "Shown on the drawing but no size is printed; drawn at the proportion on the sheet.",
  "distance only, direction illustrative": "The distance is printed; the site plan is not to scale, so the direction shown is illustrative.",
  "value printed, position not given": "Its size, flow or rating is printed, but not where it sits; the position shown is illustrative.",
  "not established": "Not yet decided (a HOLD) or no size given; shown only as a marker or outline.",
  "partner volume, not defined": "Designed by others, size not given: an empty labelled volume with nothing invented inside.",
  "partner item, size printed": "Designed by others; its printed size is shown and nothing inside it."
};
const STCOL = { "dimensioned": 0xdfe6ea, "drawn, not dimensioned": 0xc9d6e3, "distance only, direction illustrative": 0xf0c27a, "value printed, position not given": 0xf3d9a6, "not established": 0xe57373, "partner volume, not defined": 0x9b8fd1, "partner item, size printed": 0xb7aee6 };
document.getElementById("status").textContent = D.status;

const view = document.getElementById("view");
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, logarithmicDepthBuffer: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.domElement.setAttribute("role", "img");
renderer.domElement.setAttribute("aria-label", "3D view of the Mars base structures. Every object is also listed in the Find an object menu.");
view.appendChild(renderer.domElement);
const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9dccd);
const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 20000);
const controls = new OrbitControls(camera, renderer.domElement); controls.enableDamping = true;
scene.add(new THREE.HemisphereLight(0xffffff, 0x8a6a50, 1.1)); const sun = new THREE.DirectionalLight(0xffffff, 1.2); sun.position.set(40, 80, 30); scene.add(sun);
const ground = new THREE.Mesh(new THREE.CircleGeometry(4000, 64), new THREE.MeshLambertMaterial({ color: 0xc9a27e })); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.02; scene.add(ground);

const mat = (st, opts = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: STCOL[st] || 0xcccccc, roughness: 0.8 }, opts));
const ROT = { x: m => { m.rotation.z = Math.PI / 2; }, z: m => { m.rotation.x = Math.PI / 2; } };
const objs = [], shells = [], labels = [], detail = [], byRec = {};

function vessel(o) {
  const g = new THREE.Group(), r = o.d / 2, m = mat(o.status, { transparent: true, opacity: 0.35, side: THREE.DoubleSide, depthWrite: false });
  const cyl = new THREE.Mesh(new THREE.CylinderGeometry(r, r, o.cyl, 48, 1, true), m); ROT.z(cyl); g.add(cyl);
  for (const s of [-1, 1]) {   // 2:1 semi-elliptical heads (depth one quarter of the diameter)
    const h = new THREE.Mesh(new THREE.SphereGeometry(r, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2), m);
    h.scale.set(1, o.head / r, 1); h.rotation.x = s * Math.PI / 2; h.position.z = s * o.cyl / 2; g.add(h);
  }
  g.position.set(...o.pos); g.userData.measure = { d: o.d, len: o.cyl + 2 * o.head, cyl: o.cyl }; shells.push(...g.children); return g;
}
function make(o) {
  let m;
  switch (o.kind) {
    case "vessel": m = vessel(o); break;
    case "cyl": { m = new THREE.Mesh(new THREE.CylinderGeometry(o.d / 2, o.d / 2, o.len, 32), mat(o.status, o.rec === "S01" ? { transparent: true, opacity: 0.45, depthWrite: false } : {})); ROT[o.axis](m); m.position.set(...o.pos); m.userData.measure = { d: o.d, len: o.len }; if (o.rec === "S01") shells.push(m); break; }
    case "head": { const r = o.d / 2; m = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2), mat(o.status, { transparent: true, opacity: 0.45 })); m.scale.set(1, o.depth / r, 1); m.rotation.z = -Math.PI / 2; m.position.set(...o.pos); break; }
    case "hatch": { m = new THREE.Mesh(new THREE.CylinderGeometry(o.d / 2, o.d / 2, 0.12, 24), new THREE.MeshStandardMaterial({ color: 0x2c5d8a })); ROT[o.axis](m); m.position.set(...o.pos); break; }
    case "placement": { m = new THREE.Mesh(new THREE.PlaneGeometry(o.w, o.l), new THREE.MeshBasicMaterial({ color: 0x6f7f8c, transparent: true, opacity: 0.18 })); m.rotation.x = -Math.PI / 2; m.position.set(...o.pos); m.userData.measure = { w: o.w, l: o.l }; break; }
    case "floor": { m = new THREE.Mesh(o.axis === "x" ? new THREE.BoxGeometry(o.l, 0.08, o.w) : new THREE.BoxGeometry(o.w, 0.08, o.l), mat(o.status, { color: 0x9aa5ad })); m.position.set(...o.pos); m.userData.measure = { w: o.w }; break; }
    case "rack": { m = new THREE.Mesh(new THREE.BoxGeometry(o.w, o.h, o.l), new THREE.MeshStandardMaterial({ color: o.tier ? 0x58a06a : 0x2e7d4f })); m.position.set(...o.pos); break; }
    case "box": { m = new THREE.Mesh(new THREE.BoxGeometry(o.w, o.h, o.l), mat(o.status)); m.position.set(...o.pos); break; }
    case "partner": { m = new THREE.Mesh(new THREE.BoxGeometry(o.w, o.h, o.l), mat(o.status, { transparent: true, opacity: 0.22, depthWrite: false })); const e = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry), new THREE.LineDashedMaterial({ color: 0x4b3f8f, dashSize: 1, gapSize: 0.6 })); e.computeLineDistances(); m.add(e); m.position.set(...o.pos); break; }
    case "partnerflat": case "panel": { m = new THREE.Mesh(new THREE.PlaneGeometry(o.w, o.l), mat(o.status, { transparent: o.kind === "partnerflat", opacity: 0.5, side: THREE.DoubleSide })); m.rotation.x = -Math.PI / 2; m.position.set(...o.pos); break; }
    case "outline": { const g = new THREE.EdgesGeometry(new THREE.BoxGeometry(o.w, 0.01, o.l)); m = new THREE.LineSegments(g, new THREE.LineDashedMaterial({ color: 0xb03a2e, dashSize: 2, gapSize: 1.2 })); m.computeLineDistances(); m.position.set(...o.pos); break; }
    case "route": { m = new THREE.Line(new THREE.BufferGeometry().setFromPoints(o.pts.map(p => new THREE.Vector3(...p))), new THREE.LineDashedMaterial({ color: 0xb03a2e, dashSize: 1.5, gapSize: 1 })); m.computeLineDistances(); break; }
    case "reactor": { m = new THREE.Mesh(new THREE.CylinderGeometry(o.d / 2, o.d / 2, o.h, 24), mat(o.status)); m.position.set(o.pos[0], o.h / 2, o.pos[2]); break; }
    case "pad": { m = new THREE.Mesh(new THREE.CylinderGeometry(o.d / 2, o.d / 2, 0.3, 48), mat(o.status)); m.position.set(...o.pos); break; }
    case "chamber": { const g = new THREE.Group(); const mo = mat(o.status, { transparent: true, opacity: 0.35, side: THREE.DoubleSide, depthWrite: false });
      const outer = new THREE.Mesh(new THREE.CylinderGeometry(o.d_in / 2 + 0.0103, o.d_in / 2 + 0.0103, o.len, 48, 1, true), mo); g.add(outer); ROT[o.axis](g); g.position.set(...o.pos); g.userData.measure = { d_in: o.d_in, d_out: o.d_out, len: o.len }; shells.push(outer); m = g; break; }
    case "ring": { m = new THREE.Mesh(new THREE.CylinderGeometry(o.d / 2, o.d / 2, 0.1, 48, 1, true), new THREE.MeshStandardMaterial({ color: 0x6f7c86, side: THREE.DoubleSide })); ROT[o.axis](m); m.position.set(...o.pos); shells.push(m); break; }
    case "liner": { m = new THREE.Mesh(new THREE.CylinderGeometry(o.d / 2, o.d / 2, o.len, 48, 1, true), mat(o.status, { transparent: true, opacity: 0.15, side: THREE.DoubleSide, depthWrite: false })); ROT[o.axis](m); m.position.set(...o.pos); m.userData.measure = { d: o.d }; shells.push(m); break; }
    case "endoutline": { const pts = []; for (let i = 0; i <= 64; i++) { const a = i / 64 * Math.PI * 2; pts.push(new THREE.Vector3(0, Math.cos(a) * o.d / 2, Math.sin(a) * o.d / 2)); } m = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineDashedMaterial({ color: 0xb03a2e, dashSize: 0.4, gapSize: 0.25 })); m.computeLineDistances(); m.position.set(...o.pos); break; }
    case "outlinebox": { m = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(o.w, o.h, o.l)), new THREE.LineDashedMaterial({ color: 0xb03a2e, dashSize: 1, gapSize: 0.6 })); m.computeLineDistances(); m.position.set(...o.pos); break; }
    case "viewport": { m = new THREE.Mesh(new THREE.CircleGeometry(o.d / 2, 24), new THREE.MeshStandardMaterial({ color: 0x9fc9e8, side: THREE.DoubleSide })); m.position.set(...o.pos); break; }
    case "psv": case "marker": default: { m = new THREE.Mesh(new THREE.OctahedronGeometry(o.kind === "psv" ? 0.25 : 0.6), mat(o.status)); m.position.set(...o.pos); }
  }
  m.userData.obj = o; return m;
}
function label(text, pos, big) {
  const c = document.createElement("canvas"), s = 3, k0 = c.getContext("2d"); k0.font = `${12 * s}px system-ui, sans-serif`;
  c.width = Math.ceil(k0.measureText(text).width) + 12 * s; c.height = 18 * s;
  const k = c.getContext("2d"); k.font = `${12 * s}px system-ui, sans-serif`; k.fillStyle = "rgba(255,255,255,0.88)"; k.fillRect(0, 0, c.width, c.height);
  k.fillStyle = "#16202a"; k.textBaseline = "middle"; k.fillText(text, 6 * s, c.height / 2);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false, sizeAttenuation: false }));
  const h = big ? 0.05 : 0.035; sp.scale.set(c.width / c.height * h, h, 1); sp.position.copy(pos); sp.renderOrder = 3; return sp;
}
const LABEL_KINDS = new Set(["vessel", "partner", "reactor", "pad", "box", "partnerflat", "panel", "outline", "route", "head", "chamber", "outlinebox"]);
for (const o of D.objects) {
  const m = make(o); scene.add(m); objs.push(m); (byRec[o.rec] ||= []).push(m);
  if (o.kind === "ring" || o.kind === "rack" || o.kind === "endoutline" && o.pos[0] !== Math.min(...D.objects.filter(x => x.kind === "endoutline").map(x => x.pos[0]))) continue;
  const major = o.kind === "vessel" || o.kind === "partner" || o.kind === "reactor" || o.kind === "pad" || o.kind === "chamber" || o.kind === "outlinebox" || (o.kind === "cyl" && o.rec !== "S08");
  const named = major || LABEL_KINDS.has(o.kind) || o.kind === "marker" || (o.kind === "hatch" && o.name.startsWith("HT-SP")) || o.rec === "S08";
  if (named && o.kind !== "rack") {
    const p = o.kind === "route" ? new THREE.Vector3(...o.pts[1]) : new THREE.Vector3(...o.pos).add(new THREE.Vector3(0, (o.d_out || o.d || o.h || 1) / 2 + 1.2, 0));
    const short = o.kind === "vessel" ? o.name.split(" ")[0] : o.name.length > 46 ? o.name.slice(0, 44) + "..." : o.name;
    if (o.kind === "reactor" && !/-01 /.test(o.name)) continue;
    const txt = o.kind === "reactor" ? o.name.split(" ")[0] + " to -04 fission units, " + o.dist_km + " km (direction illustrative)" : short;
    const sp = label(txt, p, major); sp.visible = major; sp.userData.site = ["reactor", "pad", "partner"].includes(o.kind); if (o.kind === "reactor" || o.kind === "pad") sp.center.set(0.5, -0.5); scene.add(sp); (major ? labels : detail).push(sp);
  }
}

// site-scale markers (OI-423): reactors and pads keep a fixed screen size so they can be seen from the whole-site view
function dot(color) { const c = document.createElement("canvas"); c.width = c.height = 64; const k = c.getContext("2d"); k.fillStyle = color; k.beginPath(); k.arc(32, 32, 26, 0, Math.PI * 2); k.fill(); k.lineWidth = 6; k.strokeStyle = "#ffffff"; k.stroke();
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false, sizeAttenuation: false })); sp.scale.set(0.022, 0.022, 1); sp.renderOrder = 4; return sp; }
const siteDots = [];
for (const m of objs) { const o = m.userData.obj; if (o.kind === "reactor" || o.kind === "pad") { const d = dot(o.kind === "reactor" ? "#b03a2e" : "#1f5f99"); d.position.set(o.pos[0], 12, o.pos[2]); d.userData.obj = o; scene.add(d); siteDots.push(d); } }
// E-329: every drawn size with where it comes from
const WORD = { d: "diameter", w: "width", h: "height", l: "length", len: "length", d_in: "inside diameter", d_out: "outside diameter", depth: "head depth", cyl: "straight length", head: "head depth" };
const TAGW = { source: "printed", derived: "worked out", assumption: "modelling choice [CL]", placeholder: "placeholder" };
function sizesHtml(o) {
  if (o.symbol) return `<p style="font-size:13px;color:var(--muted)">Drawn as a symbol; its size means nothing.</p>`;
  if (!o.geo) return "";
  const rows = Object.entries(o.geo).map(([k, g]) => `<li>${esc(WORD[k] || k)} ${(+g.v).toFixed(3).replace(/\.?0+$/, "")} m: <b>${esc(TAGW[g.tag])}</b>${g.tag === "source" ? " (" + esc(g.ref) + ")" : g.tag === "derived" ? ", " + esc(g.why) : ", " + esc(g.why.replace(" [CL]", ""))}</li>`).join("");
  const weak = Object.values(o.geo).some(g => g.tag === "assumption" || g.tag === "placeholder");
  return `<p style="font-size:13px;margin:8px 0 2px"><b>Sizes in this view</b></p><ul style="font-size:13px">${rows}</ul>` +
    (weak && o.status === "dimensioned" ? `<p class="st">The record's values are printed, but some sizes drawn here are not: see the list above.</p>` : "");
}
// side panel
const panel = document.getElementById("panel"), sel = document.getElementById("pick");
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function show(o) {
  const r = D.records[o.rec];
  panel.innerHTML = `<b>${esc(o.name)}</b><br><span style="color:var(--muted)">Record ${o.rec}: ${esc(r.item)}</span>` +
    `<p>${esc(r.stated)}</p><p style="font-size:13px">Drawing <a href="../drawings.html">${esc(r.sheet)}</a>: ${esc(r.printed.replace(/ \[Round \d.*?\[CL\]\.?\]/g, ""))}</p>` +
    `<div class="st"><b>How sure:</b> ${esc(o.status)}. ${esc(o.status === "dimensioned" && o.geo && Object.values(o.geo).some(g => g.tag === "assumption" || g.tag === "placeholder") ? "The record's values are printed on the drawing, but not every size drawn here is." : (PLAIN[o.status] || ""))}</div>` + sizesHtml(o) +
    (/^G\d/.test(o.name) && o.kind === "vessel" ? `<p style="font-size:13px">Inside a growth room: <a href="./?m=1">water loops</a>, <a href="./?m=2">air and heat</a>.</p>` : "");
  panel.dataset.rec = o.rec; panel.dataset.status = o.status;
}
const names = [...new Set(D.objects.filter(o => !["rack", "placement", "floor", "psv", "ring"].includes(o.kind)).map(o => o.name))];
for (const n of names) { const op = document.createElement("option"); op.value = n; op.textContent = n; sel.appendChild(op); }
sel.onchange = () => { const m = objs.find(x => x.userData.obj.name === sel.value); if (m) { show(m.userData.obj); const p = new THREE.Box3().setFromObject(m).getCenter(new THREE.Vector3()); controls.target.copy(p); } };
const lg = document.getElementById("legend");
for (const [st, txt] of Object.entries(PLAIN)) { const li = document.createElement("li"); li.innerHTML = `<span class="sw" style="background:#${STCOL[st].toString(16).padStart(6, "0")}"></span><b>${esc(st)}</b>: ${esc(txt)}`; lg.appendChild(li); }
document.getElementById("holds").innerHTML = (D.holds || []).map(h => `<li>${esc(h.hold)}: ${h.records.map(r => esc(D.records[r].item)).join(", ")}</li>`).join("") || "<li>None on these sheets.</li>";
document.getElementById("oos").textContent = D.out_of_scope.map(x => `${x.item}: ${x.reason}.`).join(" ") + " Underfloor tanks and pumps, pipes and panels are in the systems walkthrough. Ground height of the vessels and the base layout's facing are illustrative.";
document.getElementById("shells").onchange = e => { for (const s of shells) s.visible = e.target.checked; };
document.getElementById("labels").onchange = () => syncLabels();
document.getElementById("detail").onchange = e => { for (const s of detail) s.visible = e.target.checked; };

// views
const C = D.base_centre;
const VIEWS = D.views || { base: [[C[0] + 38, 30, 40], [C[0], 3, 0]], inside: [[13.05, 4.2, 9], [13.05, 3.6, 14]], site: [[C[0] - 400, 9000, 1400], [C[0] - 400, 0, -300]] };
let mode = "base";
function syncLabels() { const on = document.getElementById("labels").checked; for (const s of labels) s.visible = on && (mode !== "site" || s.userData.site); }
function go(v) { mode = v; camera.position.set(...VIEWS[v][0]); controls.target.set(...VIEWS[v][1]); controls.update(); syncLabels(); }
document.getElementById("vBase").onclick = () => go("base"); document.getElementById("vInside").onclick = () => { document.getElementById("shells").checked = false; for (const s of shells) s.visible = false; go("inside"); }; document.getElementById("vSite").onclick = () => go("site");
go("base");

// picking
const ray = new THREE.Raycaster(), mouse = new THREE.Vector2(); let down = null;
renderer.domElement.addEventListener("pointerdown", e => { down = [e.clientX, e.clientY]; document.getElementById("hint").style.display = "none"; });
renderer.domElement.addEventListener("pointerup", e => {
  if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 5) return;
  const r = renderer.domElement.getBoundingClientRect(); mouse.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(mouse, camera); const hit = ray.intersectObjects(objs.filter(m => m.visible).concat(siteDots), true).find(h => h.object.visible);
  if (!hit) return; let t = hit.object; while (t && !t.userData.obj) t = t.parent; if (t) { show(t.userData.obj); sel.value = t.userData.obj.name; }
});
function resize() { const w = view.clientWidth, h = view.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
window.addEventListener("resize", resize); resize();
renderer.setAnimationLoop(() => { controls.update(); renderer.render(scene, camera); });

// test hook (E-324 checks)
window.__st = { ready: true, objects: objs.map(m => ({ geo: m.userData.obj.geo || null, symbol: !!m.userData.obj.symbol, rec: m.userData.obj.rec, kind: m.userData.obj.kind, name: m.userData.obj.name, status: m.userData.obj.status, children: m.userData.obj.kind === "partner" ? m.children.filter(c => c.isMesh).length : 0, measure: m.userData.measure || null, pos: m.userData.obj.pos || null })),
  schema: D.schema, holds: (D.holds || []).map(h => h.hold), site: SITE, solid: m => !["outlinebox", "endoutline", "marker", "route", "outline"].includes(m), records: Object.keys(D.records), base_centre: C, show: name => { const m = objs.find(x => x.userData.obj.name === name); if (m) show(m.userData.obj); return { rec: panel.dataset.rec, status: panel.dataset.status, text: panel.textContent }; }, go };
