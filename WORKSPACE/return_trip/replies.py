"""Generate return opportunities from receipts. All times in hundredths."""
from pathlib import Path
import sys
from heapq import heappush, heappop
from collections import Counter
from random import Random
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'after_break'))
from contact import first, pause, wind_down, replay, U, T, Snapshot, audit
from again import Flight, coverage, peaks
from route import ledger

FRESH = Snapshot((5*U//2,)*2,(0,0),0)


def proposals(mode, window=40, reaction=0, delay=40, jitter=0, seed=0,
              extra=0, floor=0, limit=26, opener=True):
    # Each send after the initial opening(s) needs a parent arrival.
    # The optional second seed is an independent control.
    rng = Random(seed)
    q = [(0,0,-1)] if opener else []
    if mode=='two' and opener:
        heappush(q,(70,1,-1))
    sent = [0,0]
    free = [0,0]
    path = []
    parents = []
    while q and len(path)<limit:
        t,i,parent = heappop(q)
        j=1-i
        if parent>=0:
            origin=path[parent]
            assert origin.side==j and 0<=t-origin.land<=window
        land=t+100
        work=40+rng.randint(-jitter,jitter)
        clear=max(land,free[j])+work
        free[j]=clear
        index=len(path)
        path.append(Flight(i,t,land,clear))
        parents.append(parent)
        sent[i]+=1
        if mode=='none':
            continue
        # First landing at an end which has
        # never sent. All later primary bids occur at local clearance.
        if mode=='double' and index==0:
            assert sent[j]==0
            if reaction<=window:
                heappush(q,(land+reaction,j,index))
        due=land+reaction if mode=='land' else max(clear+extra,land+floor)
        if mode=='double' and index==0 and delay!=40:
            due=land+delay
        if due<=land+window:
            heappush(q,(due,j,index))
    uses=Counter(p for p in parents if p>=0)
    assert all(n==1 or (p==0 and n==2 and mode=='double') for p,n in uses.items())
    return path


def balance(path,s=FRESH,early=0,deposit=0, minima=False):
    # Money in ten-thousandths. An early amount out of the OLD
    # holding is available at landing. The same amount is removed
    # from that holding, and clearance releases only the remainder.
    def units(v):
        assert v%(U//10000)==0
        return v//(U//10000)
    assert 0<=early<=9900
    cash=[units(x)-deposit for x in s.ready]
    held=list(map(units,s.held))
    record=units(s.record)
    pending=prev=0
    events=[]
    for f in path:
        events.extend([(f.start,2,f.side),(f.land,1,1-f.side),(f.clear,0,1-f.side)])
    lows=cash.copy()
    for t,k,i in sorted(events):
        delta=t-prev
        prev=t
        cash=[x-delta for x in cash]
        record+=2*delta
        lows=[min(m,x) for m,x in zip(lows,cash)]
        if k==2:
            cash[i]-=10200
            pending+=10000
            record+=200
        elif k==1:
            cash[i]-=100
            record+=100
            lows[i]=min(lows[i],cash[i])
            if held[i]:
                assert held[i]==10000
                cash[i]+=early
                held[i]-=early
        else:
            pending-=10000
            if held[i]:
                cash[i]+=held[i]-100
                record+=100
            held[i]=10000
        lows=[min(m,x) for m,x in zip(lows,cash)]
        assert sum(cash)+2*deposit+sum(held)+pending+record==50000
    assert pending==0
    if minima:
        return lows
    return min(lows),tuple(x+deposit for x in cash),record


def measure(path,s=FRESH,early=0,deposit=0,slots=2):
    # Replay and pay to settlement for each prefix. A required
    # departure that fails ends this protocol, even if later bids exist.
    paid=0
    for n in range(1,len(path)+1):
        prefix=path[:n]
        if peaks(prefix)[0]>slots or balance(prefix,s,early,deposit)[0]<0:
            break
        paid=n
    return paid,coverage(path[:paid])[0] if paid else 0


def show(p,s=FRESH,**kw):
    n,k=measure(p,s,**kw)
    return n,k,''.join('AB'[f.side] for f in p[:n]) or '-',p[n-1].land/100 if n else 0


if __name__=='__main__':
    assert proposals('double',opener=False)==[]
    print('rule window reaction paid consecutive word last_landing')
    for mode in ('none','land','clear','double','two'):
        for window,reaction in [(0,0),(2,2),(39,0),(40,0),(40,2),(70,0)]:
            p=proposals(mode,window,reaction)
            print(mode,window,reaction,*show(p))
            n,k=measure(p)
            for j in range(1,min(n+1,len(p))+1):
                scaled=[Flight(f.side,f.start*T//100,f.land*T//100,f.clear*T//100)
                        for f in p[:j]]
                lo,cash,record=balance(p[:j])
                old=ledger(scaled)
                assert (lo,cash,record)==(old[0]//(T//100),tuple(round(v*10000) for v in old[2]),
                                          round(old[1]*10000))
    for mode in ('double','two'):
        p=proposals(mode)
        n,k=measure(p)
        print(mode,'funded start times',[f.start/100 for f in p[:n]])
        print('last, next',balance(p[:n]),balance(p[:n+1]))
        for dep in (0,100,500,1000,2500,5000):
            print(mode,'locked each',dep/10000,*measure(p,deposit=dep))
    print('second launch delay after first landing, both responses require permission')
    for delay in (20,39,40,41,50,60,70,80,90,99,100,101):
        print(delay,*show(proposals('double',window=110,delay=delay)))
    print('stress jitter window second_delay minimum_wait frequency(total uninterrupted)')
    for jitter in (1,4):
        for window,delay,floor in ((40,40,0),(44,40,0),(44,40,44),(70,70,0),(70,40,44)):
            counts=Counter()
            for seed in range(500):
                p=proposals('double',window,jitter=jitter,seed=seed,delay=delay,floor=floor)
                counts[measure(p)[1]]+=1
            print(jitter,window,delay,floor,sorted(counts.items()))
            if floor==44:
                assert counts=={18:500}
    for reaction in (0,2):
        p=proposals('double',window=44,floor=44,reaction=reaction)
        n,k=measure(p)
        print('fixed .44',reaction,show(p),balance(p[:n]))
