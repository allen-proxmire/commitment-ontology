"""A visit when the return point is available. Prepared histories only."""
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'return_memory'))
from gate import cases, row, best, trial

def test(m,phase=0,blocked=True):
    rows=[]
    for i,j,k in cases:
        first=32+i+j
        high=2 if i+j==0 else 1
        p=(phase+first+(0 if blocked else high))%m
        d=(-p)%m
        y,_,_,z,_,_=row(i,j,k,common=d)
        assert (y==3)==(i+j==2)
        rows.append((i,int(y==3),z,d))
    return rows

def scores(a):
    return tuple(best([(r[i],r[2]) for r in a]) for i in (0,1))
if __name__=='__main__':
    for m in [1,2,3,4,5,6,7,8,11,16,32,33,34,64]:
        allph=[test(m,h) for h in range(m)]
        hits=[h for h,u in enumerate(allph) if scores(u)==(7,8)]
        mixed=sum(allph,[])
        assert len(hits)==int(m>=3)
        if hits:assert hits==[(-33)%m]
        print('period',m,'aligned scores',scores(allph[0]),'exact phases',hits,
              'unknown phase scores',scores(mixed),'of',len(mixed),
              'unblocked aligned',scores(test(m,blocked=False)))
    for m in range(1,65):
        for phase in range(m):
            u=test(m,phase)
            assert (scores(u)==(7,8))==(m>=3 and (phase+33)%m==0)
            assert scores(test(m,phase,False))!=(7,8)
    for low,high in [(32,2),(33,1),(34,1)]:
        d=(-low)%3
        print('unoccupied beats, occupied beats, wait to next visit',low,high,d)
    for i,j,k in cases:
        _,flag,z,d=test(3)[4*i+2*j+k]
        a=trial(i,j,k,lag=d,threshold=114)
        assert a[3][-1]==z and flag==(z in (0,4))
        print('first and stalls, first residual, wait, second residual','AC'[i],j,k,a[3][0],d,z)
    # Any common lag independent of first residual. All larger lags saturate.
    for d in range(10):
        a=[(i,int(i+j==2),row(i,j,k,common=d)[3]) for i,j,k in cases]
        print('independent fixed lag, source and flag',d,scores(a))
        assert scores(a)[0]<=6 and scores(a)[1]<8
