"""E-569 A3: depth of the coils in the cooler's case. AI safety gate not yet passed; human review required (DR-25)."""
import json
I={k:v["v"] for k,v in json.load(open("inputs_E569_A3.json")).items() if k!="_about"}; F=I["face_m"][0]*I["face_m"][1]; d=lambda kW,dT,U=I["U"],a=I["fin_m2_m3"]:kW*1000/(U*dT)/a/F
m,e=d(I["peak_kW"],I["dT_main_K"]),d(I["survival_kW"],I["dT_em_K"]); tot=m+e+I["fans_m"]; lo=d(I["peak_kW"],I["dT_main_K"],25,300)+d(I["survival_kW"],I["dT_em_K"],25,300)+I["fans_m"]
R=dict(main_coils_m=round(m,3),emergency_coil_m=round(e,3),fans_m=I["fans_m"],together_m=round(tot,3),case_m=I["case_m"][2],ok=tot<I["case_m"][2],at_the_poor_end_of_the_textbook_ranges_m=round(lo,2)); json.dump(R,open("cooler569.json","w"),indent=1); print(R)
