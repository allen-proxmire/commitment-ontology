"""Variable time between consecutive departures, with measured external exchange."""
import outbound  # supply sibling paths
from open_pair import turn
from physical import Account
from math import log,tanh,expm1
from random import Random

D=.86
K=1/(30*D)
MODES=('fixed','scale','pair','joint')


def controls(m,x,y):
    a=turn('weak',x,y)
    if m=='fixed':
        d=D
    elif m=='pair':
        z=log(x/y)/30
        d=D*tanh(z)/z if z else D
    else:
        if m=='joint':
            a=.5/(1+log(x/2)/15)
        d=2*D*a
    assert 0<a<1 and .71<=d<=1.
    return a,d


def predicted(m,x,y):
    a,d=controls(m,x,y)
    b,e=controls(m,y,x)
    return (b-a)/(b*d+a*e)


def check_four(xs):
    def g(i,j):
        x,y=xs[i],xs[j]
        return (1/turn('weak',x,y)-1/turn('weak',y,x))/(K*log(x/y))
    gap=g(0,1)+g(2,3)-g(0,2)-g(1,3)
    assert abs(gap-expm1(log(2)/15)**3/(K*log(2)))<1e-12
    print('weak rule, stocks',xs,'required sums',round(g(0,1)+g(2,3),10),
          round(g(0,2)+g(1,3),10),'difference',round(gap,10))


def run(m,x,y,N,seed):
    # Public scheduler enforces the selected gaps. The identity of the
    # sender after two slots is specified on the current flight.
    # The sender information carried by the current flight could not
    # coordinate a remote departure in the very next slot by itself.
    targets=[x*10000,y*10000]
    b=Account(100*x,100*y)
    b.held=[10000,10000]
    b.start+=20000
    senders=[0,1]
    signed=time=added=removed=0
    delta=[0,0]
    choices=[controls(m,x,y),controls(m,y,x)]
    flip,wait=Random(seed),Random(seed+10000)
    def reset():
        nonlocal added,removed
        for i in (0,1):
            change=targets[i]-b.x[i]
            added+=max(0,change)
            removed+=max(0,-change)
            b.start+=change
            delta[i]+=change
            b.x[i]+=change
        b.check()
    for n in range(N):
        assert b.advance(time)
        reset()
        i=senders[n%2]
        assert b.send(i,header=True) and b.busy<=2
        a,d=choices[i]
        if flip.random()<a:
            senders[n%2]=1-i
        signed+=1-2*i
        last=time
        time+=100 if wait.random()<(d-.71)/.29 else 71
    assert b.settle() and b.clock==last+140
    reset()
    assert delta[0]-delta[1]==20100*signed
    assert added-removed==b.record==500*N+2*b.clock
    # N intervals include the time through the next scheduled opportunity.
    # The cost ledger continues through the last actual clearance.
    return signed,round(signed/N,7),round(100*signed/time,7),time/100,added/10000,removed/10000,b.record/10000


if __name__=='__main__':
    check_four((2,4,8,16))
    print('x y target per time fixed scale pair joint')
    for x,y in ((2,2),(4,2),(8,4),(16,8),(32,16),(8,2),(16,2),(32,2),(2,32)):
        target=K*log(x/y)
        preds=[predicted(m,x,y) for m in MODES]
        assert all(abs(p-target)<1e-12 for p in preds[2:])
        print(x,y,round(target,10),*[round(p,10) for p in preds])
    for i in range(2,33):
        for j in range(2,33):
            for m in ('pair','joint'):
                assert abs(predicted(m,i,j)-K*log(i/j))<1e-12
    print('paid 20000: mode x y signed_count per_trip per_time elapsed added removed record')
    for x,y in ((2,2),(4,2),(8,4),(32,2),(2,32)):
        for m in MODES:
            print(m,x,y,*run(m,x,y,20000,509+100*x+y),flush=True)
