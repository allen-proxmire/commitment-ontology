"""Adapted from ../common_count/beat.py. Endogenous advances and external inflow."""
from dataclasses import dataclass
from math import log,inf

EPS=1e-10

@dataclass(frozen=True)
class Setup:
    left:float=2.75
    right:float=2.75
    k:float=3.
    delay:float=.15
    loss:float=.5
    ta:float=7/11
    tb:float=17/11
    first:int=1
    rule:str="advance"
    offset:float=0.
    advances:float=inf
    lag:float=0.
    policy:str='alternate'
    preferences:str=""
    feed:tuple=()

def flip(h):
    return h.translate(str.maketrans('LR','RL'))

def run(h,m=Setup(),weight=None,detail=False):
    # h is the route visited on successive nominal A beats.
    # weight is the optional probability of following h vs its mirror.
    assert m.rule in ('advance','direct','local') and m.delay>0
    assert weight is None or (m.rule!='local' and 0<=weight<=1)
    assert 0<=m.offset<1 and m.lag>=0
    f=[m.left,m.right]
    rec=[0.,0.]
    carry=[m.offset,0.]
    count=[0,0]
    ticks=[0,0]
    next_t=[m.ta,m.tb]
    t=credit=0.
    received=0.
    queue=list(m.feed)
    assert queue==sorted(queue) and all(t>0 and i in (0,1) and v>0 for t,i,v in queue)
    flights=[]
    sponsor=m.first
    bank=None
    open_at=0.
    waiting=[None,None]
    seq=[]
    samples=[]
    logbook=[]
    def mark(label):
        if min(f)==0 and label.startswith(("send-","reserve-")):
            raise ValueError("zero free stock at t="+str(round(t,9))+" "+label+"; logarithmic update undefined")
        assert min(f)>0 and min(rec)>=0
        assert abs(sum(f)+sum(rec)+len(flights)+int(bank is not None)-m.left-m.right-received)<1e-8
        assert abs(sum(rec)-sum(count)*m.loss)<1e-8
        if detail:
            logbook.append((round(t,10),label,*f,*rec,bank,round(credit,10),
                            tuple((round(u,10),i) for u,i in flights),*count,*carry))
    assert m.policy in ('alternate','fallback','rich','poor')
    assert m.rule=='advance'
    def advance():
        nonlocal bank,sponsor
        if t>=open_at-EPS and count[0]<m.advances and bank is None:
            can=[i for i in (0,1) if f[i]>=1-EPS]
            if not can:
                return
            if m.policy!='alternate':
                if count[0]<len(m.preferences):
                    sponsor=int(m.preferences[count[0]]=='R')
                if len(can)==1:
                    sponsor=can[0]
                elif m.policy in ('rich','poor') and f[0]!=f[1]:
                    sponsor=int(f[1]>f[0]) if m.policy=='rich' else int(f[1]<f[0])
                # Equal balances use the previous nonpayer; initial tie via first.
            if sponsor not in can:
                return
            if waiting[0] is not None:
                waiting[0]=sponsor
            f[sponsor]-=1
            bank=sponsor
            mark('reserve-'+'LR'[sponsor])
    def fund(j):
        nonlocal bank,sponsor,open_at
        if waiting[j] is None:
            return
        i=waiting[j]
        if not j and count[0]<m.advances:
            if bank is None:
                return
            assert i==bank
            bank=None
        else:
            if f[i]<1-EPS:
                return
            f[i]-=1
        assert abs(sum(f)+sum(rec)+len(flights)+int(bank is not None)+1-m.left-m.right-received)<1e-8
        f[i]+=1-m.loss
        rec[i]+=m.loss
        carry[j]-=1
        count[j]+=1
        waiting[j]=None
        seq.append((round(t,10),'AB'[j],i))
        mark('pay-'+'AB'[j]+'LR'[i])
        if not j:
            sponsor=1-sponsor
            open_at=t+m.lag
    advance()
    stop=len(h)*m.ta
    for _ in range(10000):
        while queue and queue[0][0]<=t+EPS:
            _,i,amt=queue.pop(0)
            f[i]+=amt
            received+=amt
            mark("feed-"+"LR"[i])
        while flights and flights[0][0]<=t+EPS:
            _,i=flights.pop(0)
            f[i]+=1
            mark('arrive-'+'LR'[i])
        # Standing sponsorship has priority. Pending requests keep their donor.
        advance()
        for j in (0,1):
            if t+EPS>=next_t[j]:
                if waiting[j] is None:
                    i=0 if j else int(h[ticks[0]]=='R')
                    share=f[i]/(1+f[i])
                    if not j:
                        if weight is not None:
                            share=weight*share+(1-weight)*f[1-i]/(1+f[1-i])
                        samples.append((tuple(f),share))
                    carry[j]+=share
                    mark('beat-'+'AB'[j])
                    if carry[j]>=1-EPS:
                        waiting[j]=i if j else sponsor
                ticks[j]+=1
                next_t[j]=(ticks[j]+1)*(m.ta if not j else m.tb)
            fund(j)
            if not j:
                advance()
        if abs(credit)>=1-EPS:
            src=int(credit<0)
            if f[src]>=1-EPS:
                f[src]-=1
                flights.append((t+m.delay,1-src))
                credit-=1-2*src
                mark('send-'+'LR'[src])
        if t>=stop-EPS:
            mark('end')
            return dict(received=received,ready_in=max(0.,open_at-t),f=tuple(f),rec=tuple(rec),credit=credit,carry=tuple(carry),
                        count=tuple(count),bank=bank,waiting=tuple(waiting),sponsor=sponsor,
                        flights=tuple(flights),seq=tuple(seq),samples=samples,log=logbook)
        J=m.k*log(f[0]/f[1])
        sign=1 if J>0 else -1
        if J and sign*credit<1-EPS:
            ds=(sign-credit)/J
        else:
            J,ds=0.,inf
        dt=min(queue[0][0]-t if queue else inf,open_at-t if open_at>t+EPS else inf,min(next_t)-t,stop-t,flights[0][0]-t if flights else inf,ds)
        assert dt>0
        t+=dt
        credit=max(-1.,min(1.,credit+dt*J))
    raise RuntimeError('event limit')

def freeze(x):
    # Future-relevant state at a common horizon; nominal beat offsets are implicit.
    return (x['f'],x['rec'],round(x['credit'],9),tuple(round(v,9) for v in x['carry']),
            x['count'],x['bank'],x['waiting'],x['sponsor'],round(x['ready_in'],9),
            tuple((round(t,9),i) for t,i in x['flights']))

def times(x,j='A'):
    return tuple(t for t,label,_ in x['seq'] if label==j)

def checks(h,m=Setup()):
    a,b=(run(g,m,detail=True) for g in (h,flip(h)))
    return a,b,times(a)==times(b),freeze(a)==freeze(b)
