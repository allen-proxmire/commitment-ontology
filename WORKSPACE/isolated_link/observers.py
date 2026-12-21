"""Same reflection events, different observation protocols."""
from fractions import Fraction as F
import numpy as np
from returning import flights

def count(tau,period,phase):
    return (tau/period+phase).__floor__()

def radar(t1,t2,period,phase):
    d=(t2-t1)/2
    ticks=count(t2,period,phase)-count(t1,period,phase)
    estimate=period*ticks/2
    assert abs(estimate-d)<period/2
    return float(d),ticks,float(estimate)

def main():
    rows=list(flights(count=11))
    print('echo index, legs, start proper time, end proper time, radar distance, fast ticks, estimate, slow ticks, estimate')
    for i in range(0,10,2):
        t1,t2=rows[i]['tau'],rows[i+2]['tau']
        # The event at the far end is located at the radar midpoint in radar time.
        fast=radar(t1,t2,F(1,10),0)
        slow=radar(t1,t2,F(3),0)
        print(i//2+1,2,*np.round([float(t1),float(t2),*fast,*slow[1:]],7))
        for j in range(100):
            for period in (F(1,10),F(1),F(3)):
                radar(t1,t2,period,F(j,100))
    end=rows[2]['tau']
    for T in (F(1,10),F(1),F(3)):
        z=sum(radar(F(0),end,T,F(j,300))[1]==0 for j in range(300))
        print('first echo, period, phases giving zero count of 300',T,z)
    # Use two distinguishable initial launch histories only as bookkeeping.
    # A0->B1->A2; B0->A1->B2. Add forward local order separately.
    # The earliest echo for A0 is A2, not A1.
    for label,t in [('A0',F(0)),('B0',F(0)),('B1',rows[1]['tau']),
                    ('A1',rows[1]['tau']),('A2',rows[2]['tau'])]:
        print('label, proper time, completed counts (period 3)',label,float(t),count(t,F(3),0))
    assert rows[0]['tau']<rows[1]['tau']<rows[2]['tau']
    # Abstract event labels contain no metric scale. Scale the same kinematic
    # history in length and time, keeping masses and incident energies fixed.
    large=list(flights(length=2,count=7))
    assert all(g['t']==2*r['t'] and g['tau']==2*r['tau'] and g['e']==r['e']
               for g,r in zip(large,rows))
    print('identical event order and velocities at 2x scale, first radar distances',
          float(end/2),float(large[2]['tau']/2))

if __name__=='__main__': main()
