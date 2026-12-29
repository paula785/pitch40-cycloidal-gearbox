"""Matching planet-only alternatives. All stock sun and ring geometry stays in place."""
from kernel import *
from shapely.affinity import rotate,translate
assert not stepmode
lines=[]
def rot(g,t):return rotate(g,t,origin=(0,0),use_radians=True)
for tag,s,p,N,m,w,z in stages:
    rb,bw=(11,7) if tag=='C' else (8,5)
    r=s+2*p;d=(s+p)*m/2
    for label,j in [('tight',.06),('loose',.34)]:
        dest=root/'options'/label;dest.mkdir(parents=True,exist_ok=True)
        h=w-1.2
        a=cut(gear(p,m,0,h,j=j),cyl(rb-1.05,-1,h+2))
        for level in (-1,h-bw):a=cut(a,cyl(rb+.015,level,bw+1))
        file=dest/(tag+'_'+label+'_planet.stl')
        mesh(a).export(file)
        mesh(gear(p,m,0,3,j=j) - cyl(rb+.015,-1,5)).export(dest/(tag+'_'+label+'_slice.stl'))
        for f in dest.glob('*.stl'):
            M=tm.load_mesh(f);assert M.is_volume and M.body_count==1
        ring=shape(r,m,True);sun=shape(s,m);V=shape(p,m,j=j)
        lo=999
        for ang in np.linspace(0,2*pi/r,121):
            P=translate(rot(V,pi/p-ang*r/p),d,0)
            S=rot(sun,ang*r/s);R=rot(ring,-ang)
            assert S.disjoint(P) and R.contains(P)
            lo=min(lo,S.distance(P),R.boundary.distance(P))
        line=f'{label} {tag}, combined pitch backlash {(j+lash)/2:.2f} mm, smallest nominal flank gap over 121 profile positions {lo:.4f} mm'
        print(line,flush=True);lines.append(line)
(root/'inspection'/'alternates.txt').write_text('\n'.join(lines))

