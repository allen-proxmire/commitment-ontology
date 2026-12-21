"""Signed P1 relaxation before any assumed terminal release. Units as in relay.py."""
from math import log
from relay import HALF, FEE, RULES, U

def relax(rule,q,limit,retire=False):
    # A and B were each at five. One trial birth adds C from B's own balance.
    p=[5*U,5*U-HALF-FEE,HALF]
    r=FEE
    floor=[HALF,U,HALF]
    site,end=RULES[rule]
    fees=[site+end,site+2*end,site+end]
    for step in range(1,10000):
        # Signed current per step from starting balances, truncated toward zero.
        # If the proposal hits the feed floor or cap, stop instead of redirecting it.
        currents=[max(-q,min(q,int(U*log(a/b)))) for a,b in zip(p,p[1:])]
        x,y=currents
        incoming=[-x,x-y,y]
        # Do not forward incoming funds in this step.
        gross_out=[max(x,0),max(-x,0)+max(y,0),max(-y,0)]
        if any(s<out for s,out in zip(p,gross_out)):
            return 'outflow',step-1,p,r
        if retire and 0<=p[0]-fees[0]-FEE<=q:
            # A different rule allows all remaining A to be released on closure.
            x=p[0]-fees[0]-FEE
            new=[0,p[1]+x-y-fees[1],p[2]+y-fees[2]]
            if min(new[1:])>=HALF and max(new)<=limit:
                assert sum(new)+r+FEE+sum(fees)==10*U
                return 'terminal-release',step,new,r+FEE+sum(fees)
        new=[s+flow-bill for s,flow,bill in zip(p,incoming,fees)]
        if any(a<b for a,b in zip(new,floor)) or max(new)>limit:
            return 'floor-or-cap',step-1,p,r
        p=new
        r+=sum(fees)
        assert sum(p)+r==10*U
    raise AssertionError

if __name__=='__main__':
    print('fee rule, rate, allow special terminal release, result, steps, balances, record')
    for rule in RULES:
        for q in [U,U//2]:
            for allow in (False,True):
                why,t,p,r=relax(rule,q,5*U,allow)
                print(rule,q/U,allow,why,t,*[x/U for x in p],r/U)
    # The exact argument uses ln(x)<=x-1 for positive x. Check the funded domain as well.
    for rule,(site,end) in RULES.items():
        gap=min((a-site-end-FEE)/U-max(0,log(a/U)) for a in range(HALF,5*U+1))
        print(rule,'minimum transfer shortfall with B>=1',round(gap,6))
        assert gap>0
