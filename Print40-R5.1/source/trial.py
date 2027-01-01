from gears import *
from shapely.affinity import rotate, translate
def rot(g,t):return rotate(g,t,origin=(0,0),use_radians=True)
for tag,s,p,N,m,w,z in stages:
 a=pressure(m);r=s+p*2;d=(s+p)*m/2
 for n in [s,p,r]:
  rp=m*n/2;rt=rp+addm(n)*m
  print(n,2*rt*(pi/(2*n)+(1 if n!=r else -1)*(bias(n)/(2*rp)+inv(a)-inv(np.arccos(rp*cos(a)/rt)))-lash/(4*rp)))
 for j in [.13]:
    sun=shape(s,m);pl=shape(p,m,j=j);ring=shape(r,m,True)
    g=h=3
    for ang in np.linspace(0,2*pi/r,41):
        P=translate(rot(pl,phase(0,s,p,N)-ang*r/p),d,0)
        S=rot(sun,ang*r/s);R=rot(ring,-ang)
        g=min(g,S.distance(P));h=min(h,R.boundary.distance(P))
    print(tag,g,h)
