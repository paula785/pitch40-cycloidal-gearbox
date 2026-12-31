"""Print40 R3 • Z from motor towards load. All dimensions in mm.
Run python source/build.py Core40 --mesh (or --step, Duo40, Unit5, Unit8).
"""
from kernel import *
def nut(name,d,z,pts,co=0):
    af,h={3:(5.5,2.4),5:(8,4),6:(10,5),8:(13,6.5)}[d]
    add(name,cut(hexprism(af,0,h),cyl(d/2,-1,h+2)),z,f'M{d} DIN 934 hex nut AF{af} height {h}',pts,'steel',co,co,buy=True)
def cap(name,d,L,z,pts,co=0,invert=False):
    r={3:2.75,5:4.25,6:5}[d]
    v=join(cyl(d/2,0,L),cyl(r,-d if invert else L,d))
    add(name,v,z,f'M{d} x {L} socket cap DIN 912',pts,'steel',co,co,buy=True)
def bearing(name,z,pts=(0j,),co=0,planet=False):
    d,D,b,c=(8,22,7,'608') if planet else (40,68,15,'6008')
    add(name,tube(D/2,d/2,0,b),z,c+' ball bearing '+str(d)+' x '+str(D)+' x '+str(b),pts,'steel',co,co,buy=True,density=4.95)
def recess(body,pts,af,z,h):
    for p in pts:body=cut(body,hexprism(af,z,h,p))
    return body
def ann(a,b,z,h):return tube(a,b,z,h)
def spoke(s,h):
    # Circular sector cutouts leave continuous bearing races, rim and eight ribs.
    for i in range(8):
        def arc(r,ang):return [(r*cos(t+i*pi/4),r*sin(t+i*pi/4)) for t in ang]
        a=np.linspace(-.295,.295,11)
        s=cut(s,prism(arc(62,a)+arc(39,a[::-1]),-1,h+2))
    return s
def pocket(s,z):return cut(s,tube(25.12,21.88,z,2.2))
arm=pattern(4,34,pi/4)
m5=[complex(x*23.57,y*23.57) for x in (-1,1) for y in (-1,1)]
hub=pattern(4,12)
keep=pattern(4,11.8,pi/4)
ties=[pattern(8,72,(1 if model=="Unit8" else i)*pi/8) for i in (0,1)]
# Printed axial indexing buttons are staggered to clear all tie bolts.
index=pattern(4,72,pi/16)
joints=[]
def fixed(s,h,i,bot=True,top=True):
    s=bore(s,ties[i],3.3,-1,h+2)
    if bot:s=bore(s,index,3.14,-1,4.2)
    if top:s=bore(s,index,3.14,h-3.2,4.2)
    return s
def case(name,s,z,h,note,i=0,bot=True,top=True):
    add(name,fixed(s,h,i,bot,top),z,note,color='case')
    if bot:
        add(name+'_index',cyl(3,0,6),z-3,'Printed 6 x 6 locating button. Stand upright.',index,'cyan')
def light(s,rad,qty,rr,h,ang=0):
    return bore(s,pattern(qty,rad,ang),rr,-1,h+2)
# Motor mounting, pocket side up for captured M5 nuts. Pilot is a through register.

