"""Count returns at one end. Use exact integer and rational arithmetic."""
from itertools import product,permutations
from fractions import Fraction as F
from math import gcd
from collections import Counter

def pulse(q,x,k):
    # k out of q equal opportunities. The phase is the entire internal state.
    tick,y=divmod(x+k,q)
    assert (y-k)%q==x
    return y,tick

def word(q,x,ks):
    result=[]
    for k in ks:
        x,tick=pulse(q,x,k)
        result.append(tick)
    return x,result

def trace(q,k):
    x=0
    seen=set()
    while x not in seen:
        seen.add(x)
        x,_=pulse(q,x,k)
    assert x==0
    return len(seen)

def variation():
    # Every new leg or round trip starts on arrival. Durations are input
    # to the environment. The local transition below never reads a clock.
    n=8
    totals=Counter()
    for times in product((1,2),repeat=2*n):
        totals[sum(times)]+=1
    paired=Counter()
    for tags in product((1,2),repeat=n):
        # Preserve each tag. The return leg uses its complementary length.
        paired[sum(x+(3-x) for x in tags)]+=1
    for name,d in [('fresh',totals),('paired',paired)]:
        m=sum(d.values())
        mean=F(sum(t*c for t,c in d.items()),m)
        var=sum((t-mean)**2*c for t,c in d.items())/m
        print(name,'histories, min, mean, max, variance',m,min(d),mean,max(d),var)
    assert len(paired)==1 and totals[24]==12870

def clocks():
    for q in range(1,65):
        for k in range(q+1):
            assert trace(q,k)==q//gcd(q,k)
    print('period check passed through denominator 64')
    count=0
    for q in range(1,6):
        for ks in product(range(q+1),repeat=6):
            for x in range(q):
                y,bits=word(q,x,ks)
                assert q*sum(bits)+y==x+sum(ks)
                count+=1
    print('variable sequences and initial phases',count)
    ks=[3]*8
    for t in range(3):
        if t==0:
            _,bits=word(8,0,ks)
            name='carry'
        elif t==1:
            bits=[int(i<3) for i in range(8)]
            name='rotating selector'
        else:
            _,bits=word(64,0,[k*k for k in ks])
            name='two free samples, squared response'
        print(name,''.join(map(str,bits)),'ticks',sum(bits))
    # Identical totals, two distinct rest sink strengths for the same clock.
    for d in (F(0),F(1,64),F(1,32)):
        phase,bits=word(8,0,[3]*32)
        stock=F(2)
        record=F(0)
        for tick in bits:
            if tick:
                assert stock>=1
                stock-=1
                stock+=1-d
                record+=d
            assert stock+record==2
        print('d, ticks, ending phase, available, record, draw per arrival',
              d,sum(bits),phase,stock,record,record/len(bits))
    # Equal total access, unequal numbers of completions if partial work is lost.
    rows=[]
    for ks in ((4,0,4,0,4,0,4,0),(4,4,4,4,0,0,0,0)):
        x=n=0
        for k in ks:
            x,y=pulse(8,x if k else 0,k)
            n+=y
        rows.append((sum(word(8,0,ks)[1]),n))
    assert rows==[(2,0),(2,2)]
    print('interleaved and grouped: carry, reset on zero',rows)

def record():
    # Count nondecreasing binary record labels on small deterministic maps.
    for n in range(1,6):
        stats=[]
        for invertible in (True,False):
            maps=permutations(range(n)) if invertible else product(range(n),repeat=n)
            good=growth=0
            for f in maps:
                for r in product((0,1),repeat=n):
                    if all(r[f[i]]>=r[i] for i in range(n)):
                        good+=1
                        growth+=any(r[f[i]]>r[i] for i in range(n))
            stats.append((good,growth))
        assert stats[0][1]==0
        print('states',n,'permutations then all maps: monotone, strict somewhere',stats)
    for n in (1,8,16,32):
        # Every correctable binary sequence reaches the same visible output.
        # Information the inverse needs outside the visible clock:
        print('independent tags, distinguishable residues, bits for exact reversal',n,2**n,n)

def exposure():
    # Same 16 arrivals, 32 units of duration. The arrival rule is
    # calibrated to the common mean spacing 2. Duration rule uses 1.
    for durations in ((1,3),(2,2),(3,1)):
        ks=[1,3]*8
        expanded=[k for k,d in zip(ks,durations*8) for _ in range(d)]
        a=sum(word(4,0,[2*k for k in ks])[1])
        b=sum(word(4,0,expanded)[1])
        assert a==16 and b==8+4*durations[1]
        print('low/high durations, event and exposure counts',durations,a,b)
    # Check all possible segment splits of an integer free fraction.
    for q in (4,8,16,32):
        def failures(values):
            return sum(values[i+j]!=values[i]+values[j]
                       for i in range(1,q) for j in range(1,q-i+1))
        print('denominator, failed splits for linear and square',q,
              failures(range(q+1)),failures([k*k for k in range(q+1)]))

def grade(edges):
    # A scalar count must rise by exactly the edge label. Traverse
    # constraints in both directions, even for one-way transitions.
    adj={}
    for a,b,d in edges:
        adj.setdefault(a,[]).append((b,d))
        adj.setdefault(b,[]).append((a,-d))
    h={}
    for u in adj:
        if u in h:
            continue
        h[u]=0
        stack=[u]
        while stack:
            v=stack.pop()
            for w,d in adj[v]:
                if w not in h:
                    h[w]=h[v]+d
                    stack.append(w)
                elif h[w]!=h[v]+d:
                    return False
    return True

def path_tests():
    equal=[('a','b',1),('a','c',1),('b','d',1),('c','d',1)]
    clash=equal+[('a','d',1)]
    cycle=[(i,(i+3)%8,(i+3)//8) for i in range(8)]
    split=equal+[('a','e',1)]
    for label,graph,want in [('two equal paths',equal,True),('one vs two',clash,False),
                             ('phase only',cycle,False),('distinguish final counts',split,True)]:
        assert grade(graph)==want
        print('fixed amount possible on these states',label,want)
    for n in range(1,7):
        edges=[(i,j,0) for i in range(n) for j in range(i+1,n)]
        # On a complete ordered graph, every assignment of increments
        # is consistent iff all triangles agree. Compare both tests.
        for weights in product((0,1),repeat=len(edges)):
            w={(i,j):v for (i,j,_),v in zip(edges,weights)}
            triangle=all(w[i,j]+w[j,k]==w[i,k] for i in range(n)
                         for j in range(i+1,n) for k in range(j+1,n))
            assert grade([(i,j,v) for (i,j),v in w.items()])==triangle
        print('triangle cross-check',n,2**len(edges))

if __name__=='__main__':
    variation()
    clocks()
    record()
    exposure()
    path_tests()
