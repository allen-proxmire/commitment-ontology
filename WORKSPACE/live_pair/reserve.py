"""A paid relationship reserve, endpoint records, and possible settlement."""
from pair import Model,paths
from itertools import product
from fractions import Fraction as Q

def settle(r,y):
    # End the trial with a sharp result y and keep prior endpoint records.
    # Release any unused reserve to the same sponsors at par. This is a
    # terminal accounting transfer, not a whole P1 hop.
    f=[a+b for a,b in zip(r['F'],r['bank'])]
    d=list(r['record'])
    total=sum(f)+sum(d)+r['flight']
    ok=f[y]>=1
    if ok:
        f[y]-=1
        f[y]+=.5
        d[y]+=.5
    assert abs(sum(f)+sum(d)+r['flight']-total)<1.e-10
    return ok,tuple(f),tuple(d)

if __name__=='__main__':
    print('initial upkeep | B first times (L,R,superposed rate then common rate) | common counts A,B, free, reserve, record, in flight')
    for f,c in product((1.75,2.25,2.75), (0.,.125,.25)):
        M=dict(policy='bank',initial=f,k=3,upkeep=c)
        t=[next(paths(p,Model(**M)))['paid'] for p in (1,0,.5)]
        r=next(paths(.5,Model(**M,clock='common'),True))
        print(f,c,*(round(u,7) if u is not None else '-' for u in t+[r['paid']]),
              *r['n'],sum(r['F']),round(sum(r['bank']),6),round(sum(r['record']),6),r['flight'])
    trials=0
    for k,up,s,f in product((.25,1.,2.,3.,4.,8.),(0.,.125,.25),(0,1),(1.75,2.25,2.75)):
        m=Model(policy='bank',k=k,upkeep=up,sponsor=s,initial=f,clock='common')
        rows=[next(paths(p,m,True)) for p in (1,0,.5,.1,.9)]
        assert all(r==rows[0] for r in rows)
        for y in (0,1):
            assert len({settle(r,y) for r in rows})==1
        trials+=1
    print('identical classical histories, fixed common rule',trials)
    print('terminal examples: initial, result (0=L), funded, free and permanent entries')
    for f,y in product((1.75,2.75),(0,1)):
        r=next(paths(.5,Model(policy='bank',k=3,upkeep=.125,initial=f,clock='common')))
        print(f,y,settle(r,y))
    # No irreversible prepayment can end entirely on either chosen side.
    for K in (1,2,4,16,64):
        both=0
        for j in range(K+1):
            old=[Q(j,K),Q(K-j,K)]
            both+=int(all(all(old[i]<=int(i==y) for i in (0,1)) for y in (0,1)))
        assert both==0
        print('partitions allowing both retrospective placements',K,both)
