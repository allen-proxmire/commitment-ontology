"""Memory and timing inside the same two-renewal model."""
from itertools import product
from collections import Counter
from fractions import Fraction as Q
def advance(x,full):
    halves=3 if full else 1
    events=[]
    for b in (1,2,3):
        if x<3:x+=halves
        if x>=3 and halves>=2:
            halves-=1
            x-=3
            events.append(b)
    assert halves==1 and len(events)==2*full
    return x,tuple(events)
if __name__=="__main__":
    for i in [0,1,2,3]:
        print('initial thirds',i,'empty,full -> (final thirds, paid beats)',advance(i,0),advance(i,1))
    c=Counter()
    for u in product((0,1),repeat=10):
        x=0
        for full in u:x,ev=advance(x,full)
        expected=3 if not u[-1] else 1
        assert x==expected
        c[x]+=1
        if u[-1]: assert ev==((1,2) if u[-2] else (1,3))
    print('input words, final thirds and multiplicities',sorted(c.items()))
    # An initially full home pays twice. K counts thereafter up to and
    # including the first productive round. Conditional first arrival is geometric.
    p=Q(6,11)
    for k in [1,2,3,5,10,20]:
        print('rounds, no further unit, arrival on round k',k,
              round(float((1-p)**k),10),round(float(p*(1-p)**(k-1)),10))
    print('mean K, variance K',1/p,(1-p)/p**2)
    # Arrival on very first attempt empties exactly one of six adjacent sites.
    print('next success conditional on first success',Q(5,11))
    # Full then empty repeated vs empty then full repeated, with the initial
    # full and initial preparation held common. Timings differ at equal counts.
    for word in ['0101','0011','1100']:
        x=0
        paid=[]
        for i,f in enumerate('1'+word):
            x,ev=advance(x,int(f))
            paid.extend(3*i+b for b in ev)
        print('prepared input','1'+word,'renewal beats',paid,'final thirds',x)
        assert len(paid)==6
