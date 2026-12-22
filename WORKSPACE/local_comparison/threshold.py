"""Can a recurrence of the local signal select the commitment interval?"""
import numpy as np
from clock import A,B,mode,device,read

def check(spec,N):
    mult,*gs=spec
    m=.01*mult
    modes=[mode(m,g,N,1,16384) for g in gs]
    E=np.array([s[0] for s in modes])
    z=np.array([s[1][0,0] for s in modes])
    w=device(spec,.01,N,1)[0]
    T=2*np.pi/w
    t=T*np.linspace(0,4,4001)
    y=read(t,E,z)
    overlap=abs(np.mean(np.exp(-1j*E*T)))**2
    assert abs(1-overlap)<1e-10
    err=max(max(abs(y-read(t,E,z,c))) for c in (.007,-.013,.041))
    assert err<1e-11
    # Show why a counter that follows the raw mean phase is convention dependent.
    fake=[int((E.mean()+c)*T) for c in (0.,.007,.041)]
    # A *separate* resolved resting chain with the same bare m. Its action
    # rate is specified by C4 and the lapse, with a variable threshold.
    angle=N*m*T
    trials=(.5,1.,2.,2*np.pi)
    counts=[int(angle/h) for h in trials]
    assert len(set(counts))==4
    print('A' if spec==A else 'B',N,round(T,6),format(err,'.3g'),fake,round(angle,6),counts)
    # Even the full relative phase repeats every T. No absolute count
    # is fed into the projected signal. A one-radian relative phase is
    # a possible intermediate reading with no distinguished recurrence.
    assert abs(np.cos((E[0]-E[1])/w)-np.cos(1.))<1e-8

if __name__=='__main__':
    print('device N period shift_error naive_mean_counts rest_angle rest_counts[.5,1,2,2pi]')
    for spec in (A,B):
        for N in (1.,.99,.9,.75):
            check(spec,N)
    # A constructive non-uniqueness example even with a separate pointer
    # tied to relative phase. Projection onto the initial state at phase h.
    print('relative angle, return probability, local slope per radian')
    for h in (.5,1.,np.pi/2,2.,np.pi,2*np.pi):
        print(*[round(x,9) for x in (h,(1+np.cos(h))/2,-np.sin(h)/2)])
