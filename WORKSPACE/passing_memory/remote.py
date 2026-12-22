"""Distinct sites. A finite stock on three arms generates two possible histories.
A fourth link requests one shipment, with delayed request and cargo."""
from fractions import Fraction as Q

from math import log
from itertools import product
from collections import Counter
X=(0,1,0,2)
Y=(0,0,1,2)
def run(w,k=.053,start=Q(3,85),fee=Q(0),control=None):
    # One-shot link compares to a previously known 2.5. It stops accumulating
    # at the first request. The remote stock must actually stay at 2.5 to then.
    f=[Q(3,2),Q(1,2),Q(3,2),Q(3,2)]
    r=Q(5,2)
    a=Q(0)
    b=start
    ca=cb=0
    z=0
    req=sent=0
    flying=cost=0
    rows=[]
    for t in range(1,18):
        if a<1:a+=2*f[0]/3
        if a>=1 and f[0]>=1:
            ca+=1;a-=1;f[0]-=Q(1,2)
        if b<1:b+=2*r/85
        if b>=1 and r>=1:
            cb+=1;b-=1;r-=Q(1,2)
        # A compares local stock immediately after its own renewal.
        if not req:
            assert r==Q(5,2) and cb==0
            sample=control if t==14 and control is not None else f[0]
            z+=k*log(2.5/float(sample))
            if z>=1:req=t
        if req and t==req+1:
            assert r>=1+fee
            r-=1+fee;cost=fee;sent=t;flying=1
        # Cargo launch at end s, usable at start s+3 after two full beats.
        if flying and t==sent+2:
            f[0]+=1;flying=0
        if t%3==0 and t//3<=len(w):
            j=1+w[t//3-1]
            if f[j]-f[0]==1:f[0],f[j]=f[j],f[0]
        assert sum(f)+r+flying+cost+Q(ca+cb,2)==Q(15,2)
        rows.append((tuple(f),a,ca,r,b,cb,z,req,sent,flying))
    return rows
if __name__=='__main__':
    for w in (X,Y):
        rows=run(w)
        print('arms',w,'t, home F, progress, count, remote F, progress, count, score, request, sent, flying after beat')
        for t in range(12,18):
            f,a,ca,r,b,cb,z,u,v,l=rows[t-1]
            print(t,str(f[0]),str(a),ca,str(r),str(b),cb,round(z,7),u,v,l)
    p,q=run(X),run(Y)
    assert p[15][:4]==q[15][:4] and p[15][5]==q[15][5]==0
    assert p[15][4]==Q(83,85) and q[15][4]==Q(81,85)
    assert p[16][5]==1 and q[16][5]==0
    for test in [None,Q(1,2),Q(1)]:
        hits=[run(w,control=test)[16][5] for w in (X,Y)]
        print('beat 14 local input override, renewals',test,hits)
        assert hits=={None:[1,0],Q(1,2):[0,0],Q(1):[1,1]}[test]
    for fee in (Q(0),Q(1,8),Q(1,4)):
        print('cargo fee, remote renewals',str(fee),[run(w,fee=fee)[16][5] for w in (X,Y)])
    print('conductance interval closed/open',round(1/(5*log(2.5)+9*log(5)),9),
          round(1/(6*log(2.5)+8*log(5)),9))
    # Include all input words at the chosen preparation.
    cases=Counter()
    for w in product(range(3),repeat=4):
        r=run(w)
        if r[15][:4]==p[15][:4] and r[15][5]==0:
            cases[r[15][7],r[16][5]]+=1
    print('all 81 histories, matching local states (request beat, first remote count by 17)',sorted(cases.items()))
    for t in (14,15,16):
        assert all(r[t-1][5]==0 for r in (p,q))
    assert p[15][9]==q[15][9]==1
    assert sorted(cases.items())==[((14,0),10),((15,1),4)]
