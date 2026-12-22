"""Four active claims at one place with a finite, internally timed inflow."""
from pump import Clock,simulate,g
from itertools import product
from collections import Counter

def trial(phases,k=.25,end=30):
    clocks=[Clock(0,a,1,c) for a,c in zip((.03,.27,.52,.88),phases)]
    rows=simulate(end,clocks,(1.5,40.5),k)
    time=Counter()
    for r,s in zip(rows,rows[1:]):
        time[r[2]]+=s[0]-r[0]
    counts=tuple(c.count for c in clocks)
    mean=rows[-1][-2]/end
    progress=rows[-1][-4]/end
    assert max(time)>min(time)>=.5 and sum(counts)/2==rows[-1][5]
    assert abs(sum(f*t for f,t in time.items())/end-mean)<1e-10
    assert abs(sum(g(f)*t for f,t in time.items())/end-progress)<1e-10
    assert g(mean)>progress
    return rows,counts,mean,progress,time

if __name__=='__main__':
    for x in (.125,.875):
        rows,counts,mean,rate,time=trial((x,.875,.625,.125))
        print('first progress',x,'counts',counts,'total',sum(counts))
        print('free stock, fraction of time',[(a,round(t/30,7)) for a,t in sorted(time.items())])
        print('mean stock, passive gain, gain at same steady stock, relative shortfall',
              *[round(y,9) for y in (mean,rate,g(mean),1-rate/g(mean))])
        print('withdrawals and returns, incoming, net new record',
              sum(counts),sum(counts)*.5,sum(r[1]=='arrival-L' for r in rows),rows[-1][5])
    grid=(.125,.375,.625,.875)
    for k in (.14,.2,.25,.3):
        hist=Counter()
        loss=[]
        same=changed=0
        for rest in product(grid,repeat=3):
            a,b=[trial((x,*rest),k) for x in (.125,.875)]
            hist[b[1][3]-a[1][3]]+=1
            same+=sum(a[1])==sum(b[1])
            changed+=sum(a[1])==sum(b[1]) and a[1][3]!=b[1][3]
            loss.extend(1-z[3]/g(z[2]) for z in (a,b))
        print('k, change to fourth count and frequency',k,sorted(hist.items()))
        print('same total, fourth differs within those, passive relative loss range',same,changed,
              round(min(loss),7),round(max(loss),7))
