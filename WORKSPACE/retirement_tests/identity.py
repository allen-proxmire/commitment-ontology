"""Operational tests on the six-contact takeover. No geometry outside the star."""
from itertools import permutations
from collections import Counter

def reach(order,launch,mirror=False):
    # Initial bits at each leaf tag independent probes. Waiting is allowed.
    # Each update adds reachable destinations through one current undirected edge.
    # A,B are internal labels. Swapping the two for the entire history tests identity.
    a,b=(7,6) if mirror else (6,7)
    loc=[a]*6
    labels=[1<<i for i in range(6)]+[0,0]
    times=[[0 if i==j else None for j in range(6)] for i in range(6)]
    for t in range(launch,launch+5):
        for leaf in order[:min(6,max(0,t))]:
            loc[leaf]=b
        edges=list(enumerate(loc))
        if 0<=t<=6:
            edges.append((a,b))
        new=labels.copy()
        for p,q in edges:
            new[p]|=labels[q]
            new[q]|=labels[p]
        labels=new
        for dest in range(6):
            for src in range(6):
                if times[src][dest] is None and (labels[dest]>>src)&1:
                    times[src][dest]=t-launch+1
        if all(mark==63 for mark in labels[:6]):
            return tuple(times[i][j] for i in range(6) for j in range(6) if i!=j)
    raise AssertionError('incomplete reachability')

def main():
    ref=None
    for order in permutations(range(6)):
        rows=[]
        for t in range(-2,9):
            z=reach(order,t)
            assert z==reach(order,t,True)
            assert set(z)<={2,3}
            c=Counter(z)
            rows.append((t,c[2],c[3]))
        if ref is None:
            ref=rows
        assert rows==ref
    print('720 switch orders, both center labelings. Launch, arriving after 2, after 3')
    for row in ref:
        print(*row)
    print('delay count in (6 launches x 30 routes)',sum(c for t,b,c in ref if 0<=t<6))
    assert ref[0][1:]==ref[-1][1:]==(30,0)
    # After replacement the old history cannot be read from labels by an
    # exchange law that only sees current neighbors and stocks.
    # Distinguish the earlier actual budget at takeover from a matched-stock control.
    from math import log
    neighbor=5-7*.03
    for name,stock in [('unchanged',neighbor),('new',4.70),('same-old-stock-control',4.70)]:
        print(name,stock,neighbor,'J from center',round(log(stock/neighbor),8))
if __name__=='__main__':
    main()
