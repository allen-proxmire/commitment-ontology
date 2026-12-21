"""Compare equal traffic with and without a local read of a stored outcome.

Condition on a completed, locally readable outcome at B. The marker is a
separate degree of freedom. The carrier is an additional pending trip.
"""
from fractions import Fraction as F
from itertools import product

def observe(outcome, eta, switch, departure, end, flight=F(1)):
    # Change the readable marker, not the immutable paid record. At a tie
    # the switch happens first. A carrier can read only during the hold.
    assert 1 <= switch < end and flight > 0
    assert 0 <= eta <= 1
    result={}
    for copied,weight in [(False,1-eta),(True,eta)]:
        marker=int(switch<=departure<end and outcome)
        observed=int(copied and marker)
        # Local A outcomes ordered as no arrival, unmarked, marked.
        for t in sorted({F(1),switch,departure,departure+flight,end}):
            row=result.setdefault(t,[F(0)]*3)
            row[(1+observed) if t>=departure+flight else 0]+=weight
    assert all(sum(row)==1 for row in result.values())
    return result

def distance(p,q):
    return sum(abs(x-y) for x,y in zip(p,q))/2

def audit():
    switch=F(5,4)
    print('release departure copy_probability first_difference max_before_release difference_at_release best_success_before_release')
    for end,depart,eta in product([F(2),F(5,2)],[F(3,4),F(1),switch],[F(0),F(1,2),F(1)]):
        off,on=[observe(bit,eta,switch,depart,end) for bit in (0,1)]
        diffs={t:distance(off[t],on[t]) for t in off}
        first=next((float(t) for t,d in diffs.items() if d),None)
        early=max(d for t,d in diffs.items() if t<end)
        assert first==(float(depart+1) if eta and switch<=depart<end else None)
        assert early==(eta if switch<=depart and depart+1<end else 0)
        print(float(end),float(depart),float(eta),first,float(early),float(diffs[end]),float((1+early)/2))
    # Immediate copy on arrival at B. This reaches the exact tie at t=2.
    off,on=[observe(bit,F(1),F(1),F(1),F(2)) for bit in (0,1)]
    assert distance(off[F(1)],on[F(1)])==0 and distance(off[F(2)],on[F(2)])==1
    print('immediate_copy first_difference 2.0 max_before_release 0.0')

if __name__=='__main__':
    audit()
