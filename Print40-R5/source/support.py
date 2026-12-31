"""Screen vertical sun bending, pin compliance and as-exported print overhangs."""
from gears import *
import trimesh as tm,csv
def write(name,rows):
    with (root/'inspection'/name).open('w',newline='') as f:csv.writer(f).writerows(rows)
def second(t,z):
    I=0
    for vs in t.section([0,0,1],[0,0,z]).discrete:
        x,y=vs[:,:2].T
        j=abs((((x[:-1]*y[1:]-x[1:]*y[:-1])*(y[1:]**2+y[1:]*y[:-1]+y[:-1]**2))).sum()/12)
        I+=j if np.hypot(x,y).max()>3 else -j
    return I
data=[['stage','output_Nm','sharing','Z_modulus_MPa','pilot_free_travel_mm','net_force_N','pilot_reaction_N','unpropped_at_load_mm','propped_at_load_mm','unpropped_root_core_MPa','propped_root_core_MPa','journal_step_MPa','gear_I_mm4','journal_I_mm4']]
axles=[['stage','output_Nm','active_planets','support_span_mm','load_inset_mm','pin_mid_deflection_mm','pin_bending_MPa']]
for i,(tag,s,p,N,m,w,z) in enumerate(stages):
    part,base,gear_end,step,L,a,bore=('A_carrier',27.4,67.6,68.2,71.8,38.2,4.4) if i else ('A_sun',7.5,37.4,38,41.6,23,0)
    t=tm.load_mesh(root/'print'/(part+'.stl'))
    I=second(t,base+a); neck=second(t,base+step-.3); journal=second(t,base+step+1)
    D=m*(s-2*ded(m));S=pi*(D**4-bore**4)/(32*D)
    def compliance(x,y):
        v=0
        for start,end,moment in [(0,gear_end,I),(gear_end,step,neck),(step,L,journal)]:
            def integ(t):return (x*y*t-(x+y)*t*t/2+t**3/3)/moment
            if min(x,y)>start:v+=integ(min(end,x,y))-integ(start)
        return v/E
    for T in (14.5,22):
        Ft=T*1000/(5*.85 if i else 40*.85**2)/(s*m/2)
        Fn=Ft/cos(pressure(m))
        for active in [N,2,1]:
            span=w+5;u=2.5+1+3.5;force=Fn/active
            mid=force*u*(3*span**2-4*u**2)/(24*200000*pi*8**4/64)
            axles.append([tag,T,active,span,u,round(mid,5),round(force*u*32/(pi*8**3),3)])
        cases=[('one',1),('adjacent equal',cos(pi/N)),('all equal',0)]
        if i:cases.extend([('opposed 75/25',.5),('opposed 60/40',.2)])
        for case,factor in cases:
            for E in [2786.4,2386.8]:
                for gap in [0,.065,.15]:
                    F=Fn*factor
                    R=max(0,(F*compliance(a,L)-gap)/compliance(L,L))
                    bare=F*compliance(a,a)
                    result=bare-R*compliance(a,L)
                    assert 0<=result<=bare
                    data.append([tag,T,case,E,gap]+[round(x,5) for x in (F,R,bare,result,F*a/S,abs(F*a-R*L)/S,R*(L-step)*3.97/journal,I,journal)])
write('sun_support.csv',data);write('axles.csv',axles)
roofs=[['part','total_mm2','height_mm','area_by_height_mm2']]
for f in sorted((root/'print').glob('*.stl')):
    t=tm.load_mesh(f)
    z=t.triangles_center[:,2].round(4)
    mask=(t.face_normals[:,2]<-.99999)&(z>.001)
    heights=sorted(set(z[mask]))
    roofs.append([f.stem,round(t.area_faces[mask].sum(),3),' / '.join(map(str,heights)),' / '.join(str(round(t.area_faces[mask&(z==h)].sum(),2)) for h in heights)])
write('roofs.csv',roofs)
