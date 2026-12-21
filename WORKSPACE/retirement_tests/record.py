"""Check if totals, local amounts or a timed observation determine a transfer order."""
from collections import Counter
from itertools import permutations,combinations_with_replacement
from math import comb
from identity import reach

def ledger(order):
    # Cost accounting for the links-only, earliest-start cubic test.
    # R in 0.005 units. Two units each for birth (old pays) and death.
    old,new=6,7
    R=[0]*8
    R[old]+=2
    for t in range(7):
        # During these seven paid intervals the six contacts are transferred
        # at the ends of intervals 0..5. Ignore the exterior's constant past.
        for i in range(6):
            R[i]+=6
            R[new if i in order[:t] else old]+=1
        R[new]+=1
        R[old]+=1
    R[old]+=2
    assert sum(R[6:])==60
    return tuple(R)

def main():
    totals,places,timed,probe,aggregate=[Counter() for _ in range(5)]
    for order in permutations(range(6)):
        a=ledger(order)
        totals[sum(a)]+=1
        places[a]+=1
        routes=tuple(reach(order,t) for t in range(6))
        timed[routes]+=1
        aggregate[tuple(r.count(3) for r in routes)]+=1
        # All five trips starting at leaf 0, labels of destinations retained.
        probe[tuple(r[:5] for r in routes)]+=1
    print('unique total, site ledger, anonymous delay counts, one source, all ordered probes',
          *[len(c) for c in (totals,places,aggregate,probe,timed)])
    print('local recorded amounts for six neighbors and old/new',*[x/200 for x in next(iter(places))])
    print('number of histories, minimum binary digits to recover order',sum(timed.values()),(len(timed)-1).bit_length())
    assert len(places)==len(totals)==len(aggregate)==1 and len(timed)==720
    # A conserved closed budget can order successive amounts even after location
    # is discarded. One event moves one unit from P to R.
    states={(10-t,t) for t in range(11)}
    assert len(states)==11 and all((p-1,r+1) in states for p,r in states if p)
    print('steps of positive retention before depletion, total-only',len(states)-1)
    # Compare histories, per-site counts and global record for six draws at six places.
    counts=Counter(tuple(sorted(x.count(i) for i in range(6))) for x in combinations_with_replacement(range(6),6))
    print('six acts: ordered locations, labeled count vectors, unordered count vectors, total',
          6**6,sum(counts.values()),len(counts),1)
    assert sum(counts.values())==comb(11,6)

if __name__=='__main__':
    main()
