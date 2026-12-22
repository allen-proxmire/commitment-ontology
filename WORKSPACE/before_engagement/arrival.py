"""A passive sample at any point in the two-date window."""
from setup_pair import Q
from window import low,high,reply

early,late=Q(63,11),Q(70,11)
def view(payment,maturity,t):
    returned=t>=max(payment,maturity)
    left=Q(3,20)+Q(returned,2)
    held=Q(payment<=t and not returned,2)
    record=2+Q(t>=payment,2)
    bank=int(t<payment)
    assert left+Q(17,20)+held+record+bank==4
    return left/(1+left),int(left>=1)

def compare(maturity):
    gaps=[]
    for k in range(700):
        t=early+(late-early)*Q(2*k+1,1400)
        a,b=[view(p,maturity,t) for p in (early,late)]
        assert a[1]==b[1]==0
        gaps.append(a[0]-b[0])
    width=(late-max(early,maturity))/(late-early)
    assert sum(gaps)/700==width*(high-low)
    # Fixed previous progress plus a common final offer, as in the last
    # intervention. This is a passive hypothetical reader, not a new solver.
    assert sum(reply(low+g)[2]-reply(low)[2] for g in gaps)==width*700
    return float(width),float(sum(gaps)/700)

if __name__=='__main__':
    print('release floor, fraction of arrival window with unequal gains, average gain gap')
    for m in (early,Q(68,11),Q(69,11),late):
        print(m,*[round(x,10) for x in compare(m)])
