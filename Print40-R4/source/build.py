"""R4. Matched 8 x 5 reducer for bench qualification. Units mm. +Z toward output."""
from kernel import *
def nut(name,d,z,pts,co=0):
    af,h={4:(7,3.2),3:(5.5,2.4),5:(8,4),6:(10,5),8:(13,6.5)}[d]
    add(name,cut(hexprism(af,0,h),cyl(d/2,-1,h+2)),z,f'M{d} DIN 934 hex nut AF{af} height {h}',pts,'steel',co,co,buy=True)
def cap(name,d,L,z,pts,co=0,invert=False):
    r={4:3.5,3:2.75,5:4.25,6:5}[d]
    v=join(cyl(d/2,0,L),cyl(r,-d if invert else L,d))
    add(name,v,z,f'M{d} x {L} socket cap DIN 912',pts,'steel',co,co,buy=True)
def recess(body,pts,af,z,h):
    for p in pts:body=cut(body,hexprism(af,z,h,p))
    return body

ties=[pattern(8,54.5,a) for a in (0,pi/8)]
index=pattern(4,54.5,pi/16)
arm=pattern(4,34,pi/4)
frame=pattern(8,47.5)
hub=pattern(4,12)
keep=pattern(4,17.5,pi/4)
motor=[complex(x*23.57,y*23.57) for x in [-1,1] for y in [-1,1]]
def fixed(s,h,i,bot=True,top=True):
    s=bore(s,ties[i],2.7,-1,h+2)
    if bot:s=bore(s,index,2.58,-1,4.2)
    if top:s=bore(s,index,2.58,h-3.2,4.2)
    return s
joints=[]
def housing(name,s,z,desc):
    if z:joints.extend([(p,z-3) for p in index])
    add(name,s,z,desc,color='case')
def vents(s,h,inner,outer,span,phase=pi/8):
    for t in np.arange(8)*pi/4+phase:
        a=np.linspace(t-span,t+span,10)
        s=cut(s,prism([(r*cos(x),r*sin(x)) for r,b in [(outer,a),(inner,a[::-1])] for x in b],-1,h+2))
    return s
def bearing(name,z,d,D,w,typ,pts=(0j,),co=0):
    add(name,tube(D/2,d/2,0,w),z,f'{typ} radial ball bearing {d} x {D} x {w}',pts,'steel',co,co,buy=True,density=5)
