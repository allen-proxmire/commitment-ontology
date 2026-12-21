"""Delayed one-for-one refunds. Uniform matching order lets one site represent all.
Each degree reduction deletes a perfect matching. No links may be born."""
from collections import deque

def run(lag):
    pending=deque([0]*lag)
    P=1000
    d=6
    first=last=None
    low=P
    for t in range(1,2001):
        P+=pending.popleft()
        k=min(d,P//101)
        if k<d and first is None:
            first=t
        if d>0 and k==0:
            last=t
        d=k
        P-=d
        pending.append(d)
        low=min(low,P)
        assert P+sum(pending)==1000 and P>=100*d
    if last:
        assert P==1000
    return first,last,d,low/200,P/200

if __name__=='__main__':
    print('return lag, first drop, total loss, final degree, lowest P, final P')
    for lag in (1,32,66,67,80,100,150,300,500):
        print(lag,*run(lag))
    assert run(66)[2]==6 and run(67)[2]<6
    assert run(500)[2:]==(0,.5,5.)
