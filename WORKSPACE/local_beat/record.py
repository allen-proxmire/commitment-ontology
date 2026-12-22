"""A threshold on accumulated gate exposure triggers renewal and retention."""
from pathlib import Path
import sys
from math import log
from gate import evolve
from beat import CAL,data,infer
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'commitment_cycle'))
from supply import transfer,UNIT

def supply_cycle(scale,loss,threshold=1.,B=6,H=2,gain=.125,dt=1.,span=65536,trace=None):
    assert dt*scale<threshold
    free=B*UNIT
    total=free+(H+1)*UNIT
    held=UNIT
    record=net=pending=0
    u=phi=credit=0.
    steps=round(span/dt)
    warm=round(4096/dt)
    n=0
    ideal=angle=err=maxerr=0.
    for j in range(-warm,steps):
        if j==0:
            start=free+abs(pending)*UNIT
            prior=net
            oldrecord=record
            oldphi=phi
        net+=min(pending,0)
        free+=max(pending,0)*UNIT
        F=free/UNIT
        assert F>=2
        pending,credit=transfer(B,F,credit,dt)
        # Freeze contacts inside each interval. Settle any crossed
        # threshold at its end. No reference to the target f for decisions.
        before=u
        u,area=evolve(u,F,H,gain,dt=dt)
        phi+=scale*area
        tick=int(phi>=threshold)
        phi-=threshold*tick
        assert 0<=phi<threshold
        if j>=0:
            if trace is not None:
                trace.append(pending)
            n+=tick
            ideal+=dt*scale*F/(F+H)
            angle+=scale*area
            err-=scale*(u-before)/(gain*(F+H))
            maxerr=max(maxerr,abs(n-ideal/threshold))
        net+=max(0,pending)
        free+=min(0,pending)*UNIT
        if tick:
            assert free>=UNIT
            free-=UNIT
            free+=held-loss
            record+=loss
            held=UNIT
        assert free+held+UNIT*(H+abs(pending))+record==total+UNIT*net
    drift=(free+abs(pending)*UNIT-start)/UNIT
    draw=(record-oldrecord)/UNIT
    assert draw==loss*n/UNIT and net-prior==drift+draw
    assert abs(threshold*n+phi-oldphi-angle)<1e-6
    assert abs(angle-ideal-err)<1e-6
    return n,ideal/threshold,err/threshold,maxerr,draw,net-prior,drift,angle/span

if __name__=='__main__':
    for m in (.05,.2):
        y=data(CAL,m,.37)
        scale=float(infer(y[1:]-y[0])[0])
        print('inferred scale',round(scale,8))
        print('B H d threshold gain dt | count ideal gate_error peak_count_error record net stock_change angle_rate')
        for B,H,d,k,g,dt in [(8,0,4,1,.125,1),(6,2,0,1,.125,1),
                              (6,2,2,1,.125,1),(6,2,4,1,.125,1),
                              (6,2,8,1,.125,1),(6,2,2,.5,.125,1),
                              (6,2,8,2,.125,1),(6,2,4,1,.0125,1),
                              (6,2,4,1,.125,.5),(6,2,4,1,.125,.25)]:
            values=supply_cycle(scale,d,k,B,H,g,dt)
            print(B,H,d/UNIT,k,g,dt,*[round(v,8) for v in values])
    # Matched mean charge per unit of progress. Inspect timing in the
    # transport channel alone, including changes of time resolution.
    from collections import Counter
    y=data(CAL,.2,.37)
    scale=float(infer(y[1:]-y[0])[0])
    print('step threshold | inward outward net most frequent inward gaps')
    for dt in (1.,.5,.25):
        for k in (.5,1.,2.):
            packets=[]
            supply_cycle(scale,int(4*k),k,dt=dt,trace=packets)
            pos=[j*dt for j,v in enumerate(packets) if v>0]
            gaps=Counter(b-a for a,b in zip(pos,pos[1:]))
            print(dt,k,len(pos),packets.count(-1),sum(packets),gaps.most_common(4))
    # At constant availability, count opening flux separately from phase.
    for F,H in ((6,2),(2,1),(4,2),(8,0)):
        u=F/(F+H)
        opening=.125*F*(1-u)
        print('stationary F,H,gate,opening,angular rate at m=.2',F,H,
              round(u,7),round(opening,7),round(.2*u,7))
