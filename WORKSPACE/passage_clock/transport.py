"""Exact vertex accounting in 1+1 dimensions; weak-field test off axis in 3+1."""
from fractions import Fraction as F
from dataclasses import dataclass
from math import hypot,sqrt
import numpy as np

@dataclass(frozen=True)
class Segment:
    name:str
    t:F
    x:F
    E:F
    p:F
    begin:object
    end:object
    def at(self,t):
        return self.x+self.p*(t-self.t)/self.E
    def live(self,t):
        return (self.begin is None or self.begin<=t) and (self.end is None or t<self.end)

def build(w,r):
    # c=1, sites at +/-1, two helpers at +/-3. w is initial right share.
    U=F(2); base=F(10); helper=F(12); sig=F(1,20)
    p={1:w,-1:1-w}
    d=U*p[-r]; e=d/2
    paths=[]
    def add(name,t,x,E,P=0,begin=None,end=None):
        assert E>=abs(P) and E>0
        paths.append(Segment(name,F(t),F(x),F(E),F(P),begin,end))
    add('hub',0,0,5,end=0);add('hub',0,0,5-2*sig,begin=0)
    # Ideal passive forwarding of the outcome. Directions and energies are
    # identical across outcomes. Internal degenerate flags are prescribed.
    for side in (-1,1):
        for lo,hi in ((0,1),(1,3),(3,None)):
            add('signal',lo,side*lo,sig,side*sig,begin=lo,end=hi)
    add('donor',3,-r,base+d,end=3); add('donor',3,-r,base,begin=3)
    add('receiver',5,r,base+U-d,end=5); add('receiver',5,r,base+U,begin=5)
    add('helper-out',3,3*r,helper,end=3)
    add('helper-out',3,3*r,helper-e,r*e,begin=3)
    add('helper-in',5,-3*r,helper,end=5)
    add('helper-in',5,-3*r,helper+e,-r*e,begin=5)
    add('inner',3,-r,e,r*e,begin=3,end=5)
    add('outer',3,-r,e,-r*e,begin=3,end=5)
    add('return',3,3*r,e,-r*e,begin=3,end=5)
    return paths,d

def check(paths,d,r):
    vertices={}
    for z in paths:
        for t,sign in ((z.begin,1),(z.end,-1)):
            if t is None: continue
            x=z.at(t)
            v=vertices.setdefault((t,x),[0,0]); v[0]+=sign*z.E;v[1]+=sign*z.p
            assert t>=abs(x) # every vertex in or on future of the hub
    assert all(a==b==0 for a,b in vertices.values())
    def totals(t,which=lambda z:True):
        alive=[z for z in paths if z.live(t) and which(z)]
        return sum(z.E for z in alive),sum(z.p for z in alive),sum(z.E*z.at(t) for z in alive)
    start=totals(-1)
    for t in [F(i,4) for i in range(-4,41)]+[F(100)]:
        assert totals(t)==start
    assert start[1]==0
    helper=lambda z:z.name.startswith('helper')
    pair=lambda z:z.name in ('donor','receiver')
    assert totals(5,helper)[2]-totals(-1,helper)[2]==-2*r*d
    assert totals(5,pair)[2]-totals(-1,pair)[2]==2*r*d
    return len(vertices),start

def metric(paths,t,x,y):
    # Retarded wavefront arrival at observer identifies contributing segments.
    # h00 and hyy divided by 2G, R_0y0y divided by G. Avoid exact fronts.
    a=b=tidal=0.
    for z in paths:
        def arrival(s): return s+hypot(x-float(z.at(s)),y)
        if z.begin is not None and t<arrival(z.begin): continue
        if z.end is not None and t>=arrival(z.end): continue
        E=float(z.E);v=float(z.p/z.E);h=1-v*v
        X=x-float(z.x)-v*(t-float(z.t))
        D=sqrt(X*X+h*y*y)
        a+=E*(1+v*v)/D
        b+=E*h/D
        dyy=3*h*h*y*y/D**5-h/D**3
        dtt=3*v*v*X*X/D**5-v*v/D**3
        tidal-=E*((1+v*v)*dyy+h*dtt)
    return np.array([a,b,tidal])

def checked_metric(paths,t,x=1.,y=1.):
    a,b,T=metric(paths,t,x,y)
    # Independent second differences for R_0y0y, away from radiation fronts.
    eps=1.e-3
    dy=metric(paths,t,x,y+eps)[0]+metric(paths,t,x,y-eps)[0]-2*a
    dt=metric(paths,t+eps,x,y)[1]+metric(paths,t-eps,x,y)[1]-2*b
    assert abs(T+(dy+dt)/eps**2)<1.e-4
    return a,T

def main():
    print('initial right share, selected side, moved, missing pair dipole if relabeled, helper compensation, vertices, E P D')
    for w in (F(1,4),F(1,2),F(3,4)):
        for r in (1,-1):
            p,d=build(w,r); n,initial=check(p,d,r)
            print(w,r,d,2*r*d,-2*r*d,n,*initial)
    R,_=build(F(1,2),1); L,_=build(F(1,2),-1)
    print('turning plus double travel, P6 scalar draw / delta, normalized c=1')
    for t in (-1,2,4,6):
        active=[z for z in R if z.live(t)]
        rest=sum((z.E*z.E-z.p*z.p)/z.E for z in active)
        travel=sum(z.p*z.p/z.E for z in active)
        assert rest+travel==51 and rest+2*travel==sum(z.E+z.p*z.p/z.E for z in active)
        print(t,'energy',rest+travel,'travel',float(travel),'draw/delta',float(rest+2*travel))
    print('right minus left outcome, at x=1 y=1. times, delta h00/(2G), delta tidal/G')
    for t in (0.,1.5,2.,3.,3.9,4.2,4.8,5.5,5.9,6.2,7.,8.,12.,25.):
        a,T=np.subtract(checked_metric(R,t),checked_metric(L,t))
        assert abs(metric(R,t,0.,1.)[2]-metric(L,t,0.,1.)[2])<1.e-10
        if t<4: assert abs(T)+abs(a)<1.e-10
        print(t,round(a,8),round(T,8))
    print('first distinct smooth response just after t=4. arrival of common news',sqrt(2))
    # Control: the apparatus starts identically in both cases. A local two-output
    # readout at the hub selects a program. No invisible preparation label enters.
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    readings=np.array([metric(p,8.,1.,1.)[2] for p in (R,L)])
    for op in (np.eye(2),H):
        probs=[]
        for mix in (np.eye(2),H):
            probs.append(np.mean(abs(mix@op.T)**2,axis=0))
        assert np.allclose(probs,.5)
        print('local program probabilities and mean tidal reading for Z and X',np.round(probs,8).ravel(),
              np.round(probs@readings,9))
    assert np.allclose(abs(H@H.T)**2,np.eye(2))
    assert np.allclose(abs((-H)@H.T)**2,np.eye(2))
    # Counter-reading: an engagement at t=0, propagated at speed 1, merely
    # reassigns equal shares at t=1. No energy crosses either local boundary.
    print('instantaneous or delayed relabel only, symmetric example: energy residual at selected and other site',1,-1)
if __name__=='__main__': main()
