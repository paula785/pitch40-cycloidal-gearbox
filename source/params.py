import numpy as np
from math import pi
R=81.; e=6.; rr=11.; pr=43.; ro=9.; c=.07; h=.06
stages=[('A',5,14,0),('B',8,60,76)]
def pattern(n,r,phi=0):
    return [complex(r*np.exp(1j*(2*pi*k/n+phi))) for k in range(n)]
def profile(n,angle=0,gap=c,count=720):
    # roller-centre path in the disc frame, offset along its exact normal
    a=np.exp(1j*np.arange(count)*2*pi/count)
    w=a**(n+1)
    d=R*a-e*(n+1)*w
    return (R*a-e*w-(rr+gap)*d/abs(d))*np.exp(1j*angle)

