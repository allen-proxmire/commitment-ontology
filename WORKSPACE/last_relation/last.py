"""Same-event release, loss of location, and the cost of a fresh pair. Integer hundredths."""
from itertools import product

FEED=50
def retire(p,q,fee):
    assert min(p,q)>=FEED
    free_before=p+q-2*FEED
    # Both shares were already included. Make the final payment from released stock.
    after=free_before+2*FEED-fee
    assert after+fee==p+q
    return free_before,after

def main():
    print("hundredths per end | before spare | after expiry | enough for one fresh pair at 102")
    for p in [50,51,55,100,500]:
        before,after=retire(p,p,1)
        print(p,before,after,after>=102)
    assert retire(50,50,1)==(0,99)
    assert retire(51,51,1)==(2,101)
    assert retire(52,51,1)==(3,102)
    # Site has P+R=5.00 throughout the uniform release experiment.
    # Just before dropping the last relation, 0.50 per end remains.
    print("last pair before release P,R",100,900)
    print("release only P,R",*([100,900]))
    print("release plus terminal cost P,R",99,901)
    # Compare preserving individual balances with collapsing them to totals.
    # A diagnostic external matching rule allows a new tie if both ends can fund 0.50.
    # Eliminate endpoints' names by retaining sorted balances.
    states={}
    for p,q in product(range(101),repeat=2):
        if p>q: continue
        states.setdefault(p+q,set()).add(min(p,q)>=FEED)
    mixed=[k for k,v in states.items() if len(v)==2]
    print('same totals permit opposite matching results, out of',len(states),'possible totals:',
          len(mixed),'range',min(mixed),max(mixed))
    assert mixed==list(range(100,150))
    # Same P total, same R total and same multiset of per-site P+R.
    for p,q in [(50,50),(25,75)]:
        print('sites (P,R)',(p,100-p),(q,100-q),'both can pay',min(p,q)>=50)
    # Prior 512-place coordinated example ends with 256 separate pairs.
    # Supposing they close in isolation, separate terminal parcels cannot pool.
    print('pairs | each after fee | joint amount if pooled | affordable seeds separately vs pooled')
    for n in (1,2,256):
        print(n,99,99*n,0,(99*n)//102)

if __name__=='__main__':
    main()
