"""Variable-pull comparison. Instantaneous two-body potential in one chosen frame."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'link_stress'))
from asymmetric import start,cases
from math import hypot,asinh,sqrt,cosh
from scipy.optimize import brentq
from scipy.integrate import quad,solve_ivp

def work(L):
    return 2*asinh(sqrt(max(0.,L-1)))**2

def force(L):
    # Stage evaluations past an event use the tangent for the root finder only.
    if L<=1:return 2.
    return 2*asinh(sqrt(L-1))/sqrt(L*(L-1))

def roundtime(e,m,L):
    def recip(q):
        U=work(L)+sum(hypot(x,e)-hypot(x,q) for x in m)
        return 1/force(cosh(sqrt(max(0.,U)/2))**2)
    return 2*quad(recip,0,e,epsabs=2.e-13,epsrel=2.e-13)[0]

def periodic(m=(10,10),L=1.):
    e=brentq(lambda z:roundtime(z,m,L)-L,.01,5.,xtol=2.e-15)
    peak=cosh(sqrt((work(L)+sum(hypot(x,e)-x for x in m))/2))**2
    return e,peak,dict(m=m,L=L,p=(-e,e),rays=((0,1,e),(1,-1,e)))

def trace(args,n=100,tol=2.e-11,constant=False,history=False):
    ends,rays=start(**args)
    A,B=ends
    def budget():
        L=B.x-A.x
        U=2*L if constant else 2+work(L)
        D=A.x*A.E+B.x*B.E+sum(r.e*r.x for r in rays)+(A.x+B.x)*U/2
        return (A.E+B.E+sum(r.e for r in rays)+U,
                A.p+B.p+sum(r.e*r.s for r in rays),D)
    H,P,D=budget()
    t=0.; lo=hi=B.x-A.x
    defect=moment=0.; out=[]; status='limit'; count=0
    for j in range(n):
        L=B.x-A.x
        assert L>0 and (constant or L>=1-1e-9)
        if not constant and L<=1+2e-12 and B.p/B.E-A.p/A.E<=0:
            status='floor'; break
        signs=[r.s for r in rays]
        def rhs(t,y):
            F=2. if constant else force(y[2]-y[0])
            return [y[1]/hypot(A.m,y[1]),F,y[3]/hypot(B.m,y[3]),-F,*signs]
        def floor(t,y):return y[2]-y[0]-(0. if constant else 1.)
        floor.direction=-1
        floor.terminal=True
        def top(t,y):return y[3]/hypot(B.m,y[3])-y[1]/hypot(A.m,y[1])
        top.direction=-1
        def event(i,s):
            def hit(t,y):return s*(y[2 if s>0 else 0]-y[4+i])
            hit.terminal=True
            return hit
        events=[floor,top]+[event(i,r.s) for i,r in enumerate(rays)]
        sol=solve_ivp(rhs,[0.,100.],[A.x,A.p,B.x,B.p,*[r.x for r in rays]],
                      events=events,method='DOP853',rtol=tol,atol=tol/10,
                      dense_output=history,max_step=.25)
        assert sol.status==1
        if history:
            import numpy as np
            u=np.linspace(0,sol.t[-1],35)
            z=sol.sol(u)
            out.extend(zip(t+u,z[2]-z[0]))
        for y in sol.y_events[1]:hi=max(hi,y[2]-y[0])
        t+=sol.t[-1]
        A.x,A.p,B.x,B.p=map(float,sol.y[:4,-1])
        L=B.x-A.x
        lo=min(lo,L); hi=max(hi,L)
        for i,r in enumerate(rays):r.x=float(sol.y[4+i,-1])
        hit_any=False
        for r in rays:
            s=r.s; z=ends[int(s>0)]
            if abs(z.x-r.x)>max(2.e-10,10*tol):continue
            hit_any=True
            en=r.e*(z.E-s*z.p)/(z.E+s*z.p+2*r.e)
            z.p+=s*(r.e+en); r.x=z.x; r.s=-s; r.e=en
        h,p,d=budget()
        defect=max(defect,abs(h-H),abs(p-P))
        moment=max(moment,abs(d-D-P*t))
        if hit_any:count+=1
        if not hit_any or (not constant and L<=1+2.e-12 and B.p/B.E-A.p/A.E<=0):
            status='floor'; break
    assert defect<1.e-6
    return (status,count,t,lo,hi,defect,moment),out

def grid():
    m=(4,16)
    e,_,base=periodic(m,1.10)
    return {**cases,'raised repeat':base,
        'raised offset':dict(base,rays=((.025,1,e),(1,-1,e))),
        'raised energy':dict(base,rays=((0,1,e+.025),(1,-1,e-.025))),
        'raised both':dict(base,rays=((.025,1,e+.025),(1,-1,e-.025))),
        'raised large':dict(base,rays=((.25,1,e+.25),(1,-1,e-.25)))}

def main():
    print('periodic by quadrature. masses, initial L, energy and impulse, peak L, computed duration')
    for m in ((10,10),(4,16)):
        for L in (1.,1.01,1.10):
            e,peak,args=periodic(m,L)
            row,_=trace(args,1,tol=5.e-13)
            assert abs(row[2]-L)<1.e-8 and abs(row[4]-peak)<1.e-8
            print(m,L,*(f'{x:.11g}' for x in [e,peak,roundtime(e,m,L)]))
    print('test, status, event times, time, min L, peak L, energy/momentum error, max moment defect')
    for name,args in grid().items():
        row,_=trace(args,500)
        print(name,*row[:2],*(f'{x:.9g}' for x in row[2:]),flush=True)
    print('leading initial interval-average fractional imbalance speed, f=1')
    e,_,_=periodic()
    rate=2*e/hypot(10,e)
    for dt in (1.e-2,1.e-4,1.e-6,1.e-8):
        print(dt,sqrt(rate/dt))
    print('force, work, work+2-L*force')
    for L in (1.,1.01,1.05,1.1,1.2):
        print(L,force(L),work(L),work(L)+2-L*force(L))
if __name__=='__main__':main()
