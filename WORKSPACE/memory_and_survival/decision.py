"""Exact branching decisions for a paid ring reader and the earlier hub."""
from pathlib import Path
import sys
from collections import Counter
import numpy as np

base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/'retained_information'),str(base/'inherited_order')]
from bit import PAIRS,WRITES,ODD,key,write,one_turn
from hub import trial


def prepare():
    assert Counter(WRITES[0])==Counter(WRITES[1])
    rows=[]
    for w in WRITES:
        order=write(w)
        rows.append(np.bincount([key(order[j:]+order[:j]) for j in range(8)],
                                minlength=28)/8)
    return np.array(rows)


def observe(pair,station):
    return tuple(i in pair for i in (2*station,2*station+1))


def best(p,limit):
    # Joint success contributions include the equal history priors.
    # At 2 hops we may choose left or right after seeing the home station.
    # At 4 hops a complete circuit is possible and reaches the full-data bound.
    assert limit in (0,2,4)
    win=0.
    for home in set(observe(pair,0) for pair in PAIRS):
        directions={0:[()],2:[(1,),(3,)],4:[(1,2,3)]}[limit]
        values=[]
        for route in directions:
            groups={}
            for j,pair in enumerate(PAIRS):
                if observe(pair,0)!=home:
                    continue
                seen=tuple(observe(pair,i) for i in route)
                groups.setdefault(seen,np.zeros(2))
                groups[seen]+=p[:,j]/2
            values.append(sum(max(g) for g in groups.values()))
        win+=max(values)
    if limit==4:
        assert np.isclose(win,.5+abs(p[0]-p[1]).sum()/4)
    return win


def stats(r,n=1):
    p=prepare()@np.linalg.matrix_power(one_turn(r),n)
    assert np.allclose(p.sum(axis=1),1)
    for i in range(8):
        assert np.allclose(p[:,[i in pair for pair in PAIRS]].sum(axis=1),.25)
    return [best(p,k) for k in (0,2,4)]+[.5+.5*abs((p[0]-p[1])@ODD)]


def cases(balance,charge):
    # The five units include the prepaid charge as record, the remainder
    # when A starts below the reference is set aside.
    # hub.trial supports extra A stock rather than this redistribution.
    # In these tests A starts at or below reference. Any leftover remains
    # inaccessible. The extra amount is outside the active ledger.
    assert balance<=11500
    wins=Counter()
    for u in range(2,59):
        for v in range(u+42,101):
            for b,c in ((u,v),(v,u)):
                for label in ('B','C'):
                    good=(b<c)==(label=='B')
                    ok,why,sends,trace=trial(b,c,label,extra=balance-11500-charge)
                    assert why!='unpaid'
                    if ok:
                        assert good and len(sends)==2
                        wins[good]+=1
                    # Before the second send A has paid both landings if v=u+42.
                    required=10540+10200-9900+100+u+42
                    if v==u+42:
                        required+=100
                    assert ok==(good and balance-charge>=required)
    return wins[True]


def out(*a):
    print(*[round(float(x),7) for x in a])


if __name__=='__main__':
    print('r turns home, neighbor, full, parity')
    for r in (1,.999,.99,.95,.9,0):
        for n in (0,1,4,16):
            out(r,n,*stats(r,n))
    assert np.isclose(best(prepare(),0),.5)
    assert np.isclose(best(prepare(),4),1)
    print('one turn, 75% criterion, r then minimum worst-case read hops')
    for r in (1,.999,.99,.98,.97,.96,.95,.9):
        vals=stats(r)
        print(r,next((k for k,v in zip((0,2,4),vals) if v>=.75-1e-12),None))
    print('eligible pairs, correct picks funded, expected dual successes')
    print('A charge funded r=.99 full reader rho=1,.75,.5, paid blind, no-tour blind')
    a=stats(.99)[2]
    for balance in (11500,11200,11100,11050,11000):
        free=cases(balance,0)
        for charge in (88,176):
            num=cases(balance,charge)
            out(balance,charge,num,*[num*(.5+(2*rho-1)*(a-.5)) for rho in (1,.75,.5)],
                num/2,free/2)
    print('accuracy and expected dual successes, one turn, full price, A=1.15')
    for r in (1,.999,.99,.95,.9):
        for rho in (1,.75,.5,.25):
            q=.5+(2*rho-1)*(stats(r)[2]-.5)
            out(r,rho,q,3306*q)
    print('same full observation, assumed per-hop charge, total and read-only cost')
    for price in (1e-4,1e-6,1e-8,1e-10):
        print(price,format(88*price,'.9g'),format(4*price,'.9g'),round(stats(.99)[2],8))
    for charge,want in ((360,3306),(361,3304),(516,112),(517,0)):
        actual=cases(11500,charge)
        print('charge threshold',charge,actual)
        assert actual==want
