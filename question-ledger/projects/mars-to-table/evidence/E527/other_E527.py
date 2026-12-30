"""E-527: what already sits under the floor besides plant food lines: cooling and condensate pipes, taken from the 3D model's source."""
import re, math, json
src = open("/home/claude/e502_walk/src/room.js").read(); C = []
for m in re.finditer(r'(?:pp|\.pipe)\((\[\[.*?\]\]), (\.\d+), "\w+", (CW|"TK-CD-Gn")', src):
    try: C.append(dict(line=m[3].strip('"'), od=2000 * float(m[2]), pts=json.loads(re.sub(r"(?<![\d])(-?)\.(\d)", r"\g<1>0.\2", m[1]))))
    except Exception as e: print("skipped", m[1][:60], e)
wz = lambda x, y: -(13.667 / 2 + 1.825 * math.sqrt(1 - (x * x + (y - 1.275) ** 2) / 3.699 ** 2)) - .01
for x, y, d in ((1.75, -1.53, .03), (1.90, -1.42, -.03)): C += [dict(line="HX-CW-Gn", od=48, pts=[[1.25 + d, y, .73], [1.25 + d, y, .60], [x, y, .60], [x, y, wz(x, y)]]), dict(line="HX-CW-Gn", od=48, pts=[[1.55 + d, y, .73], [1.55 + d, y, .60]])]
# E-527: the two tanks at their printed volumes (D-301: 0.80 and 0.12 m3) move the ends of three condensate lines
for c in C:
    if c["line"] == "TK-CD-Gn":
        if c["pts"][0] == [-.65, -.56, 2.98]: c["pts"] = [[-.65, -.74, 2.88], [-.65, -.455, 2.88], [-.65, -.450, 7.28], [-.65, .37, 7.28]]
        if c["pts"][0] == [-.37, -1.22, 2.78]: c["pts"][0] = [-.42, -1.22, 2.78]
if __name__ == "__main__": print(len(C)); [print(c["line"], c["od"], c["pts"][0], c["pts"][-1]) for c in C]
