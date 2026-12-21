"""Settle the actual last receipt and try paying for a fresh exchange."""
from pathlib import Path
import sys
from dataclasses import dataclass
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recovery'))
from capacity import account,best
from timing import simulate,T,ticks,Flight,peaks,coverage

# Money in 1/T hundredths. All amounts carried across the break.
U=100*T
@dataclass(frozen=True)
class Snapshot:
    ready:tuple
    held:tuple
    record:int

def audit(s):
    assert sum(s.ready)+sum(s.held)+s.record==5*U
    assert min(s.ready)>=0

def first(kind,amount):
    p=simulate()[0]
    j,a=best(p,kind,amount,p[-1].clear)
    assert a[6]==2 and p[j-1].clear==max(v.clear for v in p[:j])
    s=Snapshot(tuple(round(x*U) for x in a[5]),(U,U),round(a[3]*U))
    audit(s)
    return j,s

def pause(s,time):
    d=ticks(time)
    z=Snapshot(tuple(x-d for x in s.ready),s.held,s.record+2*d)
    audit(z)
    return z

def replay(s,word,gap=1.,reserve=0,fee=0):
    # The basic route remains callable. Extra simultaneous capacity,
    # if needed, can have its own activation bill and security deposit.
    ready=[x-(reserve+fee)*T for x in s.ready]
    held=list(s.held)
    record=s.record+2*fee*T
    low=min(ready)
    prev=pending=0
    path=[]
    events=[]
    for j,c in enumerate(word):
        t=j*ticks(gap)
        i=int(c=='B')
        path.append(Flight(i,t,t+T,t+ticks(1.4)))
        events.extend([(t,2,i),(t+T,1,1-i),(t+ticks(1.4),0,1-i)])
    assert not path or peaks(path)[0]<=2
    for t,k,i in sorted(events):
        dt=t-prev
        ready=[x-dt for x in ready]
        record+=2*dt
        prev=t
        low=min(low,min(ready))
        if k==0:
            pending-=U
            if held[i]:
                ready[i]+=99*T
                record+=T
            held[i]=U
        elif k==1:
            ready[i]-=T
            record+=T
        else:
            ready[i]-=102*T
            pending+=U
            record+=2*T
        low=min(low,min(ready))
        assert sum(ready)+sum(held)+record+pending+2*reserve*T==5*U
    z=Snapshot(tuple(x+reserve*T for x in ready),tuple(held),record)
    assert not pending and z.record>=s.record
    if low>=0:audit(z)
    return low,z,coverage(path)[0]

def touching(s):
    # One slot, no gap, unit flights. State at a landing after paying
    # receipt but before its clearance. Both holdings are already present.
    assert s.held==(U,U)
    @lru_cache(None)
    def walk(x,y,waiting):
        bestword=''
        for i in (0,1):
            cash=[x,y]
            cash[i]-=102*T
            cash=[v-ticks(.4) for v in cash]
            if min(cash)<0:continue
            if waiting>=0:cash[waiting]+=99*T
            cash=[v-ticks(.6) for v in cash]
            cash[1-i]-=T
            if min(cash)<ticks(.4):continue
            w='AB'[i]+walk(*cash,1-i)
            if len(w)>len(bestword):bestword=w
        return bestword
    w=walk(*s.ready,-1)
    lo,end,n=replay(s,w)
    assert lo>=0 and n==len(w)
    return w,end

def prefix(s,stream,gap,**kw):
    for j in range(len(stream),-1,-1):
        m,z,n=replay(s,stream[:j],gap,**kw)
        if m>=0:
            assert j<len(stream)
            return stream[:j],z,n

def view(s):
    return tuple(round(x/U,6) for x in s.ready),round(s.record/U,6)

if __name__=='__main__':
    print('kind, price each, first flights, ready after settlement, record, longest single-slot restart, example, final balances')
    for price in (0,3,4,5,10,25,50):
        for kind in ('reserve','fee'):
            n,s=first(kind,price)
            w,z=touching(s)
            print(kind,price,n,*view(s),len(w),w or '-',*view(z))
    for kind in ('reserve','fee'):
        n,s=first(kind,50)
        assert (n,view(s))==((2,((1.449,1.449),.102)) if kind=='reserve' else (2,((.949,.949),1.102)))
        print('restart',kind)
        # Two previously held units. A opens, B can send before or on
        # arrival, the first release can already start a new departure.
        for label,gap,word,price in [('one_slot',1.,'ABBA'*14,0),
                ('positive_reaction',1.01,'ABBA'*14,0),
                ('after_processing',1.4,'AB'*26,0),
                ('two_slots',.70,'ABBA'*14,0),
                ('same_price',.70,'ABBA'*14,50)]:
            w,z,k=prefix(s,word,gap,**{kind:price})
            print(label,len(w),k,w or '-',*view(z))
        result=[]
        for t in [0,.5,1,5,10,20,30,40,41.5,41.51]:
            w,z=touching(pause(s,t))
            result.append((t,len(w)))
        print('idle time and restart crossings',result)
    s=first('reserve',50)[1]
    for q in [41,42,43,49,50]:
        print('repost cents',q,'one whole trip low',replay(s,'A',reserve=q)[0]/U)
    for n in range(1,4):
        w,s=touching(s)
        print('successive exact restarts',n,len(w),w or '-',view(s))
        if not w:break
    print('extra dismantling hypothesis: each holding releases .99 and pays .01')
    for kind in ('reserve','fee'):
        s=first(kind,50)[1]
        empty=Snapshot(tuple(x+99*T for x in s.ready),(0,0),s.record+2*T)
        audit(empty)
        for charge in [0,50]:
            w,end,n=prefix(empty,'ABAB'+'BAAB'*12,1. if not charge else .70,**{kind:charge})
            print(kind,charge,view(empty),len(w),n,view(end))
