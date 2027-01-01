"""R5. Matched 8 x 5 reducer for bench qualification. Units mm. +Z toward output."""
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

def key(side,z,h):
    a=side/2
    return prism([(-a,-a),(a,-a),(a,a),(-a,a)],z,h)
def fixed(s,h,i,bot=True,top=True):
    s=bore(s,ties[i],2.7,-1,h+2)
    for q in pattern(2,54.5,pi/16):
        s=cut(s,loc(key(5.18,-1 if bot else 3.8,h+2 if top else 2.4),q))
    return s
def housing(name,s,z,desc):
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
housing('M_mount',fixed(m,7,0,False),0,'47.14 square. Nut seats up.')
nut('M_mount_nuts',5,2.7,motor)
wheel=join(cyl(8,0,10),cyl(16,10,3))
wheel=bore(cut(wheel,cyl(4,-1,15)),hub,2,9,6)
add('M_steel_hub',wheel,8.5,'Stock 8 mm bore hub OD32 x 13, 16 boss, four plain 4 through on 24 PCD allowing M4 with set screws. Centre in assembly jig.',color='steel',spin=1,buy=True)
cap('M_adapter_screw',4,10,18.5,hub,1,True)
nut('M_adapter_nut',4,25.2,hub,1)
disc=recess(bore(cyl(16,0,7.5),hub,2.09,-1,11),hub,7.32,3.7,5)
def nose(s,L):
    return join(join(s,cyl(5.22,L-.6,.6)),cyl(3.97,L,7))
add('A_sun',nose(join(disc,gear(9,1.51,7.5,37.4)),45.5),21.5,'Flat hub seat down, 8 mm journal up. Use centring jig.',color='cyan',spin=1)
housing('M_shroud',fixed(tube(60,48,0,22.6),22.6,0),7,'Slide on after motor hub alignment.')
add('H_key',key(5,0,205),4,'5 square alignment bar. Print flat. Check straightness.',pattern(2,54.5,pi/16),'cyan')
cap('A_tie',5,100,0,ties[0],invert=True)
cap('B_tie',5,120,92.2,ties[1])
nut('A_tie_nut',5,95.5,ties[0])
nut('B_tie_nut',5,92.8,ties[1])
for i,(tag,s,p,N,m,w,z) in enumerate(stages):
    pre=tag+'_'
    speed=1 if not i else 1/8
    co=speed/ratios[i];spin=co-(speed-co)*s/p
    r=s+2*p;d=m*(s+p)/2
    planets=pattern(N,d);posts=pattern(N,39,pi/N)
    H=100.8 if i else 30;G=H+7;F=G+w
    t=9 if i else 7.6;rh=round(F+5.2+t+.4-z,2)
    ann=fixed(cyl(60,0,rh),rh,i)
    housing(pre+'ring',cut(ann,gear(r,m,-1,rh+2,True)),z,f'{r} internal teeth. Align to clocking sheet.')
    rear=tube(45,m*(s/2+addm(s))+1.35,0,7)
    rear=bore(rear,pattern(N,23,pi/N),6.4,-1,10)
    for q in planets:rear=join(rear,cyl(5.78,7,.8,q))
    rear=bore(rear,planets,4.045,1.8,7)
    for q in posts:rear=join(rear,cyl(5.2,7,w,q))
    rear=recess(bore(rear,posts,2.2,-1,10+w),posts,7.32,-1,5.2)
    add(pre+'bridge',rear,H,'Posts and raised inner-race pads up. Check nut pocket bridges.',color='blue',spin=co)
    nut(pre+'cage_nut',4,H+1,posts,co)
    cap(pre+'cage_screw',4,w+15,H+.2,posts,co)
    add(pre+'axle',cyl(4,0,w+10),G-5,f'Stock parallel pin 8 x {w+10} steel, smooth full land, slip fit to actual 608',planets,'steel',co,co,buy=True)
    b=w-2.
    g=planet_body(i,p,m,b)
    for side,start in [('rear',0),('front',b-7)]:
        bearing(pre+'planet_bearing_'+side,G+1+start,8,22,7,'608',planets,co)
    add(pre+'planet',g,G+1,f'{p} teeth. Two flush 608 bearings.',planets,'brass',co,spin,[phase(k,s,p,N) for k in range(N)])
    plate=tube(45,11.035,.8,5.2)
    for q in planets:plate=join(plate,cyl(5.78,0,.8,q))
    plate=bore(bore(plate,planets,4.045,-1,8),posts,2.17,-1,8)
    if i:plate=recess(plate,keep,8.32,-1,8)
    else:plate=bore(plate,pattern(N,26,pi/N),6.4,-1,8)
    add(pre+'plate',plate,F-.8,'Print pads up. Install pads toward planets. Align bearing seat with carrier.',color='blue',spin=co)
    bearing(pre+'pilot',F+.1,8,22,7,'608',co=co)
    face=bore(bore(cyl(45,0,t),posts,2.2,-1,t+2),posts,3.78,3,t)
    if not i:
        face=bore(face,pattern(N,26,pi/N),6.4,-1,t+2)
        face=join(join(face,cyl(19.5,t,2)),cyl(17.47,t+2,17.8))
        face=nose(join(face,gear(12,2,27.4,67.6)),95.6)
        # Front of pilot pocket relieved by a 45 degree internal taper. Continuous small core hole.
        if stepmode:
            from OCP.BRepPrimAPI import BRepPrimAPI_MakeCone
            taper=BRepPrimAPI_MakeCone(9.75,2.0,7.75).Shape()
        else:taper=mf.Manifold.cylinder(7.75,9.75,2.0,100)
        face=cut(cut(face,cyl(2.2,-1,107)),loc(taper,0,1.9))
    else:
        face=join(join(face,cyl(26.7,t,2)),cyl(24.97,t+2,44))
        face=join(face,driver(55,6.5))
        face=bore(cut(face,cyl(9.5,-1,64)),keep,2.72,-1,64)
    face=cut(face,cyl(11.035,-1,2.9))
    add(pre+'carrier',face,F+5.2,'Journal up. Front pilot bearing seats 1.90 into rear face.',color='blue' if i else 'cyan',spin=co)
    D,L,land=(65,20.6,1.6) if i else (55,11.6,1.6)
    cup=cut(tube(60,D/2-1.5,0,L),cyl(D/2+.035,land,L))
    housing(pre+'cup',fixed(vents(cup,L,D/2+5,48,.27),L,i),round(z+rh,3),'Bearing seat up.')
