"""Static estimates for screening only. Run after build. No measured material limits."""
from gears import *
import csv
from collections import Counter
def write(name,rows):
    with (root/name).open('w',newline='',encoding='utf-8') as f:csv.writer(f).writerows(rows)
bom=list(csv.DictReader(open(root/'BOM.csv')))
buy=Counter()
for line in bom:
    if line['Route']=='buy':buy[line['Specification']]+=int(line['Qty'])
write('stock.csv',[('Order specification','Quantity')]+sorted(buy.items()))
write('prints.csv',[('STL file','Copies','Notes')]+[(r['ID']+'.stl',r['Qty'],r['Specification']) for r in bom if r['Route']=='print'])
motion=list(csv.DictReader(open(root/'placement.csv')))
def part(name):return [v for v in motion if v['ID']==name]
def rate(name,field='spin'):return float(part(name)[0][field])
speed=1
E=4500/(2*(1-.38**2))
out=[];checks=[];tip=0
for i,(tag,s,p,N,m,w,z) in enumerate(stages):
    k=ratios[i];r=s+2*p;after=ratio/np.prod(ratios[:i+1]);b=w-1.4;alpha=pressure(m)
    sun='A_carrier' if i else tag+'_sun'
    assert abs(rate(sun)-speed)<1e-8 and rate(tag+'_ring')==0
    carrier=rate(tag+'_carrier')
    assert abs((rate(sun)-carrier)*s-(carrier)*r)<1e-7
    assert abs((rate(tag+'_planet')-carrier)*p+(speed-carrier)*s)<1e-7
    assert abs(rate(tag+'_planet','orbit')-carrier)<1e-7
    checks.append(f'{tag} sun {s}, planet {p}, fixed ring {r}, counts {N}, module {m:.2f}, face {b:.1f} mm, stage {k}:1')
    checks.append(f'Per motor revolution: sun {speed:g}, carrier {carrier:g}, planet spin {rate(tag+"_planet"):.6f}.')
    tip+=550*lash/((s+p)*m/2*after)
    cr=sum(( ((n/2+(.8 if n==12 else .88))**2-(n/2*cos(alpha))**2)**.5-n/2*sin(alpha)) for n in [s,p])/(pi*cos(alpha))
    checks.append(f'Nominal external pitch contact ratio {cr:.3f}, ignores fillets and tolerances.')
    # Nominal sun root section at base circle, with radial extension to root.
    rb=m*s/2*cos(alpha);rootR=m*(s/2-1.16);tipR=m*(s/2+(.80 if s==12 else .88))
    chord=2*rootR*sin(pi/(2*s)+inv(alpha)-lash/(2*m*s))
    checks.append(f'Sun simplified root chord {chord:.3f} mm, full tooth lever {tipR-rootR:.3f} mm.')
    speed=carrier
    for T in [14.5,22]:
        tin=T/after/(.85**(len(stages)-i)*k)
        for count in [N,2,1]:
            ft=1000*tin/(m*s/2)/count
            normal=ft/cos(alpha)
            req=sin(alpha)*m/2/(1/s+1/p)
            press=(normal*E/(pi*b*req))**.5
            bend=(2*normal)*(w+5)/4*32/(pi*8**3)
            for share in [1,.7]:
                # Cantilever tooth, point on tip, one pair. No empirical stress concentration.
                rootstress=6*ft*(tipR-rootR)/(b*share*chord**2)
                socket=normal/(8*4.5)
                sag=2*normal*(w+5)**3/(48*200000*(pi*8**4/64))
                out.append([tag,T,count,share,round(tin,3),round(ft,1)]+[round(press*(mod/4500/share)**.5,2) for mod in [4500,5136.7,3990.8]]+[round(rootstress,2),round(bend,2),round(sag,4),round(socket,2)])
assert abs(speed*ratio-1)<1e-8
checks.append(f'Mesh lash only at 550 mm radius: {tip:.2f} mm. Excludes load deflection and all interfaces.')
checks.append(f'{ratio} input turns = one forward output turn. Kinematic check only.')
for gap in [.04,.08,.16]:
    checks.append(f'Drive width gap {gap:.2f}, centred free reversal {gap*550/23.5:.2f} mm at 550 mm, linearized.')
    checks.append(f'Two loaded lugs, nominal face pressure at 22 Nm {22000/(2*18*10*6.5):.2f} MPa. Root nominal average shear {22000/(2*18*10*10):.2f} MPa.')
write('inspection/loads.csv',[['stage','output_Nm','active_planets','effective_width_fraction','stage_input_Nm','tangential_N_each','contact_ref4500_MPa','contact_dry_MPa','contact_wet_MPa','simple_sun_root_MPa','pin_bending_MPa','pin_midpoint_mm','one_socket_MPa']]+out)
write('inspection/motor.csv',[['output_Nm','efficiency_assumed','motor_Nm_before_accel','motor_Nm_with_25pct_allowance']]+[[t,k,round(t/40/k,4),round(1.25*t/40/k,4)] for t in [13.49,14.5,22] for k in [.60,.7225,.834,.90]])
(root/'inspection'/'motion.txt').write_text('\n'.join(checks)+'\n')
print(*checks,sep='\n')
