from kernel import *
# All z coordinates measured from NEMA face, nominal mm
hub_pcd=36.0  # provisional COTS four M5 face tap pattern
board=23.0
chip_height=1.5
mag_d=4
shaft_fit=15.16
seat=32.08
def square(w,h,z,l):
    x=w/2;y=h/2
    return prism([(-x,-y),(x,-y),(x,y),(-x,y)],z,l)
def sector(a,half,r,R,z,h):
    t=np.linspace(a-half*pi/180,a+half*pi/180,9)
    return prism([(d*cos(u),d*sin(u)) for d,b in [(r,t),(R,t[::-1])] for u in b],z,h)
def cup(d=mag_d):
    return cut(tube(10.5,(d+.16)/2,0,17),cyl(shaft_fit/2,-1,11))
def spider(half,h=21):
    elast=tube(13.5,7.8,0,h)
    for i in range(8):
        elast=join(elast,sector(i*pi/4+pi/8,half,13,28,0,h))
    return elast
def joint(add,cap,nut):
    rate=1/40
    mp=[complex(x*23.57,y*23.57) for x in [-1,1] for y in [-1,1]]
    motor=bore(join(square(57.2,57.2,0,56),cyl(19.05,56,1.6)),mp,2.72,-1,60)
    add('J_motor',cut(motor,cyl(4.2,55,4)),-56,'NEMA 23 23HS5628-8.0 envelope 56 deep, verify 38.1 pilot x 1.6 and 47.14 square',color='steel',buy=True,density=3.75)
    add('J_motor_shaft',cyl(4,0,21),0,'Included with motor. Round envelope of 8 mm D shaft. Verify 21 projection.',spin=1,buy=True,density=0)
    # Fixed plate, separate frame cheek mounting
    mount=pattern(8,47.5)
    ears=[complex(x*55,y*55) for x in [-1,1] for y in [-1,1]]
    plate=bore(bore(cut(square(132,132,0,6),cyl(42.55,-1,8)),mount,2.75,-1,9),ears,3.35,-1,9)
    add('J_anchor',plate,218,'Frame reference plate. Four 6.7 holes on 110 square. Provide rigid backing.',color='case')
    cap('J_anchor_screw',5,20,204,mount)
    bolt=pattern(4,34,pi/4)
    face=pattern(4,hub_pcd/2)
    a=bore(cyl(42,0,13.5),bolt,3.3,-1,16)
    b=bore(bore(cyl(34,21.5,15),face,2.75,20,18),face,4.6,20,7)
    elast=spider(12.42)
    for i in range(4):
        a=join(a,sector(i*pi/2,10,14.5,28,13.5,21.5))
        b=join(b,sector(i*pi/2+pi/4,10,14.5,28,0,21.5))

    add('J_driver',a,244.5,'Four jaws. Rear face down.',color='blue',spin=rate)
    cap('J_driver_screw',6,25,233,bolt,rate)
    add('J_spider',elast,258.5,'TPU 95A experimental spider. Solid. Gate on torsion and fatigue bench tests.',color='brass',spin=rate)
    add('J_driven_plate',b,258.5,'Jaw tips up in STL. Bolt to purchased clamp before mating.',color='blue',spin=rate)
    cap('J_hub_screw',5,20,285.5,face,rate,True)
    add('J_shaft',cyl(7.5,0,150),295,'Stock 15 x 150 plain ground shaft. Check actual fits.',color='alloy',spin=rate,buy=True)
    hub=bore(tube(24,7.5,0,20),face,2.5,-1,22)
    for z,what in [(295,'drive'),(347,'arm')]:
        add('J_'+what+'_hub',hub,z,'15 mm keyless torque clamp, envelope OD48 x 20 with 4 M5 taps PCD36. VERIFY SUPPLIER before printing.',color='steel',spin=rate,buy=True)
    # independent frame cheeks. Top-access seat. Reserve axial float at far bearing.
    ties=pattern(4,25.5,pi/4)
    feet=[complex(x*39,y*25) for x in [-1,1] for y in [-1,1]]
    for i,z in enumerate((321,396)):
        block=bore(bore(cut(square(96,70,0,14),cyl(13.6,-1,16)),ties,2.22,-1,16),feet,3.35,-1,16)
        block=cut(block,cyl(seat/2,5-.4*i,11))
        add('J_'+('float' if i else 'locating'),block,z,'Seat up. Bolt to rigid cheek through 78 x 50 rectangle.',color='case')
        add('J_6002',tube(16,7.5,0,9),z+5-.2*i,'6002 deep groove 15 x 32 x 9. Envelope.',color='steel',buy=True,density=5)
        add('J_cover',bore(tube(33,13.6,0,4),ties,2.22,-1,6),z+14,'Outer race retainer. Check shield clearance.',color='case')
        cap('J_tie_'+str(i),4,65 if i else 25,z,ties,invert=True)
        nut('J_nut',4,454.6 if i else 339,ties)
    add('J_inner_long',tube(9.65,7.6,0,11),315,'Inner race contact only. Match to bearing.',color='blue',spin=rate)
    add('J_inner_short',tube(9.65,7.6,0,6.2),409.8,'Inner race contact only. Fit collar without bearing preload.',color='blue',spin=rate)
    add('J_stop',tube(17,7.5,0,12),416,'15 bore split stop collar envelope 34 x 12',color='steel',buy=True,spin=rate)
    add('E_rotor',cup(),435,'Bonded shaft-end cup. Seat against shaft end. Through pocket for flush magnet.',color='cyan',spin=rate)
    add('E_magnet',cyl(mag_d/2,0,2),450,'Diametrically magnetized disc 4 x 2. Bond flush with rotor face.',color='mag',spin=rate,buy=True,density=7.5)
    add('E_post',tube(6,2.25,0,37.8),414,'Nonmagnetic spacer, four equal lengths.',ties,'alloy')
    add('E_shim',tube(6,2.25,0,.8),451.8,'Matched 0.8 nominal. Select by field and clearance.',ties,'brass')
    tray=bore(tube(33,8.6,0,2),ties,2.22,-1,4)
    tray=bore(tray,[19j+4,19j-4],1.7,-1,4)
    add('E_tray',tray,452.6,'Chip faces rotor. Bond PCB on outer face. Two cable tie holes at +Y.',color='case')
    add('E_board',square(board,board,0,1.6),454.8,'AS5600 3.3 V compatible breakout. Centred 23 square template, 0.2 adhesive.',color='pcb',buy=True,density=1.85)
    add('E_AS5600',square(6,5,0,chip_height),454.8-chip_height,'Included IC. Centre package on shaft axis. Measure protrusion.',color='dark',buy=True,density=1.3)
