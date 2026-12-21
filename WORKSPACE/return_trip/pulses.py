"""Two disturbed receipts in the previous 18-flight controller."""
import replies  # load sibling paths
from timing_test import test
from itertools import product, combinations
from collections import Counter
from local import play, score, ledger, T, ticks, Flight
from statistics import median



def trial(d, mode, changes, h=.4):
    starts=[ticks(max(0,-d)),ticks(max(0,d))]
    times=[[t] for t in starts]
    readings=[[],[]]
    work=[[],[]]
    clear=[0,0]
    packet=[None,None]
    baseline=[0,0]
    path=[]
    for n in range(1,10):
        for i in (0,1):
            j=1-i
            t=times[i][-1]
            land=t+T
            delay=changes.get((i,n),0.)
            duration=ticks(h+delay)
            work[j].append(duration)
            clear[j]=max(land,clear[j])+duration
            path.append(Flight(i,t,land,clear[j]))
        if n==9:
            break
        for i in (0,1):
            own=times[i]
            r=readings[i]
            t=own[0]+ticks(1.04) if n==1 else clear[i]
            if n>=3:
                correction=0
                if n==5 and mode not in ('anomaly','middle'):
                    correction=packet[1-i]
                r.append(round((t-own[-2]-correction)/4))
            if n>=4 and (mode!='repair' or n>=5):
                a=r[0] if n==4 else median(r[:3])
                if n>=5 and mode in ('anomaly','middle'):
                    # Under one pulse, a bad second reading can come from
                    # only the partner's third receipt or my fourth.
                    a=r[0] if packet[1-i] or abs(work[i][3]-baseline[i])>ticks(.04) else r[1]
                t=max(t,own[-1]+(3*a if own[-1]-own[-2]<2*a else a))
            if n==4:
                wait=t-clear[i]
                if mode in ('anomaly','middle'):
                    baseline[i]=work[i][0] if mode=='anomaly' else median(work[i][:4])
                    packet[i]=abs(work[i][2]-baseline[i])>ticks(.04)
                elif mode=='tag':
                    packet[i]=wait
                else:
                    packet[i]=0
            assert t>own[-1]
            own.append(t)

    return sorted(path,key=lambda f:f.start)


def pairs(stage):
    early=list(product(range(2),range(2,5)))
    if stage=='reference':
        return list(product([(0,1),(1,1)],early))
    if stage=='same_turn':
        return [((0,k),(1,k)) for k in (2,3,4)]
    if stage=='two':
        return list(combinations(early,2))
    raise ValueError(stage)


def run(stage):
    modes=('repair','tag','anomaly','middle')
    counts={m:Counter() for m in modes}
    total=0
    for (p,q),v,w,d in product(pairs(stage),(-.12,.12),(-.12,.12),range(40,96)):
        total+=1
        exact={}
        for mode in modes:
            plan=trial(d/100,mode,{p:v,q:w})
            if mode!='middle' and d in (40,70,95):
                # The old controller accepts a stream of travel/work offsets.
                stream=iter([x for n in range(1,10) for i in (0,1)
                             for x in (0.,{p:v,q:w}.get((i,n),0.))])
                assert test(d/100,mode,noise=stream.__next__)==plan
            n,e,_=score(plan)
            ok=n==18 and ledger(plan,lane=1)[0]>=0
            counts[mode]['paid']+=ok
            counts[mode]['near']+=ok and e<=.02
            exact[mode]=ok and e==0
            counts[mode]['exact']+=exact[mode]
        for mode in modes:
            counts[mode]['gain']+=exact[mode] and not exact['anomaly']
            counts[mode]['loss']+=exact['anomaly'] and not exact[mode]
    for m in modes:
        c=counts[m]
        print(stage,total,m,c['paid'],c['exact'],c['near'],c['gain'],c['loss'],flush=True)


if __name__=='__main__':
    print('stage trials method full exact within_.02 exact_gained_vs_first_reference exact_lost')
    for stage in ('two','same_turn','reference'):
        run(stage)
