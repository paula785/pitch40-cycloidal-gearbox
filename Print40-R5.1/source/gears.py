"""Print40 R5. Units are mm and radians. Internal contours bound the empty space."""
import numpy as np, shapely as sh
from math import pi,cos,sin
from pathlib import Path
from functools import lru_cache
import sys
base=Path(__file__).resolve().parents[1]
model='Print40-R5.1'
root=base
ratios=[8,5];ratio=40
# name, sun, planet, number of planets, module, axial cage gap, ring start
stages=[('A',9,27,3,1.51,30,29.6),('B',12,18,4,2.,60,100.4)]
def pressure(m):return np.deg2rad(22.5 if m<2 else 25)
def addm(n):return {9:.765,27:.727,63:-.80,12:.825,18:.825,48:-.825}[n]
def ded(m):return 1.03 if m<2 else 1.08
def bias(n):return {9:.088,27:-.088,63:-.088}.get(n,0.)
lash=.13 # combined transverse clearance per mesh
def pattern(n,r,phi=0):
    return [complex(r*np.exp(1j*(2*pi*k/n+phi))) for k in range(n)]
def inv(a):return np.tan(a)-a
@lru_cache(None)
def shape(n,m,internal=False,j=lash):
    alpha=pressure(m)
    rp=n*m/2;rb=rp*cos(alpha)
    lo=rp+m*(addm(n) if internal else -ded(m))
    hi=rp+m*(ded(m) if internal else addm(n))
    rs=np.linspace(max(rb,lo),hi,24)
    a=pi/(2*n)+bias(n)/(2*rp)+(inv(alpha)-inv(np.arccos(np.minimum(1,rb/rs))))-(-1 if internal else 1)*j/(4*rp)
    # Internal tooth spaces centered offset by parity for odd planets.
    if lo<rb:rs=np.r_[lo,rs];a=np.r_[a[0],a]
    assert a.min()>0 and a.max()<pi/n
    def arc(r,p,q):return r*np.exp(1j*np.linspace(p,q,10,endpoint=False)[1:])
    one=np.r_[rs*np.exp(-1j*a),arc(hi,-a[-1],a[-1]),(rs*np.exp(1j*a))[::-1],arc(lo,a[0],2*pi/n-a[0])]
    pts=np.hstack([one*np.exp(1j*(k*2+int(internal and n%2==0))*pi/n) for k in range(n)])
    g=sh.Polygon(np.c_[pts.real,pts.imag])
    assert g.is_valid
    # Rounded valleys and tooth tips. Check the resulting contour independently.
    if internal:g=g.buffer(-.28,quad_segs=6).buffer(.28,quad_segs=6).buffer(.085,quad_segs=5).buffer(-.085,quad_segs=5)
    else:g=g.buffer(.28,quad_segs=6).buffer(-.28,quad_segs=6).buffer(-.085,quad_segs=5).buffer(.085,quad_segs=5)
    g=g.simplify(.003,preserve_topology=True)
    assert g.is_valid and g.geom_type=='Polygon'
    return g
def phase(i,s,p,N):return ((1+p%2)*pi/p+2*pi*i/N*(1+s/p))%(2*pi/p)

