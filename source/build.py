"""Pitch40 R1. Millimetres. Run with Python 3.10 and requirements.txt."""
from params import *
from pathlib import Path
import csv,sys,shutil
from OCP.gp import gp_Pnt,gp_Vec,gp_Trsf
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCone,BRepPrimAPI_MakeBox,BRepPrimAPI_MakeCylinder,BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Fuse
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform,BRepBuilderAPI_MakeWire,BRepBuilderAPI_MakeEdge,BRepBuilderAPI_MakeFace
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Compound
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.IFSelect import IFSelect_RetDone
from OCP.GeomAPI import GeomAPI_Interpolate
from OCP.TColgp import TColgp_HArray1OfPnt
root=Path(__file__).resolve().parents[1]
for path in ['print','metal','assembly','inspection','trial']:
    (root/path).mkdir(exist_ok=True)
def shift(s,p,z):
    t=gp_Trsf();t.SetTranslation(gp_Vec(p.real,p.imag,z))
    return BRepBuilderAPI_Transform(s,t,False).Shape()
def cyl(r,z,L,p=0j): return shift(BRepPrimAPI_MakeCylinder(float(r),float(L)).Shape(),p,z)
def box(x,y,z,w,d,H):return BRepPrimAPI_MakeBox(gp_Pnt(x,y,z),w,d,H).Shape()
def cut(a,b):return BRepAlgoAPI_Cut(a,b).Shape()
def plus(a,b):return BRepAlgoAPI_Fuse(a,b).Shape()
def tube(r,b,z,L):return cut(cyl(r,z,L),cyl(b,z-1,L+2))
def holes(a,pts,r,z,L):
    for p in pts:a=cut(a,cyl(r,z,L,p))
    return a
def comp(parts):
    u=TopoDS_Compound(); b=BRep_Builder();b.MakeCompound(u)
    for s in parts:b.Add(u,s)
    return u
def step(s,path):
    w=STEPControl_Writer()
    assert w.Transfer(s,STEPControl_AsIs)==IFSelect_RetDone and w.Write(str(path))==IFSelect_RetDone
def stl(s,path):
    BRepMesh_IncrementalMesh(s,.045,False,.10,False)
    assert StlAPI_Writer().Write(s,str(path))
pieces=[];bom=[];record=[]
def add(name,s,z,mat,desc,pts=[0j],group='metal',tone='alloy'):
    assert BRepCheck_Analyzer(s).IsValid(),name
    g=GProp_GProps();BRepGProp.VolumeProperties_s(s,g)
    assert g.Mass()>0
    bom.append([name,len(pts),group,mat,desc,round(g.Mass()/1000,2)])
    if group in ('metal','print'):step(s,root/group/(name+'.step'))
    if group=='print' and 'shell' in name:stl(s,root/group/(name+'.stl'))
    if '--mesh' in sys.argv:
        temp=root.parent/'review';temp.mkdir(exist_ok=True)
        if 'disc' not in name:stl(s,temp/(name+'.stl'))
    for p in pts:
        record.append([name,p.real,p.imag,z,tone])
        pieces.append(shift(s,p,z))
    print('PART',name,flush=True)
def bearing(name,code,ri,rout,w,z,x=0):
    add(name,tube(rout,ri,0,w),z,'sealed ball bearing',code+' envelope, check shoulders and fits with supplier',[complex(x)],'buy','steel')
PA='PA6-CF, conditioned';AL='7075-T6';ST='Q&T alloy steel';BR='7075-T6 hardcoat, lubricated'; SS='ground hardened steel'
ties=pattern(8,100,pi/8);out=pattern(6,pr)
def disc(n,t,phase,cr,co,bore):
    points=profile(n,phase,cr)
    arr=TColgp_HArray1OfPnt(1,len(points))
    for i,p in enumerate(points,1):arr.SetValue(i,gp_Pnt(p.real,p.imag,0))
    k=GeomAPI_Interpolate(arr,True,1e-7);k.Perform(); assert k.IsDone()
    f=BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(k.Curve()).Edge()).Wire(),True).Face()
    s=BRepPrimAPI_MakePrism(f,gp_Vec(0,0,t)).Shape()
    return holes(cut(s,cyl(bore,-1,t+2)),out,ro+e+co,-1,t+2)
def plate(start=False):return holes(cyl(107,0,18 if start else 20),ties,3.35,-1,23)
def doubleD(z,L):
    return cut(cut(cyl(10,z,L),box(-12,7.5,z-1,24,8,L+2)),box(-12,-15.5,z-1,24,8,L+2))
