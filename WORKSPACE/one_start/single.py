"""Separate clocks and real transit jitter. Times in hundredths of a unit."""
from heapq import heappop,heappush
from random import Random
from collections import Counter
from cuts import gaps

EPS=1e-7


class Lost(Exception):
    pass


class Site:
    def __init__(self,i,x,seed,mode,rate,offset,guard,gain,width):
        self.me=i
        self.gaps=gaps(x,seed,mode)
        self.rate=rate
        self.offset=offset
        self.short=100+guard
        self.gain=gain
        self.width=width
        self.phase=[0,0]
        self.todo={}
        self.seen={}
        self.next=0
        self.bias=0.

    def event(self,t,send):
        clock=t*self.rate+self.offset
        new=[]
        if not self.todo:
            # Only A is triggered. B awakens on seeing its first landing.
            assert send==(self.me==0)
            self.zero=clock if send else clock-self.short
            self.todo[0]=(0,0)
        local=clock-self.zero
        possible=[k for k,(_,i) in self.todo.items()
                  if (i==self.me)==send and k not in self.seen]
        if not possible:
            raise Lost('unexpected')
        n=min(possible)
        nominal,i=self.todo[n]
        if send:
            gap=next(self.gaps)
        else:
            gap=100 if local-nominal-self.bias>=self.short+self.width/2 else 72
            error=local-nominal-self.bias-self.short-self.width*(gap==100)
            self.bias+=self.gain*error
        if n==0:
            # This controller's first choice is always short. Reuse that
            # choice to start the second sequence locally, once only.
            assert gap==72
            self.todo[1]=(gap,0)
            if send:
                new.append(t+gap/self.rate)
        self.seen[n]=gap
        while self.next in self.seen:
            k=self.next
            g=self.seen.pop(k)
            _,who=self.todo.pop(k)
            self.phase[who]+=g
            change=self.phase[who]>=172
            if change:
                self.phase[who]-=172
            dest=who^int(change)
            due=self.todo[k+1][0]+g
            self.todo[k+2]=(due,dest)
            if dest==self.me:
                if due+self.bias<local+2-EPS:
                    raise Lost('late')
                new.append((self.zero+due+self.bias-self.offset)/self.rate)
            self.next+=1
        return new,self.short+self.width*(gap==100),n,gap


def settle(pair,path):
    # Independent audit, including all trailing payments. Two initial
    # holdings remain in place by replacement. No controller reads this.
    events=[]
    for t,i,f,g in path:
        events.extend([(t,2,i),(t+f,1,1-i),(t+f+40,0,1-i)])
    x=list(pair)
    net=[0.,0.]
    last=record=busy=pending=0
    def restore():
        for i in (0,1):
            net[i]+=pair[i]-x[i]
            x[i]=pair[i]
    for t,kind,i in sorted(events):
        cost=(t-last)*.0001
        last=t
        x[0]-=cost
        x[1]-=cost
        record+=2*cost
        assert min(x)>=0
        if kind==2:
            restore()
            x[i]-=1.03
            record+=.03
            busy+=1
            pending+=1
        elif kind==1:
            busy-=1
            x[i]-=.01
            record+=.01
        else:
            x[i]+=.99
            record+=.01
            pending-=1
        assert min(x)>=0 and 0<=busy<=min(pending,2)
        assert abs(sum(x)+pending+record-sum(pair)-sum(net))<1e-5
    restore()
    diff=sum(1-2*i for _,i,_,_ in path)
    assert not pending and abs(sum(net)-.05*len(path)-.0002*last)<1e-5
    assert abs(net[0]-net[1]-2.01*diff)<1e-5
    return record


def run(pair,N,seed=1,noise=0,ppm=0,guard=0,gain=0,mode='uniform',
        offsets=(137,-495),erase=False,width=2):
    rng=Random(seed)
    sites=[Site(i,x,seed*7919+i,mode,1+(1-2*i)*ppm/1e6,offsets[i],guard,gain,width)
           for i,x in enumerate(pair)]
    q=[(0.,1,0)]
    path=[]
    owed=[0,0]
    phase=[0,0]
    why='done'
    try:
        while len(path)<N:
            if not q:
                raise Lost('stalled')
            t,send,i=heappop(q)
            starts,f,k,g=sites[i].event(t,bool(send))
            for due in starts:
                heappush(q,(due,1,i))
            if not send:
                if k>=len(path) or path[k][1]==i or abs(path[k][0]+path[k][2]-t)>EPS:
                    raise Lost('order')
                if path[k][3]!=g:
                    raise Lost('decode')
                continue
            # Stop the experiment on the first discrepancy. Checks provide
            # no data or correction to the sites.
            n=len(path)
            if k!=n or i!=owed[n%2]:
                raise Lost('order')
            if n and t>path[-1][0]+path[-1][2]+EPS:
                raise Lost('gap')
            if n>=2 and t+EPS<path[-2][0]+path[-2][2]+42:
                raise Lost('processing')
            phase[i]+=g
            if phase[i]>=172:
                owed[n%2]=1-i
                phase[i]-=172
            f=(100+guard if erase else f)+rng.uniform(-noise,noise)
            path.append((t,i,f,g))
            heappush(q,(t+f,0,1-i))
    except Lost as e:
        why=str(e)
    record=settle(pair,path)
    return path,why,record


def stress(noise,ppm,guard,gain,width=2,n=200,trials=80):
    reasons=Counter()
    total=0
    for seed in range(trials):
        p,why,_=run((8,4),n,seed,noise,ppm,guard,gain,width=width)
        reasons[why]+=1
        total+=len(p)
    return sorted(reasons.items()),total/trials


if __name__=='__main__':
    from math import log
    print('mode pair counts elapsed current predicted uniform limit record')
    for pair in [(2,2),(4,2),(8,4),(16,8),(32,16),(32,2)]:
        for mode in ['uniform','middle','whole']:
            p,why,record=run(pair,20000,mode=mode)
            assert why=='done'
            a=sum(i==0 for t,i,f,g in p)
            elapsed=(p[-1][0]+p[-2][3])/100
            print(mode,pair,a,len(p)-a,elapsed,round((2*a-len(p))/elapsed,7),
                  round(log(pair[0]/pair[1])/25.8,7),round(record,5))
    p,why,_=run((8,4),500,offsets=(0,0))
    assert why=='done' and p==run((8,4),500)[0]
    print('initial sends',p[:7])
    print('erase contrast',run((8,4),500,erase=True)[1])
    print('jitter ppm guard gain width outcomes mean accepted prefix (80 x 200)')
    for noise,ppm in [(0,0),(.5,0),(0,100),(.5,100),(.5,1000),(.99,100),(1.1,100)]:
        for guard,gain,width in [(0,0,2),(1,0,2),(1,.5,2),(1,.5,4)]:
            print(noise,ppm,guard,gain,width,*stress(noise,ppm,guard,gain,width))

    print('longer clock tests, 20 seeds, 2000 starts, jitter .5, guard 1, gain .5, width 4')
    for ppm in (100,-100,1000,-1000):
        print(ppm,*stress(.5,ppm,1,.5,4,n=2000,trials=20))
