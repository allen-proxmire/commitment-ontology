"""Can the entire final wave recover a single weighted clock?
Two imposed phase reversals on R. No position readout or path register.
"""
from model import run,base,times,gain,a,b
from motion import ring,B,R,M,TA
from math import cos,sin,pi
import numpy as np
from scipy.linalg import expm

W=ring(TA)
Z=np.diag([1.]*4+[-1.]*4)

def evolve(start,n,theta):
    op=np.eye(8)
    psi=np.zeros(8,complex)
    psi[0],psi[4]=cos(theta),1j*sin(theta)
    if start==0:
        op=Z@op
    weights=[]
    ops=[]
    for t in range(1,14):
        op=W@op
        if t in (start,start+n):
            op=Z@op
        p=float(np.linalg.norm((op@psi)[:4])**2)
        u=t-2*min(n,max(0,t-start))
        assert abs(p-cos(theta+u*R*TA)**2)<1e-13
        weights.append(min(1.,max(0.,p)))
        ops.append(op)
    return ops,weights

def earned(p):
    return np.cumsum([x*float(l)+(1-x)*float(r)
                      for x,(l,r) in zip(p,gain+[(a,b)]*2)])

def replay(weights,setup=base):
    # Feed the actual event solver one L sample per beat with a time-varying
    # weight on L. The original scalar weight expression is p*fL+(1-p)*fR.
    class Sequence:
        def __init__(self):
            self.i=0
        def __le__(self,v):
            return max(weights)<=v
        def __ge__(self,v):
            return min(weights)>=v
        def __mul__(self,x):
            return weights[self.i]*x
        def __rsub__(self,x):
            self.i+=1
            return x-weights[self.i-1]
    s=Sequence()
    y=run('L'*len(weights),setup,weight=s,detail=True)
    assert s.i==len(weights)
    for p,((l,r),v) in zip(weights,y['samples'],strict=True):
        assert abs(v-(p*l/(1+l)+(1-p)*r/(1+r)))<1e-13
    return y

if __name__=='__main__':
    for start,n,theta in [(1,3,7*pi/24),(0,5,0.)]:
        print('starting angle, reversed steps',theta,n)
        runs=[]
        for j in (start,start+1):
            ops,p=evolve(j,n,theta)
            x=earned(p)
            t=int(np.flatnonzero(x>=4)[0]+1)
            y=replay(p[:10])
            assert np.allclose(np.array(times(y))/TA,[2,4,6,t])
            assert y['count']==(4,1)
            assert all(abs(x[i]-u[11]-u[9])<1e-9 for i,u in
                       enumerate(row for row in y['log'] if row[1]=='beat-A') if i<t)
            assert abs(x[7]-4)>.001
            runs.append((ops,p,y))
            print('pulses',j,j+n,'P(L) through eight',[round(z,6) for z in p[:8]])
            print('carry at six, total at eight, fourth payment beat',round(x[5]-3,9),round(x[7],9),t)
        (U,u,L),(V,v,H)=runs
        assert max(np.linalg.norm(U[i]-V[i]) for i in range(5,13))<1e-13
        assert np.allclose(u[5:],v[5:]) and times(L)!=times(H)
        logs=[[row[:11]+row[12:] for row in y['log'] if row[0]<=round(7*TA,10)] for y in (L,H)]
        assert logs[0]==logs[1]
        if n==3:
            assert np.linalg.norm(U[5]-np.kron(np.eye(2),expm(-6j*TA*(M+R)*B)))<1e-13
            vals=[]
            for d in range(-10,11):
                due=[]
                for j in (1,2):
                    _,p=evolve(j,n,theta+d*pi/1800)
                    due.append(int(np.flatnonzero(earned(p)>=4)[0]+1))
                vals.append(due)
            print('input offsets in tenths of degree from -10 to 10, splits',sum(i!=j for i,j in vals))
        print('all spinor propagators equal within 1e-13 from six onward, supplies identical through seven')
        print('B carries after B beat four',round(L['carry'][1],9),round(H['carry'][1],9))
        if n==5:
            from dataclasses import replace
            feed=replace(base,feed=((7.7,0,1.),(7.7,0,1.)))
            for j,p in enumerate([u,v]):
                z=replay(p,feed)
                assert z['count']==(5,2-j)
                print('B progress before funding',round(next(row[12] for row in z['log'] if row[1]=='beat-B' and row[0]>7.7),9))
                print('two new units at L at 7.7, counts through A beat thirteen',z['count'],times(z,'B'))
