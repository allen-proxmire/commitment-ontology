"""Exact timing margins and a control with unplanned traffic."""
from carry import next_arrival,tick
from reuse import State
from fractions import Fraction as F
from itertools import product

def test(x,e,k):
    states=[State(2,3,3,61,x,0,0,d,2*k+1,1,1) for d in (1,2)]
    ds=[1,2]*k+[2]
    count=0
    for t in range(1,100*(k+1)):
        route=ds[count] if count<len(ds) else 1
        a,b=[tick(s,108+e,route) for s in states]
        if a.cb!=b.cb:
            return count,t,a.cb>b.cb
        if a.cb>states[0].cb:
            count+=1
            if count==2*k+2:return count,t,None
            assert a.xb-b.xb==4
        states=[a,b]
    raise AssertionError

if __name__=='__main__':
    # At either silent pair, exactly one choice keeps the dates equal.
    for a,b in [(4,0),(6,2)]:
        for d in [1,2]:
            y,u,_,t=next_arrival(a,d)
            z,v,_,r=next_arrival(b,d)
            assert (u==v)==(t==r)==(d==(1 if a==4 else 2))
            print('starts, route, immediate answers, ends',a,b,d,u,v,y,z)
    for k in (0,1,2,10):
        n=0
        for f,e in product([F(i,8) for i in range(8)],[F(i,64) for i in range(-16,17)]):
            if not all(0<=f-j*e<1 for j in [1,2*k+2]):continue
            z=test(2+f,e,k)
            assert z==(2*k+1,68+68*k,True)
            n+=1
        print('quiet pairs, exact rational tests within sufficient band',k,n)
    for e in [F(-1,100),F(1,100),F(-1,1000),F(1,1000)]:
        print('centered start, threshold shift, matching payments before first split, beat and short-first flag',
              str(e),test(F(5,2),e,1024))
