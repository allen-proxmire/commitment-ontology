"""Finite feed, turn time and replenishment from one closed supply.
A time step equals one crossing. All endpoint, ray and receipt debits are explicit.
"""
from math import hypot
from functools import lru_cache

def solve(init=(2.,2.),hold=1,extra=True,ray=.02,turn=.01,running=True,details=False):
    demand=tuple(.01*hypot(m,1) if running else 0. for m in (4,16))
    assert ray+turn+sum(demand)>0
    actions=[(1,0),(0,1)]
    if extra:actions.extend([(2,0),(0,2),(1,1)])
    def stocks(t,l,r):
        return (init[0]+r-l-t*demand[0]-l*ray-r*turn,
                init[1]+l-r-t*demand[1]-r*ray-l*turn)
    @lru_cache(None)
    def best(t,l,r,queue):
        A,B=stocks(t,l,r)
        # queue holds the last 'hold' arrival batches, not available at dispatch.
        u=A-sum(x[1] for x in queue)
        v=B-sum(x[0] for x in queue)
        choices=[(0,0,())]
        for a,b in actions:
            # Before credits old holds cannot fund this slot's demand.
            # Reserve also the receiving fee to leave each new whole packet intact.
            if u+1e-11<a*(1+ray)+demand[0]+b*turn:continue
            if v+1e-11<b*(1+ray)+demand[1]+a*turn:continue
            z=(queue+((a,b),))[-hold:] if hold else ()
            duration,volume,seq=best(t+1,l+a,r+b,z)
            choices.append((1+duration,volume+a+b,((a,b),)+seq))
        return max(choices,key=lambda row:(row[0],-row[1]))
    t,total,seq=best(0,0,0,())
    A,B=init; paid=0.; crossing=0; locked=[]
    for i,(a,b) in enumerate(seq):
        assert a+b>=1 and a+b<=1+extra
        assert min(A-a*(1+ray)-demand[0]-b*turn,B-b*(1+ray)-demand[1]-a*turn)>=-1.e-10
        A-=a*(1+ray)+demand[0]+b*turn
        B-=b*(1+ray)+demand[1]+a*turn
        paid+=sum(demand)+(a+b)*(ray+turn)
        crossing+=a+b
        assert abs(A+B+sum(sum(z) for z in locked)+paid+a+b-sum(init))<1.e-9
        locked.append((b,a))
        if len(locked)>hold:
            left,right=locked.pop(0);A+=left;B+=right
        if details: print('slot, send left/right, usable left/right after, locked, record',
                         i+1,a,b,round(A,6),round(B,6),sum(map(sum,locked)),round(paid,6))
    assert abs(paid+A+B+sum(map(sum,locked))-sum(init))<1.e-9 and crossing==total
    return (t,total,round(sum(init)-paid,7),
            ' '.join({(1,0):'L',(0,1):'R',(1,1):'LR',(2,0):'LL',(0,2):'RR'}[s] for s in seq))

def main():
    for init in [(2.,2.),(1.5,2.5),(2.5,1.5),(3.,3.),(4.,4.)]:
        for hold in (0,1,2,3):
            a=solve(init,hold,False); b=solve(init,hold,True)
            assert b[0]>=a[0]
            print('start, hold, max slots with one departure, with extra, total packets, unspent, example (sender)',
                  init,hold,a[0],*b)
    print('base one-slot hold, full trace')
    solve(details=True)
    print('equal start, endpoint activity, ray cost, turn cost, hold 0..3 durations')
    for running,ray,turn in [(True,0.,0.),(True,.02,0.),(True,.02,.01),(True,.02,.05),(False,.02,.01)]:
        print(running,ray,turn,[solve((2.,2.),d,True,ray,turn,running)[0] for d in range(4)])
    # Each of N reusable whole units can cover at most one slot per 1+h.
    for h in range(5):
        seq=[i%(1+h) for i in range(12*(1+h))]
        assert all(seq[t] not in seq[max(0,t-h):t] for t in range(len(seq)))
        print('minimum reusable whole units for unlimited duty ignoring draw',h,1+h)
    improved=0
    for i in range(4,17):
        for j in range(4,17):
            for h in (0,1,2):
                a=solve((i/4,j/4),h,False)
                b=solve((i/4,j/4),h,True)
                improved+=int(b[0]>a[0])
    print('extra cargo extended survival in',improved,'of',13*13*3,'additional grid tests')
if __name__=='__main__':main()
