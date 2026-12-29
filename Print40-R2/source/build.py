"""Print40 R2. Drive axis Z, motor at minus Z. Basic dimensions in mm."""
from kernel import *
bolts=pattern(8,55,pi/8)
m5=[complex(u*23.57,v*23.57) for u in [-1,1] for v in [-1,1]]
output=pattern(5,11.2)
keys=pattern(5,12.4,pi/5)
def fixed(a,z,H):
    a=bore(a,bolts,2.75,-1,H+2)
    for i,j in enumerate([0,32,45,82,93,155,181]):
        lo=max(z-1,j-5.3);hi=min(z+H+1,j+5.3)
        if hi>lo:a=bore(a,pattern(2,55,(i%2)*pi/2),2.07,lo-z,hi-lo)
    return a
def bearing(name,code,ri,rout,w,z,points=(0j,),orbit=0):
    add(name,tube(rout,ri,0,w),z,code+' bearing '+str(int(2*ri))+' x '+str(int(2*rout))+' x '+str(w),points,'steel',orbit,orbit,buy=True,density=5)
def pin(name,d,L,z,points,orbit):
    add(name,cyl(d/2,0,L),z,f'Ground pin {d} x {L} nominal. Check fit before assembly',points,'steel',orbit,orbit,buy=True)
def nut(name,af,th,d,z,points,orbit):
    add(name,cut(hexprism(af,0,th),cyl(d/2,-1,th+2)),z,f'M{d} full hex nut, {af} across flats',points,'steel',orbit,orbit,buy=True)
def bolt(name,d,L,z,points,orbit):
    cap=7 if d==4 else 8.5
    add(name,join(cyl(d/2,0,L),cyl(cap/2,L,d)),z,f'M{d} x {L} socket head screw',points,'steel',orbit,orbit,buy=True)
def shim(name,ri,ro,z,points,orbit):
    add(name,tube(ro,ri,0,.5),z,f'Shim washer {2*ri} x {2*ro} x 0.5, clear shields',points,'steel',orbit,orbit,buy=True)
def receiver(a,pts,af,z,h):
    for p in pts:a=cut(a,hexprism(af,z,h,p))
    return a
def drilled(a,pts,r,depth):return bore(a,pts,r,-1,depth+1)
def planet(n,m,w,rb,bw):
    h=w-1.2
    a=cut(gear(n,m,0,h),cyl(rb-1.05,-1,h+2))
    for z in (-1,h-bw):a=cut(a,cyl(rb+.015,z,bw+1))
    return a
# Motor plate. Motor pilot enters the lower face. Nut recesses face inward.
a=fixed(cyl(60,0,8),-8,8)
a=cut(cut(a,cyl(16,-1,10)),cyl(19.15,-1,3))
a=receiver(bore(a,m5,2.75,-1,10),m5,8.35,3.45,6)
add('M_motor_mount',a,-8,'NEMA 23. Ø38.3 pilot x 2. Four captured M5 nuts. Print pilot down.')
nut('M_motor_nut',8,4,5,-4.55,m5,0)
# Input sun printed flat gear face down. The rear boss faces up during printing.
def input_sun(rad,flat):
    a=join(cyl(15,0,6),gear(36,1.15,6,21.4))
    hole=cut(cyl(rad,-1,30),prism([(-5,flat),(5,flat),(5,7),(-5,7)],3,27))
    return cut(a,hole)
add('A_input_sun',input_sun(4.045,3.545),-5.5,'8 mm D shaft, flat to +Y. Reverse Z for the bed as in STL.',color='cyan',spin=1)
if not stepmode:
    b=tm.load_mesh(root/'print'/'A_input_sun.stl')
    b.apply_transform(tm.transformations.rotation_matrix(pi,[1,0,0]));b.apply_translation([0,0,-b.bounds[0,2]])
    b.export(root/'print'/'A_input_sun.stl')
