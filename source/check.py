from params import *
from pathlib import Path
from scipy.spatial import cKDTree
import csv,trimesh as tm,shapely,collections
root=Path(__file__).resolve().parents[1]
s=[]
def log(txt):
    print(txt);s.append(txt)
for sub in ['print','trial']:
 for p in sorted((root/sub).glob('*.stl')):
    m=tm.load_mesh(p)
    log(f'{p.stem:25} solids={m.body_count} closed={m.is_volume} size mm {m.extents.round(3)}')
    assert m.body_count==1 and m.is_volume
log('Final STL outlines against perfect cylindrical rollers, no load, 0.5 degree input steps over one full output revolution per stage')
def contour(v,center):
    v=v[np.argsort(np.angle(v-center))]
    return shapely.Polygon(np.c_[v.real,v.imag])
def pts(v):
    return shapely.points(v.real,v.imag)
for tag,n,t,z in stages:
    th=np.deg2rad(np.arange(720*n+1)/2)[:,None]
    for j in [0,1]:
        m=tm.load_mesh(root/'print'/(tag+'_'+str(j+1)+'_disc.stl'))
        v=m.vertices[m.vertices[:,2]==0];v=v[:,0]+1j*v[:,1]
        d=abs(v)>30
        holes=[]
        for center in pattern(6,pr):
            sel=abs(v-center)<ro+e+h+.001
            holes.append(contour(v[sel],center))
            d&=~sel
        rim=contour(v[d],0)
        assert rim.is_valid
        disc=(-1)**j*e*np.exp(1j*th)
        ring=(np.array(pattern(n+1,R))-disc)*np.exp(1j*th/n)
        out=np.array(pattern(6,pr))-disc*np.exp(1j*th/n)
        # The disc 2 outline is pre-indexed in its STL.
        g1=shapely.distance(rim,pts(ring)).min()-rr
        g2=shapely.distance(np.array([x.boundary for x in holes]),pts(out)).min()-ro
        assert shapely.contains(holes,pts(out)).all() and min(g1,g2)>.05
        log(f'{tag}{j+1} ring min {g1:.5f} mm, output min {g2:.5f} mm')
def lash(n):
    return 2*((c+.02)/(e*n)+(h+.02)/pr)
a=lash(8)+lash(5)/8
log(f'First order best lever estimate incl sleeve play: {np.rad2deg(a):.3f} deg or {550*a:.2f} mm at 550 mm. Excludes compliance, driver, register and joint play.')
m=collections.Counter()
for v in csv.DictReader(open(root/'parts.csv')):
    if v['ID'].startswith('S01'):continue
    mat=v['Material']
    m[mat]+=float(v['Envelope cm3 each'])*int(v['Count'])*(2.81 if '7075' in mat else 1.15 if 'PA6' in mat else 5 if 'sealed' in mat else 7.85)
for k,v in m.items():log(f'{k} {v/1000:.2f} kg')
log(f'Total {sum(m.values())/1000:.2f} kg (solid polymer, 5 g/cm3 effective bearing density, no motor, brake, parked tool, auxiliary screws or fixture)')
(root/'inspection'/'geometry.txt').write_text('\n'.join(s)+'\n')

