"""Start from one supplied A event. All other launches have local parents."""
from pathlib import Path
from heapq import heappop,heappush
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'three_shadows'))
from motion import Flight,balance,peaks
from pace import Account
from replies import U, Snapshot


def trial(split=250, gap=72, cutoff=10540, launch=True):
    # Time in hundredths, accounting in ten-thousandths. The agenda
    # represents proposed sends. The book processes receipts before them.
    assert gap is None or gap>=40  # no overlapping processing at B
    bank=Account(split,500-split)
    q=[(0,0,'open')] if launch else []
    path=[]
    reason='quiet'
    while q:
        t,i,kind=heappop(q)
        if path and t>path[-1].land:
            reason='gap'
            break
        if not bank.advance(t):
            reason='unpaid'
            break
        if bank.x[i]<cutoff:
            continue
        if bank.busy>=2:
            reason='slots'
            break
        assert bank.send(i)
        path.append(Flight(i,t,t+100,t+140))
        # Every successful opening starts the same end's next local cycle.
        if kind=='open' and gap is not None:
            heappush(q,(t+gap,i,'extra'))
        heappush(q,(t+142,1-i,'receipt'))
        assert len(path)<100
    s=Snapshot((split*U//100,(500-split)*U//100),(0,0),0)
    low,cash,record=balance(path,s)
    if reason=='unpaid' or not bank.settle():
        assert low<0
        return -1,'unpaid',path,cash,record
    assert tuple(bank.x)==cash and bank.record==record and low>=0
    assert all(a.land>=b.start for a,b in zip(path,path[1:]))
    assert peaks(path)[0]<=2
    return len(path),reason,path,cash,record


def show(result):
    n,why,path,cash,record=result
    print(n,why,''.join('AB'[f.side] for f in path),[f.start for f in path],
          cash,record)


if __name__=='__main__':
    assert not trial(launch=False)[2]
    show(trial(gap=None))
    assert trial(gap=None)[0]==1
    n,_,path,cash,record=trial(352)
    assert n==18 and cash==(352,19952) and record==9696
    replay=Account(352,148)
    for f in path:
        assert replay.advance(f.start) and replay.send(f.side)
    for t in (1278,1308,1348):
        assert replay.advance(t)
        print('after 18 sends, time, free A, free B, pending, record',
              t,*replay.x,replay.pending,replay.record)
        if t==1278:
            assert replay.x[1]==10222
    assert trial(313)[0]==4 and trial(314)[0]==5
    assert [i for i in range(501) if trial(i)[0]>=5]==list(range(314,388))
    for split in (250,310,312,320,325,330,335,340,350,352,360):
        print('A starts in cents',split)
        show(trial(split))
    for cutoff in (10340,10540,10640,10740):
        for gap in (42,72,86,100):
            runs=[trial(x,gap,cutoff)[0] for x in range(501)]
            best=max(runs)
            print('cutoff gap best winning A splits unpaid 5+ runs',cutoff,gap,
                  best,[i for i,r in enumerate(runs) if r==best],
                  runs.count(-1),sum(r>=5 for r in runs))
    print('post opening continuous candidates on the whole spacing grid')
    print([d for d in range(40,111) if trial(330,d)[0]>=5])
