"""Face-diagonal support in the recorded W stencil. Source independent of y."""
import numpy as np


def C(a,i):
    return (np.roll(a,1,i)+np.roll(a,-1,i))/2


def W(a,r):
    cx,cz=C(a,0),C(a,1)
    return (1-r)*C(cx,1)+r*(cx+cz-a)


if __name__=='__main__':
    print('r, ticks after deposition, distance, hbar_yy corner coefficient')
    for r in (.1,.25,.45):
        # Increment in transverse stress Tyy, with T00 unchanged.
        # D_y Tyy vanishes identically. Periodic transverse test box
        # is large enough that no front reaches the boundary.
        now=np.zeros((47,47))
        now[23,23]=1
        old=np.zeros_like(now)
        for t in range(1,13):
            new=2*W(now,r)-old
            old,now=now,new
            v=now[23+t,23+t]
            assert np.isclose(v,((1-r)/2)**t,atol=1e-16)
            assert not np.any(now[24+t:,:])
            if t in (1,3,6,12):
                print(r,t,np.sqrt(2)*t,v)
        # Even counting one tick to deposit a source, the support
        # reaches (3,3) in four ticks.
        assert 3*np.sqrt(2)>4
