"""Two real histories, carried work, and the origin of a test pulse."""
from fractions import Fraction as F
from math import ceil
from itertools import product

# Stock counts in quarters. Input B=3, waiting whole cargo=8, held=4.
# First cargo becomes available at 32 or 33, and remains until payment.
def finish(start,x,arrival,n,threshold=108):
    # All edges aligned to receiver's subdivisions for finite n.
    low=arrival-start
    assert low>=0 and x+3*low<threshold
    if n:assert (n*low)%1==0
    need=F(threshold-x-3*low,7)
    high=F(ceil(n*need),n) if n else need
    return arrival+high,7*(high-need)

def trial(low,n,anchor='return',width=F(8,7),offset=F(0)):
    t1,x=finish(0,2,low,n)
    if anchor=='return':arrival=t1+33+offset
    else:arrival=67+offset
    t2,y=finish(t1,x,arrival,n)
    used=t2<=arrival+width
    # On expiry an unspent unit passes downstream. Freeze the comparison
    # at use or expiry, including B's two half-returns if both spent.
    count=1+int(used)
    stock,held,down,release,record=3,4,4*int(not used),2*count,2*count
    assert stock+held+down+release+record==15
    return t1,x,t2-arrival,used

def show(r):return ','.join(map(str,r))

if __name__=='__main__':
    for n in [1,2,4,7,8,64,1024,None]:
        a,b=[trial(l,n) for l in (32,33)]
        print('steps per beat, first date / remainder / second high time needed / takes second unit',n,show(a),show(b))
        if n:
            assert max(a[1],b[1])<F(7,n)
            assert abs(a[2]-b[2])<=F(1,n)
        if n==1:assert a[-1] and not b[-1]
        if n is None:assert a[1:]==b[1:]==(F(0),F(9,7),False)
    for anchor in ['return','prior']:
        for n in [1,None]:
            r=[trial(l,n,anchor) for l in (32,33)]
            print('anchor, subdivisions, take flags, high durations',anchor,n,[s[-1] for s in r],[str(s[2]) for s in r])
            assert r[1][-1]==False and r[0][-1]==(anchor=='prior' or n==1)
    # For any width inside the common open interval the test table persists.
    for w in range(52,63):
        width=F(w,49)
        for anchor,n,l in product(['return','prior'],[1,None],[32,33]):
            assert trial(l,n,anchor,width)[-1]==(l==32 and (anchor=='prior' or n==1))
    print('interior pulse widths checked',11)
    # Exact crossings, same release-triggered schedule relative to last event.
    # All future cycles coincide in internal variables, despite the global shift.
    ta,tb=F(234,7),F(34)
    for j in range(4096):
        delay=F(31+(7*j)%5)
        a,x=finish(ta,0,ta+delay,None)
        b,y=finish(tb,0,tb+delay,None)
        assert x==y==0 and b-a==F(4,7) and a-ta==b-tb
        ta,tb=a,b
    print('exact return-triggered cycles, constant time difference',4096,str(tb-ta))
    # An exact-crossing clock still remembers unequal earlier supplies
    # before renewal. Both finish the first 20 low-funded time units
    # at the same input after a temporary credit in one.
    for x in [60,64]:
        t,y=finish(20,x,33,None)
        print('within-cycle progress, high time needed, residual',x,str(t-33),y)
