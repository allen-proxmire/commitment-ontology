"""Continuous C1 progress with instantaneous equilibration of log-flow bulk."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'moving_clue'))
from crowd import green
from math import log,exp,expm1
from scipy.special import exp1
from scipy.optimize import brentq
from scipy.integrate import quad
d=1/3
L=log(3)
# parameter z is the upper log gap, log(f_eq/f_pre).
def pieces(z,m,u):
    h=exp(-u); hi=h*exp(-z); lo=hi-d
    w=log(h/lo)
    return [float((1-m*m)*h**p*(exp1(p*z)-exp1(p*w))) for p in (1,2)]

def cycle(v,m=0,u=None):
    if u is None:u=m*L
    zmax=log(1.5)-u
    assert zmax>0
    def miss(z):return v*pieces(z,m,u)[1]-1
    blocked=miss(zmax)>=0
    z=zmax if blocked else brentq(miss,1e-180,zmax,xtol=1e-190,rtol=1e-14,maxiter=1500)
    t,p=pieces(z,m,u)
    hi=exp(-u-z)
    assert (blocked and v*p>=1-1e-10) or abs(v*p-1)<1e-9
    return 1/t,hi,blocked,z

def slope(v):
    # Differentiate the two integrals at fixed upper log gap and then impose I1=1/v.
    rate,h,blocked,z=cycle(v)
    w=-log(h-d)
    times=pieces(z,0,0)
    dz=[]
    du=[]
    for p,t in enumerate(times,1):
        dz.append((h-d)**(p-1)*h/w-h**p/z)
        du.append(-p*t+(h-d)**(p-1)*d/w)
    change=-1 if blocked else -du[1]/dz[1]
    return rate*(du[0]+dz[0]*change)

if __name__=='__main__':
    print('continuous binary clock, minimum speed for two payments from full',1+1.5)
    for v in [2.5,3,5,8,32]:
        for t in range(101):
            assert ((1-t/100)+1.5)/v<=1
    G=green((0,0,0),64)
    marks=[float(green((0,0,r),72)/G) for r in (1,4,16,32)]
    print('distance 1 4 16 32, static fractional slowdown',*[round(-expm1(-L*m),8) for m in marks])
    print('speed, isolated rate, prepayment fraction, blocked, weak ratio to static, slowdowns at 1 4 16 32')
    for v in [.02,.05,.1,.25,.5,1,1.5,2,3,5]:
        r,h,b,z=cycle(v)
        a=slope(v)
        du=1e-5
        verify=(cycle(v,u=-du)[0]-cycle(v,u=du)[0])/(2*du*r)
        assert abs(verify-a)<1e-7
        line=[cycle(v,m) for m in marks]
        for m,(rate,high,wait,gap) in zip(marks,line):
            # Independent integration in log(-log(f/f_eq)) coordinates.
            u=m*L
            for p in [1,2]:
                z0=log(gap);z1=log(log(exp(-u)/(high-d)))
                I=quad(lambda y:(1-m*m)*exp(-p*(u+exp(y))),z0,z1,epsabs=1e-11)[0]
                if p==1:assert abs(I*rate-1)<1e-8
                elif wait:assert I*v>=1-1e-8
                else:assert abs(I*v-1)<1e-8
        print(v,round(r,8),round(h,8),b,round(a,8),*[round(1-t[0]/r,8) for t in line])
