"""Two free pools. Signed log progress, whole units in flight, instantaneous net renewals."""
from math import log,inf,isclose
from dataclasses import dataclass

@dataclass
class Clock:
    side:int
    due:float
    period:float
    progress:float
    count:int=0

def g(f):
    return f/(1+f)

def simulate(end,clocks=(),start=(2.,1.),k=1/log(2),flight=.15,delta=.5,initial=0.):
    # A waiting claim retries at its own nominal beat. The net debit
    # combines withdrawal and release from the previous unit in one event.
    f=list(start)
    t=record=0.
    z=initial
    flying=[]
    logbook=[]
    area=[0.,0.]
    gain=[0.,0.]
    eps=1e-10
    def note(what):
        assert min(f)>0 and abs(sum(f)+record+len(flying)-sum(start))<eps
        assert abs(record-sum(c.count for c in clocks)*delta)<eps
        logbook.append((t,what,*f,z,record,len(flying),*gain,*area))
    note('start')
    while True:
        while flying and flying[0][0]<=t+eps:
            _,side=flying.pop(0)
            f[side]+=1
            note('arrival-'+'LR'[side])
        for j,c in enumerate(clocks):
            if c.due<=t+eps:
                c.due+=c.period
                if c.progress<1-eps:
                    c.progress+=g(f[c.side])
                status='building'
                if c.progress>=1-eps:
                    status='waiting'
                    if f[c.side]>=1-eps:
                        c.progress-=1
                        f[c.side]-=delta
                        record+=delta
                        c.count+=1
                        status='paid'
                note(str(j)+'-'+status)
        if abs(z)>=1-eps:
            src=int(z<0)
            if f[src]>1+eps:
                f[src]-=1
                z-=1-2*src
                flying.append((t+flight,1-src))
                note('send-'+'LR'[src])
        if t>=end-eps:
            note('end')
            return logbook
        v=k*log(f[0]/f[1])
        target=1 if v>0 else -1
        wait=inf if not v or target*z>=1-eps else (target-z)/v
        dt=min([end-t,wait]+[c.due-t for c in clocks]+[u-t for u,i in flying])
        assert dt>0
        for i in range(2):
            gain[i]+=g(f[i])*dt
            area[i]+=f[i]*dt
        z=min(1.,max(-1.,z+v*dt))
        t+=dt

def sample(a,probe=1.5,k=1/log(2),delay=.15,delta=.5):
    A=Clock(0,a,2.,.4)
    P=Clock(1,probe,2.,.4)
    out=simulate(probe,(A,P),k=k,flight=delay,delta=delta)
    return out,P

def date(a,k=1/log(2),delay=.15,delta=.5):
    assert 0<=a<1/(k*log(2)) and 0<=delta<1
    return a+(1-k*log(2)*a)/(k*log(2-delta))+delay

def pulse(a,k=1/log(2),delay=.15,delta=.5):
    hit=date(a,k,delay,delta)
    back=k*delay*log(1/(1-delta))
    assert back<1
    return hit,hit+(1-back)/(k*log(2/(1-delta)))

if __name__=='__main__':
    for a in (.25,.75):
        out,p=sample(a)
        t1=simulate(1.,(Clock(0,a,2.,.4),))[-1]
        print('first renewal',a,'at t=1 free, progress, record',*[round(x,9) for x in t1[2:6]])
        for row in out:
            print(round(row[0],8),row[1],*[round(x,8) for x in row[2:7]])
        arrival=date(a)
        check=simulate(1.8,(Clock(0,a,2.,.4),))
        assert abs(next(r[0] for r in check if r[1]=='arrival-R')-arrival)<1e-10
        print('arrival without probe',round(arrival,10),'probe count and residual',p.count,round(p.progress,9))
        assert p.count==int(a==.75)
    for k in (.8,1.,1.2):
        for d in (.1,.25,.5,.75):
            first,second=[date(a,k/log(2),delta=d) for a in (.25,.75)]
            counts=[]
            for a in (.25,.75):
                out,p=sample(a,k=k/log(2),delta=d)
                t,u=pulse(a,k/log(2),delta=d)
                assert p.count==int(t<=1.5+1e-10<u)
                counts.append(p.count)
            print('initial transfer rate, debit, time gap, early and late renewals',
                  k,d,round(first-second,9),*counts)
    for a in (.25,.75):
        print('time high for drain at',a,*[round(x,10) for x in pulse(a)])
    for t in (1.25,1.5,1.70,1.85,2.15):
        print('probe at',t,'early and late counts',*[sample(a,t)[1].count for a in (.25,.75)])
    assert abs(date(.25,delta=0)-date(.75,delta=0))<1e-12
