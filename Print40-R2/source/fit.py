"""Fit samples. These are deliberately short sections and are not load parts."""
from kernel import *
from math import sqrt
def sample(name,obj):mesh(obj).export(root/'fit'/(name+'.stl'))
def dshape(r,y,z,L):return cut(cyl(r,z,L),prism([(-6,y),(6,y),(6,9),(-6,9)],z-1,L+2))
# fit against motor and arm before long prints
M=[complex(u*23.57,v*23.57) for u in [-1,1] for v in [-1,1]]
sample('01_mount_120',bore(tube(60,19.5,0,2),M,2.75,-1,4))
sample('02_arm_84',bore(tube(42,15,0,2),pattern(4,34,pi/4),3.3,-1,4))
sample('03_input_D',cut(cyl(10,0,6),dshape(4.045,3.545,-1,8)))
coupon=prism([(-34,-16),(34,-16),(34,16),(-30,16),(-34,12)],0,5)
for x,y,r in [(-18,0,11.015),(5,0,8.015),(24,8,4.04),(23,-5,2.54),(30,-6,2.07)]:
    coupon=cut(coupon,cyl(r,-1,7,complex(x,y)))
sample('04_pockets',coupon)
for j,(ri,ro) in enumerate([(55,72),(40,52),(35,47)]):
    a=tube(ro/2+3,ro/2+.015,0,3)
    b=tube(ri/2-.015,ri/2-3,0,3)
    sample('05_'+str(ri)+'_journal',b)
    sample('06_'+str(ro)+'_seat',a)
for tag,s,p,N,m,w,z in stages:
    r=s+p*2
    d=(s+p)*m/2
    sample(tag+'_sun_3mm',cut(gear(s,m,0,3),cyl(6,-1,5)))
    sample(tag+'_planet_3mm',cut(gear(p,m,0,3),cyl((11 if tag=='C' else 8)+.015,-1,5)))
    sample(tag+'_ring_3mm',bore(cut(cyl(60,0,3),gear(r,m,-1,5,True)),pattern(8,55,pi/8),2.75,-1,5))
    # Full-size phase templates and hole clocking marks for the real assembly
    def path(g,col,off=0j,rot=0):
        v=np.asarray(g.exterior.coords);P=(v[:,0]+1j*v[:,1])*np.exp(1j*rot)+off
        return '<polygon stroke="#143c4b" fill="'+col+'" points="'+' '.join(f'{q.real:.4f},{q.imag:.4f}' for q in P)+'"/>'
    def circle(p,r,f):return f'<circle cx="{p.real}" cy="{p.imag}" r="{r}" fill="{f}"/>'
    v=['<svg xmlns="http://www.w3.org/2000/svg" width="150mm" height="172mm" viewBox="-75 -86 150 172">','<rect x="-75" y="-86" width="150" height="172" fill="white"/>',f'<text x="-65" y="-75" font-family="Arial" font-size="5.5" font-weight="bold" fill="#104058">Print40 R2    /    Stage {tag}     •     arm-side view</text>','<g transform="scale(1,-1)" stroke="#143c4b" stroke-width=".105">',circle(0j,60,'#a3b6c4'),path(shape(r,m,True),'white'),path(shape(s,m),'#36baba'),circle(0j,4,'white')]
    for j,pt in enumerate(pattern(N,d)):
        v.extend([path(shape(p,m),'#f5b966',pt,phase(j,s,p,N)),circle(pt,11 if tag=='C' else 8,'white'),circle(pt,4 if tag=='C' else 2.5,'#8aa5af')])
    for pt in pattern(8,55,pi/8):v.append(circle(pt,2.75,'white'))
    for pt in pattern(N,41,pi/N):v.append(circle(pt,2,'#e9847b'))
    v.extend(['<path d="M0 -64V64M-64 0 H64" stroke-dasharray="1,1" stroke-width=".25"/></g>','<g font-family="Arial" font-size="3.2" fill="#143c4b"><text x="64" y="-2">+X</text><text x="0" y="69" text-anchor="middle">Orange planets   /   teal sun   /   red carrier screws</text><text x="0" y="82" text-anchor="middle">100 mm reference     •     print at actual size</text></g><path d="M-50 76H50M-50 74V78M50 74V78" stroke="#183c46" stroke-width=".3"/></svg>'])
    (root/'inspection'/(tag+'_clocking.svg')).write_text(''.join(v),encoding='utf-8')

