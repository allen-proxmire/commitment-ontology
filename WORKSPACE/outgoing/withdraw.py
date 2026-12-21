"""Equal-time comparison for the receiver only. Amounts in .0001."""
from outbound import run

def receiver(stop, cue=None, veto=None, accept=None, cost=0, maintain=True):
    # The canceled and silent controls keep the same standby policy.
    # 'tag' denotes a conditional choice of destination, never a duplicate
    # carrier. At the deadline a simultaneous veto has priority.
    ready,locked,moving,record,tag=14800,10200,0,0,0
    pending=None
    for t in range(stop+1):
        if t:
            charge=1+int(locked>0 and (maintain or tag==1))
            ready-=charge
            record+=charge
        if t==cue:
            tag=1
            ready-=cost
            record+=cost
        if t==veto and pending is None:
            tag=0
        if t==accept and tag:
            pending=t+2
        if t==pending:
            moving=10000
            record+=200
            locked=0
            tag=0
        if t==120 and pending is None:
            ready+=locked
            locked=0
            tag=0
        assert ready+locked+moving+record==25000 and ready>=0
    return ready,locked,moving,record,tag


if __name__=='__main__':
    print('B only, silent vs canceled at .90, measured at 1.20')
    for maintain,cost in ((True,0),(True,10),(False,0)):
        silent=receiver(120,maintain=maintain)
        canceled=receiver(120,69,90,98,cost,maintain)
        print(maintain,cost,silent,canceled,'extra record',canceled[3]-silent[3])
    baseline=receiver(120)
    for t in range(69,99):
        assert receiver(120,69,t,98)==baseline
    # Authorizing earlier sacrifices a wider range of withdrawal times.
    # Compare at 1.00 (before any new landing is processed).
    print('authorize dispatch vetoes honored among 69..100 continuous if completed')
    for a in (69,80,90,98,99,100):
        honors=sum(receiver(120,69,t,a)==baseline for t in range(69,101))
        n=run(fire=a+2)[0]
        print(a,a+2,honors,n if a+2<=100 else 1)
    print('authorization .98; state at 1.00 with different veto arrival times')
    for v in (90,98,99,100,None):
        print(v,receiver(100,69,v,98))
    # Early funding with outgoing signal vs physical release only at landing.
    assert receiver(100,69,98,98)==receiver(100)
    assert receiver(100,69,99,98)[2]==10000
