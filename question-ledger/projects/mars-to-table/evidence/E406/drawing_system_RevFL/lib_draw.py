"""DS-001 drawing library: every artist is registered in a sheet manifest for check_e058.py."""
import json, math, hashlib, matplotlib, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch, Ellipse
FONT = "DejaVu Sans"; plt.rcParams["font.family"] = FONT
LS = {  # service: (color, linestyle, width, key text)
 "E": ("#b03a2e", "-", 1.6, "E  power feeder / branch circuit"),
 "EB": ("#b03a2e", "-", 4.0, "Bus bar"),
 "EE": ("#b03a2e", (0, (3, 2)), 1.6, "E  essential (survival) circuit, short dash"),
 "W": ("#1f4e79", "-", 1.6, "W  water supply (circulating supply and make-up)"),
 "NS": ("#1e8449", "-", 1.6, "NS  nutrient solution"),
 "CD": ("#2e86c1", (0, (8, 3)), 1.6, "CD  condensate, long dash"),
 "A": ("#566573", "-", 2.4, "A  air duct"),
 "CO2": ("#6c3483", "-", 1.4, "CO2  carbon dioxide gas"),
 "OG": ("#943126", (0, (4, 1.5, 1, 1.5)), 1.6, "OG  process off-gas, flammable or toxic (dash-dot)"),
 "CW": ("#ca6f1e", "-.", 1.6, "CW  coolant (module and habitat loops), dash-dot"),
 "SOL": ("#6e2c00", (0, (5, 1.5, 1, 1.5, 1, 1.5)), 2.0, "SOL  solids, manual or conveyed (dash-dot-dot)"),
 "SIG": ("#212f3d", (0, (1, 2)), 0.9, "Signal (instrument or controller), fine dots"),
 "BND": ("#000000", (0, (12, 3, 2, 3)), 0.9, "Module or typical boundary, long-short (not a pipe)"),
 "PC": ("#000000", "-", 0.8, "Instrument process connection (thin black)"),
 "EG": ("#117a65", (0, (6, 2)), 2.2, "Egress route to the habitat shelter (not a pipe)"),
 "O2": ("#148f77", "-", 1.4, "O2  oxygen gas (power-free heater supply)"),
 "FG": ("#b7950b", (0, (6, 2, 1, 2)), 1.6, "FG  fuel gas, methane (flammable), dash-dot"),
 "HW": ("#a93226", (0, (2, 1.2)), 1.8, "HW  heating loop (glycol, runs by thermosiphon), short dash"),
 "MC": ("#000000", (0, (5, 1.5, 1, 1.5, 1, 1.5)), 0.9, "Mechanical pull cable (no power), thin dash-dot-dot"),
}
STYLE_NAME = {"-": "solid", "--": "dashed", "-.": "dashdot", ":": "dotted"}
def sname(k): s = LS[k][1]; return STYLE_NAME.get(s, "custom") if isinstance(s, str) else "pattern" + "-".join(str(v) for v in s[1])
HOLDS = {}
import os as _os
NUDGES = json.load(open(_os.environ["M2T_NUDGES"])) if _os.environ.get("M2T_NUDGES") else {}  # E-111
class Sheet:
    def __init__(self, number, title, index_no, total, rev, model_hash, date="2026-11-24"):
        self.fig = plt.figure(figsize=(17, 11)); self.ax = self.fig.add_axes([0, 0, 1, 1]); ax = self.ax
        ax.set_xlim(0, 17); ax.set_ylim(0, 11); ax.axis("off")
        self.m = dict(sheet=number, title=title, index_no=index_no, texts=[], symbols=[], lines=[], key=[], offsheet=[], holds={}, hold_refs=[])
        self._t = []; self.used = []; self.holds = {}; self.rev = rev; self.date = date; self.total = total; self.model_hash = model_hash
        ax.add_patch(Rectangle((0.25, 0.25), 16.5, 10.5, fill=False, lw=1.6))
        for i in range(1, 8):  # zone ticks
            x = 0.25 + 16.5 * i / 8; ax.plot([x, x], [10.75, 10.6], color="k", lw=0.6); (ax.plot([x, x], [0.25, 0.4], color="k", lw=0.6) if x < 11.0 else None)
        for i in range(8):
            ax.text(0.25 + 16.5 * (i + 0.5) / 8, 10.66, str(8 - i), fontsize=6, ha="center", va="center", zorder=10)
        for j in range(1, 4): yv = 0.25 + 10.5 * j / 4; ax.plot([0.25, 0.4], [yv, yv], color="k", lw=0.6); ax.plot([16.6, 16.75], [yv, yv], color="k", lw=0.6)
        for j in range(4): ax.text(0.17, 0.25 + 10.5 * (j + 0.5) / 4, "ABCD"[j], fontsize=6, ha="center", va="center", zorder=10)
        for _l in ax.lines: _l.set_gid("frame")  # E-111 line class
    # text
    def t(self, x, y, s, size=7, src=(), role="label", ha="left", va="baseline", weight="normal", color="#111111", in_symbol=None, **kw):
        kw.setdefault("zorder", 10)
        _key = f"{self.m['sheet']}|{s}|{x:.3f}|{y:.3f}"; _nd = NUDGES.get(_key)  # E-111: declared label nudges (listed in the manifest)
        if _nd: x, y = x + _nd[0], y + _nd[1]
        a = self.ax.text(x, y, s, fontsize=size, ha=ha, va=va, weight=weight, color=color, **kw)
        self._t.append((a, dict(text=s, size_pt=size, src=list(src), role=role, in_symbol=in_symbol, anchor=[x - (_nd[0] if _nd else 0), y - (_nd[1] if _nd else 0)], nudge=_nd))); return a
    # lines
    def line(self, kind, pts, lid=None, label_at=None, arrow=True, label_pos=None, unlabeled_ok=False, ha="center", show_label=True, rot=0):
        c, st, w, _ = LS[kind]; xs, ys = zip(*pts)
        _pl = self.ax.plot(xs, ys, color=c, ls=st, lw=w, solid_capstyle="butt", zorder=6); _pl[0].set_gid("proc:" + kind)
        if arrow:
            (x0, y0), (x1, y1) = pts[-2], pts[-1]; L = math.hypot(x1 - x0, y1 - y0) or 1
            self.ax.annotate("", xy=(x1, y1), xytext=(x1 - 0.18 * (x1 - x0) / L, y1 - 0.18 * (y1 - y0) / L), arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.25", color=c, lw=w), zorder=7)
        if lid and show_label:
            if label_pos is None:
                i = label_at if label_at is not None else 0
                (x0, y0), (x1, y1) = pts[i], pts[i + 1]; label_pos = ((x0 + x1) / 2, (y0 + y1) / 2 + 0.07)
            self.t(label_pos[0], label_pos[1], lid, size=6, role="lineid", ha=ha, va="bottom" if not rot else "center", color=c, rotation=rot)
        self.used.append(kind)
        self.m["lines"].append(dict(kind=kind, style=sname(kind), id=lid or "", unlabeled_ok=unlabeled_ok or not lid and kind in ("EB", "SIG", "BND", "PC")))
    def dot(self, x, y, kind): self.ax.add_patch(Circle((x, y), 0.04, color=LS[kind][0], zorder=4))
    # symbols
    def sym(self, typ, x, y, *a, **kw):  # E-111: tag the lines each symbol draws
        n0 = len(self.ax.lines); r = self._sym_body(typ, x, y, *a, **kw)
        for _l in self.ax.lines[n0:]:
            if _l.get_gid() is None: _l.set_gid("sym:" + str(kw.get("tag") or (a[0] if a else "") or typ))
        return r
    def _sym_body(self, typ, x, y, tag=None, tag_pos="below", ref=False, scale=1.0, letters=None, loop=None, note=None, src=(), allow_text_over=False, w=None, h=None, label=None, direction="right"):
        ax = self.ax; k = scale; lw = 1.1; z = 5
        if typ == "pump":
            r = 0.16 * k; ax.add_patch(Circle((x, y), r, fill=True, fc="white", ec="k", lw=lw, zorder=z))
            ang = {"right": 0, "up": 90, "left": 180, "down": 270}[direction]; import math as _m
            pts = [(-r * .55, r * .6), (-r * .55, -r * .6), (r * .75, 0)]; ca, sa = _m.cos(_m.radians(ang)), _m.sin(_m.radians(ang))
            ax.add_patch(Polygon([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts], closed=True, fc="k", zorder=z + 1)); bb = (x - r, y - r, x + r, y + r)
        elif typ == "orifice":
            s = 0.1 * k; ax.add_patch(Rectangle((x - 0.035, y - s), 0.07, 2 * s, fc="white", ec="none", zorder=z)); ax.plot([x - 0.03, x - 0.03], [y - s, y + s], color="k", lw=1.3, zorder=z + 1); ax.plot([x + 0.03, x + 0.03], [y - s, y + s], color="k", lw=1.3, zorder=z + 1); bb = (x - 0.04, y - s, x + 0.04, y + s)
        elif typ == "fan":
            r = 0.17 * k; ax.add_patch(Circle((x, y), r, fc="white", ec="k", lw=lw, zorder=z))
            for a in (90, 210, 330): ax.plot([x, x + r * .8 * math.cos(math.radians(a))], [y, y + r * .8 * math.sin(math.radians(a))], color="k", lw=1, zorder=z + 1)
            bb = (x - r, y - r, x + r, y + r)
        elif typ == "filter":
            s = 0.17 * k; ax.add_patch(Polygon([(x - s, y), (x, y + s), (x + s, y), (x, y - s)], closed=True, fc="white", ec="k", lw=lw, zorder=z)); ax.plot([x, x], [y - s, y + s], color="k", lw=0.9, ls="--", zorder=z + 1); bb = (x - s, y - s, x + s, y + s)
        elif typ == "smoke_damper":
            s = 0.11 * k; ax.add_patch(Rectangle((x - s, y - s * 1.3), 2 * s, 2.6 * s, fc="white", ec="k", lw=lw, zorder=z)); ax.plot([x - s, x + s], [y - s * 1.3, y + s * 1.3], color="k", lw=1, zorder=z + 1)
            ax.plot([x, x], [y + s * 1.3, y + s * 2.4], color="k", lw=1, zorder=z); ax.add_patch(Rectangle((x - s * .9, y + s * 2.4), 1.8 * s, s * 1.0, fc="white", ec="k", lw=lw, zorder=z)); ax.text(x, y + s * 2.9, "M", fontsize=5, ha="center", va="center", zorder=10)
            bb = (x - s, y - s * 1.3, x + s, y + s * 3.4)
        elif typ in ("valve", "check_valve", "control_valve", "damper"):
            s = 0.11 * k
            if typ == "damper":
                ax.add_patch(Rectangle((x - s, y - s * 1.3), 2 * s, 2.6 * s, fc="white", ec="k", lw=lw, zorder=z)); ax.plot([x - s, x + s], [y - s * 1.3, y + s * 1.3], color="k", lw=1, zorder=z + 1); bb = (x - s, y - s * 1.3, x + s, y + s * 1.3)
            elif direction in ("up", "down"):
                ax.add_patch(Polygon([(x - s, y - s), (x + s, y - s), (x - s, y + s), (x + s, y + s)], closed=True, fc="white", ec="k", lw=lw, zorder=z)); right = x + s
                if typ == "check_valve":
                    sg = 1 if direction == "up" else -1; ax.add_patch(Polygon([(x, y), (x - s, y + sg * s), (x + s, y + sg * s)], closed=True, fc="k", zorder=z + 1))
                if typ == "control_valve": ax.plot([x, x + 2.2 * s], [y, y], color="k", lw=1, zorder=z); ax.add_patch(matplotlib.patches.Wedge((x + 2.2 * s, y), s * 1.0, -90, 90, fc="white", ec="k", lw=lw, zorder=z)); right = x + 3.2 * s
                bb = (x - s, y - s, right, y + s)
            else:
                ax.add_patch(Polygon([(x - s, y + s), (x - s, y - s), (x + s, y + s), (x + s, y - s)], closed=True, fc="white" if typ != "check_valve" else "white", ec="k", lw=lw, zorder=z))
                if typ == "check_valve":
                    sg = -1 if direction == "left" else 1; ax.add_patch(Polygon([(x, y), (x + sg * s, y + s), (x + sg * s, y - s)], closed=True, fc="k", zorder=z + 1))
                top = y + s
                if typ == "control_valve": ax.plot([x, x], [y, y + 2.2 * s], color="k", lw=1, zorder=z); ax.add_patch(matplotlib.patches.Wedge((x, y + 2.2 * s), s * 1.0, 0, 180, fc="white", ec="k", lw=lw, zorder=z)); top = y + 3.2 * s
                bb = (x - s, y - s, x + s, top)
        elif typ == "instrument":
            r = 0.19 * k; ax.add_patch(Circle((x, y), r, fc="white", ec="k", lw=lw, zorder=z))
            self.t(x, y + 0.03, letters, size=6, ha="center", va="bottom", weight="bold", role="tag", in_symbol=True); self.t(x, y - 0.03, loop, size=6, ha="center", va="top", role="tag", in_symbol=True)
            bb = (x - r, y - r, x + r, y + r)
        elif typ == "breaker":
            s = 0.08 * k; ax.add_patch(Rectangle((x - s, y - s), 2 * s, 2 * s, fc="white", ec="k", lw=lw, zorder=z)); bb = (x - s, y - s, x + s, y + s)
        elif typ == "load":
            s = 0.12 * k; ax.add_patch(Polygon([(x - s, y), (x + s, y), (x, y - 1.5 * s)], closed=True, fc="white", ec="k", lw=lw, zorder=z)); bb = (x - s, y - 1.5 * s, x + s, y)
        elif typ == "psv":
            s = 0.11 * k; ax.add_patch(Polygon([(x - s, y - s), (x + s, y - s), (x, y)], closed=True, fc="white", ec="k", lw=lw, zorder=z)); ax.add_patch(Polygon([(x, y), (x + s, y + s), (x + s, y - s)], closed=True, fc="white", ec="k", lw=lw, zorder=z))
            ax.plot([x, x], [y, y + 2.0 * s], color="k", lw=1, zorder=z); ax.plot([x - .6 * s, x + .6 * s, x - .6 * s, x + .6 * s], [y + 1.2 * s, y + 1.45 * s, y + 1.7 * s, y + 1.95 * s], color="k", lw=0.8, zorder=z)
            bb = (x - s, y - s, x + s, y + 2.0 * s)
        elif typ == "backdraft_damper":
            s = 0.08 * k; ax.add_patch(Rectangle((x - 1.6 * s, y - s), 3.2 * s, 2 * s, fc="white", ec="k", lw=lw, zorder=z))
            for dx in (-0.8 * s, 0.8 * s): ax.plot([x + dx - 0.6 * s, x + dx + 0.6 * s], [y - 0.7 * s, y + 0.7 * s], color="k", lw=0.9, zorder=z + 1); ax.add_patch(Circle((x + dx - 0.6 * s, y - 0.7 * s), 0.012, color="k", zorder=z + 1))
            bb = (x - 1.6 * s, y - s, x + 1.6 * s, y + s)
        elif typ == "fpv":
            s = 0.1 * k
            if direction in ("up", "down"):
                ax.add_patch(Polygon([(x - s, y - s), (x + s, y - s), (x - s, y + s), (x + s, y + s)], closed=True, fc="white", ec="k", lw=lw, zorder=z))
                ax.plot([x, x + 1.9 * s], [y, y], color="k", lw=1, zorder=z); ax.add_patch(Circle((x + 2.4 * s, y), 0.5 * s, fc="#5dade2", ec="k", lw=0.8, zorder=z)); bb = (x - s, y - s, x + 2.9 * s, y + s)
            else:
                ax.add_patch(Polygon([(x - s, y + s), (x - s, y - s), (x + s, y + s), (x + s, y - s)], closed=True, fc="white", ec="k", lw=lw, zorder=z))
                ax.plot([x, x], [y, y + 1.9 * s], color="k", lw=1, zorder=z); ax.add_patch(Circle((x, y + 2.4 * s), 0.5 * s, fc="#5dade2", ec="k", lw=0.8, zorder=z)); bb = (x - s, y - s, x + s, y + 2.9 * s)
        elif typ in ("mvv", "efv", "regulator"):
            s = 0.11 * k; ax.add_patch(Polygon([(x - s, y + s), (x - s, y - s), (x + s, y + s), (x + s, y - s)], closed=True, fc="white", ec="k", lw=lw, zorder=z)); top = y + s
            if typ == "mvv":
                ax.plot([x, x], [y, y + 1.8 * s], color="k", lw=1, zorder=z); ax.add_patch(Rectangle((x - 1.1 * s, y + 1.8 * s), 2.2 * s, 1.5 * s, fc="white", ec="k", lw=lw, zorder=z))
                ax.text(x, y + 2.55 * s, "mV", fontsize=4.5, ha="center", va="center", zorder=10); top = y + 3.3 * s
            elif typ == "efv":
                ax.plot([x - 0.6 * s, x + 0.6 * s], [y - 0.6 * s, y + 0.6 * s], color="k", lw=1.4, zorder=z + 1); ax.add_patch(Circle((x, y + 1.6 * s), 0.45 * s, fc="k", zorder=z)); top = y + 2.05 * s
            else:
                ax.plot([x, x], [y, y + 1.6 * s], color="k", lw=1, zorder=z); ax.add_patch(matplotlib.patches.Wedge((x, y + 1.6 * s), s * 1.1, 0, 180, fc="#eaecee", ec="k", lw=lw, zorder=z))
                ax.plot([x - 1.1 * s, x + 1.1 * s], [y + 1.6 * s, y + 1.6 * s], color="k", lw=1, zorder=z + 1); ax.plot([x + 1.1 * s, x + 1.8 * s, x + 1.8 * s], [y + 2.0 * s, y + 2.0 * s, y], color="k", lw=0.6, zorder=z); top = y + 2.7 * s
            bb = (x - s, y - s, x + (1.8 * s if typ == "regulator" else (1.1 * s if typ == "mvv" else s)), top)
        elif typ == "burner":
            s = 0.13 * k; ax.plot([x - 1.3 * s, x + 1.3 * s], [y - s, y - s], color="k", lw=1.6, zorder=z)
            ax.add_patch(Polygon([(x - 0.8 * s, y - s), (x - 0.5 * s, y + 0.2 * s), (x - 0.15 * s, y - 0.2 * s), (x, y + 1.2 * s), (x + 0.2 * s, y - 0.1 * s), (x + 0.55 * s, y + 0.3 * s), (x + 0.8 * s, y - s)], closed=True, fc="#f5b041", ec="#a04000", lw=0.8, zorder=z + 1))
            bb = (x - 1.3 * s, y - s, x + 1.3 * s, y + 1.2 * s)
        elif typ == "bfp":
            w0, h0 = 0.42 * k, 0.2 * k; ax.add_patch(Rectangle((x - w0 / 2, y - h0 / 2), w0, h0, fc="white", ec="k", lw=lw, zorder=z))
            for dx in (-0.09, 0.09): ax.add_patch(Polygon([(x + dx - .05, y + .06), (x + dx - .05, y - .06), (x + dx + .05, y)], closed=True, fc="k", zorder=z + 1))
            bb = (x - w0 / 2, y - h0 / 2, x + w0 / 2, y + h0 / 2)
        elif typ == "hatch":
            w0, h0 = 0.16 * k, 0.5 * k; ax.add_patch(Rectangle((x - w0 / 2, y - h0 / 2), w0, h0, fc="#d6eaf8", ec="k", lw=lw, zorder=z)); ax.plot([x - w0 / 2, x + w0 / 2], [y - h0 / 2, y + h0 / 2], color="k", lw=0.8, zorder=z + 1)
            bb = (x - w0 / 2, y - h0 / 2, x + w0 / 2, y + h0 / 2)
        elif typ == "shell":
            r = (w or 0.4) / 2; ax.add_patch(Circle((x, y), r, fill=False, ec="k", lw=2.2, zorder=z)); bb = (x - r, y - r, x + r, y + r)
        elif typ == "dot":
            ax.add_patch(Circle((x, y), 0.04, color="k", zorder=z)); bb = (x - 0.04, y - 0.04, x + 0.04, y + 0.04)
        elif typ in ("tank", "vessel", "coil", "filter", "box", "source", "ats", "converter", "tray", "heater", "reactor", "block", "led", "stock"):
            w = (w or {"tank": 0.55, "vessel": 0.55, "coil": 0.42, "filter": 0.3, "box": 1.2, "source": 1.5, "ats": 0.6, "converter": 0.5, "tray": 1.6, "heater": 0.42, "reactor": 0.6, "block": 2.0, "led": 1.6, "stock": 0.35}[typ]) * k
            h = (h or {"tank": 0.75, "vessel": 0.75, "coil": 0.55, "filter": 0.42, "box": 0.6, "source": 0.8, "ats": 0.45, "converter": 0.45, "tray": 0.16, "heater": 0.55, "reactor": 0.8, "block": 1.0, "led": 0.12, "stock": 0.45}[typ]) * k
            x0, y0 = x - w / 2, y - h / 2
            if typ in ("tank", "stock"): ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=0.08", fc="white", ec="k", lw=lw, zorder=z))
            elif typ == "reactor": ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=0.25", fc="white", ec="k", lw=lw, zorder=z))
            elif typ == "source": ax.add_patch(Rectangle((x0, y0), w, h, fc="white", ec="k", lw=lw, zorder=z)); ax.add_patch(Rectangle((x0 + .05, y0 + .05), w - .1, h - .1, fill=False, ec="k", lw=0.7, zorder=z))
            else: ax.add_patch(Rectangle((x0, y0), w, h, fc="white" if typ not in ("tray", "led") else ("#d5f5e3" if typ == "tray" else "#fcf3cf"), ec="k", lw=lw, zorder=z))
            if typ == "coil":
                n = 5; xs = [x0 + w * (0.15 + 0.7 * (i % 2)) for i in range(n + 1)]; ys = [y0 + h * (0.1 + 0.8 * i / n) for i in range(n + 1)]; ax.plot(xs, ys, color="k", lw=0.9, zorder=z + 1)
                ax.plot([x0, x0 + w], [y0 + h, y0], color="k", lw=0.5, zorder=z + 1)
            if typ == "heater":
                n = 8; xs = [x0 + w * (0.1 + 0.8 * i / n) for i in range(n + 1)]; ys = [y + (0.12 * h if i % 2 else -0.12 * h) for i in range(n + 1)]; ax.plot(xs, ys, color="#922b21", lw=1.2, zorder=z + 1)
                for xx in (x0 + w * .3, x + 0, x0 + w * .7): ax.plot([xx, xx], [y0 + h * .7, y0 + h * .88], color="#922b21", lw=0.8, zorder=z + 1)
            if typ == "reactor":
                ax.plot([x, x], [y0 + h * 1.0, y0 + h * 0.3], color="k", lw=0.9, zorder=z + 1); ax.plot([x - w * .25, x + w * .25], [y0 + h * .3, y0 + h * .3], color="k", lw=1.6, zorder=z + 1)
            if typ == "filter": ax.plot([x0, x0 + w], [y0, y0 + h], color="k", lw=0.9, zorder=z + 1); ax.plot([x0 + w / 2, x0 + w / 2], [y0, y0 + h], color="k", lw=0.6, ls=":", zorder=z + 1)
            if typ == "converter": ax.plot([x0, x0 + w], [y0, y0 + h], color="k", lw=0.9, zorder=z + 1)
            if typ == "ats":
                ax.add_patch(Circle((x0 + .1, y + h * .3), .025, color="k", zorder=z + 1)); ax.add_patch(Circle((x0 + .1, y - h * .3), .025, color="k", zorder=z + 1)); ax.add_patch(Circle((x0 + w - .1, y), .025, color="k", zorder=z + 1))
                ax.plot([x0 + w - .1, x0 + .14], [y, y + h * .26], color="k", lw=1, zorder=z + 1)
                ax.text(x0 + .05, y + h * .3 + .07, "N", fontsize=5, zorder=10); ax.text(x0 + .05, y - h * .3 - .1, "B", fontsize=5, zorder=10)
            if typ == "led":
                for i in range(6): xi = x0 + w * (i + .5) / 6; ax.add_patch(Polygon([(xi - .05, y0), (xi + .05, y0), (xi, y0 - .08)], closed=True, fc="#f4d03f", ec="k", lw=.4, zorder=z + 1))
            bb = (x0, y0 - (0.08 if typ == "led" else 0), x0 + w, y0 + h)
        else: raise ValueError(typ)
        if label: self.t((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2, label, size=6, ha="center", va="center", role="tag", in_symbol=True, weight="bold")
        rec = dict(type=typ, tag=tag, bbox=list(bb), ref=ref, allow_text_over=allow_text_over); self.m["symbols"].append(rec)
        if tag and typ != "instrument" and tag_pos:
            cx = (bb[0] + bb[2]) / 2
            if tag_pos == "below": self.t(cx, bb[1] - 0.05, tag, size=6, ha="center", va="top", role="tag", weight="bold")
            elif tag_pos == "above": self.t(cx, bb[3] + 0.05, tag, size=6, ha="center", va="bottom", role="tag", weight="bold")
            elif tag_pos == "left": self.t(bb[0] - 0.05, (bb[1] + bb[3]) / 2, tag, size=6, ha="right", va="center", role="tag", weight="bold")
            elif tag_pos == "right": self.t(bb[2] + 0.05, (bb[1] + bb[3]) / 2, tag, size=6, ha="left", va="center", role="tag", weight="bold")
        if note:
            for k2, (s, sr) in enumerate(note):
                cx = (bb[0] + bb[2]) / 2
                self.t(cx, bb[1] - 0.2 - 0.14 * k2, s, size=6, ha="center", va="top", src=sr)
        return bb
    def offsheet(self, x, y, to, lid, direction="right", text=None):
        w, h = 0.62, 0.24
        if direction == "right": pts = [(x, y - h / 2), (x + w - .1, y - h / 2), (x + w, y), (x + w - .1, y + h / 2), (x, y + h / 2)]
        else: pts = [(x, y - h / 2), (x - w + .1, y - h / 2), (x - w, y), (x - w + .1, y + h / 2), (x, y + h / 2)]
        self.ax.add_patch(Polygon(pts, closed=True, fc="white", ec="k", lw=1, zorder=5))
        cx = x + (w / 2 if direction == "right" else -w / 2)
        self.t(cx, y, to, size=6, ha="center", va="center", role="sheetref", in_symbol=True, weight="bold")
        if text: self.t(cx, y - h / 2 - 0.05, text, size=6, ha="center", va="top", role="ref")
        self.m["offsheet"].append(dict(to=to, id=lid)); xs = [p[0] for p in pts]
        self.m["symbols"].append(dict(type="offsheet", tag=None, bbox=[min(xs), y - h / 2, max(xs), y + h / 2], ref=True, allow_text_over=False))
    def hold_label(self, item, oi):
        n = HOLDS.setdefault(item, (len(HOLDS) + 1, oi, []))[0]; HOLDS[item][2].append(self.m["sheet"]); self.holds[item] = (n, oi)
        lab = f"HOLD {n}"; self.m["hold_refs"].append(lab); return lab
    def hold(self, x, y, item, oi, ha="left"):
        lab = self.hold_label(item, oi)
        self.t(x, y, lab, size=6, role="hold", ha=ha, va="center", weight="bold", color="#922b21", bbox=dict(boxstyle="round,pad=0.15", fc="#fdedec", ec="#922b21", lw=0.7))
    def table(self, x, y, headers, rows, colw, src_rows=None, size=6.5, rowh=0.19, title=None, unit_in_header=True):
        if title: self.t(x, y + 0.12, title, size=8, weight="bold", role="ref")
        X = [x + sum(colw[:i]) for i in range(len(colw) + 1)]; nrow = len(rows) + 1
        n0 = len(self.ax.lines)
        for r in range(nrow + 1): self.ax.plot([x, X[-1]], [y - r * rowh, y - r * rowh], color="k", lw=0.8 if r in (0, 1, nrow) else 0.4)
        for c in X: self.ax.plot([c, c], [y, y - nrow * rowh], color="k", lw=0.4)
        for _l in self.ax.lines[n0:]: _l.set_gid("table")
        for c, hd in enumerate(headers):
            self.t(X[c] + 0.04, y - rowh + 0.05, hd, size=size, weight="bold", role="ref"); self._t[-1][1]["cell"] = [X[c], y - rowh, X[c + 1], y]
        for r, row in enumerate(rows):
            for c, cell in enumerate(row):
                sr = (src_rows[r] if src_rows else [])
                self.t(X[c] + 0.04, y - (r + 2) * rowh + 0.05, str(cell), size=size, src=sr if c else [], role="tablecell" if c else "ref")
                self._t[-1][1]["unit_in_header"] = unit_in_header; self._t[-1][1]["cell"] = [X[c], y - (r + 2) * rowh, X[c + 1], y - (r + 1) * rowh]
        return y - nrow * rowh
    def finalize(self, path, extra_notes=(), keypos=(0.45, 1.75), holdpos=None, holdw=None, keycols=3, keycolw=3.0, holdrowh=0.19):
        ax = self.ax
        # line key (only kinds drawn on this sheet)
        kinds = list(dict.fromkeys(self.used))
        if kinds:
            x0, y0 = keypos; self.t(x0, y0 + 0.08, "Line key (this sheet)", size=7, weight="bold", role="ref")
            for i, k in enumerate(kinds):
                xx = x0 + keycolw * (i % keycols); yy = y0 - 0.2 - 0.2 * (i // keycols)
                ax.plot([xx, xx + 0.45], [yy, yy], color=LS[k][0], ls=LS[k][1], lw=LS[k][2])[0].set_gid("key"); self.t(xx + 0.55, yy - 0.04, LS[k][3], size=6, role="ref")
                self.m["key"].append(dict(kind=k, style=sname(k)))
        # holds table
        if self.holds:
            hx, hy = holdpos or (0.45, 1.0 + 0.0); rows = sorted(((n, item, oi) for item, (n, oi) in self.holds.items()))
            self.table(hx, hy, ["Hold", "Undecided item", "Open item"], [(f"HOLD {n}", it, oi) for n, it, oi in rows], holdw or [0.6, 4.2, 0.7], title="Holds (undecided; do not assume)", rowh=holdrowh)
            self.m["holds"] = {f"HOLD {n}": oi for n, it, oi in rows}
        # title block
        tb = dict(project="Mars to Table food system", title=self.m["title"], number=self.m["sheet"], sheet=f"{self.m['index_no']} of {self.total}", rev=self.rev, date=self.date,
                  originator="Christopher Blake Head, Navigator's Log R&D", status="Concept, not for construction", scale=getattr(self, "scale", "NTS"), units="SI (see D-001)", size="ANSI B 17 x 11 in",
                  generated_from=f"plant_model.json {self.model_hash[:10]}")
        x0, y0, W, Hh = 11.15, 0.25, 5.6, 1.7
        ax.add_patch(Rectangle((x0, y0), W, Hh, fill=False, lw=1.2))
        n_tb = len(ax.lines)
        for yy in (0.62, 0.95, 1.2, 1.5): ax.plot([x0, x0 + W], [yy, yy], color="k", lw=0.6)
        ax.plot([x0 + 2.8, x0 + 2.8], [0.4, 0.95], color="k", lw=0.6); ax.plot([x0 + 4.4, x0 + 4.4], [0.4, 0.95], color="k", lw=0.6); ax.plot([x0, x0 + W], [0.4, 0.4], color="k", lw=0.6)
        T = lambda xx, yy, s, sz=6.5, w="normal": self.t(xx, yy, s, size=sz, role="titleblock", weight=w)
        T(x0 + .08, 1.74, tb["project"], 8, "bold"); T(x0 + .08, 1.57, tb["originator"], 6.5)
        T(x0 + .08, 1.31, tb["title"], 7.5, "bold")
        T(x0 + .08, 1.04, "Drawn: generated from model   Checked: " + getattr(self, "checked", "E-058 automated and blinded review") + "   Approved: pending (DR-08)", 6)
        T(x0 + .08, 0.78, "DWG " + tb["number"], 9, "bold"); T(x0 + 2.88, 0.78, "REV " + tb["rev"], 8, "bold"); T(x0 + 4.48, 0.78, "Sheet " + tb["sheet"], 6.5)
        T(x0 + .08, 0.47, "Status: " + tb["status"], 6.5); T(x0 + 2.88, 0.47, "Scale: " + tb["scale"], 6.5); T(x0 + 4.48, 0.47, "Date " + tb["date"], 6.5)
        T(x0 + .08, 0.29, "Units: " + tb["units"] + "   Size: " + tb["size"] + "   Model: " + tb["generated_from"], 6)
        tb["checked"] = getattr(self, "checked", "E-058 automated and blinded review")
        self.m["title_block"] = tb
        # resolve text boxes
        self.fig.canvas.draw(); r = self.fig.canvas.get_renderer(); dpi = self.fig.dpi
        # E-109: record shape outlines (edges) in sheet inches for check D14
        shp = []
        for p in ax.patches:
            try:
                lw = p.get_linewidth(); ec = p.get_edgecolor()
                if lw is None or lw <= 0 or ec is None or (len(ec) == 4 and ec[3] == 0): continue
                polys = p.get_path().transformed(p.get_transform()).to_polygons(closed_only=False)
                shp.append(dict(kind=type(p).__name__, lw=float(lw), polys=[[[float(x) / dpi, float(y) / dpi] for x, y in poly] for poly in polys], tag=getattr(p, "_m2t_tag", None), zorder=float(p.get_zorder()), filled=bool(p.get_fill()) and float(p.get_facecolor()[3]) > 0))
            except Exception as e:
                shp.append(dict(kind=type(p).__name__, error=str(e)))
        self.m["shapes"] = shp
        # E-114: every filled patch (with or without an edge), with draw order, for hidden-line checks
        fil = []
        for p in ax.patches:
            try:
                if not (p.get_fill() and float(p.get_facecolor()[3]) > 0): continue
                polys = p.get_path().transformed(p.get_transform()).to_polygons(closed_only=False)
                fil.append(dict(kind=type(p).__name__, zorder=float(p.get_zorder()), polys=[[[float(x) / dpi, float(y) / dpi] for x, y in poly] for poly in polys]))
            except Exception as e:
                fil.append(dict(kind=type(p).__name__, error=str(e)))
        self.m["fills"] = fil
        # E-111: record drawn lines (sheet inches) with their class for check D16
        for _l in ax.lines[n_tb:]:
            if _l.get_gid() is None: _l.set_gid("titleblock")
        lns = []
        for _l in ax.lines:
            try:
                xy = _l.get_transform().transform(_l.get_xydata())
                lns.append(dict(cls=_l.get_gid() or "other", lw=float(_l.get_linewidth()), ls=str(_l.get_linestyle()), zorder=float(_l.get_zorder()), color=str(matplotlib.colors.to_hex(_l.get_color())), pts=[[float(a) / dpi, float(b) / dpi] for a, b in xy]))
            except Exception as e:
                lns.append(dict(cls=_l.get_gid() or "other", error=str(e)))
        self.m["drawn_lines"] = lns
        for a, rec in self._t:
            bb = a.get_window_extent(r); rec["bbox"] = [bb.x0 / dpi, bb.y0 / dpi, bb.x1 / dpi, bb.y1 / dpi]; self.m["texts"].append(rec)
        self.fig.savefig(path + ".png", dpi=150); self.fig.savefig(path + ".pdf")
        if os.environ.get("M2T_INK"): self._ink_layers(path)
        plt.close(self.fig)
        return self.m

    def _ink_layers(self, path, dpi=300):
        """E-119 (OI-215): after the sheet is saved, render text ink alone and line/shape ink alone at print resolution, for check D20.
        Fills are painted white in the line layer, so they still hide what they cover; text bbox patches (HOLD labels) stay with their text."""
        import matplotlib.text as _mt
        ax = self.ax; d = os.path.join(os.path.dirname(path), "ink"); os.makedirs(d, exist_ok=True); stem = os.path.join(d, os.path.basename(path))
        arts = [c for c in ax.get_children() if c is not ax.patch]
        is_text = lambda c: isinstance(c, _mt.Text) and not (isinstance(c, _mt.Annotation) and c.get_text() == "")
        vis = {c: c.get_visible() for c in arts}; fcs = {}
        try:
            for c in arts: c.set_visible(vis[c] and is_text(c))
            self.fig.savefig(stem + "_ink_text.png", dpi=dpi)
            for c in arts:
                c.set_visible(vis[c] and not is_text(c))
                if hasattr(c, "get_fill") and hasattr(c, "set_facecolor") and c.get_fill() and float(c.get_facecolor()[3]) > 0:
                    fcs[c] = c.get_facecolor(); c.set_facecolor((1, 1, 1, 1))
            self.fig.savefig(stem + "_ink_line.png", dpi=dpi)
        finally:
            for c, v in vis.items(): c.set_visible(v)
            for c, f in fcs.items(): c.set_facecolor(f)
