from gears import *
import csv, trimesh as tm
from shapely.affinity import rotate,translate
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.BRepCheck import BRepCheck_Analyzer
log=[]
def say(t):print(t,flush=True);log.append(t)
for folder in ['print','fit','D-input','selection']:
    for f in sorted((root/folder).glob('*.stl')):
        mesh=tm.load_mesh(f)
        assert mesh.is_volume and mesh.body_count==1 and abs(mesh.bounds[0,2])<.0001, f
        say(f'{f.stem:24} closed, one solid   {mesh.extents.round(2)} mm')
def stepcheck(f,expected):
    reader=STEPControl_Reader();reader.ReadFile(str(f));reader.TransferRoots()
    it=TopExp_Explorer(reader.OneShape(),TopAbs_SOLID);n=0
    while it.More():
        assert BRepCheck_Analyzer(it.Current()).IsValid(),(f,n)
        n+=1;it.Next()
    assert n==expected,(f,n,expected)
    say(f'{f.name}: {n} STEP solids valid after re-import')
rows=list(csv.DictReader(open(root/'placement.csv')))
if '--fast' not in sys.argv:stepcheck(root/'assembly'/(model+'.step'),len(rows))
if '--fast' not in sys.argv:
    for folder in ['step','D-input','selection']:
        for f in sorted((root/folder).glob('*.step')):stepcheck(f,1)
def section(name,h,inside=False):
    mesh=tm.load_mesh(root/'print'/(name+'.stl'))
    sec=mesh.section([0,0,1],[0,0,h])
    v=sorted([sh.Polygon(p[:,:2]) for p in sec.discrete],key=lambda x:-x.area)
    x=v[int(inside)].simplify(.00001)
    assert x.is_valid and len(x.exterior.coords)>180
    return x
def rot(g,t):return rotate(g,t,origin=(0,0),use_radians=True)
say('STL profiles. Check all planet clockings, then one complete repeating tooth engagement at 241 positions for each stage.')
for ii,(tag,s,p,N,m,w,z) in enumerate(stages):
    ring=section(tag+'_ring',4.1,True)
    planet=section(tag+'_planet',3.5)
    sun=section('A_carrier',54) if ii==1 else section(tag+'_sun',16)
    
    pos=[r for r in rows if r['ID']==tag+'_planet']
    assert len(pos)==N
    r=s+2*p;d=m*(s+p)/2
    g=999;h=999
    for j,row in enumerate(pos):
        point=complex(float(row['X']),float(row['Y']))
        pl=translate(rot(planet,float(row['theta'])),point.real,point.imag)
        assert ring.contains(pl) and pl.disjoint(sun)
        g=min(g,sun.distance(pl));h=min(h,ring.boundary.distance(pl))
        assert abs(point-pattern(N,d)[j])<1e-6
    # Carrier frame, fixed planet centres. Integer equal-spacing and ring closure
    # make the remaining meshes phase-shifted copies over a tooth period.
    assert (r+s)%N==0
    for ang in np.linspace(0,2*pi/r,241):
        P=translate(rot(planet,float(pos[0]['theta'])-ang*r/p),d,0)
        S=rot(sun,ang*r/s);R=rot(ring,-ang)
        assert S.disjoint(P) and R.contains(P)
        g=min(g,S.distance(P));h=min(h,R.boundary.distance(P))
    # Continuous swept outer envelope guards against neighbouring planets and cage columns.
    mx=(p/2+addm(p))*m
    post=abs(pattern(N,39,pi/N)[0]-d)-mx-5.2
    adj=2*d*sin(pi/N)-2*mx
    assert min(post,adj)>0 and min(g,h)>.05
    say(f'{tag} min flank distance in mm: sun {g:.4f}, ring {h:.4f}. Envelope gaps to post {post:.3f}, to adjacent planet {adj:.3f}.')
bom=list(csv.DictReader(open(root/'BOM.csv')))
for category in ['print','buy']:
    items=[r for r in bom if r['Route']==category]
    say(f"{category}: {sum(int(i['Qty']) for i in items)} pieces, {sum(int(i['Qty'])*float(i['Estimated grams each']) for i in items):.1f} estimated g")
say('Mass assumes fully solid PA612-CF15 1.03 g/cm3, simplified fasteners and effective bearing density 5.0 g/cm3. Motor is an envelope. TPU at 1.20. Frame, arm, brake and external fasteners excluded.')
(root/'inspection'/'checks.txt').write_text('\n'.join(log))



