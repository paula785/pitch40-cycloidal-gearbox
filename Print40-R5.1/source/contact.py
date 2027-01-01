"""Nominal first contact on both flanks. Fixed carrier frame. For each position,
find angular take-up at each mesh with the other member held still."""
from gears import *
from shapely.affinity import rotate,translate
import csv
def rot(o,x):return rotate(o,x,origin=(0,0),use_radians=True)
rows=[['stage','mesh','step','direction','pitch_advance_mm_to_contact']]
for tag,s,p,N,m,w,z in stages:
    d=(s+p)*m/2;r=s+2*p
    for n in [s,r]:
        ext=n==s
        S=shape(n,m,not ext);P=shape(p,m)
        for j,a in enumerate(np.linspace(0,2*pi/r,121)):
            pl=translate(rot(P,phase(0,s,p,N)-a*r/p),d,0)
            sh.prepare(pl)
            for sign in [-1,1]:
                def free(q):
                    other=rot(S,(a*r/s if ext else -a)+sign*q/(m*n/2))
                    return pl.disjoint(other) if ext else pl.within(other)
                lo,hi=0.,.16
                assert free(lo) and not free(hi)
                for k in range(11):
                    mi=(lo+hi)/2
                    if free(mi):lo=mi
                    else:hi=mi
                rows.append([tag,'sun' if ext else 'ring',j,sign,round(mi,6)])
        values=[l[4] for l in rows[-242:]]
        print(tag,n,min(values),max(values),flush=True)
with (root/'inspection'/'takeup.csv').open('w',newline='') as file:csv.writer(file).writerows(rows)
