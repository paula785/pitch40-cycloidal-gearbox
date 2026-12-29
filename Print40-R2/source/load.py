"""Pitch point, quasi-static sizing screen. No rated properties inferred."""
from gears import *
import csv
E=4500/(2*(1-.38**2))   # identical polymer tooth pair, MPa
rows=[]
tip=0.
for i,(tag,s,p,N,m,w,z) in enumerate(stages):
    r=s+2*p
    after=[12,4,1][i]
    R=m*(s+p)/2
    tip+=550*lash/R/after
    for T in [14.5,22]:
        # Model each sun at 85% isolated stage efficiency. Use tangential force
        # on the driving pinion as the input for all the estimates below.
        Tin=T/after/(.85**(3-i)*(1+r/s))
        for k in [N,2,1]:
            ft=1000*Tin/(m*s/2)/k
            fn=ft/cos(alpha)
            req=sin(alpha)*m/2/(1/s+1/p)
            pressure=np.sqrt(fn*E/(pi*(w-1.2)*req))
            d=[5,5,8][i]
            L=w+5
            fpin=2*fn
            bend=fpin*L/4*32/(pi*d**3)
            defl=fpin*L**3/(48*205000*pi*d**4/64)
            rows.append([tag,T,k,round(Tin,3),round(ft,2),round(fn,2),round(pressure,2),round(pressure/np.sqrt(.7),2),round(bend,2),round(1000*defl,2)])
with (root/'inspection'/'loads.csv').open('w',newline='') as f:
    csv.writer(f).writerows([['stage','joint_Nm','active_planets','stage_input_Nm','tangential_N','sun_normal_N','pitch_MPa','70pct_width_MPa','pin_bend_MPa','pin_deflection_um']]+rows)
print('Idealized mesh-only lost motion at 550 mm',tip)
print('5 kg uniform arm',5*9.81*.275)
for r in rows:print(*r)

