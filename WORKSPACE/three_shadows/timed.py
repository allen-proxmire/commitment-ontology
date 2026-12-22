"""No header. Two local controllers reconstruct turns from observed arrivals."""
from heapq import heappush,heappop
from random import Random
from collections import Counter
from itertools import product
from pace import Account, desired, expected


class Lost(Exception):
    pass


class Site:
    def __init__(self,me,offset,aim):
        self.me=me
        self.offset=offset
        self.aim=aim
        self.remainder=0.
        self.phase=[0,0]  # local reconstruction of both remainders
        self.next=0
        self.todo={0:(offset,0),1:(offset+86,1)}
        self.observed={}

    def event(self,now,send,error=0):
        # The receiver gets only a landing and its local clock reading.
        local=now+self.offset
        pending=[k for k,(_,who) in self.todo.items()
                 if (who==self.me)==send and k not in self.observed]
        if not pending:
            raise Lost('unpredicted event')
        n=min(pending)
        start,who=self.todo[n]
        if send:
            if local!=start:
                raise Lost('unexpected start')
            self.remainder+=self.aim-72
            long=self.remainder>=28
            if long:
                self.remainder-=28
        else:
            # Error is in the observation only, not in propagation.
            long=local-start+error>=101
        self.observed[n]=100 if long else 72
        starts=[]
        while self.next in self.observed:
            k=self.next
            gap=self.observed.pop(k)
            _,origin=self.todo.pop(k)
            self.phase[origin]+=gap
            change=self.phase[origin]>=172
            if change:
                self.phase[origin]-=172
            dest=origin^int(change)
            due=self.todo[k+1][0]+gap
            self.todo[k+2]=(due,dest)
            if dest==self.me:
                if due<local+2:
                    raise Lost('insufficient reaction time')
                starts.append(due-self.offset)
            self.next+=1
        return starts,102 if long else 100


class Book(Account):
    def launch(self,i,flight):
        self.x[i]-=10300  # 1.02 plus .01 timing allowance as in paid header test
        self.record+=300
        self.pending+=1
        self.busy+=1
        heappush(self.events,(self.clock+flight,1,1-i))
        heappush(self.events,(self.clock+flight+40,0,1-i))
        self.check()
        assert min(self.x)>=0 and self.busy<=2


def run(x,y,N,mode='log',offsets=(328,-903),noise=0,seed=1,erase=False):
    rng=Random(seed)
    pair=(x,y)
    ends=[Site(i,offsets[i],desired(mode,b)) for i,b in enumerate(pair)]
    q=[(0,1,0),(86,1,1)]
    path=[]
    while q and len(path)<N:
        t,send,i=heappop(q)
        error=rng.uniform(-noise,noise) if noise and not send else 0.
        starts,flight=ends[i].event(t,bool(send),error)
        for due in starts:
            heappush(q,(due,1,i))
        if send:
            # Ablation. Keep intended local choices, remove only the
            # physical distinction on the way to the other endpoint.
            if erase:
                flight=100
            path.append((t,i,flight))
            heappush(q,(t+flight,0,1-i))
    if len(path)!=N:
        raise Lost('stalled')
    # Replay on an independent observer, after the entire schedule exists.
    # Neither accounts nor audit checks are inputs to the controllers.
    bank=Book(100*x,100*y)
    bank.held=[10000,10000]
    bank.start+=20000
    net=[0,0]
    def restore():
        for j,stock in enumerate(pair):
            diff=stock*10000-bank.x[j]
            net[j]+=diff
            bank.x[j]+=diff
            bank.start+=diff
        bank.check()
    count=[0,0]
    phases=[0,0]
    owed=[0,1]
    for n,(t,i,flight) in enumerate(path):
        if n and t>path[n-1][0]+path[n-1][2]:
            raise Lost('gap')
        if n>=2 and t-path[n-1][0]!=(72 if path[n-2][2]==100 else 100):
            raise Lost('wrong interval')
        if i!=owed[n%2]:
            raise Lost('wrong sender')
        phases[i]+=72 if flight==100 else 100
        if phases[i]>=172:
            owed[n%2]=1-i
            phases[i]-=172
        count[i]+=1
        assert bank.advance(t)
        restore()
        bank.launch(i,flight)
    assert bank.settle()
    restore()
    assert sum(net)==bank.record==2*bank.clock+500*N
    assert net[0]-net[1]==20100*(count[0]-count[1])
    elapsed=(t+(72 if path[-2][2]==100 else 100))/100
    rate=(count[0]-count[1])/elapsed
    return path,(count,elapsed,round(rate,8),round(expected(x,y,mode),8),bank.record/10000)


if __name__=='__main__':
    print('mode x y counts elapsed observed limit record')
    for x,y in ((2,2),(4,2),(8,4),(16,8),(32,2),(2,32)):
        for m in ('constant','linear','log'):
            print(m,x,y,*run(x,y,20000,m)[1],flush=True)
    grid=list(product((2,3,4,6,8,12,16,24,32),repeat=2))
    errors=[]
    for x,y in grid:
        p,result=run(x,y,1000)
        assert run(x,y,1000,offsets=(0,0),noise=.99)[0]==p
        errors.append(abs(result[2]-result[3]))
    print('grid',len(grid),'1000 starts worst error',round(max(errors),8))
    for noise in (.99,1.01,1.05,1.2):
        counts=Counter()
        for seed in range(200):
            try:
                run(8,4,200,noise=noise,seed=seed)
            except Lost as fail:
                counts[str(fail)]+=1
            else:
                counts['finished']+=1
        print('arrival reading error up to',round(noise/100,6),sorted(counts.items()))

    controls=Counter()
    for x,y in grid:
        try:
            run(x,y,1000,erase=True)
        except Lost as fail:
            controls[str(fail)]+=1
        else:
            controls['finished']+=1
    print('erased timing contrast, 81 pairs',sorted(controls.items()))
