"""REQ-015 benchmark scenarios as data. Times in hours (BioSim ticks, tickLength = 1 h).

Each scenario has:
  name, description
  lighting: list of (start_h, end_h, lit_fraction)          power outage (lighting shed first)
  makeup_water: list of (start_h, end_h)                     make-up supply off; crew and crops keep asking
  crew: list of (start_h, end_h, n_crew)                     crew size change
  metabolic: list of (start_h, end_h, base_multiplier, extra_kcal_per_day_total)
  eva_per_14_sols_hours: EVA hours per person per 14 sols (menu v2 baseline 8)
"""
DAY = 24


def _base(name, desc):
    return dict(name=name, description=desc, lighting=[], makeup_water=[], crew=[], metabolic=[], eva_per_14_sols_hours=8)


def build(start_day=200):
    s0 = start_day * DAY
    S = [_base("B0_nominal", "Nominal A1 run, 513.75 days")]
    for d in (1, 3, 7, 14, 21):
        x = _base(f"B1_lights_off_{d}d", f"Lighting off for {d} days from day {start_day}; non-lighting loads on backup")
        x["lighting"] = [(s0, s0 + d * DAY, 0.0)]; S.append(x)
    x = _base("B1_intermittent_14d", f"Lighting off 12 h per day for 14 days from day {start_day}")
    x["lighting"] = [(s0 + k * DAY + 12, s0 + (k + 1) * DAY, 0.0) for k in range(14)]; S.append(x)
    for d in (7, 30, 90):
        x = _base(f"B2_no_water_{d}d", f"Make-up water supply off for {d} days from day {start_day}; crew and crops live on the stores")
        x["makeup_water"] = [(s0, s0 + d * DAY)]; S.append(x)
    x = _base("B3_plus3_100d", "Crew 15 to 18 for 100 days"); x["crew"] = [(s0, s0 + 100 * DAY, 18)]; S.append(x)
    x = _base("B3_minus3_100d", "Crew 15 to 12 for 100 days"); x["crew"] = [(s0, s0 + 100 * DAY, 12)]; S.append(x)
    x = _base("B3_plus3_to_end", "Crew 15 to 18 from day 200 to the end"); x["crew"] = [(s0, 10 ** 9, 18)]; S.append(x)
    x = _base("B4_eva_doubled", "Four 4 h EVAs per 14 sols per person for the whole stay"); x["eva_per_14_sols_hours"] = 16; S.append(x)
    x = _base("B4_metabolic_plus10_100d", "+10% base energy for all crew for 100 days"); x["metabolic"] = [(s0, s0 + 100 * DAY, 1.10, 0.0)]; S.append(x)
    x = _base("B4_eva_campaign_30d", "4 crew on 4 h EVA every sol for 30 days"); x["metabolic"] = [(s0, s0 + 30 * DAY, 1.0, 4 * 4 * 200.0)]; S.append(x)
    return S
