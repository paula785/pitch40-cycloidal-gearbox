"""Bench compatibility variant. Only for a through-hole flange that cannot pass M4."""
from kernel import *
out=root/'selection'
hub=pattern(4,12)
disc=bore(cyl(16,0,7.5),hub,1.64,-1,10)
for q in hub:disc=cut(disc,hexprism(5.8,4.5,4,q))
s=join(join(join(disc,gear(9,1.51,7.5,37.4)),cyl(5.22,44.9,.6)),cyl(3.97,45.5,7))
if stepmode:
    assert BRepCheck_Analyzer(s).IsValid()
    save_step(s,out/'A_sun_M3.step')
else:
    import csv
    mesh(s).export(out/'A_sun_M3.stl')
    nut=cut(hexprism(5.5,4.5,2.4),cyl(1.5,4,4))
    screw=join(cyl(1.5,-3,10),cyl(2.75,-6,3))
    parts=[loc(s,z=21.5)]+[loc(obj,q,21.5) for q in hub for obj in [nut,screw]]
    import itertools
    for a,b in itertools.combinations(parts,2):assert (a^b).volume()<.0001
    for r in csv.DictReader(open(root/'placement.csv')):
        if float(r['Z'])>74 or r['ID'] in ['A_sun','M_adapter_nut','M_adapter_screw']:continue
        m=tm.load_mesh(root/'_mesh'/(r['ID']+'.stl'))
        x=mf.Manifold(mf.Mesh(np.asarray(m.vertices,dtype=np.float32),np.asarray(m.faces,dtype=np.uint32)))
        other=loc(x,complex(float(r['X']),float(r['Y'])),float(r['Z']),float(r['theta']))
        assert x.status()==mf.Error.NoError
        for a in parts:assert (a^other).volume()<.0001,r['ID']
    (root/'inspection'/'input_M3.txt').write_text('M3 substitute, four cap screws and four nuts. Home-pose check with surrounding hardware passed at 0.0001 cubic mm threshold. Sun shape unchanged. No clamp slip or load test.\n')
