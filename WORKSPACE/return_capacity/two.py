"""Two positions, one unit. Contrast holding, bouncing, and a common reset."""
from fractions import Fraction as F
from collections import defaultdict
from echo import classes
from loans import trial


def motion(p,n=16):
    # State consists of destination (current site if remaining time zero)
    # and remaining slots. Start anew whenever a leg has just ended.
    laws=[]
    for initial in (0,1):
        law={(initial,0):F(1)}
        for t in range(n):
            after=defaultdict(F)
            for (i,k),weight in law.items():
                if k:
                    after[i,k-1]+=weight
                else:
                    after[1-i,0]+=weight*(1-p)
                    after[1-i,1]+=weight*p
            law=after
        assert sum(law.values())==1
        laws.append(law)
    x,y=laws
    # Snapshot at A, just before departures. No intermediate observations.
    local=F(1,2)+abs(x[0,0]-y[0,0])/2
    joint=F(1,2)+sum(abs(x[k]-y[k]) for k in set(x)|set(y))/4
    return local,joint


if __name__=='__main__':
    s,t,r=classes(100)
    print('chance of two-slot leg, A only, full motion state, both covered using A')
    for u in [0,1,2,5,10,25,50,75,90,99,100]:
        p=F(u,100)
        a,b=motion(p)
        assert .5<=a<=b<=1
        if u==0 or u==100:
            assert a==1
        print(u,*[round(float(q),9) for q in (a,b,s*a+r*(1-a))])
    print('delay 2 at ring, one unit')
    print('reader, accuracy, both covered')
    for name,a in [('kept',1),('cleared',.5),('ring',trial(100,(2,),'odd')[-1])]:
        print(name,a,round(float(s*a+r*(1-a)),9))