m=light(tube(79,19.15,0,7),51,8,12,7,pi/8)
m=recess(bore(m,m5,2.72,-1,10),m5,8.35,2.7,6)
case('M_mount',m,0,7,'NEMA 23 on 47.14 square. Pilot through. Nut seats up.',bot=False)
nut('M_mount_nuts',5,2.7,m5)
# Metal flange wheel hub, 32 OD / 24 PCD / 13 long / 16 boss
wheel=join(cyl(8,0,10),cyl(16,10,3))
wheel=bore(cut(wheel,cyl(4,-1,15)),hub,2,9,6)
add('M_steel_hub',wheel,7,'Stock 8 mm flange hub 32 OD x 13, 16 boss, 4 x 4 on 24 PCD. Includes two radial set screws. Verify dimensions.',color='steel',spin=1,buy=True)
cap('M_adapter_screw',3,12,17,hub,1,True)
nut('M_adapter_nut',3,26.6,hub,1)
wheelbody=bore(cut(tube(42,4.55,0,11),cyl(16.16,-1,2)),hub,1.7,-1,14)
wheelbody=recess(wheelbody,hub,5.78,7.6,5)
wheelbody=recess(bore(wheelbody,arm,3.28,-1,14),arm,10.32,-1,7)
add('M_drive_disc',pocket(wheelbody,8.9),19,'32.32 pilot pocket down. Lock M3 nuts in top seats. M6 nuts face motor.',color='blue',spin=1)
nut('M_drive_nuts',6,20,arm,1)
case('M_shroud',tube(79,65,0,35),7,35,'Fit after setting hub. Full perimeter guard.')
def driven_sun(tag,s,p,m,z,w,speed):
    # 12 mm from mating flange to rear of ring
    pre=tag+'_'
    body=bore(bore(cyl(42,0,11.5),arm,3.3,-1,14),arm,5.35,5,8)
    body=pocket(body,-.1)
    body=join(body,gear(s,m,11.5,12.5+w)) # tip stops 0.5 before carrier
    body=cut(body,cyl(5,-1,11))
    add(pre+'sun',body,z-12,'Sun points up. Four M6 drive screws. Rear annular pilot groove.',color='cyan',spin=speed)
    add(pre+'register',tube(25,22,0,4),z-14,'Centre both annular seats. Check slip fit.',color='cyan',spin=speed)
    cap(pre+'drive_screw',6,16,z-23,arm,speed)
