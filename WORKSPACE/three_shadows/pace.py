"""Two local event loops. No central choice of departures after two seeds."""
from motion import Flight  # load workspace dependencies
from physical import Account
from heapq import heappop, heappush
from math import log
from itertools import product
from collections import Counter

# Integers here are hundredths of one flight time.
def desired(mode,stock):
    if mode=='constant':
        return 86.
    if mode=='linear':
        return 86/(1+(stock-2)/240)
    if mode=='log':
        return 86/(1+log(stock/2)/15)
    raise ValueError(mode)


class End:
    def __init__(self,offset):
        self.offset=offset  # arbitrary clock origin
        self.known={}
        self.pending=set()
        self.phase=0
        self.length_error=0.

    def choose(self,mode,local_stock):
        # Alternate the two permitted gaps to track a local mean.
        target=desired(mode,local_stock)
        assert 71<=target<=100
        self.length_error+=target-71
        gap=100 if self.length_error>=29 else 71
        self.length_error-=gap-71
        # Carry the remainder locally. No probability for turning.
        self.phase+=gap
        turn=self.phase>=172
        if turn:
            self.phase-=172
        assert 0<=self.phase<172 and 0<=self.length_error<29
        return gap,turn

    def learn(self,when,local,packet,first=False):
        # Stamp a local send now or reconstruct a foreign send from
        # its arrival and the known transit duration. No remote timestamp.
        gap,turn=packet
        now=when+self.offset
        stamp=now if local else now-100
        if stamp in self.known:
            raise ValueError('duplicate stamp')
        self.known[stamp]=gap
        if local!=turn:  # keep my turn, or accept a handover
            self.pending.add(stamp)
        starts=[]
        for t in sorted(self.pending):
            prev=[g for u,g in self.known.items() if 71<=t-u<=100]
            if first and t==stamp:
                prev=[86]  # supplied first separation
            if not prev:
                continue
            if len(prev)!=1:
                raise ValueError('ambiguous order')
            due=t+prev[0]+self.known[t]
            if due<now:
                raise ValueError('late')
            starts.append(due-self.offset)
            self.pending.remove(t)
        self.known={t:g for t,g in self.known.items() if now-t<=300}
        return starts


def run(x,y,mode='log',N=2000,offsets=(0,937),late=0):
    target=(x*10000,y*10000)
    ends=[End(t) for t in offsets]
    # Audit observer and external reservoirs. No callback from the ledger
    # selects a sender or tells either endpoint when the next send is due.
    bank=Account(100*x,100*y)
    bank.held=[10000,10000]
    bank.start+=20000
    net=[0,0]
    def restore():
        for i in (0,1):
            change=target[i]-bank.x[i]
            net[i]+=change
            bank.start+=change
            bank.x[i]+=change
        bank.check()
    events=[(0,1,0,None,True),(86,1,1,None,False)]
    path=[]
    count=[0,0]
    allocated=[0,0]
    handed=[0,0]
    while events and len(path)<N:
        t,kind,i,packet,opening=heappop(events)
        if kind:
            if path and t-path[-1][0] not in (71,86,100):
                raise ValueError('unexpected separation')
            if len(path)>=2:
                if t-path[-1][0]!=path[-2][2][0]:
                    raise ValueError('changed timing')
                assert i==path[-2][1]^int(path[-2][2][1])
            assert bank.advance(t)
            restore()
            packet=ends[i].choose(mode,bank.x[i]/10000)
            assert bank.send(i,header=True) and bank.busy<=2
            path.append((t,i,packet))
            count[i]+=1
            allocated[i]+=packet[0]
            handed[i]+=packet[1]
            # Only the two choices travel. The opening is identifiable
            # as the first A send. Delay is an unannounced fault test.
            heappush(events,(t+100+(late if len(path)==1 else 0),0,
                             1-i,packet,opening))
        for due in ends[i].learn(t,bool(kind),packet,opening):
            heappush(events,(due,1,i,None,False))
    if len(path)<N:
        raise ValueError('stalled')
    assert bank.settle()
    restore()
    assert abs(handed[0]-handed[1])<=2
    for i,e in enumerate(ends):
        assert allocated[i]==172*handed[i]+e.phase
        assert abs(count[i]*desired(mode,(x,y)[i])-allocated[i])<29.000001
    assert sum(net)==bank.record==N*500+2*bank.clock
    assert net[0]-net[1]==20100*(count[0]-count[1])
    assert path[-1][0]==86+sum(allocated)-path[-1][2][0]-path[-2][2][0]
    # Elapsed to the next scheduled opportunity, with one start-up gap.
    elapsed=path[-1][0]+path[-2][2][0]
    assert elapsed==86+sum(allocated)-path[-1][2][0]
    return path,(count,handed,[e.phase for e in ends],elapsed/100,
                 (count[0]-count[1])*100/elapsed,bank.record/10000)


def expected(x,y,mode):
    return 50*(1/desired(mode,x)-1/desired(mode,y))


if __name__=='__main__':
    print('mode x y sends handovers residuals duration measured limit target record')
    for x,y in ((2,2),(4,2),(8,4),(16,8),(32,2),(2,32)):
        for mode in ('constant','linear','log'):
            p,(counts,handover,phase,elapsed,rate,cost)=run(x,y,mode,20000)
            target=log(x/y)/(30*.86)
            pred=expected(x,y,mode)
            if mode=='log':
                assert abs(pred-target)<1e-12
            print(mode,x,y,counts,handover,phase,elapsed,round(rate,8),
                  round(pred,8),round(target,8),cost,flush=True)
    grid=list(product((2,3,4,6,8,12,16,24,32),repeat=2))
    for n in (100,1000,4000):
        errors=[]
        for x,y in grid:
            p,row=run(x,y,N=n)
            errors.append(abs(row[-2]-expected(x,y,'log')))
            if n==100:
                assert run(x,y,N=n,offsets=(-211,65000))[0]==p
        print('grid',len(grid),'horizon',n,'worst error',round(max(errors),9),flush=True)
    for delay in (1,10,29):
        try:
            run(8,4,N=100,late=delay)
        except ValueError as error:
            print('first notice delayed by',delay,str(error))
        else:
            print('first notice delayed by',delay,'no error')
