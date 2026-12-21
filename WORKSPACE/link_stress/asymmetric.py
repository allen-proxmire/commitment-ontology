"""Exact flight map evaluated in floating point. Right is +1, left is -1."""
from math import hypot, asinh, prod
from dataclasses import dataclass
import numpy as np

@dataclass
class End:
    m: float
    x: float
    p: float

    @property
    def E(self): return hypot(self.m,self.p)

@dataclass
class Ray:
    x: float
    s: int
    e: float

def start(m=(10,10),p=(-1,1),rays=((0,1,1),(1,-1,1)),L=1.):
    return ([End(m[i],L*i,p[i]) for i in range(2)], [Ray(L*x,s,e) for x,s,e in rays])

cases={
    'repeat': {},
    'mass only': dict(m=(4,16)),
    'energy': dict(rays=((0,1,1.3),(1,-1,.7))),
    'offset': dict(rays=((.27,1,1),(1,-1,1))),
    'mixed': dict(m=(4,16),p=(-1.6,1),rays=((.27,1,1.3),(1,-1,.7))),
    'single':dict(m=(4,16),p=(-1,0),rays=((0,1,1),)),
    'three':dict(m=(3,11),p=(.6,-.2),rays=((0,1,.4),(.2,1,.6),(.8,-1,.7)))}

def totals(ends,rays,T):
    L=ends[1].x-ends[0].x
    H=sum(b.E for b in ends)+sum(r.e for r in rays)+T*L
    P=sum(b.p for b in ends)+sum(r.s*r.e for r in rays)
    D=sum(b.x*b.E for b in ends)+sum(r.x*r.e for r in rays)+T*L*(ends[0].x+ends[1].x)/2
    return H,P,D

def advance(ends,rays,T):
    # Contact when the remaining distance b equals integral (1-s*v) dt.
    def time(r):
        s=r.s
        z=ends[int(s>0)]
        b=s*(z.x-r.x)
        return b*(1+(z.E+s*z.p)/(z.E-s*z.p+T*b))/2
    times=[time(r) for r in rays]
    dt=min(times)
    assert dt>0
    active=[]; proper=[]
    L=ends[1].x-ends[0].x
    com=sum(z.p for z in ends)
    peak=L
    ttop=(com*ends[0].m/(ends[0].m+ends[1].m)-ends[0].p)/T
    if 0<ttop<dt:
        peak=L+sum(z.E-hypot(z.m,z.p-s*T*ttop) for s,z in zip((-1,1),ends))/T
    for s,z in zip((-1,1),ends):
        q=z.p-s*T*dt
        E=hypot(z.m,q)
        z.x+=dt*(z.p+q)/(z.E+E)
        active.append(s*(z.p*z.E-q*E)/T)
        proper.append(s*z.m*(asinh(z.p/z.m)-asinh(q/z.m))/T)
        z.p=q
    light=2*sum(r.e for r in rays)*dt
    hits=[]
    for i,r in enumerate(rays):
        r.x+=r.s*dt
        if abs(times[i]-dt)<1.e-12:
            s=r.s
            z=ends[int(s>0)]
            assert abs(z.x-r.x)<1.e-9
            w=z.E-s*z.p
            en=r.e*w/(z.E+s*z.p+2*r.e)
            hits.append((s,i,r.e,w,en))
            E=z.E+r.e
            z.p+=s*(r.e+en)
            assert abs(z.E+en-E)<1.e-10
            r.x=z.x; r.e=en; r.s=-s
    assert ends[0].x<ends[1].x
    return dt,hits,max(peak,ends[1].x-ends[0].x),active,light,proper

