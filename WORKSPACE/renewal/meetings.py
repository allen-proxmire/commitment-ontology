"""Reciprocal passage with a funded half-quantum at either end. No net export."""
from fractions import Fraction
from itertools import product
from statistics import mean

def beats(a,b,offset,t):
    # A completion carries any overshoot. No random trials.
    return ((t+1)*a+offset)//b - (t*a+offset)//b

def exchanges(a,b,i,j,wait):
    # Each end saves unused completions. Equal rates differ in count by at most one.
    x,y=0,1
    pending=[0,0]
    events=[]
    for t in range(3*b):
        for h,phase in enumerate((i,j)):
            pending[h] += bool(beats(a,b,phase,t))
        if all(pending):
            x,y=y,x
            events.append(t)
            pending=[k-1 for k in pending]
            assert max(pending)<=1
        if not wait:
            pending=[0,0]
        assert sorted((x,y))==[0,1]
    return Fraction(sum(t>=b for t in events),2*b)

def transit(a,b,wait):
    # Exact propagation over all independent *site* phases by dynamic programming.
    # The phase at the arrival site is shared with the next link.
    schedule={}
    for i,j in product(range(b), repeat=2):
        x=y=0
        open_at=set()
        for t in range(3*b):
            x += bool(beats(a,b,i,t))
            y += bool(beats(a,b,j,t))
            if x and y:
                if t>=b:
                    open_at.add(t%b)
                x-=1
                y-=1
                assert 0<=x<=1 and 0<=y<=1
            if not wait:
                x=y=0
        schedule[i,j]=open_at
    states={(i,0):1 for i in range(b)}
    for _ in range(16):
        nxt={}
        for (i,t),count in states.items():
            for j in range(b):
                opens=schedule[i,j]
                if opens:
                    k=next(z for z in range(t,t+b) if z%b in opens)
                    key=(j,k+1)
                    nxt[key]=nxt.get(key,0)+count
        states=nxt
    successes=sum(states.values())
    return successes/b**17,sum(t*v for (_,t),v in states.items())/successes

if __name__=='__main__':
    print('end rate, hold permission, min/mean/max link rate, fraction reaching 16, mean ticks if reached')
    for a,b in [(4,5),(1,2),(1,3)]:
        for wait in (False,True):
            r=[exchanges(a,b,i,j,wait) for i,j in product(range(b),repeat=2)]
            if not wait:
                assert mean(r)==Fraction(a,b)**2
            success,t=transit(a,b,wait)
            if wait:
                assert min(r)==max(r)==Fraction(a,b) and success==1
            print(f'{a}/{b}',wait,*[round(float(v),9) for v in (min(r),mean(r),max(r),success,t)])
