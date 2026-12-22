"""First relay encounter after one externally supplied departure."""
from fractions import Fraction as F
from opening_one import trial,Flight,Snapshot,U,balance,peaks
from heapq import heappush,heappop
from collections import Counter


def plan(d,swap,gap=72):
    # The second A traveler has nominal duration d. After 142 B can
    # respond to the first. Both move on one path of normalized length 1.
    assert gap+ d>142 and 100<=d<=160
    after=F(100*(d+gap-142),100+d)
    cross=142+after
    land_b=cross+after if swap else gap+d
    land_a=cross+d*(100-after)/100 if swap else 242
    assert cross<min(land_a,land_b)
    if swap:
        assert land_a-land_b==142-gap
    p=[Flight(0,0,100,140),Flight(0,gap,land_b,land_b+40),
       Flight(1,142,land_a,land_a+40)]
    q=[(land_b+42,1),(land_a+42,0)]
    busy=[land_a+40,land_b+40]
    while len(p)<22:
        t,i=heappop(q)
        j=1-i
        land=t+100
        busy[j]=max(land,busy[j])+40
        p.append(Flight(i,t,land,busy[j]))
        heappush(q,(busy[j]+2,j))
    return cross,p


def check(d,swap,split=352,gap=72):
    cross,p=plan(d,swap,gap)
    s=Snapshot((split*U//100,(500-split)*U//100),(0,0),0)
    end=0
    for n,f in enumerate(p):
        if f.start>end:
            return n,'gap'
        if peaks(p[:n+1])[0]>2:
            return n,'slots'
        if balance(p[:n+1],s)[0]<0:
            return n,'funds'
        end=max(end,f.land)
    raise AssertionError


if __name__=='__main__':
    assert plan(100,False)==plan(100,True)
    p=trial(352)[2]
    assert plan(100,True)[1][:len(p)]==p
    for d in (100,128,129,150,160):
        for swap in (False,True):
            m,p=plan(d,swap)
            print(d,swap,'meet',round(float(m),4),'first 5 (start,land)',
                  [(round(float(v.start),4),round(float(v.land),4)) for v in p[:5]],
                  check(d,swap))
    print('duration 1.00..1.60 counts by uninterrupted funded prefix')
    for g in (42,60,72,86,100):
        for sw in (False,True):
            runs=Counter(check(d,sw,gap=g) for d in range(100,161) if g+d>142)
            for d in range(100,161):
                if g+d>142:
                    assert (check(d,sw,gap=g)[0]==18)==(sw or g+d<=200)
            print(g,sw,sorted(runs.items()))
