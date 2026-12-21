"""Which event initiates B's second send? A separate local simulation."""
from heapq import heappop, heappush
from collections import Counter
from prepared import Flight, balance, funding, schedule, check

def local(rule, work=40, arrival=100, lead=31, sender_wait=71, threshold=10540,
          tag_fee=0):
    # First dispatch uses A's prepared unit. B's stays locked for its
    # first cue. Each subsequent trip, in either direction, also cues.
    q=[]
    cash=[25000,14800]
    locked=[0,10200]
    record=pending=prev=0
    held=[0,0]
    busy=[0,0]
    path=[]
    used=set()
    why='quiet'
    until=0
    causes=[]
    heappush(q,(0,3,0,-1,'start'))
    while q:
        t,event,i,key,cause=heappop(q)
        dt=t-prev
        prev=t
        for j in (0,1):
            cost=dt*(1+int(locked[j]>0))
            cash[j]-=cost
            record+=cost
        assert min(cash)>=0
        if event==0:  # clearance
            pending-=10000
            if held[i]:
                cash[i]+=9900
                record+=100
            held[i]=10000
            if rule=='both' or key not in used:
                heappush(q,(t+2,3,i,key,'clear'))
        elif event==1:  # landing
            cash[i]-=100
            record+=100
        elif event==2:  # local cue, before landing
            if locked[i]:
                if rule=='clear':
                    cash[i]+=locked[i]
                    locked[i]=0
                else:
                    used.add(key)
                    heappush(q,(t+2,3,i,key,'cue'))
        else:
            if t>until:
                why='gap'
                break
            if cause=='cue':
                cash[i]+=locked[i]
                locked[i]=0
                if rule=='sender':
                    # A new local event on B's own transmission. No
                    # callback from processing the original traveler.
                    heappush(q,(t+sender_wait,3,i,-2,'own'))
                    cash[i]-=tag_fee
                    record+=tag_fee
            if cash[i]<threshold:
                why='low'
                break
            j=1-i
            cash[i]-=10200
            pending+=10000
            record+=200
            land=t+(arrival if not path else 100)
            clear=max(land,busy[j])+(work if not path else 40)
            busy[j]=clear
            until=max(until,land)
            k=len(path)
            path.append(Flight(i,t,land,clear))
            causes.append((key,cause))
            heappush(q,(land-lead,2,j,k,''))
            heappush(q,(land,1,j,k,''))
            heappush(q,(clear,0,j,k,''))
        assert min(cash)>=0 and sum(cash)+sum(held)+sum(locked)+pending+record==50000
    # Independently finish every bill including flights still processing.
    f=arrival-lead+2 if rule!='clear' else arrival-lead
    s,_=funding(f,1,arrival,tag_fee if rule=='sender' else 0)
    assert check(path,s)[0]==len(path)
    if rule!='both':
        assert max(Counter(k for k,_ in causes if k>=0).values(),default=0)<=1
    return path,why,causes,balance(path,s)


if __name__=='__main__':
    print('rule length stop first four departures causes settled balances')
    for rule in ('clear','fast','both','sender'):
        p,why,causes,z=local(rule)
        print(rule,len(p),why,[f.start for f in p[:4]],causes[:4],z)
    for a in range(90,111):
        p=local('both',arrival=a)[0]
        q=local('sender',arrival=a)[0]
        ref=schedule(arrival=a,lead=31)[0]
        assert p==q==ref[:len(p)]
    print('first processing length, responses, third departure if continuous')
    for w in (10,11,20,40,60,69,70,80):
        for rule in ('both','sender'):
            p,why,_,_=local(rule,work=w)
            print(w,rule,len(p),why,p[2].start if len(p)>=3 else '-')
    for rule in ('both','sender'):
        good=[w for w in range(1,91) if len(local(rule,work=w)[0])>=18]
        print(rule,'processing lengths reaching 18',min(good),max(good),len(good))
    print('extra sender timer bill, length')
    for fee in (0,50,100,150,200,250,300,350,400,500):
        print(fee,len(local('sender',tag_fee=fee)[0]))
