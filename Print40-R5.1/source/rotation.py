"""Independent nominal full-turn radial envelope on exported J1 hardware meshes."""
from gears import root
import csv, math, trimesh as tm, numpy as np
from functools import lru_cache
from shapely.geometry import LineString, Point
rows=list(csv.DictReader(open(root/'placement.csv')))
@lru_cache(None)
def body(k): return tm.load_mesh(root/'_mesh'/(k+'.stl'))
def place(row):
    k=row['ID'];m=body(k).copy()
    m.apply_translation([float(row[c]) for c in 'XYZ'])
    return m
def chosen(r):
    return float(r['Z'])>=203 and r['ID'].startswith(('J_','N_flange','E_'))
moving=[r for r in rows if chosen(r) and float(r['spin'])]
fixed=[r for r in rows if chosen(r) and not float(r['spin'])]
# All fixed cross-sections are constant between vertex planes. For each slice,
# rotating OUTER bound is an exact maximum over vertices of the whole part.
# Translation-only installation for J/E. No tilted geometry is allowed.
out=[['rotor','stationary','z_low','z_high','conservative_radial_gap_mm']]
for r in moving:
    a=place(r);R=np.linalg.norm(a.vertices[:,:2],axis=1).max()
    for u in fixed:
        b=place(u)
        z0=max(a.bounds[0,2],b.bounds[0,2]);z1=min(a.bounds[1,2],b.bounds[1,2])
        if z1-z0<.0001:continue
        heights=sorted({z0,z1,*[h for h in b.vertices[:,2].round(5) if z0<h<z1]})
        for lo,hi in zip(heights,heights[1:]):
            if hi-lo<.0001:continue
            section=b.section([0,0,1],[0,0,(lo+hi)/2])
            d=min(LineString(v[:,:2]).distance(Point(0,0)) for v in section.discrete)
            gap=d-R
            if r['ID']=='J_shaft' and u['ID']=='J_6002':
                assert -.01<gap<.01
                continue
            out.append([r['ID'],u['ID'],round(lo,4),round(hi,4),round(gap,4)])
            assert gap>.05,out[-1]
def z(k):return place(next(r for r in rows if r['ID']==k)).bounds[:,2]
checks={'chip to magnet':z('E_AS5600')[0]-z('E_magnet')[1],
        'rotor to tray':z('E_tray')[0]-z('E_rotor')[1],
        'motor shaft to sun':z('A_sun')[0]-z('J_motor_shaft')[1],
        'head to clamp':z('J_tie_0')[0]-z('J_drive_hub')[1],
        'motor rear to tie tip':z('J_tie_1')[1]-z('J_motor')[0]}
assert np.allclose(list(checks.values()),[1.3,.6,.5,2,517],atol=.0001),checks
with (root/'inspection/rotation.csv').open('w',newline='') as f:csv.writer(f).writerows(out)
log=['R5.1 concentric radial separation. Nominal rigid geometry only. Shaft/bearing fits excluded.',
     'Smallest conservative gap '+str(min(out[1:],key=lambda r:r[-1]))]+[k+' %.3f mm'%v for k,v in checks.items()]
print(*log,sep='\n')
(root/'inspection/j1.txt').write_text('\n'.join(log))
