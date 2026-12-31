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
    k=ratios[i];r=s+2*p;after=ratio/np.prod(ratios[:i+1]);b=w-2.4
    sun='A_carrier' if i and model=='Core40' else tag+'_sun'
    assert abs(rate(sun)-speed)<1e-8 and rate(tag+'_ring')==0
    carrier=rate(tag+'_carrier')
    assert abs((rate(sun)-carrier)*s-(carrier)*r)<1e-7
    assert abs((rate(tag+'_planet')-carrier)*p+(speed-carrier)*s)<1e-7
    assert abs(rate(tag+'_planet','orbit')-carrier)<1e-7
    checks.append(f'{tag} sun {s}, planet {p}, fixed ring {r}, counts {N}, module {m:.2f}, face {b:.1f} mm, stage {k}:1')
    checks.append(f'Per motor revolution: sun {speed:g}, carrier {carrier:g}, planet spin {rate(tag+"_planet"):.6f}.')
    tip+=550*lash/((s+p)*m/2*after)
    cr=sum(( ((n/2+.88)**2-(n/2*cos(alpha))**2)**.5-n/2*sin(alpha)) for n in [s,p])/(pi*cos(alpha))
    checks.append(f'Nominal external pitch contact ratio {cr:.3f}, ignores fillets and tolerances.')
    speed=carrier
    for T in [14.5,22]:
        tin=T/after/(.85**(len(stages)-i)*k)
        for count in [N,2,1]:
            ft=1000*tin/(m*s/2)/count
            normal=ft/cos(alpha)
            req=sin(alpha)*m/2/(1/s+1/p)
            press=(normal*E/(pi*b*req))**.5
            bend=(2*normal)*(w+8)/4*32/(pi*8**3)
            for share in [1,.7]:
                out.append([tag,T,count,share,round(tin,3),round(ft,1),round(press/share**.5,2),round(bend,2)])
assert abs(speed*ratio-1)<1e-8
checks.append(f'Mesh lash only, 550 mm radius: {tip:.2f} mm. Excludes load deflection and all interfaces.')
checks.append(f'{ratio} input turns = one output turn. Geometric check only.')
if model=='Duo40':
    assert abs(rate('A_flange')-rate('B_sun'))<1e-8
    assert abs(rate('A_flange','Z')+23-rate('B_sun','Z'))<1e-8
    assert abs(rate('A_lid','Z')+9-rate('B_join_shell','Z'))<1e-8
    assert abs(rate('B_join_shell','Z')+46-rate('B_ring','Z'))<1e-8
    assert rate('B_join_shell')==0
    for screw,nut,offset in [('B_drive_screw','A_flange_nut',6),('B_tie','B_case_nut',6)]:
        for a in part(screw):
            match=[b for b in part(nut) if (b['X'],b['Y'])==(a['X'],a['Y'])]
            assert len(match)==1 and 0<=float(match[0]['Z'])-float(a['Z'])<=2
    checks.append('Joint: four flange bolt axes match at PCD68, eight shell axes at PCD144. Mating faces coplanar at Z185.5. Housing Z151.5 to Z197.5.')
    for f in sorted((root/'print').glob('*.stl')):
        if f.stem in ['B_join_shell','B_join_shell_index','B_lid','B_tie_pad']:continue
        q=base/('Unit8' if f.name.startswith('B_') else 'Unit5')/'print'/('A_'+f.name[2:] if f.name.startswith('B_') else f.name)
        assert q.read_bytes()==f.read_bytes(),f
    checks.append('All shared printed parts byte-identical with Unit5 or Unit8. See conversion list in ASSEMBLY.md.')
write('inspection/loads.csv',[['stage','output_Nm','active_planets','effective_width_fraction','stage_input_Nm','tangential_N_each','pitch_contact_MPa','axle_bending_MPa']]+out)
(root/'inspection'/'motion.txt').write_text('\n'.join(checks)+'\n')
print(*checks,sep='\n')
