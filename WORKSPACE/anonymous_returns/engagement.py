"""Conditional timing-sensitive readout of an arriving transfer."""
from live import simulate,L
from competition import packet,probe
from detector import complete,prob
from setup_pair import rho,np
from math import expm1
from scipy.special import gammainc

def read(d,maturity):
    return packet(simulate(d,6.,end=8.6,m=probe,maturity=maturity))

if __name__=='__main__':
    angles=(81,82,171,172)
    assert np.linalg.norm(rho(81)+rho(171)-rho(82)-rho(172))<1e-12
    late,early,other1,other2=[read(d,0) for d in angles]
    assert early==other1==other2<late
    assert all(read(d,L)==late for d in angles)
    print('arrival times',early,late)
    print('sharp mixture completion gap at time 8.5 for an ideal time flag',.5)
    delta=late-early
    for n in (10,50,100):
        rate=.01
        t=late+delta/expm1(rate*delta/n)
        def hit(start):
            return gammainc(n+1,rate*(t-start))
        h,l=hit(early),hit(late)
        assert abs(complete(t-early,n)-h)<1e-11
        assert abs(complete(t-late,n)-l)<1e-11
        assert h>l
        p=[hit(read(d,0)) for d in angles]
        gap=(p[1]+p[3]-p[0]-p[2])/2
        assert abs(gap-(h-l)/2)<1e-13
        # Quantum example, use the earlier binary effect INSTEAD of the sharp date.
        q=[l+(h-l)*prob(d) for d in angles]
        assert abs(q[0]+q[2]-q[1]-q[3])<1e-13
        print('N, deadline, early/late completion, sharp mixture gap, probabilistic gap',
              n,*[round(float(v),11) for v in (t,h,l,gap)],0)
    assert complete(6000,v=.25)==complete(6000,drive=50)==0
    print('no qualifying channel or wholly drive-supplied chain: no C8 completion by this route')
