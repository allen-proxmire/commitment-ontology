"""Previous timing controllers under ramps with a final plateau."""
import prepared  # sibling paths
from pulses import trial as old
from collections import Counter
from local import score, ledger, T, ticks, Flight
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
                if n==5 and mode not in ('anomaly','middle','track'):
                    correction=packet[1-i]
                r.append(round((t-own[-2]-correction)/4))
            if n>=4 and (mode!='repair' or n>=5):
                a=r[0] if n==4 else median(r[:3])
                if n>=5 and mode in ('anomaly','middle','track'):
                    # Under one pulse, a bad second reading can come from
                    # only the partner's third receipt or my fourth.
                    k=0 if packet[1-i] or abs(work[i][3]-baseline[i])>ticks(.04) else 1
                    a=r[k]
                    if mode=='track':
                        # Replace the two processing terms in this old
                        # estimate by twice my latest local duration.
                        prior=work[i][k+1]+work[i][k+2]
                        a+=round((2*work[i][-1]-prior)/4)
                t=max(t,own[-1]+(3*a if own[-1]-own[-2]<2*a else a))
            if n==4:
                wait=t-clear[i]
                if mode in ('anomaly','middle','track'):
                    baseline[i]=work[i][0] if mode!='middle' else median(work[i][:4])
                    packet[i]=abs(work[i][2]-baseline[i])>ticks(.04)
                elif mode=='tag':
                    packet[i]=wait
                else:
                    packet[i]=0
            assert t>own[-1]
            own.append(t)

    return sorted(path,key=lambda f:f.start)



def run(kind,stop):
    counts={m:Counter() for m in ('anomaly','middle','tag','track')}
    total=0
    for d in range(40,96):
        for step in (-12,-8,-4,4,8,12):
            total+=1
            changes={}
            for i in range(2):
                sign=1 if i==0 or kind=='together' else -1
                for n in range(1,10):
                    changes[i,n]=sign*step*min(n-1,stop-1)/(100*(stop-1))
            h=.40+(step/100 if kind=='together' else 0)
            for mode,c in counts.items():
                p=trial(d/100,mode,changes)
                if mode!='track':
                    assert p==old(d/100,mode,changes)
                n,e,_=score(p,h)
                if n==18 and ledger(p,lane=1)[0]>=0:
                    c['full']+=1
                    c['near']+=e<=.02
                    c['exact']+=e==0
                    c['sum']+=e
                    avg=(p[-1].start-p[-5].start)/(4*T)
                    difference=abs(avg-(1+h)/2)
                    c['mean_good']+=difference<=.02+1e-10
                    c['avg_error']+=difference
    for m,c in counts.items():
        print(kind,stop,total,m,c['full'],c['near'],c['exact'],round(c['sum']/c['full'],6),c['mean_good'],round(c['avg_error']/c['full'],6))


if __name__=='__main__':
    print('drift last_ramp_send trials rule full near exact mean_max_error_given_full average_near mean_error_of_average')
    for stage in ('together','opposed'):
        for stop in (5,7):
            run(stage,stop)