def simulate(args,events=1000,T=2.):
    ends,rays=start(**args)
    H,P,D=totals(ends,rays,T)
    t=0.; defect=0.; lengths=[]; peaks=[]; energies=[]; hits={1:[],-1:[]}
    for k in range(events):
        lengths.append(ends[1].x-ends[0].x)
        energies.extend(r.e for r in rays)
        dt,arr,peak,*_=advance(ends,rays,T)
        t+=dt; peaks.append(peak)
        for s,i,e,w,en in arr: hits[s].append((t,i,e,w,en,t-s*ends[int(s>0)].x))
        h,p,d=totals(ends,rays,T)
        defect=max(defect,abs(h-H),abs(p-P),abs(d-(D+P*t))/max(1,t))
    assert defect<2.e-8
    N=len(rays)
    A=hits[1];B=hits[-1]
    j=next(k for k,b in enumerate(B) if b[1]==A[0][1] and b[0]>A[0][0])
    B=B[j:]
    Q=[]; a=[]
    for i in range(min(len(A)-N,len(B))-1):
        assert A[i][1]==B[i][1]==A[i+N][1]
        assert abs(A[i][4]-B[i][2])<1.e-10
        assert abs(B[i][4]-A[i+N][2])<1.e-10
        r=A[i+1][5]-A[i][5]; l=B[i+1][5]-B[i][5]
        assert abs(A[i][4]*l*A[i+1][3]-A[i][2]*r*A[i][3])<1.e-7
        Q.append(A[i][2]*r); a.append(A[i][3]*B[i][3])
    K=np.array([a[i]*prod(Q[i:i+N]) for i in range(len(Q)-N+1)])
    error=max(abs(K/K[0]-1))
    assert error<1.e-7
    gaps=np.diff([z[0] for z in A])
    return np.array([min(lengths),max(peaks),min(energies),max(energies),
                     min(gaps),max(gaps),K[0],error,defect])

def independent():
    from scipy.integrate import solve_ivp
    from pathlib import Path
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'isolated_link'))
    from tension import step
    big=0.; n=0; T=2.
    for args in cases.values():
        ends,rays=start(**args)
        for _ in range(25):
            signs=[r.s for r in rays]
            y=[ends[0].x,ends[0].p,ends[1].x,ends[1].p]+[r.x for r in rays]
            def rhs(t,y):
                return [y[1]/hypot(ends[0].m,y[1]),T,y[3]/hypot(ends[1].m,y[3]),-T,*signs]
            def contact(k,s):
                def fun(t,y):return s*(y[2 if s>0 else 0]-y[4+k])
                fun.terminal=True
                return fun
            sol=solve_ivp(rhs,[0,100],y,events=[contact(i,s) for i,s in enumerate(signs)],
                          rtol=1.e-12,atol=1.e-13,method='DOP853')
            assert sol.status==1
            dt,hits,*_=advance(ends,rays,T)
            v=sol.y[:,-1]
            for s,i,e,w,en in hits:
                j=int(s>0); ip=2*j+1; m=ends[j].m
                Et=hypot(m,v[ip])+e; Pt=v[ip]+s*e
                er=(Et*Et-Pt*Pt-m*m)/(2*(Et+s*Pt))
                v[ip]=Pt+s*er
                big=max(big,abs(er-en))
            big=max(big,abs(dt-sol.t[-1]),max(abs(v[:4]-[ends[0].x,ends[0].p,ends[1].x,ends[1].p])))
            n+=1
    for p in (-1.,0.,1.2):
        L=1.; e=.9
        ends,rays=start(p=(-p,p),rays=((0,1,e),(1,-1,e)))
        for _ in range(60):
            L,e,p,dt,proper,active,peak=step(10,L,e,p,T)
            t,arr,mx,act,light,tau=advance(ends,rays,T)
            assert len(arr)==2
            big=max(big,max(abs(np.array([L,e,p,dt,proper,active,peak])-
                    [ends[1].x-ends[0].x,rays[0].e,ends[1].p,t,tau[1],sum(act)+light,mx])))
    print('independent integration contacts',n,'old symmetric comparisons',180,'largest error',big)
    assert big<1e-8

if __name__=='__main__':
    print('5000 event times. min/max L, min/max ray energy, min/max right gap, K, relative drift K, balance error')
    for name,args in cases.items():
        row=simulate(args,5000)
        print(name,*(f'{x:.9g}' for x in row))
    independent()
