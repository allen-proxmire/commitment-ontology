"""Two routes, two budgets. Each route has one A and one B holding."""
from dataclasses import dataclass,field
from math import log

EPS=1e-10

@dataclass(frozen=True)
class Setup:
    start:float=1.75
    k:float=3.
    delay:float=.15
    a:float=11/7
    b:float=11/17
    cost:float=.5

@dataclass
class Arm:
    route:str
    f:list
    record:list=field(default_factory=lambda:[0.,0.])
    n:list=field(default_factory=lambda:[0,0])
    phase:list=field(default_factory=lambda:[0.,0.])
    packets:list=field(default_factory=list)
    credit:float=0.
    events:list=field(default_factory=list)
    def site(self):
        return int(self.route[self.n[0]]=='R') if self.n[0]<len(self.route) else None

    def speeds(self,m):
        share=[m.a*x/(1+x) for x in self.f]
        i=self.site()
        return [0. if i is None else share[i], m.b*self.f[0]/(1+self.f[0])]

    def mark(self,t,event,m):
        assert min(self.f)>0 and min(self.record)>=0
        assert abs(sum(self.f)+len(self.packets)+sum(self.record)-2*m.start)<1e-8
        assert abs(sum(self.record)-m.cost*sum(self.n))<1e-9
        self.events.append((t,event,tuple(self.f),self.credit,len(self.packets)))

    def pay(self,t,j,m):
        i=self.site() if j==0 else 0
        assert self.phase[j]>=1-EPS and self.f[i]>=1-EPS
        self.f[i]-=1
        assert abs(sum(self.f)+len(self.packets)+sum(self.record)+1-2*m.start)<1e-8
        self.f[i]+=1-m.cost
        self.record[i]+=m.cost
        self.phase[j]=0.
        self.n[j]+=1
        self.mark(t,'AB'[j],m)

    def times(self,label='A'):
        return [e[0] for e in self.events if e[1]==label]

def evolve(routes,m=Setup(),until=7.,sync=None,finish=False,barrier=False,split=False,release=None):
    """sync=None uses local rates. Otherwise A shares one p-weighted clock."""
    arms=[Arm(h,[m.start,m.start]) for h in routes]
    if sync is not None:
        assert 0<=sync<=1 and len(arms)==2 and len(routes[0])==len(routes[1])
    t=0.
    together=sync is not None or barrier
    for _ in range(10000):
        if release is not None and t>=release-EPS:
            together=False
        for x in arms:
            while x.packets and x.packets[0][0]<=t+EPS:
                _,i=x.packets.pop(0)
                x.f[i]+=1
                x.mark(t,'arrive',m)
        ready=[x.site() is not None and x.phase[0]>=1-EPS and x.f[x.site()]>=1-EPS for x in arms]
        if not together or all(ready):
            for x,ok in zip(arms,ready):
                if ok:
                    x.pay(t,0,m)
        for x in arms:
            if x.phase[1]>=1-EPS and x.f[0]>=1-EPS:
                x.pay(t,1,m)
                if split:
                    together=False
            if abs(x.credit)>=1-EPS:
                i=int(x.credit<0)
                if x.f[i]>=1-EPS:
                    x.f[i]-=1
                    x.packets.append((t+m.delay,1-i))
                    x.credit-=1-2*i
                    x.mark(t,'send',m)
        if t>=until-EPS or (finish and all(x.site() is None for x in arms)):
            return arms
        rates=[x.speeds(m) for x in arms]
        if together and sync is not None:
            rates[0][0]=rates[1][0]=sync*rates[0][0]+(1-sync)*rates[1][0]
        dt=until-t
        if together and release is not None:
            dt=min(dt,release-t)
        flux=[]
        for x,v in zip(arms,rates):
            if x.packets:
                dt=min(dt,x.packets[0][0]-t)
            for j,u in enumerate(v):
                if x.phase[j]>=1-EPS:
                    v[j]=0.
                elif u>0:
                    dt=min(dt,(1-x.phase[j])/u)
            J=m.k*log(x.f[0]/x.f[1])
            sign=1 if J>0 else -1
            if J and sign*x.credit<1-EPS:
                dt=min(dt,(sign-x.credit)/J)
            else:
                J=0.
            flux.append(J)
        assert dt>0
        for x,v,J in zip(arms,rates,flux):
            x.phase=[min(1.,s+dt*u) for s,u in zip(x.phase,v)]
            x.credit=min(1.,max(-1.,x.credit+dt*J))
        t+=dt
    raise RuntimeError("too many events")

def mirror(h):
    return h.translate(str.maketrans("LR","RL"))