bearing('A_support',81.8,35,55,10,'61907')
plate=vents(tube(60,26,0,8.6),8.6,32,47,.26)
plate=recess(bore(fixed(plate,8.6,0),ties[1],2.7,-1,11),ties[0],8.32,3.7,7)
plate=recess(plate,ties[1],8.32,-1,6)
housing('A_divider',plate,91.8,'Eight B nuts behind. Eight A nuts in front.')
bearing('B_inner',184,50,65,7,'61810')
bearing('B_outer',196,50,65,7,'61810')
add('B_race_inner',tube(26.6,25.08,0,5),191,'Match outer spacer height.',color='blue',spin=1/40)
add('B_race_outer',tube(32.42,31,0,5),191,'Match inner spacer height.',color='case')
add('N_sleeve',tube(26.6,25.08,0,25),203,'Inner race only.',color='blue',spin=1/40)
seat=vents(tube(60,31,0,5.2),5.2,35,43,.24)
housing('B_frame',recess(fixed(seat,5.2,1),frame,8.32,-1,8),203,'Full-depth M5 hex pockets. Lid retains nuts.')
lid=vents(tube(60,31,0,9.8),9.8,35,43,.24)
lid=bore(fixed(lid,9.8,1,True,False),ties[1],4.55,4,8)
housing('B_lid',bore(lid,frame,2.72,-1,13),208.2,'Counterbores face out.')
nut('B_frame_nuts',5,204.2,frame)
nut('N_clamp_nuts',5,169,keep,1/40)
cap('N_clamp_screw',5,70,168.6,keep,1/40)
add('N_flange',flange(),228,'84 OD. Print socket up. 4 M6 on 68 PCD.',color='blue',spin=1/40)
nut('N_arm_nuts',6,233.5,arm,1/40)
from joint import joint
joint(add,cap,nut)
finish()


