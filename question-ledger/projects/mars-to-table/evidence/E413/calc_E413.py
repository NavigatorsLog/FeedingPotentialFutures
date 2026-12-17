import json, math
I = {k: v["v"] for k, v in json.load(open("inputs_E413.json")).items()}
t, sh, ex = I["days"]; r = I["rate_tray_day"]
harv = r*(t+sh); harv_ext = r*(t+sh+ex)
grow_max = min(85, harv_ext); trays = math.ceil(grow_max*(1+I["spare"]))
area = trays*I["tray_area_m2"]; ppf = I["ppfd"]*area/I["light_loss"]
nb, tb, _ = I["burst_days_trays_hold"]
o = {"TP30": {"test_trays": t*r, "burst_trays": nb*tb, "other_days_trays": t*r-nb*tb, "other_days": t-nb,
  "days_with_1": t*r-nb*tb, "days_with_0": (t-nb)-(t*r-nb*tb), "harvested": harv, "harvested_ext": harv_ext,
  "supply_trays": trays, "supply_area_m2": round(area, 2), "supply_ppf_umol_s": round(ppf),
  "fixtures": {"A_1700": math.ceil(ppf/1700), "B_850": math.ceil(ppf/850), "C_560": math.ceil(ppf/560)},
  "supply_channels": trays*I["sp_tray"][0], "supply_plants": trays*I["sp_tray"][1],
  "slips": math.ceil(trays*I["sp_tray"][1]*(1+I["supply_trays_per_tank_slip_spare"][1])),
  "supply_tanks": math.ceil(trays/I["supply_trays_per_tank_slip_spare"][0]),
  "supply_water_L_day": round(trays*I["sp_tray"][0]*I["water_L_day_channel"]),
  "pump_L_h_per_tank_at_1Lmin": I["supply_trays_per_tank_slip_spare"][0]*I["sp_tray"][0]*60},
 "TP31": {"dividers": I["tp31_dividers"][0]*I["tp31_dividers"][1], "dividers_ext": I["tp31_dividers"][0]*I["tp31_dividers"][2],
  "score_sheets": I["tp31_tasting"][0]*I["tp31_tasting"][1]}}
json.dump(o, open("calc_E413.json", "w"), indent=1); print(json.dumps(o, indent=1))