# Sun speed, carrier speed and planet spin are fractions of motor speed.
speed=1.
for i,(tag,s,p,N,m,w,z) in enumerate(stages):
    prefix=tag+'_';r=s+2*p;d=m*(s+p)/2;H=w+17
    co=speed*s/(s+r);spin=co-(speed-co)*s/p
    planets=pattern(N,d);posts=pattern(N,41,pi/N)
    rr,bw,ar=(11,7,4) if i==2 else (8,5,2.5)
    Z=z+.5;F=Z+7+w
    ring=fixed(cut(cyl(60,0,H),gear(r,m,-1,H+2,True)),z,H)
    add(prefix+'ring',ring,z,f'{r} inward teeth. Input side on bed. X datum at first inward tooth.',color='case')
    add(prefix+'planet',planet(p,m,w,rr,bw),Z+7.6,f'{p} teeth. Seat one bearing flush each end.',planets,'brass',co,spin,[phase(k,s,p,N) for k in range(N)])
    for j in (0,1):
        bearing(prefix+'planet_bearing_'+str(j+1),'608' if i==2 else '625',ar,rr,bw,Z+7.6+j*(w-1.2-bw),planets,co)
        shim(prefix+'inner_shim_'+str(j+1),ar+.1,6 if i==2 else 4,Z+7.05+j*(w-.6),planets,co)
    pin(prefix+'axle',int(ar*2),w+10,Z+2,planets,co)
    # The bridge and front carrier are both structural. The screw bosses
    # maintain the race stack length without preloading the planet teeth.
    rear=tube(46,(s/2+1)*m+1,0,7)
    rear=bore(rear,planets,ar+.04,1.8,6)
    for q in posts:rear=join(rear,cyl(4.85,7,w,q))
    rear=bore(rear,posts,2.18,-1,w+10)
    rear=receiver(rear,posts,7.32,-1,5.1)
    add(prefix+'bridge',rear,Z,'Rear bridge with integral posts. Captured nuts face motor. Posts up.',color='blue',spin=co)
    nut(prefix+'cage_nut',7,3.2,4,Z+.9,posts,co)
    bolt(prefix+'cage_screw',4,w+10,Z+.2,posts,co)
    face=drilled(cyl(46,0,9),planets,ar+.04,5.2)
    face=bore(bore(face,posts,2.2,-1,12),posts,3.85,3.2,7)
    ri,ro,bb=[(27.5,36,9),(20,26,7),(17.5,23.5,7)][i]
    face=join(face,cyl(ri+1.5,9,2.5))
    face=join(face,cyl(ri-.015,11.5,bb if i<2 else 37.85))
    if i<2:
        _,nexts,_,_,nextm,nextw,_=stages[i+1]
        face=join(face,gear(nexts,nextm,11.5+bb,nextw+8.9))
        face=cut(face,cyl(9,-1,80))
        desc='Carrier plus integral next sun. Journal up. Indicated axle sockets on bed.'
    else:
        face=receiver(bore(face,output,2.62,-1,55),output,8.25,-1,6.2)
        face=bore(face,keys,2.53,41.15,10)
        desc='Through-bolted hollow drive interface. Five nuts trapped on gear side. Journal up.'
    add(prefix+'carrier',face,F,desc,color='cyan',spin=co)
    start=z+H
    length=bb+2 if i<2 else 26
    mid=cut(cut(cyl(60,0,length),cyl(ro-1.9,-1,length+2)),cyl(ro+.015,2,length))
    add(prefix+'support',fixed(mid,start,length),start,'Bearing cup open toward arm. Print shoulder down.')
    bearing(prefix+'main',['6811','6808','6807'][i],ri,ro,bb,start+2)
    if i<2:
        lid=fixed(tube(60,ro-1.9,0,2),start+length,2)
        add(prefix+'retainer',lid,start+length,'Flat cover captures bearing outer ring')
    speed=co
# Twin C bearings. Spacer tubes isolate the two races.
bearing('C_front_main','6807',17.5,23.5,7,174)
add('C_bearing_inner',tube(19,17.55,0,10),164,'Inner race spacer, match outer length',spin=speed)
add('C_bearing_outer',tube(23.4,21.8,0,10),164,'Outer race spacer, match inner length')
add('C_nose_spacer',tube(18.85,17.55,0,14),181,'Drive sleeve shim. Check assembled end play.',spin=speed)
lid=cut(tube(60,19.5,0,10),cyl(21.6,-1,3))
lid=receiver(bore(lid,m5,2.75,-1,12),m5,8.35,-1,5.6)
add('N_frame_plate',fixed(lid,181,10),181,'47.14 mm square mounting. Flat face, no register. Needs centre opening and flush screws.')
nut('N_frame_nuts',8,4,5,181.6,m5,0)
# External load interface. Five through bolts join it to the C carrier.
arm=pattern(4,34,pi/4)
flange=receiver(bore(cyl(42,0,12),arm,3.3,-1,14),arm,10.35,-1,6.6)
flange=bore(bore(flange,output,2.62,-1,14),output,4.6,6.5,7)
flange=drilled(flange,keys,2.53,8.2)
pin('N_drive_keys',5,16,186.925,keys,speed)
add('N_arm_flange',flange,195,'Ø84. Four M6 nuts on Ø68. Bolt from arm side. Keep heads flush.',color='blue',spin=speed)
nut('N_arm_nut',10,5,6,195.6,arm,speed)
bolt('N_hub_bolt',5,55,146.5,output,speed)
nut('N_hub_nut',8,4,5,146.7,output,speed)
for i,j in enumerate([0,32,45,82,93,155,181]):
    pin('T_locator_'+str(i+1),4,10,j-5,pattern(2,55,(i%2)*pi/2),0)
# Tie rods, washers, nuts
add('T_rod',cyl(2.5,0,220),-22,'M5 x 220 threaded rod',bolts,'steel',buy=True)
for i,(wz,nz) in enumerate([(-9,-13),(191,192)]):
    add('T_washer_'+str(i+1),tube(4.95,2.7,0,1),wz,'M5 washer, OD 10, t1',bolts,'steel',buy=True)
    nut('T_hex_'+str(i+1),8,4,5,nz,bolts,0)
finish()

