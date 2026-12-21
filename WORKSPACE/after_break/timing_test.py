"""Finite reports on the original local timing grids."""
import contact
from local import play, score, ledger, T, ticks, Flight
from statistics import median, mean
from random import Random


def test(d, mode, kick=None, noise=None, h=.4):
    starts=[ticks(max(0,-d)),ticks(max(0,d))]
    times=[[t] for t in starts]
    readings=[[],[]]
    work=[[],[]]
    clear=[0,0]
    packet=[None,None]
    path=[]
    def jitter():
        return noise() if noise else 0.
    for n in range(1,10):
        for i in (0,1):
            j=1-i
            t=times[i][-1]
            land=t+ticks(1+jitter())
            delay=kick[2] if kick and kick[:2]==(i,n) else 0.
            duration=ticks(h+jitter()+delay)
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
                if n==5 and mode not in ('flag','anomaly'):
                    correction=packet[1-i]
                r.append(round((t-own[-2]-correction)/4))
            if n>=4 and (mode!='repair' or n>=5):
                a=r[0] if n==4 else median(r[:3])
                if n>=5 and mode=='flag' and packet[1-i]:
                    # Last measurement known to contain a wait. Keep the
                    # latest of the first two measurements.
                    a=r[1]
                if n>=5 and mode=='anomaly':
                    # Under one pulse, a bad second reading can come from
                    # only the partner's third receipt or my fourth.
                    a=r[0] if packet[1-i] or abs(work[i][3]-work[i][0])>ticks(.04) else r[1]
                t=max(t,own[-1]+(3*a if own[-1]-own[-2]<2*a else a))
            if n==4:
                wait=t-clear[i]
                if mode=='flag':
                    packet[i]=bool(wait)
                elif mode=='anomaly':
                    packet[i]=abs(work[i][2]-work[i][0])>ticks(.04)
                elif mode=='tag':
                    packet[i]=wait
                elif isinstance(mode,int):
                    # Centred nearest multiple of one flight / 2^bits.
                    step=T/(2**mode)
                    packet[i]=round(min(2**mode-1,round(wait/step))*step)
                else:
                    packet[i]=0
            assert t>own[-1]
            own.append(t)
    return sorted(path,key=lambda f:f.start)


def cases(stage):
    if stage=='stress':
        rng=Random(611)
        for _ in range(800):
            d=rng.uniform(.40,.95)
            h=rng.uniform(.32,.48)
            kick=rng.randrange(2),rng.randrange(2,8),rng.choice([-1,1])*rng.uniform(.05,.15)
            draws=iter(rng.uniform(-.01,.01) for _ in range(36))
            yield d,h,kick,draws.__next__
    else:
        for ii in range(40,96):
            for site in (0,1):
                for n in ([2,3] if stage=='early' else [4,5,6,7]):
                    for pulse in [-.12,.12]:
                        yield ii/100,.40,(site,n,pulse),None


if __name__=='__main__':
    print('stage mode trials full exact within_.02 mean_error_given_full')
    for stage in ('early','late','stress'):
        for mode in ('fast','repair','flag',1,2,4,6,8,'tag','anomaly'):
            errors=[]
            for count,(d,h,kick,noise) in enumerate(cases(stage),1):
                p=test(d,mode,kick,noise,h)
                if stage!='stress' and mode in ('fast','repair','tag'):
                    assert p==play(d,h,mode,kick=kick)[0]
                n,error,_=score(p,h)
                if n==18 and ledger(p,lane=1)[0]>=0:
                    errors.append(error)
            print(stage,mode,count,len(errors),errors.count(0),
                  sum(e<=.02 for e in errors),round(mean(errors),7),flush=True)
