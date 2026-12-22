"""Source-free releases. Exact timing and crowd bounds."""
from fractions import Fraction as Q
from math import comb, exp, floor
from collections import Counter
from itertools import product

def distance(p,q):
    return sum(abs(p.get(x,0)-q.get(x,0)) for x in set(p)|set(q))/2

def shifted(weights):
    return {i+1:v for i,v in weights.items()}

def crowd(k):
    p={j:Q(comb(k,j),2**k) for j in range(k+1)}
    q=shifted(p)
    tv=distance(p,q)
    assert tv==p[k//2]
    assert sum(q.get(j,0)-p.get(j,0) for j in range(1+k//2,k+2))==tv
    # Fractional offer observed with an independent, uniformly random carry.
    advantage=sum(v*(gain(j+1)-gain(j)) for j,v in p.items())
    assert 0<advantage<=tv
    return tv,advantage

def gain(n):
    stock=Q(3,20)+Q(n,2)
    return stock/(1+stock)

if __name__=='__main__':
    print('K extra fair returns, early total variation, optimal accuracy, fixed uniform-carry request gap')
    for k in [0,1,2,3,4,8,16,64,100,1000]:
        tv,a=crowd(k)
        print(k,*[round(float(z),9) for z in (tv,(1+tv)/2,a)])
    # Enumerate releases without assigning identities to the returning units.
    for k in range(11):
        for target in (0,1):
            counts=Counter(sum(word)+target for word in product((0,1),repeat=k))
            assert counts==Counter({j+target:comb(k,j) for j in range(k+1)})
    print('Independent delay cap measured in payment gaps, best possible maximum one-time signal')
    for cap in (0,Q(1,2),1,Q(3,2),2,3,9,99):
        n=1+floor(cap)
        weights={i:Q(1,n) for i in range(n)}
        assert distance(weights,shifted(weights))==max(weights.values())==Q(1,n)
        print(cap, Q(1,n))
    print('Exponential delay mean in gaps, earliest distinguishing probability')
    for m in (1,10,100):
        print(m,round(1-exp(-1/m),9))
    # Match the entire release schedule by swapping the two contributors.
    for bit in (0,1):
        release=(bit+1-bit, (1-bit)+bit)
        assert release==(1,1)
    print('paired opposite slots: identical one early and one late, two initial whole holds, one unit retained')
