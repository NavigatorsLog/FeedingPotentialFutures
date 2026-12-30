"""E-523 amendment A1: the robot takes a tray by its side wall, standing in a walking lane. AI safety gate not yet passed; human review required (DR-25)."""
import re
p = "src/room.js"; s = open(p).read()
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
i = s.index("export const FORK"); j = s.index("\n", i); s = s[:i] + "export const GRIP = .32;   // from the arm's middle to the tray's middle: the arm stands in a walking lane beside the tray and holds its side wall with two hooks and a pad (E-523)" + s[j:]
i = s.index("arm.add("); j = s.index("; const stg", i)
s = s[:i] + 'arm.add(box(.46, .30, .02, M.orange, 0, .085, -.021), box(.04, .025, .030, M.dark, -.16, .030, -.043), box(.04, .025, .030, M.dark, .16, .030, -.043), box(.36, .03, .014, M.dark, 0, -.045, -.037), box(.08, .06, .05, M.dark, .17, .265, -.020), cyl(.02, .012, M.dark, .17, .265, -.048, "z"))' + s[j:]
open(p, "w").write(s)
p = "src/app.js"; s = open(p).read(); s = s.replace("FORK", "GRIP", 1) if "import" in s[:s.index("FORK")][-200:] else s
i = s.index("  // the robot\n"); j = s.index("  u.carry.visible = R1.userData.hasCell", i)
s = s[:i] + '''  // the robot: [time, tray x, tray z, tray height, side the tray hangs on (1 = +x, -1 = -x), hooks in (1) or drawn back (0)]
  const o2 = [-1, -1, 1][n], F = (x, o) => x, K = [[0, .52, .35, up, 1, 0], [8.5, .52, .35, up, 1, 0], [10.6, A[0], Z, up, 1, 0], [12.2, ...A, 1, 0], [12.4, ...A, 1, 1], [13.2, ...A, 1, 1], [14.6, A[0], Z, up, 1, 1], [15.6, A[0], -.50, up, 1, 1], [17.6, w[0], w[1], up, 1, 1], [18.9, ...w, 1, 1], [24, ...w, 1, 1], [25.3, w[0], w[1], up, 1, 1], [28, W[0], W[1], up, 1, 1], [29.1, ...W, 1, 1], [32, ...W, 1, 1], [33.1, W[0], W[1], up, 1, 1], [34.2, S2[0], S2[1], up, 1, 1], [35.2, ...S2, 1, 1], [38, ...S2, 1, 1], [39, S2[0], S2[1], up, 1, 1], [41, B[0] > 1 ? 1.2 : -.35, -.30, up, o2, 1], [42.2, B[0], Z, up, o2, 1], [43.4, ...B, o2, 1], [43.7, ...B, o2, 0], [45, B[0], Z, up, o2, 0], [46.3, B[0] > 1 ? 1.2 : -.35, -.30, up, o2, 0], [48.5, .52, .35, up, 1, 0], [CYC, .52, .35, up, 1, 0]];
  let i = 0; while (i < K.length - 2 && c0 > K[i + 1][0]) i++; const a = K[i], b = K[i + 1], k = T.MathUtils.smootherstep((c0 - a[0]) / (b[0] - a[0]), 0, 1), L5 = q => a[q] + (b[q] - a[q]) * k, x = L5(1), z = L5(2), y = L5(3); u.setArm(x, y, z, L5(4), L5(5));
''' + s[j:]
s = s.replace("const A = [", "const A = [")
s = s.replace("u.carry.visible = R1.userData.hasCell !== false && c0 >= 12.4 && c0 < 43.4; u.carry.position.set(x, y + .02, z);", "u.carry.visible = R1.userData.hasCell !== false && c0 >= 12.4 && c0 < 43.4;")
s = s.replace("[1.105, -.362, .97], S2 = [1.105, .362, .895]", "[1.105, -.362, 1.0], S2 = [1.105, .362, .91]")
open(p, "w").write(s)
p = "src/room.js"; s = open(p).read()
sub("R.userData.gantry = { bridge: bm, carriage: cm, arm: am, stages: stg };", """R.userData.gantry = { bridge: bm, carriage: cm, arm: am, stages: stg };
  // put the arm beside a tray whose middle is (x, y + .02, z); side: 1 = tray on the +x side; hook 1 = hooks in the wall, 0 = drawn back 30 mm
  R.userData.setArm = (x, y, z, side = 1, hook = 1) => { const an = -side * Math.PI / 2, d = GRIP + .03 * (1 - hook), cx = x - Math.sin(-an) * d, cz = z + Math.cos(an) * d; bm.position.z = cz; cm.position.x = cx; am.position.y = y; am.rotation.y = an; stg.forEach((e, i) => { e.position.y = 1.99 + (y - .06 - 1.99) * (i + 1) / 3; }); const c = R.userData.carry; if (c) { c.position.set(cx + Math.sin(-an) * GRIP, y + .02, cz - Math.cos(an) * GRIP); c.rotation.y = an + Math.PI / 2; } };""")
open(p, "w").write(s)
