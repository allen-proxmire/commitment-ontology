"""Simultaneous handoffs. Compare each run with its own late-release control."""
from collections import Counter
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'retained_information'))
from reach import relay

# With exactly two ticks of warning, a timely send occurs at landing or
# never. Group equal arrivals. At most one launch per place at that tick.
def star(due,stock,ready,noise,lock=False):
    count=len(due)
    x=list(stock)
    held=[10000]+[0]*count
    busy=[0]*(count+1)
    arrivals={e:(d,0) for e,d in enumerate(due,1)}
    clear=[]
    free_at=[0]*(count+1)
    active=set(arrivals)
    sent=[0]*(count+1)
    total=sum(x)+10000*(1+count)
    t=record=escrow=0
    while clear or arrivals:
        # Simulate exactly the warning, landing, and processing events.
        nxt=min([a[0] for a in clear]+[v[0]-(2 if len(v)==2 else 0)
                                         for v in arrivals.values()])
        assert nxt>=t
        record+=len(x)*(nxt-t)
        x=[a-(nxt-t) for a in x]
        t=nxt
        assert min(x)>=0
        for d,i,e in sorted(clear):
            if d!=t:
                continue
            clear.remove((d,i,e))
            if held[i]:
                record+=100
                if lock and i==0 and e not in active:
                    escrow+=9900
                else:
                    x[i]+=9900
            held[i]=10000
        landed=[]
        for e,v in sorted(arrivals.items()):
            d,i=v[:2]
            if d==t:
                landed.append((i,e,v[2]))
                x[i]-=100
                record+=100
                busy[i]=max(busy[i],t)+40+noise[e][sent[e]][1]
                clear.append((busy[i],i,e))
                del arrivals[e]
        for e,v in sorted(arrivals.items()):
            d,i=v[:2]
            if d-2==t:
                x[i]-=10
                record+=10
                arrivals[e]=(d,i,False)
        for i,e,armed in sorted(landed):
            # A command that began less than two ticks after a prior
            # arming cannot use the same actuator.
            if armed and x[i]>=ready:
                x[i]-=10200
                record+=200
                sent[e]+=1
                arrivals[e]=(t+100+noise[e][sent[e]][0],e-i)
            else:
                active.remove(e)
        # Only a request armed exactly two ticks before landing
        # can succeed. A single actuator is occupied for those ticks.
        for e,v in sorted(arrivals.items(),key=lambda item:(item[1][0],item[0])):
            d,i=v[:2]
            if len(v)==3 and t>=free_at[i] and x[i]>=ready:
                free_at[i]=t+2
                arrivals[e]=(d,i,d==t+2)
        assert min(x)>=0
        assert sum(x)+sum(held)+10000*(len(clear)+len(arrivals))+record+escrow==total
    assert not active
    return tuple(sent[1:]),record


def jit(rng,k,j):
    # Assigned by spoke and trip, so suppressing a branch never shifts
    # the random numbers used for a surviving branch.
    return [None]+[[(rng.randint(-j,j),rng.randint(-j,j))
                     for n in range(40)] for e in range(k)]


if __name__=='__main__':
    rng=Random(225701)
    stocks=[(11500,24250,24250),(12000,24000,24000),(14500,22750,22750)]
    no=jit(rng,2,0)
    checks=0
    for balance in stocks:
        for b in range(2,59):
            for c in range(b+42,101):
                for lock in (False,True):
                    s,l,r=relay(b,c,balance,lock=lock)
                    assert star((b,c),balance,10540,no,lock)==(s,r)
                    checks+=1
    print('matched earlier counts and settled records',checks)
    for due in ((18,60),(18,70),(8,50,92),(8,36,64,92)):
        k=len(due)
        print('initial arrivals',due)
        for ready in (10440,10540,10640):
            for j in (0,1,3,6):
                n=1 if not j else 1000
                effect=Counter()
                total=0
                joint=benefit=0
                for _ in range(n):
                    noise=jit(rng,k,j)
                    times=[d+noise[e][0][0] for e,d in enumerate(due,1)]
                    stock=(11500,)+(24250,)*k
                    s,r=star(times,stock,ready,noise)
                    u,_=star(times,stock,ready,noise,True)
                    gain=sum(s)-sum(u)
                    effect[(gain>0)-(gain<0)]+=1
                    total+=gain
                    if min(s)>=2 and min(u)>=2:
                        joint+=1
                        benefit+=gain>0
                print(ready,j,n,effect[1],effect[0],effect[-1],round(total/n,5),
                      joint,benefit,*([(s,u)] if j==0 else []))
