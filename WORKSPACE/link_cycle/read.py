"""What does previous draw retain, if amounts alone can be read? No new charges."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'link_stress'))
from asymmetric import advance,start,cases
from math import hypot,comb
from itertools import product
from copy import deepcopy
import numpy as np

def part(ends,rays,dt):
    amt=[]
    for z,s in zip(ends,(-1,1)):
        q=z.p-s*2*dt
        E=hypot(z.m,q)
        z.x+=(z.p+q)*dt/(z.E+E)
        amt.append(s*(z.p*z.E-q*E)/2+sum(r.e for r in rays)*dt)
        z.p=q
    for r in rays:r.x+=r.s*dt
    return np.array(amt)*.01

def run(ends,rays,n,last):
    costs=[]; directions=[]; times=[]
    for _ in range(n):
        dt,hits,_,act,light,proper=advance(ends,rays,2.)
        times.append(dt)
        directions.append('R' if hits[0][0]>0 else 'L')
        costs.append(.01*(np.array(act)+light/2))
    times.append(last)
    costs.append(part(ends,rays,last))
    return np.array(costs),''.join(directions),times

def reverse():
    ends,rays=start(**cases['single'])
    part(ends,rays,.1)
    old_ends,old_rays=deepcopy((ends,rays))
    a,n,ts=run(ends,rays,6,.17)
    for z in ends:z.p=-z.p
    for r in rays:r.s=-r.s
    b,k,us=run(ends,rays,6,ts[0])
    err=max(abs(a-b[::-1]).ravel())
    assert err<1e-12 and np.allclose(ts,us[::-1]) and n==k[::-1]
    assert max(abs(z.x-y.x)+abs(z.p+y.p) for z,y in zip(ends,old_ends))<1e-10
    assert abs(rays[0].x-old_rays[0].x)+abs(rays[0].e-old_rays[0].e)<1e-10
    assert rays[0].s==-old_rays[0].s
    print('right and left hit order, duration, records A/B, first segment A/B')
    for u,v,w in ((a,n,ts),(b,k,us)):
        print(v,round(sum(w),10),np.round(u.sum(axis=0),10),np.round(u[0],10))
    print('largest difference per reversed segment',err)

def main():
    # Calibrated known start/end at contact. Mark-free periodic example.
    ends,rays=start(**cases['mass only'])
    step=.01*np.array([hypot(z.m,1)+2 for z in ends])
    record=np.zeros(2)
    for n in range(1,13):
        t,h,_,act,light,_=advance(ends,rays,2.)
        record+=.01*(np.array(act)+light/2)
        assert abs(t-1)<1.e-10 and np.max(abs(record-n*step))<1e-10
        if n in (1,6,11,12):
            print('flights, local records, total, inferred count from B',n,np.round(record,10),
                  round(record.sum(),10),round(record[1]/step[1]))
    print('known endpoint count decoding absolute error bound, strictly less than',step[1]/2)
    print('totals invariant under exchanging masses, local records swap',np.round(record[::-1],10))
    # If resetting is mechanically identical, which existing charges are different?
    labels=list(product((0,1),repeat=12))
    amounts={tuple(record) for _ in labels}
    print('unchanged mechanics, alternatives and distinct totals',len(labels),len(amounts))
    # Hypothetical extra repeat already required by each interruption.
    # This is an alternative assumption, not an independent fee on top of P6.
    print('if one extra uncompensated .01 is present in each reset, # totals, max ambiguity',
          len({round(record[1]+.01*sum(s),8) for s in labels}),comb(12,6))
    reverse()
if __name__=='__main__':main()
