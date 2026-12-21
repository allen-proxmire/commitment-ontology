"""Kinematics of temporary local marks. c=1. No assumed CO boost law."""
from math import sqrt


def intervals(v):
    gamma=1/sqrt(1-v*v)
    return [(gamma*(t-v*x),gamma*(t+1-v*x)) for x,t in [(0,0),(4,2)]]


def overlap(v):
    (a,b),(c,d)=intervals(v)
    return max(0,min(b,d)-max(a,c))


def reports(x):
    # Receiver at rest at x collects each change at light speed.
    return [(t+abs(x-y),t+1+abs(x-y)) for y,t in [(0,0),(4,2)]]


if __name__=='__main__':
    print('speed, A interval, B interval, overlap duration, peak')
    for i in range(-99,100):
        v=i/100
        assert (overlap(v)>1e-10)==(.25<v<.75)
    for v in (0,.2,.3,.5,.7,.8):
        print(v,*(tuple(round(t,5) for t in ab) for ab in intervals(v)),
              round(overlap(v),5),1+int(overlap(v)>1e-10))
    for x in (0,2,3,4):
        (a,b),(c,d)=reports(x)
        print('receiver at',x,'arrival intervals',(a,b),(c,d),'peak',1+int(max(a,c)<min(b,d)))
