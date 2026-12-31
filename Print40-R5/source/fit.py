"""Fit samples. These are deliberately short sections and are not load parts."""
from kernel import *
from math import sqrt
def sample(name,obj):mesh(obj).export(root/'fit'/(name+'.stl'))
M=[complex(u*23.57,v*23.57) for u in [-1,1] for v in [-1,1]]
sample('01_motor',bore(tube(41,19.15,0,3),M,2.72,-1,5))
sample('02_arm_84',bore(tube(42,20,0,3),pattern(4,34,pi/4),3.3,-1,5))
sample('03_hub',bore(tube(16,5,0,3),pattern(4,12),2.09,-1,7))
sample('04_axle',tube(9,4.045,0,6))
sample('05_608',tube(15,11.035,0,7))
sample('06_61907_journal',tube(17.47,14,0,6))
sample('07_61907_seat',tube(31,27.535,0,6))
sample('08_drive',cut(driver(0,6.5),cyl(9.5,-1,9)))
for gap in [.04,.06,.14]:
    sample(f'09_socket_{gap:.2f}',cut(cyl(28,0,6),driver(-1,8,gap)))
sample('10_frame',bore(tube(60,43,0,2),pattern(8,47.5),2.72,-1,6))
sample('11_61810_journal',tube(24.97,21,0,6))
sample('12_61810_seat',tube(36,32.535,0,6))
sample('13_nut_traps',cut(cut(cut(cyl(17,0,5),hexprism(7.32,-1,7,-9)),hexprism(8.32,-1,7,9)),hexprism(5.8,-1,7,8j)))
sample('14_pilot',tube(3.97,2,0,7))
sample('15_hub_jig',tube(20,16.065,0,8))
sample('16_key_socket',cut(cyl(7,0,6),prism([(-2.59,-2.59),(2.59,-2.59),(2.59,2.59),(-2.59,2.59)],-1,8)))
sample('17_key',prism([(-2.50,-12),(2.50,-12),(2.50,12),(-2.50,12)],0,5))
for tag,s,p,N,m,w,z in stages:
    clock=pi/8 if tag=='B' else 0
    r=s+p*2
    d=(s+p)*m/2
    sample(tag+'_sun_3mm',cut(gear(s,m,0,3),cyl(3,-1,5)))
    sample(tag+'_planet_3mm',cut(gear(p,m,0,3),cyl(11.035,-1,5)))
    sample(tag+'_ring_3mm',bore(cut(cyl(60,0,3),gear(r,m,-1,5,True)),pattern(8,54.5,clock),2.7,-1,5))
    # Full-size phase templates and hole clocking marks for the real assembly
    def path(g,col,off=0j,rot=0):
        v=np.asarray(g.exterior.coords);P=(v[:,0]+1j*v[:,1])*np.exp(1j*rot)+off
        return '<polygon stroke="#143c4b" fill="'+col+'" points="'+' '.join(f'{q.real:.4f},{q.imag:.4f}' for q in P)+'"/>'
    def circle(p,r,f):return f'<circle cx="{p.real}" cy="{p.imag}" r="{r}" fill="{f}"/>'
    v=['<svg xmlns="http://www.w3.org/2000/svg" width="184mm" height="206mm" viewBox="-92 -103 184 206">','<rect x="-92" y="-103" width="184" height="206" fill="white"/>',f'<text x="-78" y="-89" font-family="Arial" font-size="5.5" font-weight="bold" fill="#104058">{model}    /    Stage {tag}      /      arm-side view</text>','<g transform="scale(1,-1)" stroke="#143c4b" stroke-width=".105">',circle(0j,60,'#a3b6c4'),path(shape(r,m,True),'white'),path(shape(s,m),'#36baba'),circle(0j,4,'white')]
    for j,pt in enumerate(pattern(N,d)):
        v.extend([path(shape(p,m),'#f5b966',pt,phase(j,s,p,N)),circle(pt,11,'white'),circle(pt,4,'#8aa5af')])
    for pt in pattern(8,54.5,clock):v.append(circle(pt,2.7,'white'))
    for pt in pattern(N,39,pi/N):v.append(circle(pt,2,'#e9847b'))
    v.extend(['<path d="M0 -80V80M-80 0 H80" stroke-dasharray="1,1" stroke-width=".25"/></g>','<g font-family="Arial" font-size="3.2" fill="#143c4b"><text x="81" y="-2">+X</text><text x="0" y="86" text-anchor="middle">Orange planets   /   teal sun   /   red carrier screws</text><text x="0" y="100" text-anchor="middle">100 mm reference      /      print at actual size</text></g><path d="M-50 94H50M-50 92V96M50 92V96" stroke="#183c46" stroke-width=".3"/></svg>'])
    (root/'inspection'/(tag+'_clocking.svg')).write_text(''.join(v),encoding='utf-8')

    # Hand test without hardware. Centre the loose ring in a free-running guide.
    jig=cyl(63,0,3)
    jig=join(jig,cyl(2.95,0,7))
    for q in pattern(N,d):jig=join(jig,cyl(10.985,3,3.5,q))
    jig=join(jig,tube(63,60.09,3,1.8))
    jig=bore(jig,pattern(N,28,pi/N),11,-1,5)
    sample(tag+'_fixed_jig',jig)



