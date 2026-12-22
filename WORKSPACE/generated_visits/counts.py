"""No itinerary is chosen. Bound every possible carry, then check all histories."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

from supply import Setup,run,freeze

base=Setup(1.65,2.35,2,first=0,policy='poor')

def shares():
    # Route used only to read the common pre-beat balances.
    # Every one of the 256 possible histories is independently checked.
    rows=run('L'*8,base)['samples']
    assert len(rows)==8
    def f(x):
        x=Q(str(round(x,9)))
        return x/(1+x)
    return [(f(a),f(b)) for (a,b),_ in rows]

def strings(n):
    return map(''.join,product('LR',repeat=n))

def exhaust():
    gains=shares()
    lo=hi=Q(0)
    for i,pair in enumerate(gains,1):
        lo+=min(pair)
        hi+=max(pair)
        rows=[run(h,base) for h in strings(i)]
        assert all(r['samples'][j][0]==rows[0]['samples'][j][0] for r in rows for j in range(i))
        assert min(x['count'][0] for x in rows)==int(lo)
        assert max(x['count'][0] for x in rows)==int(hi)
        print(i,*pair,round(float(lo),8),round(float(hi),8),
              len(set(x['seq'] for x in rows)),len(set(freeze(x) for x in rows)),
              sorted(Counter(x['count'] for x in rows).items()))
        if i<8:
            assert len(set(x['seq'] for x in rows))==1
            assert all(not any(q is not None for q in x['waiting']) for x in rows)
    print('range width at eight beats',hi-lo,float(hi-lo))
    for i in (6,7,8):
        vals=Counter()
        for h in strings(i):
            z=sum(g['LR'.index(s)] for g,s in zip(gains,h))
            vals[z]+=1
        print(i,'distinct exact progress values',len(vals))
    print('nearby settings with a common 6-beat schedule among every route')
    for policy in ('poor','rich','fallback','alternate'):
        total=same=success=0
        for l,r,k,d,c,ta,tb in product((.99,1.,1.01),repeat=7):
            m=Setup(1.65*l,2.35*r,2*k,.15*d,.5*c,7*ta/11,17*tb/11,first=0,policy=policy)
            # Linear time prefix test. If both extremes have the same
            # due status and every request pays, all choices do.
            x=run('L'*6,m)
            a=b=0.
            good=len(x['samples'])==6
            for j,(f,_) in enumerate(x['samples'],1):
                a+=min(f)/(1+min(f))
                b+=max(f)/(1+max(f))
                n=sum(w=='A' and t<j*m.ta+1e-8 for t,w,_ in x['seq'])
                good=good and int(a+1e-10)==int(b+1e-10)==n
            total+=1
            same+=int(good)
            success+=int(good and x['count']==(3,1))
        print(policy,total,same,success)

if __name__=='__main__':
    print('beat L R min max schedules states multiplicities')
    exhaust()
