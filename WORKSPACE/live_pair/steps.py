"""Independent fixed-step check and two alternatives to event timing."""
from math import log
from pair import Model,paths
from itertools import product

def integrate(p,seq,N=2000,k=3.,smooth=False,nominal=False):
    # Through B's first renewal or the fixed deadline. Every term uses
    # the balances at the beginning of the interval. Deliver at the end.
    flow=0.
    f=[1.75,1.75]
    work=[0.,0.]
    bare=[0.,0.]
    earned=0
    flight={}
    arrival=0
    first=None
    for j in range(1,round((3.25 if nominal else 2.95)*N)+1):
        shares=[x/(1+x) for x in f]
        for i,(rate,gain) in enumerate([(11/7,p*shares[0]+(1-p)*shares[1]),(11/17,shares[0])]):
            if work[i]>=1: continue
            if nominal:
                bare[i]+=rate/N
                if bare[i]>=1-1e-11:
                    work[i]+=gain
                    bare[i]-=1
            else:
                work[i]+=gain*rate/N
        flux=k*log(f[0]/f[1])/N
        if smooth:
            f[0]-=flux
            f[1]+=flux
        else:
            flow=max(-1.,min(1.,flow+flux))
            if j in flight:
                f[flight.pop(j)]+=1
                arrival+=1
        if work[0]>=1-1e-11:
            site=seq[earned]
            if f[site]>=1:
                f[site]-=.5
                earned+=1
                work[0]=work[0]-1 if nominal else 0.
        if work[1]>=1-1e-11:
            if first is None:
                first=(j/N,int(f[0]>=1),arrival)
            if f[0]>=1:
                f[0]-=.5
                assert abs(sum(f)+len(flight)+.5*(earned+1)-3.5)<1.e-8
                return first,j/N
        if abs(flow)>=1-1e-11:
            donor=int(flow<0)
            if f[donor]>=1:
                f[donor]-=1
                flight[j+round(.15*N)]=1-donor
                flow=0.
        assert min(f)>0 and abs(sum(f)+len(flight)+.5*earned-3.5)<1.e-8
    return first,None

def stats(N,k,smooth=False,nominal=False):
    # Three possible draws suffice by this deadline (max A rate 11/7
    # times 2.95 times max free share 3.5/4.5 < 4, or 5 discrete opportunities at 3.25).
    results=[]
    for p in (1.,0.,.5):
        tests=[integrate(p,h,N,k,smooth,nominal) for h in product((0,1),repeat=3)
               if p==.5 or all(j==int(p==0) for j in h)]
        results.append(sum(t is not None for _,t in tests)/len(tests))
    return (results[0]+results[1])/2,results[2]

if __name__=='__main__':
    print('steps per unit, largest request time difference, matching payment indicators out of six')
    for N in (100,500,2000,10000):
        err=match=0
        for p in (1.,0.,.5):
            for row in paths(p,Model(k=3.,stop=2.95)):
                first,pay=integrate(p,['LR'.index(c) for c in row['hist']]+[0],N)
                err=max(err,abs(first[0]-row['first'][0]))
                match+=int((pay is None)==(row['paid'] is None))
        print(N,err,match)
    assert err<.001 and match==6
    print('k | integrated clocks + packets | smooth flow without transit | nominal opportunities + packets by 3.25')
    for k in (.25,.5,1.,2.,3.,3.5,4.,6.,8.):
        a=[stats(1000,k,s,n) for s,n in [(0,0),(1,0),(0,1)]]
        b=[stats(2000,k,s,n) for s,n in [(0,0),(1,0),(0,1)]]
        print(k,*b,'coarser agrees',a==b)
    print('k=3 smooth first and paid by 2.95, discrete first and paid by 3.25')
    for p,h in [(1,'LL'),(0,'RR'),(.5,'LL'),(.5,'LR'),(.5,'RL'),(.5,'RR')]:
        print(p,h,*[integrate(p,[int(c=='R') for c in h+'L'],10000,3,a,b)
                    for a,b in [(True,False),(False,True)]])
