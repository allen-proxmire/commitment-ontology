"""Two identical endpoints. Timers use only local departures and receipts."""
from pathlib import Path
import sys
from heapq import heappop, heappush
from random import Random
from statistics import mean
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'opening'))
from phase import T,ticks,Flight,coverage,peaks,plan
from route import ledger

def simulate(offset=.70, h=.40, mode='measure', kick=None, start='ordinary',
             first=(1.,1.), rate=(1.,1.), reaction=0., variation=None, later=1.50):
    # Extract first landing times only at the receiving site. At a tie
    # a landing precedes the timer check. No feedback from a distant send.
    assert start in ('ordinary','threshold','symmetric')
    queue=[(ticks(max(0,-offset)),2,0),(ticks(max(0,offset)),2,1)]
    queue.sort()
    sends=[[],[]]
    arrivals=[[],[]]
    scale=[None,None]
    free=[0,0]
    paths=[]
    waits=[]
    def clock(side,w):return ticks(w/rate[side])
    while queue:
        t,kind,i=heappop(queue)
        if kind==0:
            arrivals[i].append(t)
            continue
        if kind==1: # decide at the local deadline
            if not arrivals[i] or arrivals[i][0]+ticks(reaction)>t:
                heappush(queue,(sends[i][0]+clock(i,later),2,i))
                continue
        n=len(sends[i])+1
        if n>9:continue
        if n>=5 and mode!='immediate':
            # Elapsed time from second to fourth launch divided into
            # four parts. A constant local clock rate cancels out.
            a=scale[i] if mode=='measure' else clock(i,.70)
            prev=sends[i][-1]-sends[i][-2]
            desired=3*a if prev<2*a else a
            delay=max(0,sends[i][-1]+desired-t)
            waits.append(delay)
            t+=delay
        # For the ranges tested, no earlier decision is pending at
        # this endpoint when a release triggers another send.
        assert not sends[i] or t>sends[i][-1]
        sends[i].append(t)
        if n==4:scale[i]=round((t-sends[i][1])/4)
        if n==1:
            if start=='ordinary':
                heappush(queue,(t+clock(i,1.04),2,i))
            elif start=='threshold':
                heappush(queue,(t+clock(i,1.),1,i))
            elif start=='symmetric':
                heappush(queue,(t+clock(i,1.),2,i))
            else:raise ValueError(start)
        f=first[i] if n==1 else 1.
        work=h
        if variation is not None and n>1:
            f+=variation()
            work+=variation()
        if kick and (i,n)==kick[:2]:work+=kick[2]
        land=t+ticks(f)
        j=1-i
        assert land>free[j]-ticks(1.)
        clear=max(free[j],land)+ticks(work)
        free[j]=clear
        heappush(queue,(land,0,j))
        # The nth arrival from the opposite side funds launch n+1.
        if 2<=n<=8:heappush(queue,(clear,2,j))
        paths.append(Flight(i,t,land,clear))
    p=sorted(paths,key=lambda v:v.start)
    for i in [0,1]:
        incoming=[v for v in p if v.side!=i]
        assert arrivals[i]==[v.land for v in incoming]
        assert len(sends[i])==len(incoming)==9
        for k in range(2,9):
            assert incoming[k-1].clear<=sends[i][k]
            assert sends[i][k-1]<incoming[k-1].clear
    return p,scale,sum(waits)/T

def assess(p):
    # Diagnose the proposed trajectory even beyond a first break.
    # Only a funded, uninterrupted prefix fitting two slots is service.
    n,_=coverage(p)
    live=[]
    for j,v in enumerate(p[:n]):
        live=[x for x in live if x>v.start]+[v.land]
        if len(live)>2:
            n=j
            break
    while n and ledger(p[:n])[0]<0:n-=1
    return n

def gaps(p):return [(y.start-x.start)/T for x,y in zip(p,p[1:])]

def brief(p,h):
    g=gaps(p)
    return assess(p),round(max(abs(v-(1+h)/2) for v in g[-4:]),6),round(p[-1].land/T,6)

if __name__=='__main__':
    assert simulate(mode='immediate')[0]==plan(limit=9)
    print('offset h mode estimated_spacing total_wait served last4_max_error proposed_finish')
    for h,ds in [(.4,[.40,.45,.55,.70,.85,.95]),(.2,[.48,.80]),(.6,[.68,.88])]:
        for d in ds:
            for mode in ('immediate','fixed','measure'):
                p,s,w=simulate(d,h,mode)
                print(d,h,mode,[x/T for x in s],w,*brief(p,h))
    print('single change to processing after flight i, n (sender index, local count)')
    for pulse in [(0,5,.18),(1,5,.18),(1,5,-.18),(0,5,.31),(0,2,.12)]:
        for m in ['immediate','measure','fixed']:
            p,s,w=simulate(mode=m,kick=pulse)
            print(pulse,m,*brief(p,.4),[x/T for x in s],gaps(p)[6:])
    print('grid 0.40 to 0.95, step 0.01, kick each send number 4 to 7, both signs')
    for amp in [.08,.18,.26]:
        results={}
        for m in ['immediate','measure','fixed']:
            rows=[]
            paid=[]
            for d in range(40,96):
                for i in [0,1]:
                    for n in [4,5,6,7]:
                        for x in [-amp,amp]:
                            p,_,_=simulate(d/100,mode=m,kick=(i,n,x))
                            rows.append(brief(p,.4))
                            paid.append(rows[-1][0]==18 and ledger(p,lane=1)[0]>=0)
            results[m]=[v[0]==18 for v in rows]
            ok=[v for v in rows if v[0]==18]
            print('pulse',amp,m,len(rows),len(ok),round(mean(v[1] for v in ok),6),
                  sum(v[1]<.00001 for v in ok),sum(paid))
        print('paired (immediate, measured)',amp,sorted(Counter(zip(results['immediate'],results['measure'])).items()))
    for m in ['immediate','measure','fixed']:
        rng=Random(810)
        rows=[]
        for _ in range(1200):
            p,s,w=simulate(.7,mode=m,variation=lambda:rng.uniform(-.005,.005))
            rows.append((*brief(p,.4),w))
        print('persistent jitter',m,len(rows),sum(row[0]==18 for row in rows),
              *[round(mean(row[j] for row in rows),7) for j in range(1,4)])
