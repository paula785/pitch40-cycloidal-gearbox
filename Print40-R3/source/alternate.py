"""Alternative input for 8 mm D motor only. Applies to each model."""
from kernel import *
d=base/'D-input'
d.mkdir(exist_ok=True)
# Disc z19..30, boss z7.5..19. Flat at y3.5. M5 screw axis at z13.
def lateral(r,start,end):
    if stepmode:
        t=gp_Trsf();t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(1,0,0)),-pi/2)
        return loc(BRepBuilderAPI_Transform(cyl(r,0,end-start),t,False).Shape(),start*1j,13)
    return cyl(r,0,end-start).rotate((-90,0,0)).translate((0,start,13))
a=join(cyl(14,7.5,11.5),cyl(42,19,11))
a=cut(a,tube(25.12,21.88,27.9,3))
a=bore(a,pattern(4,34,pi/4),3.28,18,13)
for q in pattern(4,34,pi/4):a=cut(a,hexprism(10.32,18,7,q))
def box(x,y,z,w,h,t):return prism([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],z,t)
def dbore(z,h):return cut(cyl(4.07,z,h),box(-6,3.57,z-1,12,5,h+2))
a=cut(a,dbore(6,18))
a=cut(cut(a,lateral(2.7,0,17)),box(-4.15,7,6,8.3,4.32,11.8))
if stepmode:
    assert BRepCheck_Analyzer(a).IsValid()
    save_step(loc(a,z=-7.5),d/'D_drive.step')
else:
    b=mesh(a);b.apply_transform(tm.transformations.rotation_matrix(pi,[1,0,0]));b.apply_translation([0,0,-b.bounds[0,2]])
    b.export(d/'D_drive.stl')
    mesh(cut(cyl(9,0,6),dbore(-1,8))).export(d/'D_gauge.stl')
    import csv
    from functools import lru_cache
    @lru_cache(None)
    def obj(key):
        t=tm.load_mesh(root/'_mesh'/(key+'.stl'),process=True)
        return mf.Manifold(mf.Mesh(np.asarray(t.vertices,dtype=np.float32),np.asarray(t.faces,dtype=np.uint32)))
    nut=box(-4,7.16,8.38,8,4,9.24)
    bolt=join(lateral(2.5,3.5,15.5),lateral(4.25,15.5,20.5))
    assert (a^nut).volume()<.0001 and (a^bolt).volume()<.0001
    for row in csv.DictReader(open(root/'placement.csv')):
        if row['ID'] in ['M_steel_hub','M_drive_disc','M_adapter_screw','M_adapter_nut']:continue
        if float(row['Z'])>31:continue
        other=loc(obj(row['ID']),complex(float(row['X']),float(row['Y'])),float(row['Z']),float(row['theta']))
        assert other.status()==mf.Error.NoError
        for part in [a,bolt,nut]:assert (part^other).volume()<.0001,row['ID']
    print('Alternate input fits nominal surrounding parts',model)
