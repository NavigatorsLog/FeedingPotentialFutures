"""E243 independent blind calculation. Inputs only from agent_prompt_E243.md.
Assumption A (primary): room total pressure held at 56.5 kPa after release
(PB used in PIO2 stays 56.5 kPa); release only dilutes O2 fraction by mole count.
Alternate B (reported under _alternates): fixed volume at 295 K, pressure rises
by added moles, PIO2 uses the raised PB.
"""
import json, math

R = 8.314; M_N2 = 0.028; MMHG = 133.322
P = 56500.0; F0 = 0.34; T_AIR = 295.0; V = 251.4
M_HALF = 0.32; N_HALF_LOOPS = 2; T_N2 = 275.0
SAT = 47.0

PB = P / MMHG                      # room PB, mmHg
def pio2(pb_mmhg, f): return (pb_mmhg - SAT) * f

# Step 1
n_air = P * V / (R * T_AIR)
n_n2_half = M_HALF / M_N2
n_n2 = N_HALF_LOOPS * n_n2_half
d = n_air / (n_air + n_n2)          # dilution ratio
f_after = F0 * d
pio2_before = pio2(PB, F0)
pio2_after = pio2(PB, f_after)

# Step 2: (PB-47)*f0*d >= 122
min_f0 = 122.0 / ((PB - SAT) * d)

# Step 3: one half loop puff
v_n2 = n_n2_half * R * T_N2 / P
def mix(target):
    ft = target / (PB - SAT)        # required mixture O2 fraction
    if ft >= F0:
        return None, None
    total = F0 * v_n2 / (F0 - ft)   # Va + Vn2 where F0*Va/(Va+Vn2)=ft
    r = (3.0 * total / (2.0 * math.pi)) ** (1.0 / 3.0)  # half sphere
    return total, r
res3 = {t: mix(t) for t in (127.0, 122.0, 79.0)}

# Step 4: air-equivalent altitude
def alt(p):
    pb_mmhg = p / 0.2095 + SAT
    pb_pa = pb_mmhg * MMHG
    return 44330.8 * (1.0 - (pb_pa / 101325.0) ** (1.0 / 5.25588))

# Step 5
sealevel = (760.0 - SAT) * 0.21

# Alternate B: fixed volume, 295 K, pressure rises
PB_B = (n_air + n_n2) * R * T_AIR / V / MMHG
pio2_after_B = pio2(PB_B, f_after)
min_f0_B = 122.0 / ((PB_B - SAT) * d)

out = {
    "room_o2_pct_after": 100 * f_after,
    "pio2_before": pio2_before,
    "pio2_after": pio2_after,
    "min_start_o2_pct": 100 * min_f0,
    "n2_m3_half_loop": v_n2,
    "radius_m_127": res3[127.0][1],
    "radius_m_122": res3[122.0][1],
    "radius_m_79": res3[79.0][1],
    "total_m3_127": res3[127.0][0],
    "total_m3_122": res3[122.0][0],
    "total_m3_79": res3[79.0][0],
    "alt_m_cabin": alt(pio2_before),
    "alt_m_room_after": alt(pio2_after),
    "alt_m_127": alt(127.0),
    "alt_m_122": alt(122.0),
    "alt_m_79": alt(79.0),
    "sealevel_check": sealevel,
    "_assumptions": "PB held at 56.5 kPa after release (primary). Intermediates: "
        f"n_air={n_air!r} mol, n_N2_total={n_n2!r} mol, dilution={d!r}, PB_mmHg={PB!r}",
    "_alternates": {
        "fixed_volume_pressure_rise_PB_mmHg": PB_B,
        "pio2_after": pio2_after_B,
        "alt_m_room_after": alt(pio2_after_B),
        "min_start_o2_pct": 100 * min_f0_B,
    },
}
with open("/home/claude/m2t_research/E243/work/independent_E243.json", "w") as fh:
    json.dump(out, fh, indent=2)
print(json.dumps(out, indent=2))
