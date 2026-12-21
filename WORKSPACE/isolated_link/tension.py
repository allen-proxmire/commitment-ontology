"""Inverse test. Add a uniform tension T with line energy per length T.
Symmetric, longitudinal motion only, c=hbar=1. Pulses cross transparently."""
from math import hypot,asinh,isclose
import numpy as np

def step(M,L,e,p,T):
    E=hypot(M,p); u=E+p
    # Right end momentum just before the next meeting is p-T*dt.
    # The light cone requires E_in-p_in=M^2/u+T*L.
    w=M*M/u+T*L
    a=M*M/w
    pre=(a-w)/2; Ein=(a+w)/2
    L1=L*u/w
    dt=(L+L1)/2
    assert isclose(p-T*dt,pre,abs_tol=1.e-10)
    assert isclose(L1,L+2*(E-Ein)/T,abs_tol=1.e-10)
    u1=a+2*e
    e1=e*w/u1
    p1=pre+e+e1
    E1=hypot(M,p1)
    assert isclose(E1+e1,Ein+e,abs_tol=1.e-10)
    # E+p^2/E = d(pE)/dp. Radiation contributes 2e per pulse, tension T-T=0.
    active=2*(p*E-pre*Ein)/T+4*e*dt
    H=2*(E+e)+T*L
    assert isclose(active-H*dt,L1*(p1-e1)-L*(p-e),abs_tol=1.e-9)
    proper=M*(asinh(p/M)-asinh(pre/M))/T
    Lmax=L+2*(E-M)/T if pre<=0<=p else max(L,L1)
    return L1,e1,p1,dt,proper,active,Lmax

def trial(T,M=10,L=1.,e=1.,p=1.,n=1000):
    u=hypot(M,p)+p
    H=2*(hypot(M,p)+e)+T*L; I=e*L*u
    rec=[]; defects=[]
    for _ in range(n):
        L1,e1,p1,dt,proper,cost,Lmax=step(M,L,e,p,T)
        rec.append([L,e,p,dt,proper,cost,Lmax])
        E=hypot(M,p1)
        defects.append([abs((2*(E+e1)+T*L1)/H-1),abs(e1*L1*(E+p1)/I-1)])
        assert 2*I/H**2<=L1<=H/T and T*I/H**2<=e1<=H/2
        L,e,p=L1,e1,p1
    assert np.max(defects)<1.e-9
    return H,I,np.array(rec),np.max(defects)

def independent():
    # Integrate coordinate, momentum, proper time and active draw until contact.
    from scipy.integrate import solve_ivp
    largest=0.
    for M,L,e,p,T in [(10,1,1,1,2),(10,1,1,0,2),(10,1,1,-1,2),
                     (12,2,.8,.3,.5),(8,1,1,1.2,2.2)]:
        for k in range(15):
            def rhs(t,y):
                x,w,_,_=y
                E=hypot(M,w)
                return [w/E,-T,M/E,2*(E+w*w/E)+4*e]
            def contact(t,y): return t-L/2-y[0]
            contact.terminal=True
            sol=solve_ivp(rhs,[0,500],[L/2,p,0.,0.],events=contact,
                          rtol=1e-12,atol=1e-13,method='DOP853')
            assert sol.status==1
            x,w,proper,cost=sol.y[:,-1]
            # Solve final mass shell directly from incoming total energy and momentum.
            Et=hypot(M,w)+e
            Pt=w+e
            reflected=(Et*Et-Pt*Pt-M*M)/(2*(Et+Pt))
            measured=np.array([2*x,reflected,Pt+reflected,sol.t[-1],proper,cost])
            ex=step(M,L,e,p,T)
            largest=max(largest,max(abs(measured-ex[:6])))
            L,e,p=ex[:3]
    assert largest<1.e-8
    print('ODE event check, 75 flights, worst absolute difference %.3g'%largest)

def main():
    print('T, min/max meeting separation, widest separation between events, min/max energy per pulse, min/max duration, max relative invariant drift')
    for T in (.5,1.,1.8,2.,2.2,3.,4.):
        H,I,Z,err=trial(T)
        print(T,*np.round([Z[:,0].min(),Z[:,0].max(),Z[:,6].max(),Z[:,1].min(),Z[:,1].max(),
                           Z[:,3].min(),Z[:,3].max()],8),'%.2g'%err)
        if T==2:
            assert np.allclose(Z[:,0:4],1)
            assert np.allclose(Z[:,5],H)
            print('periodic H, I, duration, endpoint proper time, P6 total per flight / delta',
                  H,I,*Z[0,3:6])
            for budget in (2,6):
                print('budget, flights with 1 protected, delta=0.01, light only, full',
                      budget,int((budget-1)/.04),int((budget-1)/(.01*H)))
    print('same tension, change starting momentum and energy')
    for p,e in [(0,1),(-1,1),(1,.9),(1,1.1)]:
        H,I,Z,err=trial(2.,p=p,e=e)
        print(p,e,'extreme separation, total active / (H times duration)',*np.round(
            [Z[:,0].min(),Z[:,6].max(),Z[:,5].sum()/(H*Z[:,3].sum())],9))

if __name__=='__main__':
    main()
    independent()
