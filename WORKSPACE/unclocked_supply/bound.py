"""Propagate joint probabilities. The hub's departure probability is fixed here."""
from math import comb
import numpy as np

def pair(h,g,hub,steps=48):
    # s=0,1 arrives now at endpoint 0,1. s=2,3 arrives there next step.
    # For a private link endpoint 1 denotes the hub.
    n=h+1
    p=np.zeros((4,4,4,n,n))
    p[:2,:2,:2,0,0]=1/8
    def release(arrivals):
        mat=np.zeros((n,n))
        for b in range(n):
            for y in range(b+1):
                mat[b,min(h,y+arrivals)]+=comb(b,y)*(1-1/h)**y*(1/h)**(b-y)
        assert np.allclose(mat.sum(1),1)
        return mat
    R=list(map(release,range(3)))
    risk=.1+g*np.arange(n)/h
    def options(s,f):
        if s>=2:return [(s-2,1.)]
        return [(1-s,1-f),(3-s,f)]
    # Precompute all short transitions on the three feeds.
    trans=[]
    for z,x,y in np.ndindex(4,4,4):
        moves=[]
        for zz,w in options(z,risk[:,None] if z==0 else risk[None,:]):
            for xx,v in options(x,risk[:,None] if x==0 else hub):
                for yy,u in options(y,risk[None,:] if y==0 else hub):
                    moves.append(((zz,xx,yy),w*v*u))
        trans.append(((z,x,y),R[(x==0)+(z==0)].T,R[(y==0)+(z==1)],moves))
    for _ in range(steps):
        a=np.zeros_like(p)
        for state,L,B,moves in trans:
            after=L@p[state]@B
            for new,w in moves:a[new]+=after*w
        assert abs(a.sum()-1)<1e-11
        p=a
    joint=p.sum(0).transpose(0,2,1,3).reshape(4*n,4*n)
    assert np.max(abs(joint-joint.T))<1e-12
    return joint

def score(p):
    # Competing hypotheses AB CD versus AD CB, equal priors.
    # Sum max likelihoods directly, in batches to avoid a large 4-D allocation.
    s=0
    for row in p:
        q=row[:,None,None]*p[None,:,:] # b,c,d
        s+=np.maximum(q,q.transpose(2,1,0)).sum()
    return .5*s

def two(p):
    t=p.sum(0)
    return .5*np.maximum(p,np.outer(t,t)).sum()
print('H gain hub_slow two_pools four_pools four_legs four_both')
for gain,hub in [(0,.1),(.8,.1),(.8,.5),(.8,.9)]:
    for h in [1,2,4,8,16]:
        p=pair(h,gain,hub)
        r=p.reshape(4,h+1,4,h+1)
        pools=r.sum(axis=(0,2))
        legs=r.sum(axis=(1,3))
        values=[two(pools),score(pools),score(legs),score(p)]
        assert max(values)<=values[-1]+1e-10 and min(values)>.499999
        if not gain:assert abs(values[2]-.5)<1e-10
        print(h,gain,hub,*['%.8f'%s for s in values])
