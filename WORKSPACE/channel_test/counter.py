"""Joint remaining level, actual photon count and angularly corrected phase."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import ndtr
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'count_echo'))
from echo import model,count,overlap

M=60
G,width,r,v=model(M)
E=np.r_[0.,np.cumsum(G)]
base=dict(skip=.005,dark=.003,eta=.95,recoil=2.,resolution=.30,dark_overlap=.5)
ideal=dict(skip=0.,dark=0.,eta=1.,recoil=0.,resolution=0.,dark_overlap=1.)

def readout(resolution):
    if not resolution:
        return np.eye(M+1)
    b=np.r_[-np.inf,(E[1:]+E[:-1])/2,np.inf]
    L=np.diff(ndtr((b[:,None]-E)/(E[-1]/M*resolution)),axis=0)
    assert np.allclose(L.sum(axis=0),1)
    return L

def histories(d=6.,T=150.,lam=0.,settings=None,weight=True):
    # Three opening coordinates as in the preceding echo. Afterward use
    # triangular states for level reached (j) and emitted count (m).
    opts=base if settings is None else settings
    a,b=opts['skip'],opts['dark']
    if a<0 or b<0 or a+b>1: raise ValueError('branch probabilities')
    # First spontaneous photon always emitted normally. Subsequent
    # branching changes partial widths while holding total rates fixed.
    A=np.array([[0.,0.,-2*v],[0.,-1.,2*v],[v,-v,-.5]])
    rows,cols=np.nonzero(A)
    data=list(A[rows,cols])
    rows,cols=list(rows),list(cols)
    idx=lambda j,m: 3+j*(j-1)//2+m-1
    def add(i,j,x):
        if x:
            rows.append(i);cols.append(j);data.append(x)
    def factors(gaps):
        if not weight:
            return np.ones(len(gaps))
        s=overlap(gaps,d)
        assert s.min()>0
        return ((opts['eta']+(1-opts['eta'])*s)*
                np.exp(-.5*(opts['recoil']*gaps)**2)*s**lam)
    f=factors(G)
    h=factors(G[:-1]+G[1:])
    add(idx(1,1),1,f[0])
    for j in range(1,M):
        c=a if j<M-1 else 0.
        for m in range(1,j+1):
            k=idx(j,m)
            add(k,k,-r[j])
            add(idx(j+1,m+1),k,r[j]*(1-b-c)*f[j])
            if c: add(idx(j+2,m+1),k,r[j]*c*h[j])
            add(idx(j+1,m),k,r[j]*b*(opts['dark_overlap'] if weight else 1.))
    n=idx(M,M)+1
    L=coo_matrix((data,(rows,cols)),shape=(n,n)).tocsr()
    start=np.zeros(n); start[0]=1
    x=expm_multiply(T*L,start)
    joint=np.zeros((M+1,M+1))
    joint[0,0]=sum(x[:2])
    for j in range(1,M+1):
        joint[j,1:j+1]=x[idx(j,1):idx(j,j)+1]
    assert joint.min()>-1.e-12
    if not weight:
        assert abs(joint.sum()-1)<1e-10
    return joint

def data(d=6.,T=150.,lam=0.,settings=None):
    cfg=base if settings is None else settings
    R=readout(cfg['resolution'])
    P=R@histories(d,T,settings=cfg,weight=False)
    H=R@histories(d,T,lam,cfg)
    assert np.max(H-P)<1e-11
    return P,H

if __name__=='__main__':
    q=count(M,150)
    p,h=data(settings=ideal)
    assert np.max(abs(p-np.diag(q)))<1e-11 and np.max(abs(p-h))<1e-11
    print('ideal count discrepancy',np.max(abs(p-np.diag(q))))
    print('case | observed level 50: actual >=50, ordinary contrast, selected contrast')
    for key in ['ideal','skip','dark','eta','recoil','resolution','all','dark_tag','stress']:
        cfg=ideal.copy()
        if key in base:
            cfg[key]=base[key]
            if key=='dark': cfg['dark_overlap']=base['dark_overlap']
        if key=='all': cfg=base
        if key=='dark_tag': cfg=dict(base,dark_overlap=0.)
        if key=='stress': cfg=dict(base,dark=.01,skip=.02,recoil=5.,resolution=.65,eta=.8)
        p,h=data(settings=cfg)
        print(key,*['%.8f'%v for v in (p[50,50:].sum()/p[50].sum(),h[50].sum()/p[50].sum(),
              h[50,:50].sum()/p[50].sum())])
    for d in (6.,18.):
        p,h=data(d)
        print('d',d,'level, fraction, E[m|level], Pr(m>=50), ordinary C, selected C')
        for i in range(47,56):
            z=p[i].sum()
            print(i,*['%.8f'%x for x in (z,p[i]@np.arange(61)/z,p[i,50:].sum()/z,h[i].sum()/z,h[i,:50].sum()/z)])
    print('last-level count distribution check, T=1200')
    p=histories(T=1200,weight=False)
    # Independent recursion when all emissions finish.
    out=np.zeros_like(p)
    out[1,1]=1
    for j in range(1,M):
        a=base['skip'] if j+1<M else 0
        b=base['dark']
        out[j+1]+=out[j]*b+(1-a-b)*np.roll(out[j],1)
        if a: out[j+2]+=a*np.roll(out[j],1)
    print('missing completion, max difference',1-p[-1].sum(),max(abs(out[-1]-p[-1])))
    assert max(abs(out[-1]-p[-1]))<1e-8
