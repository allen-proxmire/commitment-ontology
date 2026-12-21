"""Supply test on the earlier repeating masses 4 and 16. Units of one paired flight."""
from math import hypot, floor, log
from scipy.integrate import quad
from scipy.optimize import brentq
from collections import defaultdict

def draw(m,t):
    # Integrated endpoint plus half the light, from the old constant-pull orbit.
    n=floor(t)
    q=1-2*(t-n)
    return .01*(n*hypot(m,1)+(hypot(m,1)-q*hypot(m,q))/2+2*t)

def until(m,spare):
    if spare<=0:return 0.
    return brentq(lambda t:draw(m,t)-spare,0,100.)

def optimum(a=2.,q=1.,delay=1):
    # Any terminal net count must leave these two upper limits.
    # For these starts only the right side could need a net delivery.
    b=4-a
    base=until(16,b-.5)
    assert base<=until(4,a-.5)
    candidates=[(min(until(4,a-.5-k*q),until(16,b-.5+k*q)),k)
                for k in range(floor((a-.5)/q)+1)]
    if delay>=base: return base,0
    return max(candidates)

def plan(a,delay,kappa=1.,q=1.,first=None):
    # Net integrated P1 is rounded toward zero at each completed flight.
    # Actual dispatch uses the integer remainder. Credits due now precede dispatch.
    # An infeasible request expires. Negative signs mean transfer to the left.
    A=a; B=4-a; pending=defaultdict(float); carry=0.; sent=[]
    for t in range(30):
        d=pending.pop(t,0.)
        A+=max(-d,0.); B+=max(d,0.)
        u=A-draw(4,t); v=B-draw(16,t)
        assert min(u,v)>.5
        req=0.
        if first is not None:
            if t==0:req=first*q
        elif abs(carry)>=q:
            req=int(carry/q)*q
            carry-=req
        if (req>0 and u-req>.5) or (req<0 and v+req>.5):
            A-=max(req,0.); B-=max(-req,0.)
            if delay:pending[t+delay]+=req
            else:A+=max(-req,0.); B+=max(req,0.)
            sent.append((t,req))
        assert abs(A+B+sum(map(abs,pending.values()))-4.)<1e-11
        end=min(until(4,A-.5),until(16,B-.5))
        if end<=t+1:
            return end,A-draw(4,end),B-draw(16,end),sum(map(abs,pending.values())),sent
        if first is None:
            carry+=kappa*quad(lambda s:log((A-draw(4,s))/(B-draw(16,s))),t,t+1)[0]
    raise AssertionError

def main():
    budget=brentq(lambda t:draw(4,t)+draw(16,t)-3,0,30)
    print('pooled time limit',budget,'ideal initial A with one preplanned packet',.5+draw(4,budget)+1)
    print('optimal schedule. initial left, packet, delay, cutoff, packets, units unspent')
    for a in (2.,2.5,.5+draw(4,budget)+1):
        for q in ((1.,.5,.25,.125,.0625,.03125) if a==2. else (1.,)):
            for delay in ((0,1,5,6) if a==2.5 else (1,)):
                t,k=optimum(a,q,delay)
                r=plan(a,delay,q=q,first=k)
                assert abs(t-r[0])<1.e-9 and t<=budget+1.e-10
                print(round(a,8),q,delay,round(t,8),k,round(sum(r[1:4]),8))
    print('accumulated P1 attempts. A, delay, stop, left, right, in transit, departures (time, signed amount)')
    for a in (2.,2.5):
        for delay in (0,1,2,3,4,5,6):
            r=plan(a,delay)
            assert r[0]<=optimum(a,1.,delay)[0]+1.e-10
            print(a,delay,*(round(v,7) for v in r[:4]),r[4])
    print('fixed one transfer at time 0, initial left 2.5')
    for d in (1,5,6):
        print(d,*plan(2.5,d,first=1))
    print('threshold time at 2.5/1.5',until(16,1.))
    print('equal start, donor time with one sent, receiver time without help',until(4,.5),until(16,1.5))
if __name__=='__main__':main()
