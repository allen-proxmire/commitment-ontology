"""Independent beat offsets. Unfunded requests can clear on arrival."""
from math import log, inf
from itertools import product
from collections import Counter

def visit(x,offsets,k=.14,bank=40.5,n=30,delay=.15,probe=inf,trace=None,queue=None,chooser=None):
    # Only the monotone high-reserve part. Stop well before depletion.
    x=list(x)
    t=z=0.
    f=1.5
    total=bank+f
    checks=list(offsets)
    waiting=[]
    flight=inf
    arrivals=[]
    completed=0
    eps=1e-10
    while len(arrivals)<n:
        assert bank>max(f,1) and f>=.5
        v=k*log(bank/f)
        sent=t+(1-z)/v
        u=min(*checks,flight,sent,probe)
        z+=v*(u-t)
        t=u
        if sent<=t+eps:
            assert flight==inf
            bank-=1
            z=0.
            flight=t+delay
        landed=flight<=t+eps
        if landed:
            flight=inf
            f+=1
        for i,a in enumerate(checks):
            if a<=t+eps:
                checks[i]+=1
                if i not in waiting:
                    x[i]+=f/(1+f)
                    if x[i]>=1-eps:
                        waiting.append(i)
        if probe<=t+eps:
            assert f==.5
            x.append(.7+f/(1+f))
            assert x[-1]>=1
            waiting.append(4)
            probe=inf
        if landed and queue is not None:
            queue.append(tuple(waiting))
        ready=len(waiting)
        paid=[]
        if chooser is not None and f>=1 and ready>int(2*f)-1:
            waiting=chooser(waiting,int(2*f)-1,t)
        while f>=1 and waiting:
            i=waiting.pop(0)
            x[i]-=1
            f-=.5
            paid.append(i)
        if trace is not None and (paid or landed or sent<=t+eps):
            trace.append((round(t,10),f,bank,len(paid),landed))
        completed+=len(paid)
        assert f+bank+int(flight<inf)+completed/2==total
        if landed:
            arrivals.append((t,ready,len(paid),f,tuple(paid)))
    return arrivals

def suffix(a):
    last=max([i+1 for i,r in enumerate(a) if r[2:4]!=(2,.5)]+[0])
    return len(a)-last

if __name__=='__main__':
    offsets=(.03,.27,.52,.88)
    for k in (.12,.14,.15,.16,.20,.25,.3):
        hist=Counter()
        for x in product((.125,.375,.625,.875),repeat=4):
            a=visit(x,offsets,k)
            hist[suffix(a)]+=1
        print('k, number of consecutive two-renewal arrivals ending at shipment 30 and frequencies',k,sorted(hist.items()))
    for x in (.125,.875):
        a=visit((x,.125,.125,.125),offsets)
        print('first progress',x,'arrival, ready, paid, remaining, recipients')
        for t,w,p,f,names in a[:6]:
            print(round(t,9),w,p,f,names)
    for x in (.125,.875):
        a=visit((x,.125,.125,.125),offsets,probe=8.75)
        print('start, probe requests at 8.75, paid on shipment, time',x,
              [(i+1,round(r[0],9)) for i,r in enumerate(a) if 4 in r[-1]])
    histories=[]
    for time in (inf,8.):
        for x in (.125,.375):
            logbook=[]
            queue=[]
            a=visit((x,.875,.625,.125),offsets,probe=time,trace=logbook,queue=queue)
            histories.append(logbook)
            print('matched pair, probe time, starting progress, queue 5 and 6, probe payment',
                  time,x,queue[4:6],[(j+1,round(r[0],9)) for j,r in enumerate(a) if 4 in r[-1]])
            if time==8.:
                assert (4 in a[4][-1])==(x==.125)
                assert (4 in a[5][-1])==(x==.375)
    assert all(h==histories[0] for h in histories)
    print('identical aggregate event histories, with and without fifth clock, changes checked',len(histories[0]))
