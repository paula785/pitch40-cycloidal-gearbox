"""Quasistatic sensitivity screen. Not a rating or a fatigue model."""
from params import *
from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]
# PA6-CF and hard-coated aluminum elastic assumptions, MPa
E=1/((1-.38**2)/4500+(1-.33**2)/71000)
def screen(n,t,T,err,kind,fac):
    N=n+1
    th=np.linspace(0,2*pi,361)[:,None]
    if kind=='ring':
        a=2*pi*np.arange(N)[None,:]/N+th/n
        Z=np.exp(1j*a);W=Z**N
        V=R*Z-e*N*W;P=R*Z-e*W
        K=((R*Z-e*N*N*W)*V.conjugate()).real/abs(V)**3
        rad=1/(1/rr+K/(1-(rr+c)*K))
        arm=(V*P.conjugate()).imag/abs(V)
        gap=c+.02
    else:
        arm=pr*np.sin(2*pi*np.arange(6)[None,:]/6-th*(1+1/n))
        rad=np.full_like(arm,1/(1/ro-1/(ro+e+h)))
        gap=h+.02
    # One disc can be early with respect to the other. Also skew the gaps
    # to make one high-leverage pin take up first (a sensitivity case).
    a=np.maximum(arm,0)
    g=np.full_like(a,gap+err)
    g[np.arange(len(a)),a.argmax(axis=1)]=gap-err
    F=T*1000*fac
    # Series compliance with approximate elastic pin deflection; two
    # supports, simple central load; no credit for arm-side counterbalance.
    span=2*t+(36 if kind=='ring' else 14)
    k=1/(3/(t*E)+span**3/(48*205000*(pi*(14**4-8**4)/64)))
    lo=np.zeros((len(a),1));hi=lo+.1
    for _ in range(45):
        m=(lo+hi)/2
        tor=(k*np.maximum(0,m*a-g)*a).sum(axis=1,keepdims=True)
        lo,hi=np.where(tor<F,m,lo),np.where(tor<F,hi,m)
    force=k*np.maximum(0,hi*a-g)
    assert abs((force*a).sum(axis=1)-F).max()<.001
    p=np.sqrt(force*E/(pi*rad*t))
    return [round(force.max(),1),round(p.max(),2),round((force.max()*span/4)*32*14/(pi*(14**4-8**4)),1),round(1000*force.max()*span**3/(48*205000*pi*(14**4-8**4)/64),1)]
rows=[]
for name,n,t,_ in stages:
 for load in (14.5,22):
    T=load if name=='B' else load/(8*.85)
    for kind in ['ring','exit']:
        for desc,err,f in [('equal',0,.5),('biased',.04,.75),('single disc',.06,1.)]:
            rows.append([name,load,kind,desc,round(T,3),err,f]+screen(n,t,T,err,kind,f))
with (root/'inspection'/'contact.csv').open('w',newline='') as f:
    csv.writer(f).writerows([['stage','joint Nm','contact','case','stage Nm','gap error mm','disc share','max N','peak MPa','pin flexural MPa','pin deflection um']]+rows)
for r in rows:print(*r)

