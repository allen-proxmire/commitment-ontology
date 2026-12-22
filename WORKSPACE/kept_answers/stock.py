"""Equal clock progress, different log demand, and a reversible five-position mark."""
from itertools import product
from fractions import Fraction as Q
from collections import defaultdict,Counter
from math import log,cos,pi

def main():
    f=[Q(1),Q(7,3),Q(9)]
    levels=[x/(1+x) for x in f]
    assert levels==[Q(1,2),Q(7,10),Q(9,10)]
    rows=defaultdict(set)
    decode={}
    changes=[]
    for word in product(range(3),repeat=8):
        value=Q(1)
        total=Q(0)
        marker=0
        for a in word:
            total+=levels[a]
            value*=f[a]
            marker=(marker+int(a==1))%5
        gain=total/8
        rows[gain].add(value)
        assert decode.setdefault((gain,marker),value)==value
        changes.append(word.count(1))
        # Given the clock and the mark the number of medium visits
        # is unique. Test reversible uncomputation with both inputs retained.
        d=int(40*(gain-Q(7,10)))  # high minus low
        mid=next(k for k in range(9) if k%5==marker and (8-k-d)%2==0 and 8-k>=abs(d))
        assert mid==word.count(1)
        assert (marker-mid)%5==0
    print('eight-sample histories, gains, demands, max demands sharing one gain',
          len(changes),len(rows),len(set(decode.values())),max(map(len,rows.values())))
    print('gain 0.7, medium visits, position, excess log demand per window, first due window')
    for m in (0,2,4,6,8):
        y=decode[Q(7,10),m%5]
        excess=log(float(y))/8-log(7/3)
        print(m,m%5,round(excess,10),next((j for j in range(1,100) if j*excess>=1),'none'))
    print('mean forward one-position moves per uniformly sampled window',sum(changes)/len(changes))
    print('prepared five-way position memory incl. feed, one other protected, one cargo',1+1+1+1)
    # If the only distinction between two alternatives is a conditional
    # shift by one, compare uniform and localized memory states.
    import numpy as np
    S=np.roll(np.eye(5),1,axis=0)
    assert np.array_equal(np.linalg.matrix_power(S,5),np.eye(5))
    for t in (0.,pi/8,pi/4,3*pi/8,pi/2):
        # Interpolate from a uniform state to a localized state.
        state=cos(t)*np.ones(5)/np.sqrt(5)+np.sin(t)*np.eye(5)[0]
        state/=np.linalg.norm(state)
        overlap=abs(state@S@state)
        difference=np.outer(state,state)-S@np.outer(state,state)@S.T
        D=abs(np.linalg.eigvalsh(difference)).sum()/2
        assert abs(D**2+overlap**2-1)<1e-12
        print('single position shift: overlap, best guess given one of two equally likely marks',
              round(overlap,8),round((1+D)/2,8))
    # Same number of each amount, different order. Endpoint total does not see order.
    a=(0,1,2,1,0,1,2,1)
    b=a[::-1]
    assert a!=b and Counter(a)==Counter(b)
    assert all(sum((i==1) for i in u)%5==4 for u in (a,b))
    print('opposite orders, same final marker and gain')
if __name__=='__main__':
    main()
