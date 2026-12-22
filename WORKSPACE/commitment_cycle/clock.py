"""What can a single offer per nominal beat reproduce? Integer checks."""
from itertools import permutations, product
from collections import Counter
from math import gcd

def good(word,p):
    # Every p-beat window must have exactly one miss for f=(p-1)/p.
    return all(sum(word[j:j+p])==p-1 for j in range(len(word)-p+1))

def misses(n,start,p):
    return set(range(start,n,p))

def pulse(q,k,r):
    # One comparison. Progress r is in the same units as the free stock k.
    c=int(r>=q-k)
    return c,r+k-c*q

def check():
    counts=Counter()
    for order in permutations(range(6)):
        a=[int(i<3) for i in order]
        b=[int(i<4) for i in order]
        counts[good(a,2),good(b,3)]+=1
    assert counts[True,True]==0
    print('half and two thirds: exact windows among six-position sweeps',sorted(counts.items()))
    # No permutation assumption. Classify each probe by which offers accept it.
    kinds=((0,0),(0,1),(1,1))
    valid=0
    for seq in product(kinds,repeat=6):
        a,b=zip(*seq)
        valid+=good(a,2) and good(b,3)
    assert valid==0
    print('six arbitrary nested probes, valid',valid,'of',3**6)
    for p,q in [(2,3),(5,6),(99,100),(100,101)]:
        assert gcd(p,q)==1
        small=[misses(p*q,i,p) for i in range(p)]
        large=[misses(p*q,j,q) for j in range(q)]
        cross=Counter(len(s&t) for s in small for t in large)
        assert cross=={1:p*q}
        print('miss periods, minimum contradictions per block',p,q,p-1,'block',p*q)
    trials=0
    for q in range(1,65):
        for k in range(q+1):
            for r in range(q):
                x=r
                count=0
                for n in range(1,q+1):
                    c,x=pulse(q,k,x)
                    count+=c
                    assert count*q+x==n*k+r and 0<=x<q
                assert x==r and count==k
                trials+=1
    print('adaptive balances verified, all initial residues and fixed shares through denominator 64',trials)

def compare():
    print('constant stock, six beats, free sixths, sweep, balance, repeated pair probe count per 36')
    for k in (6,5,4,3):
        x=0
        bits=[]
        for _ in range(6):
            c,x=pulse(6,k,x)
            bits.append(str(c))
        rival=sum(i<k and j<k for i,j in product(range(6),repeat=2))
        print(k,''.join(str(int(i<k)) for i in range(6)),''.join(bits),rival)
    # Same exposure, changed ordering. Probe phase resets only at the start.
    stats=Counter()
    for split in set(permutations([2]*4+[6]*4)):
        sweep=sum(i<k for i,k in enumerate(split))
        x=count=0
        for k in split:
            c,x=pulse(8,k,x)
            count+=c
        assert count==4 and x==0
        stats[sweep]+=1
    print('four rounds each at 1/4 and 3/4, balance always 4. Sweep counts and frequencies',sorted(stats.items()))
    # Change the size of the pool while preserving 2/3 free throughout.
    for pattern in [(3,6),(6,3),(3,3,3,6,6,6)]:
        x=y=0
        raw=normalized=''
        for q in pattern*(24//len(pattern)):
            c,x=pulse(q,2*q//3,x)
            g,y=pulse(3,2,y)
            raw+=str(c)
            normalized+=str(g)
        print('two-thirds free',pattern,raw,raw.count('1'),normalized.count('1'),x)
        assert x==y==0 and normalized.count('1')==16

def rescale():
    # In units of 1/D, any two distinct residues can be distinguished
    # by a single future offer that lies on the crossing threshold.
    tested=0
    for q in range(2,65):
        for a in range(q):
            for b in range(a+1,q):
                offer=q-b
                assert pulse(q,offer,a)[0]==0 and pulse(q,offer,b)[0]==1
                tested+=1
    print('distinct residue pairs with one distinguishing offer',tested)

if __name__=='__main__':
    check()
    compare()
    rescale()
