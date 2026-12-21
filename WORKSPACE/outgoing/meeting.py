"""Test a mark carried back on the opening traveler, without a separate report trip."""
from fractions import Fraction
from collections import Counter
from outbound import plan,check,balance,run,peaks
from prepared import funding


def meet(fire=50,travel=100,work=40,fee=100,interaction=True,seed=0,jitter=0,arrival=100):
    # Each flight has constant speed along the same link.
    # B responds on the same path. Solve for intersections just to audit
    # communication. Neither endpoint uses this time to set its clock.
    cross=Fraction(arrival*(travel+fire),arrival+travel)
    assert fire<cross<arrival and cross<fire+travel
    # The original reaches B at its landing, with the answer if the flights met.
    # Reuse the earlier generator's first-receipt callback at *landing*,
    # suppress the ordinary callback for this one receipt at clearance.
    # For independent work variation, explicitly use a landing trigger.
    p,s,_=plan(rule='meet' if interaction else 'none',fire=fire,
               travel=travel,work=work,seed=seed,jitter=jitter,arrival=arrival)
    s,_=funding(fire,1,arrival,fee if interaction else 0)
    n,why=check(p,s)
    assert not interaction or any(v.side==1 and v.start==arrival+2 for v in p[2:])
    z=balance(p[:n],s)
    assert sum(z[1])+z[2]+20000==50000
    return n,why,cross,z


if __name__=='__main__':
    for f in (40,50,60,61,71):
        print('fire',f,meet(f))
    print('no mark',meet(interaction=False))
    good=[f for f in range(2,100) if meet(f)[0]==18]
    print('first send giving 18 with one-cent mark',min(good),max(good),len(good))
    for t in (0,50,100,150,200,250,300,350,400):
        print('fee',t,meet(fee=t)[0])
    for kind,grid in [('travel',range(60,141)),('work',range(1,91))]:
        values=[w for w in grid if meet(**{kind:w})[0]==18]
        print(kind,min(values),max(values),len(values))
    for f in (31,40,50,60):
        outcomes=Counter()
        for k in range(615):
            n,why,*_=meet(fire=f,travel=80+k%41,jitter=4,seed=317+k)
            outcomes[n>=18,why]+=1
        print('stress first send',f,sorted(outcomes.items()))
    # Fixed spatial cue at 48% on the opening, rounded upward. The
    # second B send follows the actual landing at L, not a known alarm.
    for L in (90,100,110):
        first=(48*L+99)//100+2
        print('first flight',L,'B sends',first,L+2,meet(fire=first,arrival=L))
    print('variable opening times',
          Counter(meet(fire=(48*L+99)//100+2,arrival=L)[0] for L in range(90,111)))
