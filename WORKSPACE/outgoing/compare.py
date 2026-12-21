"""Classify a drift before deciding whether to use the local update."""
import outbound  # load the existing controllers
from drift import trial as prior
from random import Random
from collections import Counter
from local import score, ledger, T, ticks, Flight
from statistics import median



def trial(d, mode, changes, noise, h=.4):
    guesses=[]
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
                if n==5 and mode not in ('anomaly','middle','track','switch'):
                    correction=packet[1-i]
                r.append(round((t-own[-2]-correction)/4))
            if n>=4 and (mode!='repair' or n>=5):
                a=r[0] if n==4 else median(r[:3])
                if n>=5 and mode in ('anomaly','middle','track','switch'):
                    # Under one pulse, a bad second reading can come from
                    # only the partner's third receipt or my fourth.
                    k=0 if packet[1-i] or abs(work[i][3]-baseline[i])>ticks(.04) else 1
                    a=r[k]
                    if mode=='track' or (mode=='switch' and guesses[i]>0):
                        # Replace the two processing terms in this old
                        # estimate by twice my latest local duration.
                        prior=work[i][k+1]+work[i][k+2]
                        a+=round((2*work[i][-1]-prior)/4)
                t=max(t,own[-1]+(3*a if own[-1]-own[-2]<2*a else a))
            if n==4:
                # Prior two round trips end before pacing is applied.
                # Subtract local processing to isolate the change elsewhere.
                local=work[i][3]-work[i][2]
                far=4*(r[1]-r[0])-local
                guesses.append((far*local>0)-(far*local<0))
                wait=t-clear[i]
                if mode in ('anomaly','middle','track','switch'):
                    baseline[i]=work[i][0] if mode!='middle' else median(work[i][:4])
                    packet[i]=abs(work[i][2]-baseline[i])>ticks(.04)
                elif mode=='tag':
                    packet[i]=wait
                else:
                    packet[i]=0
            assert t>own[-1]
            own.append(t)

    return sorted(path,key=lambda f:f.start),guesses




def grid(kind,noise):
    rng=Random(411)
    guesses=Counter()
    success={m:Counter() for m in ('anomaly','track','switch')}
    for stop in (5,7):
        for d in range(40,96):
            for step in (-12,-8,-4,4,8,12):
                shifts={}
                travel={}
                for i in range(2):
                    sign=1 if i==0 or kind=='together' else -1
                    for n in range(1,10):
                        shifts[i,n]=sign*step*min(n-1,stop-1)/(100*(stop-1))
                        travel[i,n]=rng.randint(-noise,noise)
                h=.4+(step/100 if kind=='together' else 0)
                true=1 if kind=='together' else -1
                for m,c in success.items():
                    p,g=trial(d/100,m,shifts,travel)
                    if m=='switch':
                        guesses['both']+=g==[true,true]
                        guesses['split']+=g[0]!=g[1]
                        guesses['correct']+=g.count(true)
                        guesses['tie']+=g.count(0)
                    elif not noise:
                        assert p==prior(d/100,m,shifts)
                    n,e,_=score(p,h)
                    if n==18 and ledger(p,lane=1)[0]>=0:
                        c['full']+=1
                        c['near']+=e<=.02
                        avg=(p[-1].start-p[-5].start)/(4*T)
                        c['average']+=abs(avg-(1+h)/2)<=.02+1e-10
    print(kind,noise/T,'both correct, disagree, correct ends, ties',
          *[guesses[k] for k in ('both','split','correct','tie')])
    for m,c in success.items():
        print(m,c['full'],c['near'],c['average'],flush=True)


if __name__=='__main__':
    print('672 trials per condition. Method, 18 paid, all four gaps close, mean gap close')
    for j in (0,100,500,1000,2000):
        for kind in ('together','opposed'):
            grid(kind,j)
