import json, math
I = {k: v["v"] for k, v in json.load(open("inputs_E412.json")).items()}
C = I["choices"]; o = {}
# ---- TP-31
pairs, ext = I["tp31_pairs_ext"]; ch = 2*pairs; ch_ext = 2*ext
w, d = I["sp_channels_per_tray_width_depth_m"][1:]; L = I["tray_footprint_m"][1]
plants_ch = I["sp_plants_per_tray_spacing_m"][0] // I["sp_channels_per_tray_width_depth_m"][0]
pitch = I["tray_footprint_m"][0] / 2
area_ch = pitch * L
mol, h = I["sp_light"]; ppfd = mol*1e6/(h*3600)
canopy = ch*area_ch; canopy_ext = (ch+ch_ext)*area_ch
ppf_need = ppfd*canopy/C["light_loss"]; ppf_need_ext = ppfd*canopy_ext/C["light_loss"]
tr = I["transpiration_kg_day_area"]; et = tr[0]/tr[1]*area_ch
cyc = I["sp_cycle_days"]
makeup = et*cyc*ch; sol_total = C["tank_L"]*ch + makeup
sheet = (w*L + 2*d*L + 2*w*d + w*L)*(1+C["waste"])
hoag = {k: round(v/2*sol_total, 1) for k, v in I["hoagland_full_g_L"].items()}
s0, iv, stop = I["tp31_tip_start_interval_stop"]; cuts = len(range(s0, cyc-stop+1, iv))
o["TP31"] = {"channels": ch, "channels_ext": ch_ext, "plants_per_channel": plants_ch, "plants": ch*plants_ch, "plants_ext": ch_ext*plants_ch,
 "slips_with_spares": math.ceil(ch*plants_ch*(1+C["spares_slips"])), "slips_ext_with_spares": math.ceil(ch_ext*plants_ch*(1+C["spares_slips"])),
 "channel_pitch_m": pitch, "canopy_m2": round(canopy, 3), "canopy_ext_m2": round(canopy_ext, 3), "row_length_12ch_m": round(12*pitch, 2),
 "ppfd_umol": round(ppfd, 1), "fixture_ppf_needed_umol_s": round(ppf_need), "fixture_ppf_needed_ext_umol_s": round(ppf_need_ext),
 "water_use_L_day_channel": round(et, 2), "makeup_L_campaign": round(makeup), "solution_total_L": round(sol_total),
 "hdpe_sheet_m2_per_channel": round(sheet, 3), "hdpe_sheet_m2_total": round(sheet*ch, 2), "hdpe_sheet_m2_ext": round(sheet*ch_ext, 2),
 "half_hoagland_salts_kg": {k: round(v/1000, 3) for k, v in hoag.items()},
 "tip_cuts_per_channel": cuts, "tip_bags": cuts*pairs, "tip_bags_ext": cuts*ext,
 "root_bags": math.ceil((ch+I["tp31_decoy_bags"])*(1+C["spare_bags"])), "coded_labels": math.ceil((ch+I["tp31_decoy_bags"])*2*(1+C["spare_bags"])),
 "fresh_root_kg_est": round(ch*plants_ch*0.45, 1), "dry_root_kg_est": round(ch*plants_ch*0.45*C["dry_fraction"], 2),
 "drip_fall_mm": round(I["slope"]*L*1000, 1), "pump_L_h_min": I["flow_L_min"][2]*60}
# ---- TP-30
lo, hi = I["cell_tray_rate"]; dtest, dshake, dext = I["tp30_days"]
days_max = dtest+dshake+dext
o["TP30"] = {"gantry_travel_m": I["cell_area_m"], "z_travel_m": round(I["cell_heights_m"][1]-I["cell_heights_m"][2], 2),
 "payload_kg_min": I["tray_loaded_kg"]+5,
 "trays_needed": {"test_only": [math.ceil(lo*dtest), math.ceil(hi*dtest)], "with_shakedown": [math.ceil(lo*(dtest+dshake)), math.ceil(hi*(dtest+dshake))], "with_extension_max": math.ceil(hi*days_max)},
 "trays_in_rotation_for_rate_sweet_potato": [math.ceil(lo*cyc), math.ceil(hi*cyc)],
 "audit_days": math.ceil(I["tp30_audit_baseline_faults"][0]*dtest), "baseline_days": I["tp30_audit_baseline_faults"][1], "faults": I["tp30_audit_baseline_faults"][2],
 "video_TB_2cams_16h": round(2*C["op_h_day"]*days_max*C["video_GB_h"]/1000, 2), "video_TB_2cams_24h": round(2*24*days_max*C["video_GB_h"]/1000, 2)}
json.dump(o, open("parts_E412.json", "w"), indent=1); print(json.dumps(o, indent=1))
