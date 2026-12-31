"""Generate separate selective-fit parts. Validate motion against both unchanged nominal gears."""
from kernel import *
from shapely.affinity import rotate, translate
path=root/'selection';path.mkdir(exist_ok=True)
def emit(name,x,flip=False):
    if stepmode:
        assert BRepCheck_Analyzer(x).IsValid()
        save_step(x,path/(name+'.step'))
    else:
        b=mesh(x)
        if flip:
            b.apply_transform(tm.transformations.rotation_matrix(pi,[1,0,0]))
            b.apply_translation([0,0,-b.bounds[0,2]])
        b.export(path/(name+'.stl'))
def rot(g,a):return rotate(g,a,origin=(0,0),use_radians=True)
for gap in [.04,.14]:emit(f'N_flange_{gap:.2f}',flange(gap),True)
out=[['stage','mesh_lash_mm','minimum_sun_gap_mm','minimum_ring_gap_mm','nominal_tip_width_sun_mm','nominal_tip_width_planet_mm','nominal_tip_width_ring_mm','bead_approx_max_sun_delta_mm','planet_delta_mm','ring_delta_mm']]
for i,(tag,s,p,N,m,w,z) in enumerate(stages):
    alpha=pressure(m)
    r=s+p*2;d=(s+p)*m/2
    for target in [.09,lash,.18]:
        j=round(2*target-lash,4)
        if target!=lash:
            emit(f'{tag}_planet_{target:.2f}',planet_body(i,p,m,w-2.,j))
            if not stepmode:
                mesh(cut(gear(p,m,0,3,j=j),cyl(11.035,-1,5))).export(root/'fit'/f'{tag}_planet_3mm_{target:.2f}.stl')
        if stepmode:continue
        planet=shape(p,m,j=j);sun=shape(s,m);ring=shape(r,m,True)
        tips=[];worst=[]
        for n,g in zip([s,p,r],[sun,planet,ring]):
            rp=n*m/2;rt=rp+addm(n)*m
            tips.append(2*rt*(pi/(2*n)+(1 if n!=r else -1)*(bias(n)/(2*rp)+inv(alpha)-inv(np.arccos(rp*cos(alpha)/rt)))-(j if n==p else lash)/(4*rp)))
            # Disk opening in the material, hence closing on the internal void.
            a=.31 if n==r else -.31
            approx=g.buffer(a,quad_segs=12).buffer(-a,quad_segs=12)
            worst.append(g.boundary.hausdorff_distance(approx.boundary))
        g=h=100
        for ang in np.linspace(0,2*pi/r,121):
            P=translate(rot(planet,phase(0,s,p,N)-ang*r/p),d,0)
            S=rot(sun,ang*r/s);R=rot(ring,-ang)
            assert S.disjoint(P) and R.contains(P)
            g=min(g,S.distance(P));h=min(h,R.boundary.distance(P))
        assert min(g,h)>.035 and min(tips)>1.15
        line=[tag,target]+[round(k,4) for k in [g,h]+tips+worst]
        out.append(line);print(line,flush=True)
if not stepmode:write('inspection/options.csv',out)
