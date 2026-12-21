"""Compare a paid local downgrade to opening with one slot throughout."""
from contact import first  # load the original ledger dependencies
from physical import Account
from copy import deepcopy


def run(mode, price=1, reaction=0, anticipate=False):
    # Money units .0001. The deposit stays in the account but locked.
    d = 100 if mode=='single' else 70
    locked = 0 if mode=='single' else 5000
    notice = price*100 if mode=='notice' else 0
    b = Account(250,250)
    word = ''
    for i,t in enumerate([0,d]):
        assert b.advance(t)
        b.x[i] -= notice
        b.record += notice
        assert b.send(i) and min(b.x)>=locked
        word += 'AB'[i]
    # A's notice arrives at B at 1.00. B may prepare to extend its own
    # flight at its expiry. A abstains and waits for B's next landing.
    # Each pledge forbids an intervening launch on the second slot.
    # A learns B's pledge at B's landing. With slow reaction, its own
    # deposit stays unavailable until the notice has been processed.
    t = d+100
    assert b.advance(t) and not b.busy
    assert min(b.x)>=locked
    scheduled = [1]
    reason='no funds'
    if mode=='locked' or (mode=='notice' and reaction>d):
        reason='locked or late'
    else:
        assert mode in ('single','notice')
        for turn in range(100):
            assert b.advance(t) and not b.busy
            # First extension belongs to B. Then each side can act at
            # its own expiration timer or on receipt. Neither reads its
            # partner's balance. The simulator detects conflicting bids.
            receiver = 1-'AB'.index(word[-1])
            eligible = [i for i in ((1,) if not turn else (0,1))
                        if b.x[i]>=10340]
            if reaction and anticipate:
                # All bids were fixed at the previous event.
                assert all(i in eligible for i in scheduled)
                if reaction<=100:
                    assert scheduled==eligible
                bidders = scheduled
            elif reaction:
                bidders = [i for i in eligible if i!=receiver]
            else:
                bidders = eligible
            if not bidders:
                if eligible:
                    reason='late receipt response'
                break
            assert len(bidders)==1
            i, = bidders
            assert b.send(i)
            scheduled = []
            for j,cash in enumerate(b.x):
                # Local expiry timer after sending. If only receiving,
                # predict a further landing and allow for its receipt fee.
                # A repeat already in processing releases .99 in .40.
                if j!=i and reaction>100:
                    continue
                free = (cash - 100 - 100*int(j!=i)
                        + 9900*int(j==receiver and b.held[j]>0))
                if free>=10340:
                    scheduled.append(j)
            word += 'AB'[i]
            assert deepcopy(b).settle()
            t += 100
        else:
            raise AssertionError('unbounded')
    assert b.settle()
    assert b.held==[10000,10000] and b.pending==0
    return len(word),word,(t/100),b.record/10000,[x/10000 for x in b.x],reason


if __name__=='__main__':
    print('mode cents per notice reaction n senders last landing record final ready cause')
    for mode,prices in [('single',[0]),('locked',[0]),('notice',[0,1,2,3,4,5,10])]:
        for price in prices:
            for r in (0,2,71) if price<=1 else (0,):
                print(mode,price,r/100,*run(mode,price,r))
    for mode,price in [('single',0),('notice',1)]:
        for r in (2,70,71,100,101):
            print('anticipate',mode,price,r/100,*run(mode,price,r,True))
    assert run('locked')[4]==[1.449]*2
    # No notice can reach the other place after the cut. For any
    # local timeout, a late trip and permanent silence can agree so far.
    for timeout in (80,200,500):
        late=timeout+101
        history=lambda arrivals:[t for t in arrivals if t<=timeout]
        assert history([0])==history([0,late])
        print('same received history through',timeout/100,'next arrival absent or',late/100)
