"""One circulating feed, optional cargo. Test the memory on the feed."""
import math
from math import log, exp, pi, cos, sin, ceil
from itertools import combinations
from paths import np
from reserve import trial

def step(z,r0,lmid,r1,k,T):
    # Three endpoint encounters. Arbitrary positive reference cancels.
    ref=1.3
    z+=k*T*.5*log(r0/ref)
    z-=k*T*log(lmid/ref)
    z+=k*T*.5*log(r1/ref)
    return z

def exchange(r,l,k=2,T=.05,n=300):
    total=r+l+1
    z=0.
    events=[]
    for i in range(n):
        assert k*T*abs(log(r/l))<1
        z=step(z,r,l,r,k,T)
        s=int(z>=1)-int(z<=-1)
        if s:
            z-=s
            assert (r if s==1 else l)>1
            # A reverse launch is authorized at the left end on the next
            # visit. Use frozen comparisons between settled exchange epochs.
            if s>0:
                r-=1
            else:
                l-=1
            assert abs(r+l+1+1-total)<1e-12
            if s>0:
                l+=1
            else:
                r+=1
            assert abs(r+l+1-total)<1e-12 and min(r,l)>0
            events.append((i+1,s,round(r,4),round(l,4)))
    return events

def delaytest():
    k=2
    for T in (.2,.1,.05,.025):
        n=ceil(1/(T*k*log(1.45/.65)))
        h=exchange(1.45,.65,k,T,n)
        assert h[0][:2]==(n,1)
        print('period, first dispatch time, continuous benchmark',T,round(n*T,8),round(1/(k*log(1.45/.65)),9))
    r=exchange(1.95,1.15)
    assert all(x[1]!=y[1] for x,y in zip(r,r[1:]))
    print('closed first 6 exchanges, settled comparisons only',r[:6])
    for T in (1.,.5,.25,.125):
        def sweep(a):
            P=lambda t: 2*exp(.25*cos(2*pi*t+a))
            return sum(step(0,P(j*T),P((j+.5)*T),P((j+1)*T),1,T) for j in range(round(2/T)))
        print('common oscillation, period of shuttle, net trial progress for two offsets, exact',T,
              *[round(sweep(a),9)+0. for a in (0,pi)],0)
    # Smooth simultaneous changes of both endpoints, known exact net integral.
    for N in (4,8,16,32):
        T=1/N
        R=lambda t:2*exp(.3*t*t)
        L=lambda t:2*exp(.2*t*t)
        estimate=sum(step(0,R(j*T),L((j+.5)*T),R((j+1)*T),1,T) for j in range(N))
        error=estimate-.1/3
        assert abs(error-T*T/15)<1e-12
        print('quadratic log stocks, laps, error',N,round(error,10))

def distinguish(M):
    # Read at complete laps, before the next kick. Units are 1/M.
    states=range(1-M,M)
    checks=0
    for x,y in combinations(states,2):
        d=1 if y>0 else -1
        tx=M-d*x
        ty=M-d*y
        assert tx!=ty and min(tx,ty)<M+1
        checks+=1
    print('resolution, distinguishable states, pairs checked',M,len(states),checks)

def wave():
    a,b=[trial(phases=(x,.125,.125,.125))[2][5] for x in (.125,.875)]
    # Equal-amplitude two-mode carrier with relative phase pi*z.
    va,vb=[np.array([1,np.exp(1j*pi*z)])/np.sqrt(2) for z in (a,b)]
    assert abs(abs(np.vdot(va,vb))-cos(pi*(a-b)/2))<1e-12
    print('reserve progress, overlap and best equal-prior success',
          *[round(x,10) for x in (a,b,abs(np.vdot(va,vb)),.5+.5*abs(sin(pi*(a-b)/2)))])
    print('one-cycle phase aliases +.25 and -.75, positive drive=1, dispatch times',.75,1.75)
    assert abs(np.exp(2j*pi*.25)-np.exp(-2j*pi*.75))<1e-12

if __name__=='__main__':
    delaytest()
    for M in (2,10,100,1000):
        distinguish(M)
    wave()

def paired():
    # At time j/2 two feeds sample simultaneously. They meet a quarter
    # period later and combine opposite signed local marks. Count only
    # the first trigger, before it changes the imposed inputs.
    high=2*exp(.25)
    low=2*exp(-.25)
    trace=[]
    for name in ('static gradient','equal oscillation'):
        seen=[]
        first=None
        score=0.
        for j in range(4):
            r,l=(high,low) if name=='static gradient' else (high,high) if j%2==0 else (low,low)
            seen.append(r if j%2==0 else l)
            score+=.5*(log(r)-log(l))
            if score>=1-1e-12 and first is None:
                first=(j+1)/2
        trace.append(seen)
        print(name,'paired midpoint score, first end-of-interval authorization, 4 half-lap samples',round(score,9),first)
    assert trace[0]==trace[1]
    print('single feed sees identical samples',*[round(x,8) for x in trace[0]])
    # Budget for one and two dedicated circulating units, same total.
    for m in (1,2):
        print('feeds, whole cargo units simultaneously affordable with total 3.5 and one protected free unit',m,
              math.floor(3.5-1-m))

if __name__=='__main__':
    paired()
