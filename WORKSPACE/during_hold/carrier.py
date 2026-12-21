"""A single excitation, the two local modes of a contact and a delayed output."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from functools import lru_cache

@lru_cache(None)
def amplitudes(g, width, t):
    # Real variables a, b where the physical second amplitude is -i*b.
    m = np.array([[0., -g], [g, -width/2]])
    return expm(m*t)[:, 0]

def local(g, width, t):
    a, b = amplitudes(g, width, max(0.,t))
    return a*a + b*b

def emitted(g, width, t):
    if t <= 0:
        return 0.
    flux = lambda u: width*amplitudes(g,width,u)[1]**2
    value = quad(flux, 0, t, epsabs=1e-13)[0]
    assert abs(1-local(g,width,t)-value)<1e-11
    return value

def audit(g,width,t,switch=.25,flight=1.,route=1.):
    # A marker at B changes only the outgoing symbol after switch.
    # It changes neither populations nor the total rate leaving B.
    held=local(g,width,t)
    out=emitted(g,width,t)
    arrived=route*emitted(g,width,t-flight)
    traveling=route*out-arrived
    lost=(1-route)*out
    seen=arrived-route*emitted(g,width,min(switch,t-flight))
    off=np.array([1-arrived,arrived,0.])
    on=np.array([1-arrived,arrived-seen,seen])
    distance=sum(abs(on-off))/2
    assert np.min([*off,*on,traveling,held,lost])>=-1e-11
    assert abs(held+traveling+arrived+lost-1)<1e-11
    assert abs(distance-seen)<1e-11 and distance<=1-held+1e-11
    if t<=switch+flight:
        assert distance<1e-11
    # In a single-excitation sector A is empty on every still-local branch.
    assert abs((held+traveling+lost)-off[0])<1e-11
    return held,traveling,arrived,lost,distance,(1+distance)/2

def cycle(seed,turn=1,top=True,delay=0,bit=0,copy=False):
    # Two locations with one old unit each, one moving unit, and seed
    # cents free on each side. Start as A dispatches that moving unit.
    symbol=0
    readings=[]
    reserve=[seed,seed]
    locked=[100,100]
    current=0
    total=300+2*seed
    record=flight=t=0
    while True:
        # A repeat releases the previous unit less record. Completing the
        # outbound quantum takes that shortfall from the local reserve.
        fill=turn if flight else 0
        if (fill and not top) or reserve[current]<3+fill or reserve[1-current]<2:
            return flight,t,record,sum(reserve),reserve,locked,tuple(readings)
        # The first trip is already funded with one whole traveler.
        if flight:
            released=locked[current]-turn
            locked[current]=100
            assert released+fill==100
            # Keep the new arrival. Mark the old release only if coupled.
            symbol=int(copy and bit and flight==1)
            record+=turn
        reserve[current]-=3+fill
        reserve[1-current]-=2
        record+=5
        assert sum(locked)+100+sum(reserve)+record==total
        flight+=1
        t+=1
        current=1-current
        if current==0:
            readings.append((t,symbol))
        if delay: # stop at first gap under a strict in-motion rule
            return flight,t,record,sum(reserve),reserve,locked,tuple(readings)

if __name__=='__main__':
    print('coupling width route time local flying arrived diverted distinguishability best_guess')
    for g,width,route in [(0.,4.,1.),(.5,0.,1.),(.5,4.,1.),(.5,4.,.5),
                           (.5,4.,0.),(1.,4.,1.),(1.5,4.,1.)]:
        for t in (1.,1.25,1.5,2.,3.,5.):
            print(g,width,route,t,*np.round(audit(g,width,t,route=route),9))
    print('renewal top_up delay starting_free_per_place repeat_cost trips elapsed record free_left by_place held')
    for top,delay,seed,cost in [(False,0,100,1),(True,0,100,1),(True,0,100,0),
                                 (True,1,100,1),(True,0,50,1),(True,0,150,1)]:
        res=cycle(seed,cost,top,delay)
        n=res[0]
        assert res[2]==5*n+(n-1)*cost
        print('renewal',top,delay,seed,cost,*res[:-1])
    for copy in [False,True]:
        a,b=[cycle(100,bit=k,copy=copy) for k in (0,1)]
        assert a[:-1]==b[:-1]
        changes=[t for (t,x),(_,y) in zip(a[-1],b[-1]) if x!=y]
        assert changes==([2] if copy else [])
        print('couple incoming choice to outgoing mark',copy,'A sees changes at',changes)
