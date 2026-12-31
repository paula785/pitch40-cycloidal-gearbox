"""Print40 R3. Units are mm and radians. Internal contours bound the empty space."""
import numpy as np, shapely as sh
from math import pi,cos,sin
from pathlib import Path
from functools import lru_cache
import sys
base=Path(__file__).resolve().parents[1]
model=sys.argv[1]
specs={'Core40':[8,5],'Duo40':[5,8],'Unit5':[5],'Unit8':[8]}
ratios=specs[model]; ratio=int(np.prod(ratios))
root=base/model;root.mkdir(exist_ok=True)
def teeth(r):return (20,30,4,1.56) if r==5 else (12,36,3,1.50)
def plan():
    z=42.
    for i,r in enumerate(ratios):
        w=30 if r==5 else (20 if model=="Core40" else 40)
        yield ('AB'[i],*teeth(r),w,z)
        z+=12.5+w+(52 if model=='Core40' else 113)

# stage, sun, planet, planet count, module, cage inner gap, ring rear z
stages=list(plan())
alpha=np.deg2rad(25)
lash=.18 # combined transverse clearance per mesh
def pattern(n,r,phi=0):
    return [complex(r*np.exp(1j*(2*pi*k/n+phi))) for k in range(n)]
def inv(a):return np.tan(a)-a
@lru_cache(None)
def shape(n,m,internal=False,j=lash):
    rp=n*m/2;rb=rp*cos(alpha)
    lo=rp-m*(.88 if internal else 1.16)
    hi=rp+m*(1.16 if internal else .88)
    rs=np.linspace(max(rb,lo),hi,24)
    a=pi/(2*n)+(inv(alpha)-inv(np.arccos(np.minimum(1,rb/rs))))-(-1 if internal else 1)*j/(4*rp)
    # Internal tooth spaces centered half a pitch beyond sun teeth.
    if lo<rb:rs=np.r_[lo,rs];a=np.r_[a[0],a]
    assert a.min()>0 and a.max()<pi/n
    def arc(r,p,q):return r*np.exp(1j*np.linspace(p,q,10,endpoint=False)[1:])
    one=np.r_[rs*np.exp(-1j*a),arc(hi,-a[-1],a[-1]),(rs*np.exp(1j*a))[::-1],arc(lo,a[0],2*pi/n-a[0])]
    pts=np.hstack([one*np.exp(1j*(k*2+int(internal))*pi/n) for k in range(n)])
    g=sh.Polygon(np.c_[pts.real,pts.imag])
    assert g.is_valid
    # Rounded valleys and tooth tips. Check the resulting contour independently.
    if internal:g=g.buffer(-.28,quad_segs=6).buffer(.28,quad_segs=6).buffer(.13,quad_segs=5).buffer(-.13,quad_segs=5)
    else:g=g.buffer(.28,quad_segs=6).buffer(-.28,quad_segs=6).buffer(-.13,quad_segs=5).buffer(.13,quad_segs=5)
    g=g.simplify(.003,preserve_topology=True)
    assert g.is_valid and g.geom_type=='Polygon'
    return g
def phase(i,s,p,N):return (pi/p+2*pi*i/N*(1+s/p))%(2*pi/p)

