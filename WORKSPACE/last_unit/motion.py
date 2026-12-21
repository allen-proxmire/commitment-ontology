"""Coverage and direction audit, q=1. Transit is a comparison ledger only."""
from itertools import product
from fractions import Fraction as F

def audit(words):
    # Coordinates 0 and 1. One continuous trip per token per frame or rest.
    for a,b in words:
        for x,y in product((0,1),repeat=2):
            n=int(x!=a)+int(y!=b)
            # both snapshots must have one on each side
            if x+y!=1: continue
            yield ((x,y),n)
def main():
    paths=list(audit([(0,1)]))
    print('start AB, labeled next state and number of crossings',paths)
    assert [n for s,n in paths]==[0,2]
    # Unlabeled instantaneous stocks alone have only 1 possible successor.
    assert len({sum(s) for s,n in paths})==1
    for frames in (1,2,4,8,16):
        # any unit moving in both successive frames on one segment must reverse
        phases=[(i%2,1-i%2) for i in range(frames+1)]
        vel=[(u-x,v-y) for (x,y),(u,v) in zip(phases,phases[1:])]
        turns=sum(p!=q for v,w in zip(vel,vel[1:]) for p,q in zip(v,w))
        assert turns==2*(frames-1) and all(sum(v)==0 for v in vel)
        print('paired frames, crossings, individual turns, total signed steps',frames,
              2*frames,turns,sum(map(sum,vel)))
    # One unit is on the link, the other is resting at the receiving end.
    # Each unit may continue on NEXT trip or yield to the unit at rest.
    print('alternating directions, one in transit, two tokens. fewest turns by token histories')
    for n in (2,4,8,14):
        def turns(tokens):
            last={}; count=0
            for t,i in enumerate(tokens):
                d=(-1)**t
                if i in last and last[i]!=d: count+=1
                last[i]=d
            return count
        # First traveler starts at A and second token at B. At the first arrival
        # both are together. Later it is necessary to check the start positions.
        best=min(turns((0,)+bits) for bits in product((0,1),repeat=n-1))
        # Adjacent trips alternate directions but following the same token does
        # not evade redirection: token at rest cannot teleport across the segment.
        # Only histories that respect the next starting location are admissible.
        def valid(tokens):
            pos=[0,1]
            for t,i in enumerate(tokens):
                if pos[i]!=t%2: return False
                pos[i]=1-pos[i]
            return True
        legal=[(0,)+bits for bits in product((0,1),repeat=n-1) if valid((0,)+bits)]
        actual=min(turns(t) for t in legal)
        assert actual==n-2
        print(n,'unconstrained',best,'legal',actual,'legal histories',len(legal))
    # Credit a token in transit half to each end. Instantaneous free at rest
    # is kept separate. An endpoint-only floor is a different assumption.
    for movers in (1,2):
        endpoints=(0,2-movers)
        credited=[F(a)+F(movers,2) for a in endpoints]
        assert sum(credited)==2 and sum(endpoints)+movers==2 and min(credited)>=F(1,2)
        print('transit, parked, credited, parked covers half each?',movers,endpoints,
              list(map(str,credited)),min(endpoints)>=.5)
    for delta in (F(1,10),F(1,100),F(1,1000)):
        # Optimistic upper bound. Ignore immobilization and every other cost.
        print('delta, paid turns at most with one total unit reserved, with two',float(delta),
              int(1/delta),0)
if __name__=='__main__': main()
