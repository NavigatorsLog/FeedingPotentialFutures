import json,sys,copy
e=json.load(open(sys.argv[1])); i=json.load(open(sys.argv[2]))
m={"room_o2_pct_after":e["R1"]["o2_pct"],"pio2_before":e["R1"]["pio2_nominal"],"pio2_after":e["R1"]["pio2"],
 "min_start_o2_pct":e["R2_min_start_O2_pct"],"n2_m3_half_loop":e["R3_N2_volume_m3_half_loop"]}
for t,k in (("127.0","127"),("122.0","122"),("79.0","79")):
    m["radius_m_"+k]=e["R3"][t]["hemisphere_radius_m"]; m["total_m3_"+k]=e["R3"][t]["total_m3"]
for a,b in (("cabin","cabin"),("room_after","room_after"),("127","127"),("122","122"),("79","79")):
    m["alt_m_"+b]=e["equivalent_altitude_m"][a]
def agree(k,x,y):
    if k=="room_o2_pct_after": return abs(x-y)<=0.005
    if k.startswith("radius"): return abs(x-y)<=0.02 and abs(x-y)<=0.005*abs(x) or abs(x-y)<=0.005*abs(x)
    return abs(x-y)<=0.005*abs(x)
rows={k:dict(e242=m[k],indep=i.get(k),agree=(i.get(k) is not None and agree(k,m[k],i[k]))) for k in m}
print(json.dumps(dict(rows=rows,all_agree=all(r["agree"] for r in rows.values()),sealevel=i.get("sealevel_check")),indent=1))
