"""Controlled free balances, with exact expected flow and a paid flight ledger."""
import prepared  # sibling dependencies
from physical import Account
from random import Random
from math import log, tanh


def turn(mode,x,y):
    # Probability that the NEXT trip on this sequence reverses direction
    # given that the current one came from a site with x units.
    if mode=='reply':
        return 1.
    if mode=='linear':
        return (1-(x-y)/60)/2
    if mode=='log':
        return (1-log(x/y)/30)/2
    if mode=='inverse':
        return 1/x
    if mode=='weak':
        return .5*(2/x)**(1/15)
    raise ValueError(mode)


def rates(mode,x,y):
    a,b=turn(mode,x,y),turn(mode,y,x)
    assert 0<a<=1 and 0<b<=1
    return (b-a)/(a+b)


def simulate(mode,x,y,cycles,seed):
    # Two interleaved sequences. Senders initially A then B. Replace
    # x,y exactly before each dispatch and again after final processing.
    target=[x*10000,y*10000]
    bank=Account(x*100,y*100)
    bank.held=[10000]*2
    bank.start+=20000
    bank.check()
    rng=Random(seed)
    senders=[0,1]
    net=[0,0]
    inside=outside=0
    signed=0
    def restore():
        nonlocal inside,outside
        for i in range(2):
            diff=target[i]-bank.x[i]
            inside+=max(diff,0)
            outside+=max(-diff,0)
            bank.x[i]+=diff
            net[i]+=diff
            bank.start+=diff
        bank.check()
    for n in range(2*cycles):
        assert bank.advance(71*n)
        restore()
        i=senders[n%2]
        assert bank.send(i,header=True)
        assert bank.busy<=2
        signed+=1-2*i
        value,other=(x,y) if i==0 else (y,x)
        if rng.random()<turn(mode,value,other):
            senders[n%2]=1-i
    assert bank.settle()
    restore()
    assert net[0]-net[1]==20100*signed
    assert inside-outside==sum(net)==bank.record
    assert bank.record==(500+2*71)*2*cycles+2*(140-71)
    return signed/(2*cycles),inside/10000,outside/10000,bank.record/10000


if __name__=='__main__':
    print('exact stationary signed net per send, x y reply linear log inverse weak P1-minus-weak')
    modes=('reply','linear','log','inverse','weak')
    for a in (2,4,8):
        for r in (1,2,4,8,16):
            x,y=r*a,a
            if x>32:
                continue
            vals=[rates(m,x,y) for m in modes]
            assert abs(vals[3]-(x-y)/(x+y))<1e-12
            assert abs(vals[4]-tanh(log(x/y)/30))<1e-12
            assert all(abs(v+rates(m,y,x))<1e-12 for v,m in zip(vals,modes))
            print(x,y,*[round(v,9) for v in vals],round(vals[2]-vals[4],9))
    for m in ('log','weak','inverse'):
        u,v,w=rates(m,32,8),rates(m,8,2),rates(m,32,2)
        combined=(u+v)/(1+u*v)
        print('32:8:2',m,'direct',round(w,9),'sum',round(u+v,9),'composed',round(combined,9))
        if m!='log':
            assert abs(w-combined)<1e-12
    print('paid runs, 20000 departures: rule x y stationary observed added removed record')
    for m in modes:
        for x,y in ((2,2),(4,2),(8,4),(16,2),(32,2),(2,32)):
            result=simulate(m,x,y,10000,509+100*x+y)
            print(m,x,y,round(rates(m,x,y),8),*result,flush=True)
