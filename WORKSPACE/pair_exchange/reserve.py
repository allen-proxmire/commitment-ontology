"""One protected moving unit, explicitly funded. Reuse the old paired-flight demand."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'link_cycle'))
from packets import draw,until
from scipy.optimize import brentq

def search(a,b,side,extra=True,latency=1,capacity=1):
    # A shared unit is in flight at t=0, initially headed to side (0=left).
    # It turns immediately on arrival. At integer times supply packets can
    # share its direction up to capacity. Keep all reachable states.
    if not extra: capacity=0
    states={(0,0,(0,)*latency):()}
    best=(0.,(),None)
    for t in range(30):
        nxt={}
        for (la,lb,q),history in states.items():
            # Credits only if deadline has not already passed.
            la+=max(-q[0],0); lb+=max(q[0],0)
            for count in range(capacity+1):
                shift=count if side==1 else -count
                A=a+la-max(shift,0); B=b+lb-max(-shift,0)
                if A<=draw(4,t) or B<=draw(16,t):continue
                queue=q[1:]+(shift,)
                assert abs(1+A+B+sum(map(abs,queue))-4)<1.e-10
                deadline=min(until(4,A),until(16,B))
                hist=history+((t,shift),) if count else history
                if deadline<=t+1:
                    if deadline>best[0]+1.e-10 or (abs(deadline-best[0])<1.e-10 and len(hist)<len(best[1])):
                        best=(deadline,hist,(A-draw(4,deadline),B-draw(16,deadline),sum(map(abs,queue))))
                else:
                    s=(la-max(shift,0),lb-max(-shift,0),queue)
                    if s not in nxt or len(hist)<len(nxt[s]):nxt[s]=hist
        if not nxt:break
        states=nxt;side=1-side
    else:raise AssertionError
    return best

def upper(a,b):
    # Grant immediate delivery of all in-flight cargo.
    return max((min(until(4,a-k),until(16,b+k)),k) for k in range(-3,4))

def main():
    print('fraction of reserve funded by left, usable L/R, upper time and net transfer to right, single lane, extra cargo from left first, extra cargo from right first')
    pool=brentq(lambda t:draw(4,t)+draw(16,t)-3,0,20)
    target=1-draw(4,pool)
    for f in (0.,target,.25,.5,.75,1.):
        a=2-f;b=1+f
        t,k=upper(a,b)
        single=search(a,b,1,False)
        left=search(a,b,1);right=search(a,b,0)
        print(*(round(v,9) for v in (f,a,b,t,k,single[0],left[0],right[0])),left[1],right[1])
        assert abs(t-left[0])<1.e-8 and abs(t-right[0])<1.e-8
    print('reserve fully from right. delay on extra cargo, best life L-to-R first / R-to-L first')
    for d in (1,4,5,6):
        print(d,search(2.,1.,1,latency=d)[0],search(2.,1.,0,latency=d)[0])
    print('single lane, left-funded. cutoff, extra sends, remaining usable endpoint amounts and cargo')
    print(search(1.,2.,1,False))
    print('pooled upper limit, exact shared funding for that limit with one cargo',pool,target)
if __name__=='__main__':main()
