"""All-copy classes, leakage and a control on apparently permanent direction."""
from history import basis,layer,current
import numpy as np


def classes():
    initial,s,maps,a=basis()
    idx=np.arange(len(s))
    walk=idx
    order=[]
    for j in range(8):
        order.append(walk)
        walk=maps[j%2][-1][walk]
    assert np.array_equal(walk,idx)
    orbit=np.array(order)
    assert np.min(np.diff(np.sort(orbit,axis=0),axis=0))>0
    label=orbit.min(axis=0)
    assert len(np.unique(label))==5040
    assert all(np.array_equal(label,label[m[-1]]) for m in maps)
    # All four possible pair swaps share a single sign, either do
    # nothing or apply the generator. Check the orbit average itself.
    value=s[orbit].mean(axis=0)
    assert all(np.array_equal(value,value[m[-1]]) for m in maps)
    return value,label


if __name__=='__main__':
    start,s,maps,a=basis()
    value,label=classes()
    scores,n=np.unique(value,return_counts=True)
    counts=n//8
    assert (counts*8==n).all()
    print('orbit score and number of classes',list(zip(scores.tolist(),counts.tolist())))
    print('independent uniform starts, probability of different limiting means',
          round(float(1-sum((counts/5040)**2)),9))
    low,high=value.argmin(),value.argmax()
    print('example orders, means, limiting rate (A high)')
    print(a[high],a[low],value[high],value[low],current(value[high],value[low]))
    print('mean score for rotations',value[start>0])
    for r in (1,.999,.99,.9):
        kernels=[layer(j,r) for j in (0,1)]
        # Difference of the distributions starting uniformly within the
        # two chosen classes. Time is counted in local decisions.
        p=((label==label[high])*1.-(label==label[low])*1.)/8
        for t in range(161):
            if t in (0,1,2,4,8,16,32,64,128,160):
                print(r,t,round(float(p@s),10),round(float(abs(p).sum()/2),10))
            if r==1:
                assert np.isclose(p@s,.75)
                if t==1:
                    break
            if abs(p).sum()<1e-11:
                break
            for j in range(16):
                q=np.zeros_like(p)
                for order,probability in kernels[j%2]:
                    q+=p[order]*probability
                p=q
