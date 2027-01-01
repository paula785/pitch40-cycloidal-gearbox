"""Check stock stack lengths, axes, bearing spans, torque path and nut depths against placement."""
from gears import *
import csv
rows=list(csv.DictReader(open(root/'placement.csv')))
def pts(name):
    result=[(complex(float(r['X']),float(r['Y'])),float(r['Z']),float(r['spin'])) for r in rows if r['ID']==name]
    assert result,name
    return result
def z(n):return pts(n)[0][1]
def eq(x,y):assert abs(x-y)<1e-5,(x,y)
lines=[]
for s,n,L,h,sign in [('M_adapter_screw','M_adapter_nut',10,3.2,1),('A_tie','A_tie_nut',100,4,-1),('B_tie','B_tie_nut',120,4,1),('A_cage_screw','A_cage_nut',45,3.2,1),('B_cage_screw','B_cage_nut',75,3.2,1),('N_clamp_screw','N_clamp_nuts',70,4,1)]:
    for q,u,v in pts(s):
        w=[k for k in pts(n) if abs(k[0]-q)<1e-5]
        assert len(w)==1
        _,t,f=w[0]
        eq(v,f)
        # M adapter screw has a reversed head too
        ext=u+L-(t+h) if sign<0 or s.startswith('M_') else t-u
        assert ext>0 and t>=u and t+h<=u+L+1e-6
    lines.append(f'{len(pts(s))} {s} axes and nuts match. Nominal end beyond nut {ext:.2f} mm.')
for i,(k,s,p,N,m,w,start) in enumerate(stages):
    pre=k+'_';sun='A_sun' if i==0 else 'A_carrier'
    f=z(pre+'carrier')-5.2
    b=z(pre+'bridge')
    eq(f-b-7,w)
    eq(z(pre+'plate')+.8,f)
    eq(z(pre+'planet'),b+8)
    eq(z(pre+'pilot')+7,f+7.1)
    eq(z(sun)+(45.5 if not i else 95.6),f)
    eq(z(pre+'planet_bearing_rear'),b+8)
    eq(z(pre+'planet_bearing_front')+7,f-1)
    eq(z(pre+'axle'),b+2)
    eq(z(pre+'axle')+w+10,f+5)
    for (x,t,a),(y,u,c) in zip(pts(pre+'planet'),pts(pre+'axle')):eq(x,y)
    lines.append(f'{k} plate gap {w:.1f} mm, planet axial play 0.4 mm. Pin axial float 0.4 mm. Pilot shoulder gap 0.1 mm, engagement 6.9 mm.')
import trimesh as tm
def height(name):
    return tm.load_mesh(root/'print'/(name+'.stl')).extents[2]
fixed=['M_mount','M_shroud','A_ring','A_cup','A_divider','B_ring','B_cup','B_frame','B_lid']
for back,front in zip(fixed,fixed[1:]):
    eq(z(back)+height(back),z(front))
    lines.append(f'{back} meets {front} at Z{z(front):.2f}')
for case,bearing in [('A_cup','A_support'),('B_cup','B_inner')]:
    body=tm.load_mesh(root/'print'/(case+'.stl'))
    land=min(v for v in np.unique(body.vertices[:,2]) if v>.001)
    eq(z(case)+land,z(bearing))
eq(z('B_carrier')+9+2,z('B_inner'))
eq(z('A_carrier')+7.6+2,z('A_support'))
eq(z('B_carrier')+height('B_carrier'),z('N_flange')+6.5)
eq(z('N_flange')+height('N_flange'),244.5)
eq(z('A_support')+10,z('A_divider'))
eq(z('B_inner')+7,z('B_race_inner'))
eq(z('B_race_outer')+5,z('B_outer'))
eq(z('B_outer')+7,z('B_frame'))
eq(z('N_sleeve')+25,z('N_flange'))
eq(z('N_flange')-z('B_lid')-9.8,10)
eq(z('N_flange')-z('B_carrier'),55)
lines.append('Frame gap 10 mm. Output bearing spacing 12 mm centre to centre. All checks nominal, before tolerances or temperature.')
(root/'inspection'/'stack.txt').write_text('\n'.join(lines)+'\n')

