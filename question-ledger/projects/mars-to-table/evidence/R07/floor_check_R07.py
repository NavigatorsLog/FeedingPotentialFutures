"""R-07 side check [CL], not a DeepSeek finding. Time for a hole to bring a volume from cabin pressure down to a low-oxygen floor.
Assumptions (stated, not taken from the sheet, which gives no floor value): air-like gas, gamma 1.4, R 287 J/kg/K, 295 K held constant,
choked flow through a sharp hole with discharge coefficient 0.6, no make-up gas, oxygen fraction fixed. Cabin 56.5 kPa (case A).
Floor options: inspired PO2 127 mmHg (NASA-STD-3001 floor named on D-612) at 34% O2, or at 36% O2 (if make-up raises the fraction to the material limit)."""
import math,json
g,R,T,Cd,P0=1.4,287.0,295.0,0.6,56.5e3
k=math.sqrt(g/(R*T))*(2/(g+1))**((g+1)/(2*(g-1)))
def floor_kpa(f): return (127/f+47)*0.133322
out={}
for f in (0.34,0.36):
    Pf=floor_kpa(f)*1e3
    for d_mm in (10,25,100):
        A=math.pi*(d_mm/2000)**2
        for V in (1000,5000,78):
            m0=P0/(R*T)*V; tau=m0/(Cd*A*P0*k)
            out[f"{int(f*100)}%_{d_mm}mm_{V}m3"]=round(tau*math.log(P0/Pf)/60,2)
    out[f"floor_kPa_{int(f*100)}%"]=round(Pf/1e3,2)
sheet={"10mm":[440,2250,34],"25mm":[70,360,5.5],"100mm":[4.5,22,0.35]}
P_needed=P0*math.exp(-440*60/((P0/(R*T)*1000)/(Cd*math.pi*0.005**2*P0*k)))
out["floor_kPa_that_reproduces_440_min"]=round(P_needed/1e3,1)
out["sheet_minutes"]=sheet
print(json.dumps(out,indent=1)); json.dump(out,open('floor_check_R07.json','w'),indent=1)
