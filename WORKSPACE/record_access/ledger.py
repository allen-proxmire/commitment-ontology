"""Whole-unit hops and fractional debits, in exact integer subunits."""
from itertools import product
from fractions import Fraction
from math import comb, gcd

def path(bits,unit=8,loss=1):
    # One mobile holding starts at R. Book the release and record
    # together there (at the OLD site), after a funded renewal.
    free=[12*unit,12*unit]
    held=[0,unit]
    record=[0,0]
    start=[free[j]+held[j] for j in range(2)]
    seen=[0,0]
    prev=1
    total=sum(start)
    for t,dest in enumerate(bits):
        assert free[dest]>=unit
        free[dest]-=unit
        pending=unit
        assert sum(free+record+held)+pending==total
        held[prev]-=unit
        free[prev]+=unit-loss
        record[prev]+=loss
        seen[prev]+=1
        held[dest]+=pending
        prev=dest
        # Exercise optional whole transfers with the sign set by the
        # stock gradient. No claim that P1 triggers this test schedule.
        if t%3==2 and abs(free[0]-free[1])>=unit:
            src=int(free[1]>free[0])
            free[src]-=unit
            assert sum(free+held+record)+unit==total
            free[1-src]+=unit
        assert min(free)>=0 and sum(free+record+held)==total
        for j in (0,1):
            assert record[j]==loss*seen[j]
            assert (free[j]+held[j]-start[j]+loss*seen[j])%unit==0

def separated(K,unit=64):
    # Common initial and terminal holdings. Enumerate every integral
    # net transfer from R to L which keeps both balances nonnegative.
    initial=6*unit
    reachable=[]
    for k in range(K+1):
        states=set()
        for j in range(-6,7):
            L=initial-k+j*unit
            R=initial-(K-k)-j*unit
            if min(L,R)>=0:
                assert L+R+K==2*initial
                states.add((L,R))
        reachable.append(states)
    return len(set.intersection(*reachable)),len(reachable[0]&reachable[-1])

def visibility(K,loss,unit):
    # Distribution of fractional residues after K debit sites.
    mod=unit//gcd(unit,loss)
    loc=[0]*mod
    sup=[0]*mod
    loc[0]+=2**(K-1)
    loc[K%mod]+=2**(K-1)
    for k in range(K+1):
        sup[k%mod]+=comb(K,k)
    return mod,Fraction(sum(abs(x-y) for x,y in zip(loc,sup)),2**(K+1))

if __name__=='__main__':
    n=0
    for t in range(1,12):
        for u,d in [(8,1),(8,3),(8,8)]:
            for seq in product(range(2),repeat=t):
                path(seq,u,d)
                n+=1
    print('funded histories checked',n)
    for K in (2,4,16,63,64,128):
        print('K common states across all counts, endpoint overlap',K,separated(K))
    print('K debit quantum residue classes and ideal TV if a residue could be inspected')
    for K in (2,4,16,64,128):
        for u,d in [(64,1),(64,16),(64,32),(64,64)]:
            mod,tv=visibility(K,d,u)
            print(K,str(Fraction(d,u)),mod,tv,float(tv))
    assert separated(64)==(0,12)
    assert visibility(64,1,64)[1]==1-Fraction(1,2**63)