def geartrain(i,tag,s,p,N,m,w,z,speed):
    pre=tag+'_'
    ratio=ratios[i];co=speed/ratio; spin=co-(speed-co)*s/p
    internal=model=='Core40' and i==0
    link=model=='Duo40' and i==0
    more=internal or link
    if not (model=='Core40' and i==1):driven_sun(tag,s,p,m,z,w,speed)
    r=s+2*p;d=m*(s+p)/2
    planets=pattern(N,d);posts=pattern(N,50,pi/N)
    H=z+1; F=H+11.5+w
    rh=F+25.5-z
    case(pre+'ring',cut(cyl(79,0,rh),gear(r,m,-1,rh+2,True)),z,rh,f'{r} internal teeth. Bolt pattern {i+1}.',i)
    # Two plates with captive screw nuts at the rear. All pilot and bearing axes are parallel to the build axis.
    rear=tube(57.8,m*(s/2+.88)+1.35,0,11.5)
    rear=recess(bore(rear,planets,4.08,-1,14),planets,13.36,-1,7.5)
    rear=light(rear,33,N,8.7,11.5,pi/N)
    for q in posts:rear=join(rear,cyl(6.4,11.5,w,q))
    rear=recess(bore(rear,posts,2.7,-1,15+w),posts,8.30,-1,6.5)
    add(pre+'bridge',rear,H,'Integral posts up. Trap M8 axle heads and M5 nuts flat.',color='blue',spin=co)
    nut(pre+'post_nut',5,H+1.5,posts,co)
    cap(pre+'post_screw',5,w+15,H+1.5,posts,co)
    # under-head shank starts H+6.5. F = H+11.5+w. Nut pair ends F+24.
    axle=join(hexprism(13,0,5.3),cyl(4,5.3,w+30))
    add(pre+'axle',axle,H+1.2,f'M8 x {w+30} DIN 931 partial thread hex bolt AF13. Require smooth full shank >= {w+4} mm.',planets,'steel',co,co,buy=True)
    for j in range(2):nut(pre+'axle_nut'+str(j+1),8,F+11+j*6.5,planets,co)
    g=gear(p,m,0,w-2.4)
    g=cut(g,cyl(10,-1,w))
    for L in [-1,w-9.4]:g=cut(g,cyl(11.035,L,8))
    # Remove mass while keeping a solid web around the bearing and below teeth.
    g=light(g,16 if p==30 else 18.5,6,3.1 if p==30 else 4.65,w)
    add(pre+'planet',g,H+12.7,f'{p} teeth. 608 flush on each side.',planets,'brass',co,spin,[phase(k,s,p,N) for k in range(N)])
    for j in range(2):
        bearing(pre+'planet_bearing_'+str(j+1),H+12.7+j*(w-9.4),planets,co,True)
        add(pre+'thrust_'+str(j+1),tube(5.75,4.15,0,1),H+11.6+j*(w-1.2),'Printed thrust ring. Must clear rotating shields.',planets,'cyan',co,co)
    # Hollow between shoulders, with bolt columns left intact.
    face=bore(cyl(57.8,0,11),planets,4.08,-1,14)
    face=bore(bore(face,posts,2.72,-1,14),posts,4.59,5,8)
    face=light(face,35,N,9,11,pi/N)
    face=join(face,cyl(24,11,17))
    face=join(face,cyl(19.965,28,15 if internal else 50))
    if internal:
        _,s2,_,_,m2,w2,z2=stages[1]
        face=join(face,gear(s2,m2,43,z2+12+w2-F-43))
        face=cut(face,cyl(7,-1,120))
        note='Integral second sun. Print gear up. Rear motor end faces bed.'
    else:
        face=join(face,hexprism(33.8,78,10))
        face=recess(bore(face,keep,2.74,-1,91),keep,8.36,-1,10.6)
        note='AF33.8 hex journal up. Capture M5 nuts from gear side.'
        nut(pre+'draw_nut',5,F+5.6,keep,co)
        cap(pre+'draw_screw',5,90,F+5,keep,co)
    add(pre+'carrier',face,F,note,color='cyan' if internal else 'blue',spin=co)
    # Bearing cup and retainer. Spacer and carrier shoulder bear only against inner races.
    count=1 if internal else 2
    S=F+25.5;h=2.5+15*count
    cup=cut(tube(79,31.5,0,h),cyl(34.04,2.5,h))
    cup=spoke(cup,h)
    case(pre+'cup',cup,S,h,'6008 cup open up. Rear lip retains outer ring.',i)
    for j in range(count):bearing(pre+'main_'+str(j+1),F+28+15*j)
    end=S+h+9
    lid=spoke(tube(79,31.5,0,9),9)
    if i==0:
        lid=recess(lid,ties[0],10.35,1.9,8)
        if more or model=='Unit5':
            lid=recess(bore(lid,ties[1],3.3,-1,12),ties[1],10.35,-1,6.55)
            nut('B_case_nut',6,end-8.45,ties[1])
    if not more and model!='Unit5':
        # Case bolts occupy 22.5 + k*45 degrees on both final 8 and 5 stages.
        frame=pattern(8,72)
        lid=recess(bore(lid,frame,3.3,-1,12),frame,10.34,-1,6.55)
        nut('N_frame_nut',6,end-8.45,frame)
    case(pre+'lid',lid,S+h,9,'Outer race keeper. A nuts toward output. B or frame nuts toward motor.',i,True,more or model=='Unit5')
    if not internal:
        # Nose sleeve centres on drive journal; flange pushed on from +Z.
        add(pre+'nose',tube(23.6,20.07,0,20),F+58,'Inner race spacer. Verify end play.',color='cyan',spin=co)
        fl=cut(cyl(42,0,23),hexprism(33.94,-1,11.4))
        fl=recess(bore(fl,arm,3.32,-1,26),arm,10.35,-1,18)
        fl=bore(bore(fl,keep,2.72,-1,26),keep,4.62,17,7)
        fl=pocket(fl,20.9)
        add(pre+'flange',fl,F+78,'Arm or link flange. Arm face down on bed. Hex socket faces up.',color='blue',spin=co)
        nut(pre+'flange_nut',6,F+90,arm,co)
    if link:
        case('B_join_shell',tube(79,65,0,46),end,46,'Fixed link housing over bolted flange and input sun. Use B bolt clocking.',1)
    return co,end
sp=1.
for i,stage in enumerate(stages):
    sp,end=geartrain(i,*stage,sp)
    if i==0:
        X=end
        L={'Core40':130,'Unit5':160,'Unit8':180,'Duo40':160}[model]
        # Ends stop below the front joint plane
        pad=L-X+1.5
        nut('A_case_nut',6,X-7.1,ties[0])
        cap('A_tie',6,L,-pad,ties[0],invert=True)
        if pad>.01:add('A_tie_pad',tube(6.15,3.22,0,pad),-pad,'Printed head spacer. Under motor-side screws.',ties[0])
    else:
        L=120 if model=='Core40' else 180
        pad=X-8.9+L-end
        cap('B_tie',6,L,X-8.9,ties[1])
        add('B_tie_pad',tube(6.15,3.22,0,pad),end,'Printed head spacer. Under forward screws.',ties[1])
assert abs(sp*ratio-1)<1e-8
finish()

