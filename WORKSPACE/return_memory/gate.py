"""Local release gate. Threshold is in clock progress, separate from stock."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'return_test'))
from feedback import trial

def encounter(x,d,q=108):
    # d low beats then a whole arrival, in the neighbourhood of interest.
    if x<q:x+=3*min(d,(q-x+2)//3)
    before=x
    if x<q:x+=7
    hit=x>=q
    while x<q:x+=7
    return x-q,hit,before

def row(i,j,k,g=4,x=2,q=108,common=None):
    y,h,_=encounter(x,32+i+j,q)
    # Open when current progress reaches g. Formula replaces iteration.
    lag=max(0,(g-y+2)//3) if common is None else common
    z,u,pre=encounter(y,32+1-i+k+lag,q)
    return y,lag,pre,z,h,u

def best(samples):
    c=Counter()
    for i,key in samples:c[key]+=1-2*i
    return (len(samples)+sum(map(abs,c.values())))//2

cases=list(product(range(2),repeat=3))
def table(**kw):
    return [(i,row(i,j,k,**kw)) for i,j,k in cases]

def test(g=4,x=2,q=108,common=None):
    a=table(g=g,x=x,q=q,common=common)
    return [best([(i,r[t]) for i,r in a]) for t in (0,2,3,5)]

if __name__=='__main__':
    for i,j,k in cases:
        y,d,p,z,h,u=row(i,j,k)
        b=trial(i,j,k,lag=d)
        assert b[3]==(y,z) and b[4]==(h,u) and b[0][b[1][1]-2][1]==p
        print('winner, stalls, first remainder, lag, prearrival, final, guess',
              'AC'[i],j,k,y,d,p,z,'C' if z in [1,4] else 'A')
    assert test()[2]==7 and test(common=1)[2]==4
    for label in ('fixed','gate'):
        for t in range(10):
            r=test(common=t) if label=='fixed' else test(g=t)
            print(label,t,'best of 8, first remainder / before arrival / final / immediate',*r)
    for q in range(105,112):
        print('threshold, final-only correct by starting bin at gate 4',q,
              [test(x=x,q=q)[2] for x in range(7)])
    # Is timing itself essential? Shuffle the same delays independently of histories.
    a=[(i,row(i,j,k,common=d)[3]) for i,j,k in cases for d in [0,2,2,1]]
    print('unrelated delay with the same marginal distribution',best(a),'of',len(a))
    for span in range(1,5):
        counter=Counter()
        for lags in product(range(span),repeat=3):
            a=[(i,row(i,j,k,common=lags[i+j])[3]) for i,j,k in cases]
            counter[best(a)]+=1
        print('available lags from zero, final score histogram',span,sorted(counter.items()))
