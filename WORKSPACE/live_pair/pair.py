"""Piecewise-exact two-chain test. Units of action are hbar."""
from dataclasses import dataclass
from math import log, inf

EPS=1e-10

@dataclass(frozen=True)
class Model:
    k: float=1.
    delay: float=.15
    initial: float=1.75
    loss: float=.5
    held: float=1.
    rate_a: float=11/7
    rate_b: float=11/17
    pa: float=0.
    pb: float=0.
    c0: float=0.
    clock: str='share'
    weight_by_rate: bool=False
    old_return: bool=False
    priority: str='ABP'
    policy: str='fresh'
    upkeep: float=0.
    sponsor: int=0
    clear_after_two: bool=False
    stop: float=7.

def paths(p,m=Model(),trace=False):
    # p is the fixed incoming L probability for A. B uses L.
    assert 0<=p<=1 and m.delay>0 and m.loss>0 and m.initial>1
    assert m.policy in ('fresh','mean','bank')
    assert not m.old_return or m.policy=="fresh"
    assert 0<=m.upkeep<=1-m.loss and (m.upkeep==0 or m.policy=='bank')
    bank=[0.,0.]
    donor=m.sponsor
    start=[m.initial]*2
    if m.policy=='bank':
        start[donor]-=1
        bank[donor]=1.
        donor=1-donor
    def walk(t,F,record,phase,credit,packets,waiting,logbook,prob,history,first,paid,sent,arrived,n):
        nonlocal donor
        def audit():
            # The two old holdings are kept outside the adjacent free pools.
            assert min(F)>0 and abs(sum(F)+sum(record)+sum(bank)+len(packets)-2*m.initial)<2e-8
            assert min(bank)>=-EPS
            assert abs(sum(record)-m.loss*sum(n)-m.upkeep*n[0])<2e-9
            assert len(packets)==sent-arrived
        def note(label):
            if trace:
                logbook.append((round(t,8),label,*[round(z,6) for z in F],
                                len(packets),round(credit,6),round(sum(record),6)))
        audit()
        for _ in range(5000):
            while packets and packets[0][0]<=t+EPS:
                _,site=packets.pop(0)
                F[site]+=1
                arrived+=1
                note('arrive-'+'LR'[site])
            audit()
            # Clear instantaneous actions, recomputing the state after each.
            acted=False
            for action in m.priority:
                if action=='P':
                    if abs(credit)<1-EPS:
                        continue
                    src=0 if credit>0 else 1
                    if F[src]<1-EPS:
                        continue
                    assert F[src]>F[1-src]-EPS
                    F[src]-=1
                    packets.append((t+m.delay,1-src))
                    credit-=1 if src==0 else -1
                    sent+=1
                    note('send-'+'LR'[src])
                else:
                    j=int(action=='B')
                    if phase[j]<1-EPS:
                        continue
                    if waiting[j] is None:
                        if j:
                            waiting[j]=0
                            if first is None:
                                first=(t,F[0]>=1-EPS,sent,arrived)
                            note('request-B')
                        elif m.policy=='bank':
                            waiting[j]=3
                        elif m.policy=='mean':
                            waiting[j]=2
                        elif p==0 or p==1:
                            waiting[j]=int(p==0)
                            history+='LR'[waiting[j]]
                        else:
                            # Both continuations inherit credit, holdings and flight.
                            q=p
                            if m.weight_by_rate:
                                left=p*F[0]/(F[0]+m.held)
                                right=(1-p)*F[1]/(F[1]+m.held)
                                q=left/(left+right)
                            for site,weight in enumerate((q,1-q)):
                                w=waiting.copy()
                                w[0]=site
                                tr=logbook.copy()
                                if trace:
                                    tr.append((round(t,8),"due-A",*[round(z,6) for z in F],
                                               len(packets),round(credit,6),round(sum(record),6)))
                                yield from walk(t,F.copy(),record.copy(),phase.copy(),credit,
                                   packets.copy(),w,tr,prob*weight,
                                   history+'LR'[site],first,paid,sent,arrived,n.copy())
                            return
                        note('due-'+action)
                        acted=True
                        break
                    site=waiting[j]
                    if site==3:
                        # A draws only on a shared reserve. No reserve is
                        # created by the simulation. Each top-up moves one.
                        if sum(bank)<1-EPS:
                            if F[donor]<1-EPS:
                                continue
                            F[donor]-=1
                            bank[donor]+=1
                            note('reserve-'+'LR'[donor])
                            donor=1-donor
                            audit()
                        # Acquire one, then release the previous holding.
                        # Split the cost proportionally over its sponsors.
                        weights=[z/sum(bank) for z in bank]
                        for i in (0,1):
                            bank[i]-=weights[i]
                        assert abs(sum(F)+sum(record)+sum(bank)+len(packets)+1-2*m.initial)<2e-8
                        for i in (0,1):
                            bank[i]+=weights[i]*(1-m.loss-m.upkeep)
                            record[i]+=weights[i]*(m.loss+m.upkeep)
                        n[0]+=1
                        phase[0]=0.
                        waiting[0]=None
                        note('pay-A-bank')
                        acted=True
                        break
                    weights=(p,1-p) if site==2 else (1-site,site)
                    if any(x+EPS<y for x,y in zip(F,weights)):
                        continue
                    for i in range(2):
                        F[i]-=weights[i]
                    assert abs(sum(F)+sum(record)+sum(bank)+len(packets)+1-2*m.initial)<2e-8
                    # Old-return control starts A with its prior holding on R.
                    if m.old_return and not j:
                        previous=history[-2] if len(history)>1 else "R"
                        weights=(int(previous=="L"),int(previous=="R"))
                    for i in range(2):
                        F[i]+=weights[i]*(1-m.loss)
                        record[i]+=weights[i]*m.loss
                    n[j]+=1
                    if m.clear_after_two and not j and n[0]==2:
                        credit=0.  # deliberate intervention, witness.py only
                    phase[j]=0.
                    waiting[j]=None
                    if j and paid is None:
                        paid=t
                    note('pay-'+action+('LRM'[site]))
                acted=True
                break
            if acted:
                continue
            if t>=m.stop-EPS:
                yield dict(phase=phase.copy(),prob=prob,hist=history,paid=paid,first=first,
                           F=F,bank=bank.copy(),record=record,credit=credit,n=n,flight=len(packets),
                           sent=sent,arrived=arrived,trace=logbook)
                return
            f=[x/(x+m.held) for x in F]
            fa=p*f[0]+(1-p)*f[1]
            if m.clock=='common':
                fa=sum(f)/2
            if m.clock=='bare':
                fa=m.initial/(m.initial+m.held)
            rate=(m.rate_a*fa,m.rate_b*f[0])
            J=m.k*log(F[0]/F[1])
            dt=min(m.stop-t,packets[0][0]-t if packets else inf)
            for j in (0,1):
                if waiting[j] is None:
                    if rate[j]==0: continue
                    dt=min(dt,(1-phase[j])/rate[j])
            if J!=0:
                toward=1 if J>0 else -1
                if toward*credit<1-EPS:
                    dt=min(dt,(toward-credit)/J)
                else:
                    J=0. # no full unit at sender, clip unsupported credit
            assert dt>0
            for j in (0,1):
                if waiting[j] is None:
                    phase[j]=min(1.,phase[j]+rate[j]*dt)
            credit=max(-1.,min(1.,credit+J*dt))
            t+=dt
        raise RuntimeError('event loop')
    yield from walk(0.,start,[0.,0.],[m.pa,m.pb],m.c0,[],[None,None],[],
                    1.,'',None,None,0,0,[0,0])

def due(row,T=2.95):
    return row['paid'] is not None and row['paid']<=T+EPS

def experiment(m=Model(),T=2.95):
    out=[]
    for p in (1.,0.,.5):
        rows=list(paths(p,m))
        assert abs(sum(r['prob'] for r in rows)-1)<1e-10
        def mean(f):
            return sum(r['prob']*f(r) for r in rows)
        out.append([mean(lambda r:due(r,T)),mean(lambda r:r['first'] is not None and r['first'][1]),
                    mean(lambda r:r['first'] is not None and r['first'][3]>0),
                    mean(lambda r:due(r,m.stop)),mean(lambda r:r['n'][1])])
    return [(x+y)/2 for x,y in zip(*out[:2])],out[2]

if __name__=='__main__':
    print('k | pay by 2.95, first funded, arrival before B, pay by 7, mean B count by 7 (localized then coherent for each)')
    for k in (0,.25,.5,.75,1,1.25,1.5,1.75,2,2.25,2.5,2.75,3,3.5,4,5,6,8,12,20):
        z,x=experiment(Model(k=k))
        print(k,*(round(v,7) for u in zip(z,x) for v in u))