def ringpins(n):return pattern(n+1,R)
# Stationary plates. Nominal taps are minor cylinders. Bearing seats are basic sizes.
a=holes(plate(True),ringpins(5),7,10,9)
a=cut(cut(cut(a,cyl(19.1,-1,3)),cyl(17,-1,20)),cyl(21,5,14))
a=holes(a,[complex(i*23.57,j*23.57) for i in [-1,1] for j in [-1,1]],2.1,-1,15)
a=holes(a,pattern(8,63,pi/8),3.4,-1,16)
a=holes(a,pattern(8,54),10,-1,20)
add('M01_motor_plate',a,-18,AL,'4x M5 motor, 8x M8 frame PCD126, 6004 seat from inside')
bearing('H01_input','6004',10,21,12,-13)
mid=holes(holes(plate(),ringpins(5),7,-1,9),ringpins(8),7,12,9)
mid=cut(cut(mid,cyl(36,-1,22)),cyl(40,2,19))
mid=holes(mid,pattern(12,57,pi/12),12,-1,22)
add('M02_bulkhead',mid,56,AL,'A rear pattern / B front pattern. 6010 from B side')
bearing('H02_interstage','6010',25,40,16,58)
front=plus(cyl(107,0,12),cyl(54,12,26))
front=holes(holes(front,ties,3.35,-1,14),ringpins(8),7,-1,9)
front=cut(cut(front,cyl(36,-1,40)),cyl(40,2,37))
cappts=pattern(6,47,pi/6)
front=holes(front,cappts,2.1,23,16)
front=holes(front,pattern(8,63,pi/8),3.4,1,12)
Z=76+2*stages[1][2]+28
front=cut(front,cyl(4.05,23,16,47+0j))
add('M03_nose_plate',front,Z,AL,'Two 6010. 6x M5 keeper PCD94. 8x M8 frame PCD126 from front')
cap=holes(tube(54,36,0,4),cappts,2.75,-1,6)
for p in cappts:cap=cut(cap,shift(BRepPrimAPI_MakeCone(2.75,5.6,2.85).Shape(),p,1.4))
cap=cut(cap,cyl(4.1,-1,6,47+0j))
add('M04_outer_keeper',cap,Z+38,AL,'6x M5x16 flush 90-degree countersunk')
for j in range(2):bearing('H0'+str(3+j)+'_output','6010',25,40,16,Z+2+j*20)
add('M05_inner_spacer',tube(28,25.05,0,4),Z+18,ST,'Match spacer lengths, do not preload by guess')
add('M06_outer_spacer',tube(39.94,37,0,4),Z+18,ST,'Ground matched pair with M05')
add('M07_clamp_ring',tube(28,25.05,0,6),Z+38,ST,'Selective grind for axial capture by M08')
facepts=pattern(6,17.5)
arm=holes(holes(cyl(60,0,16),facepts,3.35,-1,18),pattern(8,49,pi/8),3.4,2,15)
arm=cut(arm,cyl(11.05,-1,4.2))
arm=holes(arm,facepts,5.5,9.5,8)
arm=cut(arm,cyl(4.05,-1,18,47+0j))
add('M08_arm_flange',arm,Z+44,AL,'PCD35 6x M6x25 socket screws, PCD98 8x M8 tapped depth 11 for arm',tone='brass')
for i,(tag,n,t,z) in enumerate(stages):
    D=2*t+28; F=D-17; b=tag+'_'
    L=t+1.3
    ring=ringpins(n)
    shell=tube(95.5,92.95,0,D-.4)
    for p in ties:shell=plus(shell,cyl(7,0,D-.4,p))
    shell=holes(shell,ties,5.25,-1,D+2)
    add(b+'shell',shell,z+.2,PA,'Nonstructural shroud. 0.2 end clearance each side',group='print',tone='case')
    add(b+'tie_tube',tube(5,3.35,0,D),z,AL,'OD10 ID6.7 precision compression tube',ties)
    add(b+'ring_axle',tube(7,4,0,D+15.6),z-7.8,SS,'14x8 ground, 7.8 engagement each end',ring,tone='steel')
    add(b+'rear_fence',tube(10,7.08,0,7.2),z+.1,BR,'OD20 ID14.16 ring spacer',ring,tone='brass')
    add(b+'front_fence',tube(10,7.08,0,17.2),z+F-.3,BR,'OD20 ID14.16 ring spacer',ring,tone='brass')
    add(b+'bridge',holes(tube(55,30,0,6),out,7,-1,8),z+1,AL,'Ream with carrier, secured to tips of the six pins',tone='alloy')
    add(b+'drive_pin',tube(7,4,0,F+14.8),z+1,SS,'14x8, 6 through bridge, 15.8 in carrier. Retained fits',out,tone='steel')
    for j in range(2):
        k=b+str(j+1)+'_'; x=e*(-1)**j
        d=8+j*(t+2)
        # All holes clocked together in assembly, only the tooth outline rotates.
        phase=j*pi/n
        s=disc(n,t,phase,c,h,23.5)
        add(k+'disc',s,z+d,PA,'Final geometry. Disc '+str(j+1)+' is motor side' if j==0 else 'Final geometry. Disc 2 is arm side',[complex(x)],'print','cyan' if not j else 'blue')
        import shapely as sh, trimesh as tm
        for mode,ht,cr,co,bore in [('final',t,c,h,23.5),('loose_4mm',4,.17,.14,23.55),('finish_stock',t,-.18,-.19,23.25)]:
            xy=profile(n,phase,cr,3600)
            shape=sh.Polygon(np.c_[xy.real,xy.imag])
            for pt,r in [(0j,bore)]+[(pt,ro+e+co) for pt in out]:
                shape=shape.difference(sh.Point(pt.real,pt.imag).buffer(r,quad_segs=96))
            mesh=tm.creation.extrude_polygon(shape,ht,engine='earcut')
            assert mesh.is_volume and mesh.body_count==1
            if mode=='final':
                mesh.export(root/'print'/(k+'disc.stl'))
                if '--mesh' in sys.argv:mesh.export((root.parent/'review')/(k+'disc.stl'))
            else:mesh.export(root/'trial'/(k+mode+'.stl'))
        width=t+1.3
        add(k+'ring_roller',tube(11,7.02,0,width),z+d-.65,BR,'OD22 ID14.04, free sleeve',ring,tone='brass')
        add(k+'output_roller',tube(9,7.02,0,width),z+d-.65,BR,'OD18 ID14.04, free sleeve',out,tone='brass')
        for end in [0,1]:
            bearing(k+'cam_'+str(end+1),'6807 / 61807',17.5,23.5,7,z+d+end*(t-7),x)
    for typ,ps in [('ring',ring),('output',out)]:
        add(b+typ+'_shim',tube(8.8,7.1,0,.5),z+t+8.75,BR,'OD17.6 ID14.2 thrust separator',ps,tone='brass')
    # 35 mm opposed integral eccentrics, end-loaded bearings
    if i==0:
        crank=cyl(10,-15.5,23.5)
    else:
        crank=plus(doubleD(-20,19.5),cyl(10,-.5,8.5))
    crank=plus(crank,cyl(17.5,8,t,e+0j))
    crank=plus(crank,cyl(10,8+t,2))
    crank=plus(crank,cyl(17.5,10+t,t,-e+0j))
    crank=plus(crank,cyl(7.5,F-1,10))
    if not i:
        motorbore=cut(cyl(4.035,-16,20.5),box(-6,3.54,-17,12,4,24))
        crank=cut(crank,motorbore)
    add(b+'crank',shift(crank,0j,20 if i else 15.5),z-(20 if i else 15.5),ST,'One piece, two journals D35 at +/-6; D15 pilot; '+('20 double-D AF15' if i else '8 D motor bore, verify actual shaft'),tone='steel')
    hub=plus(cyl(56,0,16),cyl(28,16,3))
    hub=plus(hub,cyl(25,19,42 if i else 17.5))
    hub=holes(hub,out,7,-1,18)
    hub=cut(hub,cyl(16,-1,10.5))
    if not i:hub=cut(hub,doubleD(9,30))
    else:
        hub=plus(hub,cyl(11,61,3))
        hub=holes(hub,facepts,2.5,40,22)
    add(b+'carrier',hub,z+F,AL,'D32 pilot seat; D14 through pin bores; '+('PCD35 6x M6 tapped depth 18' if i else 'AF15 double-D through to pilot pocket'),tone='alloy')
    bearing(b+'pilot','6002',7.5,16,9,z+F+.5)
add('H05_tie_rod',cyl(3,0,Z+52),-29,'grade 8.8 or higher','M6x276 threaded rod, nut and washer both ends',ties,'buy','steel')
# Separate service tool. Never fitted during rotation.
lock=plus(cyl(4,0,35),cyl(8,35,7))
step(lock,root/'metal'/'S01_park_pin_REMOVABLE.step')
bom.append(['S01_park_pin_REMOVABLE',1,'metal',ST,'D8 x 35 working length, D16 x 7 head. Parked position only, store separately',round(np.pi*(16*35+64*7)/1000,2)])
step(comp(pieces),root/'assembly'/'Pitch40.step')
for name,rows in [('parts',[['ID','Count','Route','Material','Detail','Envelope cm3 each']]+bom),('placement',[['ID','X','Y','Z','color']]+record)]:
    with (root/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:csv.writer(f).writerows(rows)
print('DONE',len(pieces))


