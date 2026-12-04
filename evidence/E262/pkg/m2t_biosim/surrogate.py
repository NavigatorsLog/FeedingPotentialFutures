"""Hourly surrogate of the Mars to Table food system using BioSim's crop-stress rules.

Crop stress follows BioSim's Plant.java: each cohort (BioSim shelf) has a light buffer of 150 hours of need;
each hour the light deficit is taken, the kill risk is the S-curve 1/(1+exp(6 ln10 (C-x)/C)) of the missing
amount x against capacity C, then 0.5% of capacity is recovered. The surrogate applies the expected value of
the risk to the cohort's surviving fraction instead of a random draw, and uses the instantaneous deficit
(BioSim averages PPF over the plant's life, which makes deficits smaller) [CL].
"""
import math

LIGHT_TILL_DEAD = 150.0
LIGHT_RECOVERY_RATE = 0.005
WATER_TILL_DEAD = 200.0
WATER_RECOVERY_RATE = 0.005


def s_curve(x, c):
    e = (6 * math.log(10) / c) * (c - x)
    if e > 700: return 0.0
    return 1.0 / (1.0 + math.exp(e))


def _active(intervals, t):
    for iv in intervals:
        if iv[0] <= t < iv[1]: return iv
    return None


class FoodSystemModel:
    def __init__(self, P, scenario, earth_initial_kcal=None, reservoir_L_per_m2=20.0, grown_cap_days=60.0):
        self.P = P; self.S = scenario; self.D_h = int(round(P["mission_days"] * 24))
        self.earth0 = earth_initial_kcal; self.res_L_m2 = reservoir_L_per_m2; self.cap = grown_cap_days * P["grown_kcal_d_steady"]
        self.cohorts = []
        for c, cp in P["crops"].items():
            n = math.ceil(cp["cycle_d"] / 7)
            for k in range(n):
                self.cohorts.append(dict(crop=c, area=cp["area_m2"] / n, kw=cp["lighting_kW"] / n, tr=cp["transp_kg_d"] / n,
                                         yield_kcal=cp["kcal_d"] * cp["cycle_d"] / n, L_h=cp["cycle_d"] * 24,
                                         sow_h=7 * 24 * k, planted=False, prog=0.0, alive=1.0, miss=0.0))

    def lit(self, t):
        iv = _active(self.S["lighting"], t)
        return iv[2] if iv else 1.0

    def crew(self, t):
        iv = _active(self.S["crew"], t)
        return iv[2] if iv else self.P["crew"]

    def demand_h(self, t):
        n = self.crew(t); base = self.P["base_kcal_pp_d"]; eva = self.S["eva_per_14_sols_hours"] * self.P["eva_kcal_per_h"] / 14
        iv = _active(self.S["metabolic"], t); m, extra = (iv[2], iv[3]) if iv else (1.0, 0.0)
        return (n * (base * m + eva) + extra) / 24

    def run(self):
        P = self.P; grown_store = 0.0; earth_used = 0.0; grown_eaten = 0.0; demand_tot = 0.0; unmet = 0.0; wasted = 0.0
        lit_area0 = sum(c["area"] for c in self.cohorts); res0 = self.res_L_m2 * P["lit_area_m2"]; res = res0
        res_min = res0; galley_short = 0.0; light_kWh = 0.0; dead_area_peak = 0.0; harvested = 0.0
        earth = self.earth0 if self.earth0 is not None else float("inf"); earth_min = earth
        mush_start = P["mushroom_start_d"] * 24; daily = []
        for t in range(self.D_h):
            f = self.lit(t); water_cut = _active(self.S["makeup_water"], t) is not None
            for c in self.cohorts:
                if not c["planted"]:
                    if t >= c["sow_h"] and t + c["L_h"] <= self.D_h: c.update(planted=True, prog=0.0, alive=1.0, miss=0.0)
                    else: continue
                # BioSim order: take deficit, risk check, recover
                c["miss"] += (1.0 - f)
                C = LIGHT_TILL_DEAD
                risk = s_curve(c["miss"], C) if t - c["sow_h"] > 1 else 0.0
                c["alive"] *= (1.0 - risk)
                c["miss"] = max(0.0, c["miss"] - LIGHT_RECOVERY_RATE * C)
                c["prog"] += f
                light_kWh += c["kw"] * f
                if c["prog"] >= c["L_h"]:
                    y = c["yield_kcal"] * c["alive"]; grown_store += y; harvested += y
                    c["sow_h"] = t + 1; c["planted"] = False
            if t >= mush_start: grown_store += P["mushroom_kcal_d"] / 24 * self.lit_independent()
            if grown_store > self.cap: wasted += grown_store - self.cap; grown_store = self.cap
            d = self.demand_h(t); demand_tot += d
            g = min(grown_store, d); grown_store -= g; grown_eaten += g
            e = d - g
            take = min(e, max(0.0, earth)); earth -= take; earth_used += e; unmet += e - take
            earth_min = min(earth_min, earth)
            # water: closed loop; net make-up from the reservoir only when supply is cut
            frac_planted = sum(c["area"] for c in self.cohorts if c["planted"]) / lit_area0
            if water_cut:
                res -= P["net_makeup_kg_d"] * frac_planted / 24; galley_short += P["galley_water_kg_d"] / 24
            else:
                res = min(res0, res + P["net_makeup_kg_d"] / 24 * 5)  # refill when supply returns [CL]
            res_min = min(res_min, res)
            if t % 24 == 0:
                dead = sum(c["area"] * (1 - c["alive"]) for c in self.cohorts if c["planted"]) / lit_area0
                dead_area_peak = max(dead_area_peak, dead)
                daily.append(dict(day=t // 24, earth_kcal=earth, grown_store_kcal=grown_store, dead_area_frac=dead, lit=f))
        return dict(grown_share=grown_eaten / demand_tot, demand_kcal=demand_tot, grown_eaten_kcal=grown_eaten, earth_used_kcal=earth_used,
                    earth_min_kcal=earth_min, earth_end_kcal=earth, unmet_kcal=unmet, grown_wasted_kcal=wasted, harvested_kcal=harvested,
                    dead_area_peak_frac=dead_area_peak, lighting_MWh=light_kWh / 1000, reservoir_min_L=res_min, reservoir_L=res0,
                    reservoir_days_without_makeup=res0 / P["net_makeup_kg_d"], galley_water_short_kg=galley_short, daily=daily)

    def lit_independent(self):
        return 1.0  # oyster mushroom needs no light (BVAD Table 4-89)


def light_death_curve(hours, lit_fraction=0.0):
    """Expected surviving fraction of one shelf after `hours` at the given lit fraction (BioSim rules)."""
    miss, alive, out = 0.0, 1.0, []
    for h in range(1, hours + 1):
        miss += 1.0 - lit_fraction
        alive *= 1.0 - s_curve(miss, LIGHT_TILL_DEAD)
        miss = max(0.0, miss - LIGHT_RECOVERY_RATE * LIGHT_TILL_DEAD)
        out.append(alive)
    return out
