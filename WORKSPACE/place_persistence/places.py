"""Compare fixed edge work with independent site work. Units 1/2000."""
from fractions import Fraction as F

def run(d,site,edge):
    # Paid once per live round in a uniform d-regular graph.
    remaining=10000
    reserve=1000*d
    bill=site+d*(edge//2)
    if not bill:
        return 'free'
    t=0
    while remaining>=reserve+bill:
        remaining-=bill
        t+=1
    assert remaining>=reserve and remaining-reserve<bill
    return t

if __name__=='__main__':
    print('degree; cost per site and full rounds for link-only and mixed')
    for d in (1,2,3,4,6,8,10):
        print(d,d*.005,run(d,0,20),float(F(30+5*d,2000)),run(d,30,10))
    assert run(6,0,20)==run(6,30,10)==66
    print('closed graph 12 sites; degree, edges, link-only and mixed cost')
    for d in (2,6):
        E=12*d//2
        print(d,E,E*.01,(12*30+E*10)/2000)
    # Distinct uniform degree observations suffice under the additive model.
    low,high=F(40,2000),F(60,2000)
    link=(high-low)/2
    site=low-link
    assert (site,link)==(F(15,1000),F(5,1000))
    print('inferred site and link fees from mixed readings',float(site),float(link))
    print('extra charge for replacing one edge by two via one new site, link-only and mixed',
          .01,.02)
    # Any charge per link-end action is algebraically absorbed into an edge fee.
    assert all(2*e*3==e*6 for e in range(101))
