"""Return the smallest amount that permits the proposed local handoff."""
from pathlib import Path
import sys
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'shared_passage'))
from local import run as fixed, rates, replay

def move(cash,bal,fee,receiver,who,spacing):
    # cash is AFTER the latest arrival. That unit will clear one tick later.
    # The next arrival is spacing time units from now.
    bridge=.1*max(0.,spacing-1.9)
    rest=(bal-bridge)*(1-fee)
    if rest<-1e-10:return None
    rest=max(rest,0.)
    debit=np.full(2,.01);debit[who]+=1.01
    at_release=cash-rates
    if min(at_release)<-1e-10:return None
    end=cash-rates*spacing-debit
    end[receiver]+=1
    need=max(0.,-min(end))
    if spacing<2:need=max(need,-min(at_release-debit))
    refund=2*need
    if refund>.1*rest+1e-10:return None
    return end+need,rest-refund,refund

def live(R,fee,first,flex):
    t=[0.];s=[first];paid=[];reserve=R
    cash=np.full(2,2.-R/2)-.01-rates
    cash[first]-=1.01
    while True:
        # First exhaust the old schedule choices in the old order.
        # If both fail try the latest solvent handoff at 1 <= spacing < 1.9.
        candidates=[(g,i) for g in (1.9,2.) for i in (1,0)]
        if flex:
            more=[]
            for who in (1,0):
                available=cash+.05*reserve*(1-fee)-.01
                available[who]-=1.01;available[1-s[-1]]+=1
                bound=min(available/rates)
                if 1<=bound<1.9:more.append((bound,who))
            candidates+=sorted(more,reverse=True)
        for gap,who in candidates:
            option=move(cash,reserve,fee,1-s[-1],who,gap)
            if option is not None:break
        else:break
        cash,reserve,refund=option
        paid.append(refund);s.append(who);t.append(t[-1]+gap)
    gap,back,up,left,spent=replay(np.array(t),s,R,.1,fee,paid)
    assert abs(left-reserve)<1e-8 and abs(sum(cash)+1+reserve+spent-4)<1e-8
    return t[-1]+1,back,left,''.join('LR'[v] for v in s),t,paid

if __name__=='__main__':
    ref={}
    for line in (here.parent/'mobile_counts'/'return_funds.txt').read_text().splitlines():
        a=line.split()
        if a[0]=='optional':ref[float(a[1]),float(a[3])]=float(a[4])
    print('start R fee fixed3 need flexible planned fixed3_return need_return flexible_return flexible_left directions departures payouts')
    for first in [1,0]:
        z=[]
        for (R,fee),bound in sorted(ref.items()):
            base=fixed(R,fee,3,first)
            a=live(R,fee,first,False)
            b=live(R,fee,first,True)
            assert b[0]+1e-6>=a[0] and b[0]<=bound+1e-6
            z.append([base[0],a[0],b[0],bound])
            print('LR'[first],R,fee,*np.round(z[-1]+[base[3],a[1],b[1],b[2]],7),b[3],*np.round(b[4],6),*np.round(b[5],7))
        print('means',first,*np.round(np.mean(z,axis=0),7))
    # Narrow price intervals can hide a binding shortfall. Vary starting
    # reserve at a resolution of 0.0001 and count changes in both directions.
    for first in [1,0]:
        for fee in [0.,.01]:
            z=[]
            for R in np.arange(601)/10000:
                base=fixed(R,fee,3,first)[0]
                a=live(R,fee,first,False)
                b=live(R,fee,first,True)
                z.append([R,base,a[0],b[0],a[1],b[1]])
            z=np.array(z)
            for j in (2,3):
                diff=z[:,j]-z[:,1]
                print('sweep',first,fee,j,'better tie worse positive_payout',sum(diff>1e-6),sum(abs(diff)<=1e-6),
                      sum(diff< -1e-6),sum(z[:,j+2]>1e-8),'extremes',*np.round(z[diff.argmax()],7),*np.round(z[diff.argmin()],7))
