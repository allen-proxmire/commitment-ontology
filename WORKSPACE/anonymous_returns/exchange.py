"""A matched return in a single pool with two pre-funded chains and a live C."""
from fractions import Fraction as Q
from pool import gain,distance,shifted

def pair(offsets,phi,entry):
    # Entry counts gaps, 0 before the first paired step, 1 between,
    # 2 after both. C tries again just after the second paired sample.
    free=Q(3,20)
    rec=Q(0)
    held=[1,1]
    carries=list(offsets)
    history=[]
    first=[]
    waiting=False
    count=0
    def mark():
        assert free+sum(held)+rec==Q(43,20)
        history.append((free,rec,sum(held),phi,count,waiting))
    for t in (0,1,2):
        if t:
            # Same snapshot for both. Both have a reserved unit.
            for i in range(2):
                carries[i]+=free/(1+free)
            for i in range(2):
                if carries[i]>=1:
                    assert held[i]
                    first.append(i)
                    held[i]=0
                    carries[i]-=1
                    rec+=Q(1,2)
                    free+=Q(1,2)
            mark()
        if t==entry or t==2:
            if not waiting:
                phi+=free/(1+free)
                waiting=phi>=1
            if waiting and free>=1:
                free-=Q(1,2)
                rec+=Q(1,2)
                phi-=1
                count+=1
                waiting=False
            mark()
    return history,first

if __name__=='__main__':
    a,b=Q(9,10),Q(4,5)
    count=0
    for entry in range(3):
        wins=0
        for i in range(1000):
            phi=Q(2*i+1,2000)
            x,u=pair((a,b),phi,entry)
            y,v=pair((b,a),phi,entry)
            assert x==y and u==[0,1] and v==[1,0]
            wins+=x[-1][4]
            count+=1
        print('entry gap, C payments per 1000',entry,wins)
    print(count,'exact paired comparisons, all observed histories match')
    for k in (1,4,16,64,100,1000):
        # Uniformly distribute the count, no requirement of independent donors.
        p={i:Q(1,k+1) for i in range(k+1)}
        assert distance(p,shifted(p))==Q(1,k+1)
        # A single calibrated request can implement any count threshold.
        for j in range(k+1):
            x=1-(gain(j)+gain(j+1))/2
            assert x+gain(j)<1<x+gain(j+1)
        print('K, smallest worst request gap with target-independent count',k,Q(1,k+1))
