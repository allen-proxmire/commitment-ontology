"""Gapless recovery in two touching triangles. Synchronous discrete travel opportunities."""
from itertools import combinations,product
from collections import defaultdict,deque,Counter
from functools import lru_cache

arc=tuple(range(6))
base=[(s,tuple(i for i in arc if i not in s)) for s in combinations(arc,3)]
def covered(s):
    return len({i%6 for group in s for i in group})==6
def regular(s):
    if any(i>=6 for group in s for i in group): return False
    # Always cross the junction into the other triangle, one step per link.
    for t in range(6):
        if len({(i+d*t)%6 for group,d in zip(s,(1,-1)) for i in group})<6:
            return False
    return True

@lru_cache(None)
def choices(group,d,slow):
    # A flagged traveler on i+6 is still covering i, and MUST exit on the
    # next update. It has taken a slower trip, never a stationary placeholder.
    possible=[]
    for i in group:
        j=i%6; nxt=(j+d)%6
        opts=[nxt]
        if j in ((2,5) if d==1 else (0,3)):
            opts.append((nxt+3)%6)
            if slow and i<6: opts.append(i+6)
        possible.append(opts)
    return set(tuple(sorted(x)) for x in product(*possible))

def succ(s,slow):
    return sorted(z for z in product(choices(s[0],1,slow),choices(s[1],-1,slow)) if covered(z))
def handoff(s,slow):
    # Two arrivals (one in each direction) may leave the circulation together
    # at the shared hub. Test whether the next six travelers form a permanent cycle.
    for i in set(s[0]):
        if i%6 not in (2,5): continue
        for j in set(s[1]):
            if j%6 not in (0,3): continue
            a,b=list(s[0]),list(s[1]); a.remove(i); b.remove(j)
            if any(regular(z) for z in succ((tuple(a),tuple(b)),slow)): return True
    return False
def search(starts,slow,withdraw=False):
    reverse=defaultdict(list); seen=set(starts);todo=deque(sorted(seen)); goals=[]
    while todo:
        s=todo.popleft()
        if (handoff(s,slow) if withdraw else regular(s)): goals.append(s);continue
        for z in succ(s,slow):
            reverse[z].append(s)
            if z not in seen: seen.add(z);todo.append(z)
    dist=dict.fromkeys(goals,0); nxt={}
    todo=deque(goals)
    while todo:
        z=todo.popleft()
        for s in reverse[z]:
            if s not in dist:
                dist[s]=dist[z]+1; nxt[s]=z;todo.append(s)
    return dist,nxt,len(seen)
def enlarge(s,a,b):
    return tuple(tuple(sorted(group+(v,))) for group,v in zip(s,(a,b)))
def main():
    extra={s:[enlarge(s,a,b) for a,b in product(arc,repeat=2)] for s in base}
    print('Digraph reachability. Counts by shortest number of updates. -1 means impossible.')
    for pair in (False,True):
        starts=[u for s in base for u in extra[s]] if pair else base
        for slow in (False,True):
            dist,nxt,size=search(starts,slow)
            print('travelers',8 if pair else 6,'slow enabled',slow,'seeds, distinct, explored',len(starts),len(set(starts)),size)
            print('distances over seeds',sorted(Counter(dist.get(s,-1) for s in starts).items()))
            if not pair:
                assert sum(s in dist for s in starts)==2
            else:
                possible=[sum(u in dist for u in extra[s]) for s in base]
                print('base states by number of successful extra pair placements',sorted(Counter(possible).items()))
                print('original 18 imperfect seeds rescued with some placement',sum(n>0 for s,n in zip(base,possible) if not regular(s)))
                print('original 18 rescued out of 648 placements',sum(n for s,n in zip(base,possible) if not regular(s)))
                stop,_,_=search(starts,slow,withdraw=True)
                withdrawn=[sum(u in stop for u in extra[s]) for s in base if not regular(s)]
                blocked=[u for s in base if not regular(s) for u in extra[s]]
                assert (len(blocked),sum(u in dist for u in blocked),sum(withdrawn))==(648,204 if slow else 76,204 if slow else 48)
                if slow: assert all((u in stop)==(u in dist) for u in blocked)
                print('end in six with pair parked, imperfect starts recovered, successful placements',sum(bool(v) for v in withdrawn),sum(withdrawn))
                for kind,pl in [('already approaching hub',list(product((2,5),(0,3)))),
                                 ('leaving hub',list(product((0,3),(2,5)))),
                                 ('same link',[(a,a) for a in arc])]:
                    viable=[sum(enlarge(s,a,b) in stop for a,b in pl) for s in base if not regular(s)]
                    print(kind,'then park: starts and placements',sum(bool(n) for n in viable),sum(viable),'of',18*len(pl))
                if slow:
                    s=max((s for s in starts if s in dist),key=lambda s:dist[s])
                    print('example of a longest shortest recovery')
                    while True:
                        print('remaining steps',dist[s],s)
                        if s not in nxt: break
                        assert nxt[s] in succ(s,slow)
                        s=nxt[s]
                    assert regular(s)
    # A steady launch stream in a single segment. Gap between departures
    # may exceed period if one is late; occupancy follows actual transits.
    print('additional illustration. launch spacing 1, transit time 2.5')
    for missed in range(5):
        print('missed launches',missed,'empty time',max(0,1+missed-2.5))
if __name__=='__main__': main()
