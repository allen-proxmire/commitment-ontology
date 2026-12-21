"""Independent local execution. No permanent contact list or future schedule."""
from replies import proposals, measure, balance
from physical import Account
from heapq import heappop, heappush
from collections import Counter


class Unpaid(Exception):
    pass


def run(opening=0,split=250,trigger='unused',reaction=0,strict=True,
        window=40,threshold=10540):
    bank=Account(split,500-split)
    sent=[False,False]
    agenda=[]
    path=[]
    gaps=0
    last=0

    def launch(t,i):
        # Caller has a live event pointing back to this trip's sender.
        # Only the opening can occur without such an event.
        assert bank.clock==t
        if bank.x[i]<threshold:
            return
        assert bank.send(i)
        assert bank.busy<=2
        sent[i]=True
        path.append((t,i))
        heappush(agenda,(t+100,0,1-i))
        heappush(agenda,(t+140,2,1-i))

    if opening is not None:
        launch(0,opening)
    while agenda:
        t,event,i=heappop(agenda)
        if not bank.advance(t):
            raise Unpaid
        if event==0:
            # Local landing trigger. Only one ready send is requested.
            if trigger=='unused':
                want=not sent[i]
            elif trigger=='cash':
                want=bank.x[i]>=2*threshold
            else:
                want=False
            if want and reaction<=window:
                heappush(agenda,(t+reaction,1,i))
        elif event==1 or window>=40:
            # Each processed receipt can generate one regular bid.
            if t>last and bank.x[i]>=threshold:
                gaps+=1
                if strict:
                    break
            launch(t,i)
        last=path[-1][0]+100
    if not bank.settle():
        raise Unpaid
    return path,gaps,bank.x,bank.record


if __name__=='__main__':
    assert run(opening=None)[0]==[]
    for opening in (0,1):
        p=proposals('double')
        n,k=measure(p)
        for trigger in ('unused','cash'):
            path,gaps,cash,record=run(opening,trigger=trigger)
            assert path==[(f.start,f.side^opening) for f in p[:n]]
            assert (tuple(cash),record)==balance(p[:n])[1:]
            print('opening',opening,trigger,len(path),gaps,cash,record)
    print('trigger reaction window strict trips gaps_seen_including_blocked')
    for trigger in ('unused','cash','none'):
        for reaction,window in ((0,0),(0,39),(0,40),(2,40)):
            for strict in (True,False):
                path,gaps,_,_=run(trigger=trigger,reaction=reaction,window=window,strict=strict)
                print(trigger,reaction,window,strict,len(path),gaps)
    for threshold in (10340,10440,10540,10640):
        path,_,cash,record=run(threshold=threshold)
        print('sender threshold',threshold,len(path),cash,record)
    for trigger in ('unused','cash'):
        for threshold in (10340,10440,10540):
            counts=Counter()
            for split in range(215,286):
                try:
                    path,gaps,_,_=run(split=split,trigger=trigger,threshold=threshold)
                except Unpaid:
                    counts[-1]+=1
                    continue
                counts[len(path)]+=1
            print('A starting at 2.15 to 2.85',trigger,threshold,
                  '(-1 means unpaid)',sorted(counts.items()))
    print('clearance only with no continuity check')
    for limit in (10340,10440,10540):
        try:
            path,_,_,_=run(trigger='none',strict=False,threshold=limit)
            print(limit,len(path))
        except Unpaid:
            print(limit,'unpaid')