m=vents(tube(60,19.15,0,7),7,24,47,.205)
m=recess(bore(m,motor,2.72,-1,10),motor,8.35,2.7,6)
housing('M_mount',fixed(bore(m,ties[0],4.55,-1,2.4),7,0,False),0,'47.14 square. Mount nut seats up.')
nut('M_mount_nuts',5,2.7,motor)
wheel=join(cyl(8,0,10),cyl(16,10,3))
wheel=bore(cut(wheel,cyl(4,-1,15)),hub,2,9,6)
add('M_steel_hub',wheel,5,'8 mm stock flange hub 32 OD x 13, 16 boss, 4 x 4 through on 24 PCD. Includes radial set screws. Gauge first.',color='steel',spin=1,buy=True)
cap('M_adapter_screw',3,10,15,hub,1,True)
nut('M_adapter_nut',3,22.35,hub,1)
disc=cut(cut(cyl(18.5,0,9),cyl(4.55,-1,7)),cyl(16.16,-1,2))
disc=recess(bore(disc,hub,1.68,-1,12),hub,5.8,5.35,5)
add('A_sun',join(disc,gear(12,1.12,9,27.5)),17,'Sun up. Hub pilot and motor tip relief down.',color='cyan',spin=1)
housing('M_shroud',fixed(tube(60,48,0,19.5),19.5,0),7,'Slide over installed drive.')
cap('A_tie',5,80,1.4,ties[0],invert=True)
cap('B_tie',5,100,74,ties[1])
nut('A_tie_nut',5,76.8,ties[0])
nut('B_tie_nut',5,74.5,ties[1])
for i,(tag,s,p,N,m,w,z) in enumerate(stages):
    pre=tag+'_'
    speed=1 if not i else 1/8
    co=speed/ratios[i];spin=co-(speed-co)*s/p
    r=s+2*p;d=m*(s+p)/2
    planets=pattern(N,d);posts=pattern(N,39,pi/N)
    H=z+.5;h=6.5 if i else 7;G=H+h;F=G+w
    t=9 if i else 7.5;rh=F+t+.5-z
    ann=fixed(cyl(60,0,rh),rh,i)
    housing(pre+'ring',cut(ann,gear(r,m,-1,rh+2,True)),z,f'{r} internal teeth. Use clocking template.')
    rear=tube(45,m*(s/2+.88)+1.35,0,h)
    rear=bore(rear,pattern(N,23,pi/N),6.8,-1,h+2)
    rear=bore(rear,planets,4.045,h-5.25,6)
    for q in posts:rear=join(rear,cyl(5.2,h,w,q))
    rear=recess(bore(rear,posts,2.2,-1,h+w+2),posts,7.32,-1,5.1)
    add(pre+'bridge',rear,H,'Posts up. Nut traps on back. Confirm post straightness.',color='blue',spin=co)
    nut(pre+'cage_nut',4,H+.9,posts,co)
    cap(pre+'cage_screw',4,w+10,H+.2,posts,co)
    add(pre+'axle',cyl(4,0,w+10),G-5,f'Ground parallel steel pin 8 x {w+10} smooth straight, select slip fit to 608',planets,'steel',co,co,buy=True)
    b=w-1.4
    g=planet_body(i,p,m,b)
    for side,start in [('rear',0),('front',b-7)]:
        bearing(pre+'planet_bearing_'+side,G+.7+start,8,22,7,'608',planets,co)
        add(pre+'shim_'+side,tube(5.8,4.12,0,.6),G+(.05 if not start else w-.65),'0.60 thrust shim. Flat. Check inner race only.',planets,'cyan',co,co)
    add(pre+'planet',g,G+.7,f'{p} teeth. Two flush 608 seats.',planets,'brass',co,spin,[phase(k,s,p,N) for k in range(N)])
    face=bore(cyl(45,0,t),planets,4.045,-1,6.25)
    face=bore(bore(face,posts,2.2,-1,t+2),posts,3.78,10.2-h,t)
    if not i:
        face=bore(face,pattern(N,26,pi/N),6.5,-1,t+2)
        face=join(join(face,cyl(19.5,t,2)),cyl(17.47,t+2,16))
        face=cut(face,tube(19,16.50,20.55,1.60))
        face=join(face,gear(16,1.5,25.5,59))
        face=cut(face,cyl(5.5,-1,87))
    else:
        face=join(join(face,cyl(26.7,t,2)),cyl(24.97,t+2,39.5))
        face=join(face,driver(50.5,6.5))
        face=recess(bore(cut(face,cyl(9.5,-1,60)),keep,2.72,-1,60),keep,8.32,-1,6.6)
    add(pre+'carrier',face,F,'Journal up. Pin pockets down. '+('Keep four M5 nuts in rear.' if i else 'Integral B sun.'),color='blue' if i else 'cyan',spin=co)
    D,L=(65,20.5) if i else (55,11.5)
    cup=cut(tube(60,D/2-1.5,0,L),cyl(D/2+.035,1.5,L))
    housing(pre+'cup',fixed(vents(cup,L,D/2+5,48,.27),L,i),F+t+.5,'Bearing seat up. Clear all seat edges.')
bearing('A_support',63.5,35,55,10,'61907')
add('A_keeper_shim',tube(19.4,17.57,0,1),73.5,'Thrust washer under retaining ring. Check race contact.',color='cyan',spin=1/8)
# This annulus reserves the full rotating envelope including plier lugs. Actual nominal mass 4 grams.
add('A_clip',tube(22.5,16.5,0,1.5),74.60,'DIN 471 external circlip for 35 mm shaft, 1.50 thick, verify installed OD within 45',color='steel',spin=1/8,buy=True,density=4000/(pi*(22.5**2-16.5**2)*1.5))
plate=vents(tube(60,26,0,8.5),8.5,32,47,.26)
plate=recess(bore(fixed(plate,8.5,0),ties[1],2.7,-1,11),ties[0],8.32,3.3,8)
plate=recess(plate,ties[1],8.32,-1,6)
housing('A_divider',plate,73.5,'Eight B nuts behind. Eight A nuts in front.')
bearing('B_inner',150,50,65,7,'61810')
bearing('B_outer',162,50,65,7,'61810')
add('B_race_inner',tube(26.6,25.08,0,5),157,'Match outer spacer height.',color='blue',spin=1/40)
add('B_race_outer',tube(32.42,31,0,5),157,'Match inner spacer height.',color='case')
add('N_sleeve',tube(26.6,25.08,0,20.5),169,'Seat only against inner race.',color='blue',spin=1/40)
lid=vents(tube(60,30.9,0,10.5),10.5,35,43,.24)
lid=bore(fixed(lid,10.5,1,True,False),ties[1],4.55,5,6)
lid=recess(bore(lid,frame,2.72,-1,13),frame,8.32,-1,5.5)
housing('B_lid',lid,169,'Frame nut seats face cup. Counterbores face out.')
nut('B_frame_nuts',5,169.5,frame)
nut('N_clamp_nuts',5,140.6,keep,1/40)
cap('N_clamp_screw',5,60,140,keep,1/40)
fl=flange()
add('N_flange',fl,189.5,'84 OD. Print socket up. 4 M6 on 68 PCD.',color='blue',spin=1/40)
nut('N_arm_nuts',6,195,arm,1/40)
for p,z in joints:
    add('H_button',cyl(2.5,0,6),z,'5 x 6 printed alignment button.',[p],'cyan')
finish()
