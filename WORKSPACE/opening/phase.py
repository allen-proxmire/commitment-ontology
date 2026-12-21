"""A common launch and renewal rule. Time in 1/100000, money in hundredths."""
from dataclasses import dataclass
from heapq import heappop, heappush
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'first_exchange'))
from exchange import trace

T=100000
def ticks(v):return round(T*v)

@dataclass(frozen=True)
class Flight:
    side:int
    start:int
    land:int
    clear:int

def plan(offset=.70,repeat=1.04,h=.40,extra=True,errors=None,limit=None):
    """Local events generate proposed flights. Funding checked separately."""
    def draw():
        return 0 if errors is None else errors()
    # The first local alarms are external inputs. Labels are interchangeable.
    q=[(ticks(max(0,-offset)),2,0),(ticks(max(0,offset)),2,1)]
    q.sort()
    count=[0,0]
    landed=[0,0]
    second=[None,None]
    first_seen=[None,None]
    trips=[]
    inventory=[0,0]
    while q:
        t,k,i=heappop(q)
        if k==0: # finish processing a receipt
            inventory[i]+=1
            # The later end saw a first arrival before its second dispatch.
            # Only that end takes an extra turn if the extension is enabled.
            cap=limit or 8+int(extra and second[i]!=None and first_seen[i]<second[i])
            if inventory[i]>1 and count[i]<cap:
                heappush(q,(t,2,i))
        elif k==1:
            if not landed[i]:first_seen[i]=t
            landed[i]+=1
        else:
            count[i]+=1
            if count[i]==1:
                wait=ticks(repeat/(1+.005*draw()))
                heappush(q,(t+wait,2,i))
            if count[i]==2:second[i]=t
            land=t+ticks(1+.005*draw())
            clear=land+ticks(h+.005*draw())
            trips.append(Flight(i,t,land,clear))
            heappush(q,(land,1,1-i))
            heappush(q,(clear,0,1-i))
    return trips

def coverage(trips,credit=False):
    until=0
    for j,p in enumerate(trips):
        if p.start>until:return j,until
        until=max(until,p.clear if credit else p.land)
    return len(trips),until

def peaks(trips):
    peak=direction=0
    live=[]
    for p in trips:
        live=[v for v in live if v.land>p.start]+[p]
        peak=max(peak,len(live))
        direction=max(direction,sum(v.side==p.side for v in live))
    return peak,direction

def word(trips):
    return ''.join('AB'[p.side] for p in trips)

def replay(trips,split=250):
    cash=[split,500-split]
    active=record=0
    held=[0,0]
    busy=[False,False]
    events=[]
    for j,p in enumerate(trips):
        events.extend([(p.start,2,j),(p.land,1,j),(p.clear,0,j)])
    for t,k,j in sorted(events):
        i=trips[j].side
        if k==2:
            if cash[i]<103:return j,'send'
            active+=1
            cash[i]-=103
            record+=3
        elif k==1:
            assert not busy[1-i]
            busy[1-i]=True
            if cash[1-i]<2:return j,'receive'
            cash[1-i]-=2
            record+=2
        else:
            busy[1-i]=False
            active-=1
            if held[1-i]:
                cash[1-i]+=99
                record+=1
            held[1-i]=100
        assert sum(cash)+sum(held)+100*active+record==500
    return len(trips),(cash,held,record)

def evaluate(trips,split=250):
    n,t=coverage(trips)
    paid,status=replay(trips[:n],split)
    return paid,word(trips[:paid]),peaks(trips[:paid]),status

def certify():
    # Distinct first launches, gap d. Two lineages, both first repeated
    # by timer. Every later step follows the previous landing plus work.
    f0,f1=99500,100500
    h0,h1=39500,40500
    r0,r1=ticks(1.04/1.005),ticks(1.04/.995)
    width=f1+h1-f0-h0
    spread=r1-r0+6*width
    lo=max(r1-f0,spread+f1-f0+h1)
    hi=f0-spread
    assert r0>f1 and lo<hi
    print('sufficient offset interval',lo/T,hi/T,'second timer spread',(r1-r0)/T)
    print("sufficient gap bounds for nine each",lo/T,(hi-width)/T)
    rng=Random(1083)
    least=T
    checked=0
    for d in [.56,.70,.85]:
        assert lo<ticks(d)<hi
        for sign in [1,-1]:
            for sample in range(502):
                draw=(lambda:sample*2-1) if sample<2 else (lambda:rng.uniform(-1,1))
                trips=plan(sign*d,errors=draw)
                n,name,peak,result=evaluate(trips)
                assert n==17 and peak==(2,2)
                assert name==('ABABBAABBAABBAABB' if sign==1 else 'BABAABBAABBAABBAA')
                assert result[-1]==100
                assert len(list(trace(name)))==17
                for a,b in zip(trips,trips[1:]):
                    least=min(least,a.land-b.start)
                checked+=1
    print('checked',checked,'minimum sampled overlap',least/T)

if __name__=='__main__':
    certify()
    print('repeat offset paid_continuous word peak_total_and_per_direction settled_or_failure')
    for repeat in [1,1.04]:
        for d in [0,.02,.10,.39,.4,.41,.70,.99]:
            print(repeat,d,*evaluate(plan(d,repeat)))
    for h in [.05,.20,.40,.60,.90]:
        viable=[i for i in range(100) if evaluate(plan(i/100,1.04,h))[0]==17]
        print('delay',h,'first and last offsets on 0.01 grid',min(viable)/100,max(viable)/100,len(viable))
    print('stock rule: slope per cent, A cash, B minus A start, continuous paid prefix')
    for slope in [.35,-.35]:
        for x in [249,250,251]:
            delta=(250-x)*2*slope
            print(slope,x,round(delta,3),*evaluate(plan(delta),x))
    print('no extra send',*evaluate(plan(extra=False)))
    print('nominal chronology')
    for j,p in enumerate(plan()):
        print(j+1,'AB'[p.side],p.start/T,p.land/T,p.clear/T)
