"""Exact arithmetic for the prefix condition, and the seventh beat."""
from fractions import Fraction as Q
from itertools import accumulate,product
from math import floor
from beat import Setup,run,flip,times,freeze,checks

m=Setup(3.75,3.75,2.)
route='LRRLLRRL'

def totals(x):
    # Recompute the visited shares from the exact quarter-unit balances.
    amounts=[]
    for f,u in x['samples']:
        q=next(Q(z) for z in f if abs(z/(1+z)-u)<1e-13)
        amounts.append(q/(1+q))
    return list(accumulate(amounts))

def report():
    a,b=checks(route,m)[:2]
    u,v=map(totals,(a,b))
    print("beat, sides, cumulative progress, floor counts, leftover")
    for i,(x,y) in enumerate(zip(u,v)):
        print(i+1,route[i]+flip(route)[i],x,y,int(x),int(y),round(float(x%1),9),round(float(y%1),9))
    assert u[5]==v[5] and all(int(x)==int(y) for x,y in zip(u[:6],v[:6]))
    assert int(u[6])==4 and int(v[6])==5
    threshold=(v[6]-5)/(v[6]-u[6])
    print("largest p allowing payment 5 on beat 7",threshold,float(threshold))
    print("offset above zero that first changes a prefix",float(min(1-z%1 for z in u[:6]+v[:6])))
    base=run(route[:6],m)
    print("matched state after beat 6",freeze(base))
    for j in range(1001):
        p=j/1000
        w=run(route[:6],m,p)
        assert w['seq']==base['seq'] and freeze(w)==freeze(base)
        longer=run(route,m,p)
        assert (longer['count'][1]==2)==(Q(j,1000)>threshold)
    print("1001 weights checked, counts agree through beat 6. B then separates at the predicted threshold.")
    # Every route is tested separately. No synchronization condition is applied.
    for n in (2,4,6,8,10,12):
        same=full=distinct=0
        for tail in product('LR',repeat=n-1):
            h='L'+''.join(tail)
            x,y,c,d=checks(h,m)
            same+=c
            full+=c and d
            distinct+=c and d and any(f[0]!=f[1] for f,s in x['samples'])
        print('length pairs equal-A-schedule equal-final-as-well unequal-shares-in-matches',
              n,2**(n-1),same,full,distinct)
    print("fixed sides, first unequal payment")
    for x in ('L','R'):
        print(x,run(x*8,m)['seq'])

def uniform():
    # A uniform unknown initial fraction can linearize the expected count
    # at fixed accumulated progress. It need not linearize the whole history.
    def distribution(a,b):
        pts=sorted({Q(0),Q(1),1-a%1,1-(a+b)%1})
        out={}
        for lo,hi in zip(pts,pts[1:]):
            z=(hi+lo)/2
            key=(floor(a+z),floor(a+b+z))
            out[key]=out.get(key,0)+hi-lo
        return out
    for a,b in [(Q(1,4),Q(1,4)),(Q(3,4),Q(3,4)),(Q(1,2),Q(1,2))]:
        d=distribution(a,b)
        assert sum(v for v in d.values())==1
        assert sum(x[1]*v for x,v in d.items())==a+b
        print("uniform initial fraction, shares",a,b,"joint counts",d)

if __name__=='__main__':
    report()
    uniform()
