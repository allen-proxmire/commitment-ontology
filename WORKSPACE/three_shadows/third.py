"""Extra round trip. Compare the timing cost of waiting and of a duration report."""
import motion
from compare import trial as previous
from random import Random
from collections import Counter
from local import score, ledger, T, ticks, Flight
from statistics import median



def trial(d, mode, changes, noise, h=.4):
    guesses=[0,0]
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
            land=t+T+noise[i,n]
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
                if n==5 and mode=='report':
                    correction=packet[1-i][1]
                r.append(round((t-own[-2]-correction)/4))
            if n==(4 if mode=='base' else 5):
                local=work[i][n-1]-work[i][2]
                far=4*(r[-1]-r[0])-local
                guesses[i]=(far*local>0)-(far*local<0)
            if n>=4 and (mode!='defer' or n>=5):
                a=r[0] if n==4 else median(r[:3])
                if n>=5:
                    # Under one pulse, a bad second reading can come from
                    # only the partner's third receipt or my fourth.
                    k=0 if packet[1-i][0] or abs(work[i][3]-baseline[i])>ticks(.04) else 1
                    a=r[k]
                    if guesses[i]>0:
                        # Replace the two processing terms in this old
                        # estimate by twice my latest local duration.
                        prior=work[i][k+1]+work[i][k+2]
                        a+=round((2*work[i][-1]-prior)/4)
                t=max(t,own[-1]+(3*a if own[-1]-own[-2]<2*a else a))
            if n==4:
                baseline[i]=work[i][0]
                flag=abs(work[i][2]-baseline[i])>ticks(.04)
                packet[i]=(flag,t-clear[i] if mode=='report' else 0)
            assert t>own[-1]
            own.append(t)
    return sorted(path,key=lambda f:f.start),guesses


def grid(kind,jitter):
    methods=('base','raw','defer','report')
    out={m:Counter() for m in methods}
    rng=Random(411)
    for stop in (5,7):
        for d in range(40,96):
            for step in (-12,-8,-4,4,8,12):
                shifts={}
                travel={}
                for i in range(2):
                    sign=1 if i==0 or kind=='together' else -1
                    for n in range(1,10):
                        shifts[i,n]=sign*step*min(n-1,stop-1)/(100*(stop-1))
                        travel[i,n]=rng.randint(-jitter,jitter)
                true=1 if kind=='together' else -1
                h=.4+(step/100 if kind=='together' else 0)
                for m,c in out.items():
                    p,g=trial(d/100,m,shifts,travel)
                    if m=='base':
                        assert (p,g)==previous(d/100,'switch',shifts,travel)
                    right=g==[true,true]
                    c['right']+=right
                    n,e,_=score(p,h)
                    if n==18 and ledger(p,lane=1)[0]>=0:
                        c['full']+=1
                        c['both']+=right
                        c['near']+=e<=.02
                        avg=(p[-1].start-p[-5].start)/(4*T)
                        c['mean']+=abs(avg-(1+h)/2)<=.02+1e-10
    for m,c in out.items():
        print(kind,jitter/T,m,*[c[k] for k in ('right','full','both','near','mean')],flush=True)


if __name__=='__main__':
    print('672 cases: drift jitter rule classified full classified_and_full near mean_near')
    for jitter in (0,500,1000,2000):
        for kind in ('together','opposed'):
            grid(kind,jitter)
    # Three measured intervals after local processing has been removed.
    # Different partner slopes, compensating flight times, same observables.
    for sign in (-1,1):
        remote=[400+sign*t for t in (-10,0,10)]
        outbound=[1000-sign*t for t in (-10,0,10)]
        intervals=[a+b+1000 for a,b in zip(remote,outbound)]
        assert intervals==[2400]*3
        print('thousandths',remote,outbound,intervals)
