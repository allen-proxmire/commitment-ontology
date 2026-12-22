"""Three active clocks. Adapted from ../generated_visits/supply.py at 90d5310."""
import sys
from pathlib import Path
from math import log, inf, pi
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'before_engagement'))
from setup_pair import TA, feed, stalled_trial
from device import evolve_device

E=9*TA
L=10*TA
B5=5*feed.tb
EPS=1e-10

@lru_cache(None)
def weights(angle,n):
    return evolve_device(angle*pi/180,(1,4),n)[0]

def simulate(angle,entry=inf,phase=.7,period=2.2,side=0,
             maturity=0,end=13*TA,m=feed,order=(0,1,2),tail=None,initial=0.):
    """Unlabelled free stock. C arrives with a carry and samples like B."""
    assert entry>0 and 0<=phase<1 and period>0 and side in (0,1)
    assert m.lag==0 and m.advances==inf and not m.preferences and 0<=initial<1
    assert m.ta==TA and m.rule=='advance' and m.policy=='poor'
    assert m.loss==.5 and sorted(order)==[0,1,2]
    p=weights(angle,round(end/TA)+2)
    if tail is not None:
        p=p[:10]+weights(tail,len(p))[10:]
    f=[m.left,m.right]
    rec=[0.,0.]
    bank=None
    sponsor=m.first
    waiting=[False]*3
    carry=[initial,0.,phase]
    count=[0]*3
    ticks=[0]*3
    due=[TA,m.tb,entry]
    flights=[]
    incoming=list(m.feed)
    deferred=[]
    credit=received=t=0.
    history=[]
    def mark(name):
        if min(f)<=EPS:
            raise ValueError(('nonpositive free stock',t,name,f))
        assert abs(sum(f)+sum(rec)+int(bank is not None)+len(flights)
                   +.5*len(deferred)-m.left-m.right-received)<1e-8
        assert sum(rec)==.5*sum(count)
        history.append((round(t,10),name,*[round(v,10) for v in f],
                        tuple(count),tuple(round(v,10) for v in carry),
                        round(credit,10),bank,len(deferred),tuple(rec)))
    def reserve():
        nonlocal bank,sponsor
        if bank is not None:
            return
        choices=[i for i in (0,1) if f[i]>=1-EPS]
        if choices:
            sponsor=min(choices,key=lambda i:(f[i],i!=sponsor))
            bank=sponsor
            f[bank]-=1
            mark('reserve-'+'LR'[bank])
    def pay(j):
        nonlocal bank,sponsor
        if not waiting[j]:
            return
        if j==0:
            if bank is None:
                return
            i=bank
            bank=None
            sponsor=1-i
        else:
            i=0 if j==1 else side
            if f[i]<1-EPS:
                return
            f[i]-=1
        count[j]+=1
        waiting[j]=False
        carry[j]-=1
        rec[i]+=.5
        if j==0 and count[j]==4 and t<maturity-EPS:
            deferred.append((maturity,i))
        else:
            f[i]+=.5
        mark('pay-'+'ABC'[j]+'LR'[i])
    def ship():
        nonlocal credit
        if abs(credit)>=1-EPS:
            src=int(credit<0)
            if f[src]>=1-EPS:
                f[src]-=1
                flights.append((t+m.delay,1-src))
                credit-=1-2*src
                mark('send-'+'LR'[src])
    for _ in range(10000):
        while incoming and incoming[0][0]<=t+EPS:
            _,i,value=incoming.pop(0)
            f[i]+=value
            received+=value
            mark('feed-'+'LR'[i])
        while flights and flights[0][0]<=t+EPS:
            _,i=flights.pop(0)
            f[i]+=1
            mark('arrive-'+'LR'[i])
        reserve()
        for j in order:
            if due[j]<=t+EPS:
                if not waiting[j]:
                    a,b=[v/(1+v) for v in f]
                    g=(p[ticks[0]]*a+(1-p[ticks[0]])*b if j==0
                       else a if j==1 or side==0 else b)
                    carry[j]+=g
                    mark('beat-'+'ABC'[j])
                    waiting[j]=carry[j]>=1-EPS
                ticks[j]+=1
                due[j]=[(ticks[j]+1)*TA,(ticks[j]+1)*m.tb,entry+ticks[j]*period][j]
            pay(j)
            if not j:
                reserve()
                # On a maturity tie A samples first, then the old return opens.
                if deferred and deferred[0][0]<=t+EPS:
                    _,i=deferred.pop()
                    f[i]+=.5
                    mark('released')
                    reserve()
        ship()
        if t>=end-EPS:
            mark('end')
            return history
        J=m.k*log(f[0]/f[1])
        sign=1 if J>0 else -1
        if J and sign*credit<1-EPS:
            ds=(sign-credit)/J
        else:
            J,ds=0.,inf
        nxt=min(min(due),end,t+ds,*[q[0][0] for q in (incoming,flights,deferred) if q])
        assert nxt>t
        credit=max(-1.,min(1.,credit+J*(nxt-t)))
        t=nxt
    raise RuntimeError('event bound')

def payments(h,j):
    return tuple(r[0] for r in h if r[1].startswith('pay-'+j))

def compare(entry,**params):
    return tuple(simulate(d,entry,**params) for d in (81,82))

def regress():
    from dataclasses import replace
    for n in range(4):
        m=replace(feed,feed=((7.7,0,1.),)*n)
        for d in (0,45,52.5,81,82,171,172):
            a=stalled_trial(d,m)
            b=simulate(d,m=m)
            assert len(a['log'])==len(b)
            for u,v in zip(a['log'],b,strict=True):
                assert (u[0],u[1])==v[:2]
                assert all(abs(x-y)<1e-9 for x,y in zip(u[2:4],v[2:4]))
                assert u[9:11]==v[4][:2] and u[6]==v[7]
                assert abs(u[7]-v[6])<1e-9
                assert all(abs(x-y)<1e-9 for x,y in zip(u[11:13],v[5][:2]))
                assert all(abs(x-y)<1e-9 for x,y in zip(u[4:6],v[-1]))
    print('28 no-C trajectories match prior solver event by event')

if __name__=='__main__':
    regress()
    for name,kw in [('no C',dict(entry=inf)),('immediate',dict(entry=6.)),
                    ('common date',dict(entry=6.,maturity=L))]:
        for d in (81,82):
            h=simulate(d,**kw)
            print(name,d,'time, event, L, R, counts, carries, credit, bank, hidden half units, records')
            for r in h:
                if (r[1].startswith('pay-') and r[0]>5) or r[1] in ('beat-C','end','released'):
                    print(*r)
