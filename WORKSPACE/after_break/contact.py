"""Local races, fresh influence and the two accounts after the last landing."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'restart'))
from again import U, T, Snapshot, first, replay, pause, audit, view
from collections import Counter


def race(d, delay=0):
    # Hundredths of a flight. Each end knows only its own send and receipt.
    own = (0, d)
    received = (100+d, 100)
    alarm = [r+40+50+(r-s) for r,s in zip(received,own)]
    early, late = sorted(alarm)
    if early < max(received)+40:
        return 'before settlement'
    if early == late:
        return 'tie'
    if early+100+delay > late:
        return 'clash'
    return 'one opener'


def wind_down(s, mask, loss=T):
    assert 0 <= loss <= U
    remove = tuple(h if mask & (1<<i) else 0 for i,h in enumerate(s.held))
    z = Snapshot(tuple(x+(v-loss if v else 0) for v,x in zip(remove,s.ready)),
                 tuple(h-v for h,v in zip(s.held,remove)),
                 s.record+sum(bool(v) for v in remove)*loss)
    audit(z)
    return z


def renew(s, i):
    # Even grant a whole adjacent unit out of the site's own free stock.
    if s.ready[i] < U or s.held[i] != U:
        return None
    cash = list(s.ready)
    cash[i] -= U
    cash[i] += 99*T
    z = Snapshot(tuple(cash),s.held,s.record+T)
    audit(z)
    return z


def probe(s, route, bit, remember):
    # At d=.70 the earlier timer belongs to B. Test only that initiative
    # and its first echo. No independent later attempt by A in this window.
    # A blind outlet is assumed to reach the sole other site if available.
    old = 'B' if remember else '?'
    if not route or not bit:
        return (old,()), ''
    for word in (['BA','B'] if route==2 else ['B']):
        low,end,n = replay(s,word,gap=1.4)
        if low>=0:
            assert n==1 and end.record>=s.record
            return (old,('arrival',)), word
    return (old,()), ''


if __name__ == '__main__':
    for delay in (0,2,10):
        print('reaction',delay,'offsets 0..99',sorted(Counter(
            race(d,delay) for d in range(100)).items()))
    assert [d for d in range(100) if race(d)=='one opener']==list(range(34,76))
    for kind in ('reserve','fee'):
        s = first(kind,50)[1]
        print(kind,view(s))
        k,z = 0,s
        while (new:=renew(z,1)) is not None:
            k,z = k+1,new
        print('B consecutive self renewals',k,view(z))
        # B clears at 1.40 and A at 2.10. Wind down locally .80 after
        # clearance. B initiates at 2.20. A can release at 2.90 before
        # B lands at 3.20. Its release commutes with these local charges
        # since A need pay only .008 in the interval before release.
        assert min(s.ready) > 8*T//10
        for mask in range(4):
            z = wind_down(pause(s,.10),mask)
            outcomes = []
            for route in range(3):
                for remember in (False,True):
                    a,w = probe(z,route,0,remember)
                    b,u = probe(z,route,1,remember)
                    assert not w and (a!=b)==bool(u)
                    if remember:
                        assert u==outcomes[-1]
                    else:
                        outcomes.append(u)
            print('release', ['none','A','B','both'][mask],
                  'balances after scheduled releases, excluding new trips',view(z),
                  'lost / one / callable', [w or '-' for w in outcomes])
            if not outcomes[-1]:
                # Later A alarm at 4.20, if B could not send at 2.20.
                late = pause(z,2.)
                moves = next((w for w in ('AB','A') if replay(late,w,1.4)[0]>=0),'-')
                print('callable fallback A after silence',moves)
                assert moves==('AB' if mask==1 else '-')
        for dt in (0,.10,1,10):
            y = pause(s,dt)
            # Fund isolated B through settlement, even before any release at A.
            need = max(0,103*T+4*T//10-y.ready[1])
            assert y.ready[0] >= 24*T//10
            for give in sorted({0,need,max(0,need-1),U}):
                assert (replay(wind_down(y,2,U-give),'B')[0]>=0)==(give>=need)
            print('idle',dt,'minimum returned to B',need/U)
    # A fresh choice to dispatch or stay silent is itself the signal.
    # Selecting among m otherwise indistinguishable outlets needs more.
    for m in (1,2,3,4,8):
        hits=[sum(i==true for true in range(m)) for i in range(m)]
        assert hits==[1]*m
        print('symmetric outlets',m,'one useful first choice out of',m)


if __name__=='__main__':
    # A's .80 silence timer expires at 2.90, before B's landing at 3.20.
    # Until then A can fund all debits even without its release.
    s = pause(first('fee',50)[1],.10)
    one,both = (wind_down(s,m) for m in (2,3))
    for word,gap in [('B',1),('BA',1.4)]:
        low,v,n = replay(one,word,gap)
        floor,w,k = replay(both,word,gap)
        assert min(low,floor)>=0 and v==w
        print('same settled accounts',word,view(v),tuple(h/U for h in v.held))
    for z,label in [(one,'B only'),(both,'both')]:
        funded=[]
        for delay in range(41):
            low,v,n = replay(z,'BA',1+delay/100)
            if low>=0:
                funded.append(delay)
                assert (n==2)==(delay==0)
        print(label,'first payable reply delay',min(funded)/100,
              'through',max(funded)/100,'count',len(funded))
        assert funded==([40] if z==one else list(range(41)))
        assert all(replay(z,'BA'+letter,1.4)[0]<0 for letter in 'AB')
