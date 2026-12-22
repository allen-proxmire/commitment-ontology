"""Discrete alternatives and longer-run checks on local timing streams."""
from math import log,fsum
from statistics import mean,stdev
from cuts import blocks


def scores(q):
    # Compute the discrete expectations directly by conditioning on
    # each possible remainder. Use a running sum for the next rank.
    values=[0.]
    total=0.
    for n in range(1,32*q+1):
        values.append(total/n)
        if n>2*q:
            total+=1+values[-1]
    for x in range(2,33):
        v=values[q*x]
        assert abs(v-fsum(1/i for i in range(2*q+2,x*q+1)))<1e-10
        assert -1e-10<=log(x/2)-v<=1.5/(2*q)+1e-10
    return values


def pace(x,seed,steps=2500):
    # One end only, no clock drift or random travel. Complete batches
    # include unspent scores and duration rounding in their accounting.
    gen=blocks(x,seed)
    count=elapsed=0
    for _ in range(steps):
        n,k,*_=next(gen)
        count+=n
        elapsed+=72*n+28*k
    return 50*count/elapsed


if __name__=='__main__':
    xs=[2,4,8,16,32]
    print('subdivisions per unit, ideal unsaturated currents at 4:2 8:4 16:8 32:16')
    for q in (1,2,4,16,64,256,1024):
        a=scores(q)
        print(q,*[round((a[x*q]-a[x*q//2])/25.8,7) for x in xs[1:]])
    print('uniform target',round(log(2)/25.8,7))
    print('local stream estimates, 32 pairs of independent seeds, 2500 batches each')
    for x in xs[1:]:
        rates=[pace(x,9000+2*k)-pace(x//2,9001+2*k) for k in range(32)]
        print(x,x//2,'mean, sample sd',round(mean(rates),7),round(stdev(rates),7))
