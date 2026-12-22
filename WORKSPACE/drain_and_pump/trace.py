"""An ideal phase meter on the two-site pulse. No channel is asserted by the hop."""
from pump import *
from math import pi,sin,cos,sqrt
import numpy as np

def phases(T,t):
    rows=simulate(t,k=1/(T*log(2)))
    return np.array(rows[-1][7:9])

def state(p):
    return np.array([1.,np.exp(1j*p)])/sqrt(2)

def compare(p):
    u,v=map(state,p)
    visibility=abs(np.vdot(u,v))
    d=np.outer(u,u.conj())-np.outer(v,v.conj())
    separation=abs(np.linalg.eigvalsh(d)).sum()/2
    assert abs(separation**2+visibility**2-1)<1e-10
    return visibility,(1+separation)/2

def main():
    T=6*pi
    D=.15
    print('time, phase on high-first and low-first, fringe visibility if only this meter matters, optimal guess')
    for t in (1.5,T/2,T,T+D,T+D+T/2,2*(T+D)):
        p=phases(T,t)
        print(*[round(x,9) for x in (t,*p,*compare(p))])
    a=phases(T,T)
    b=phases(T,2*(T+D))
    assert compare(a)[0]<1e-11 and abs(compare(b)[0]-1)<1e-11
    # If a distinct register keeps the midpoint marker, the final overlap
    # is the final meter overlap times the saved overlap. The two midpoint
    # states are orthogonal, so a controlled write in this basis is possible.
    u,v=map(state,a)
    x,y=map(state,b)
    saved=abs(np.vdot(np.kron(x,u),np.kron(y,v)))
    print('end with orthogonal midpoint mark kept, visibility',round(saved,12))
    print('fast and slow progress at orthogonality',a/pi,'times pi, whole renewals due',np.floor(a).astype(int).tolist())
    print('charged at half each, hypothetical renewal records',np.floor(a)*.5)
    # Circulation without any draws has fixed available stock 3.
    assert min(np.floor(a)*.5)>3
    first=1/g(2)
    print('continuous unit-gain cutoff, time, relative phase and best guess',
          first,round(first*(g(2)-g(1)),9),round(compare(phases(T,first))[1],9))
    # Direct phase readout at R caused by the first pulse shifting in time.
    for t in (1.5,1.7,1.85,2.15):
        v=[simulate(t,(Clock(0,u,2.,.4),))[-1][8] for u in (.25,.75)]
        print('shifted pulse, time, phase difference magnitude, guess',
              t,round(abs(v[0]-v[1]),10),round(compare(v)[1],10))
    # Global phase only: no relative signal without independent reference.
    assert abs(np.vdot(np.exp(1j*a[0])*state(0),np.exp(1j*a[1])*state(0)))>1-1e-12
    # C8 classification examples, hbar=Gamma=1; no assumption of rates.
    for coupling,count,supplied in ((.30,50,0),(.05,1,0),(.05,50,50),(.05,50,0)):
        print('hypothetical EM opening, own+driven steps, driven, meets illustrative broad and N criteria',
              coupling,count,supplied,coupling<.25 and count-supplied>=50)
if __name__=='__main__':
    main()

def marker():
    # Two possible payment dates control an isolated equal-energy pair
    # of marker modes. Take two instantaneous ideal samples at R.
    # Read the first pulse only if externally measuring, never in the echo run.
    from pump import pulse
    Z=np.eye(2)
    X=Z[::-1]
    total=np.zeros((4,4))
    for t in (1.5,1.85):
        U=np.zeros((4,4))
        for j,a in enumerate((.25,.75)):
            start,finish=pulse(a)
            U[2*j:2*j+2,2*j:2*j+2]=X if start<=t<finish else Z
        assert np.allclose(U.T@U,np.eye(4))
        if t==1.5:
            total=U
        else:
            total=U@total
        the_two=(total@np.kron(Z,[1.,0.]).T).T.reshape(2,2,2)
        left=the_two[0,0]
        right=the_two[1,1]
        print('check time, two marker values, overlap',t,np.argmax(left),np.argmax(right),abs(left@right))
        assert abs(left@right)==int(t>1.5)
if __name__=='__main__':
    marker()
