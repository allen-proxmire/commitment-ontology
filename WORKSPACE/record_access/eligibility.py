"""One further whole-unit request. Exact half-open intervals for the two tests."""
from fractions import Fraction as F
from itertools import product

def attempt(seq,d,old,slack):
    # A holds one unit, previously at R. B has a separate holding at L.
    # Compare returns at the new site with returns at the previous site.
    start=(2 if old else 1+d)+slack
    stock=[start,start]
    record=[F(),F()]
    total=sum(stock)+2
    prev=1
    def renew(site,release):
        assert stock[site]>=1
        stock[site]-=1
        assert sum(stock)+sum(record)+2+1==total  # new holding and two prior
        stock[release]+=1-d
        record[release]+=d
        assert min(stock)>=0 and sum(stock)+sum(record)+2==total
    for site in seq:
        renew(site,prev if old else site)
        prev=site
    left=stock[0]
    funded=left>=1
    if funded:
        renew(0,0)
    assert sum(record)==(len(seq)+int(funded))*d
    return left,funded

if __name__=='__main__':
    for old,d in product((False,True),[F(1,2),F(1,64),F(1,10**6)]):
        print('old return',old,'d',d,'L free before attempt, funded')
        for slack in [F(),d/2,3*d/4,d]:
            pr=[F(),F()]
            for seq in product(range(2),repeat=2):
                left,ok=attempt(seq,d,old,slack)
                if slack==d/2:
                    print(''.join('LR'[j] for j in seq),left,ok)
                assert ok==(seq!=(0,0) or slack>=d)
                pr[0]+=F(seq[0]==seq[1],2)*ok
                pr[1]+=F(1,4)*ok
            if slack<d:
                assert pr==[F(1,2),F(3,4)]
            else:
                assert pr==[1,1]
            print('slack/d',slack/d,'localized vs superposition',*pr)
