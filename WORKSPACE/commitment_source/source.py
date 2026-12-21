"""Conditional static scalar source and a local relaxation check. Dimensionless trials."""
import numpy as np
from scipy.fft import dstn,idstn
from scipy.optimize import brentq

def green(n,index):
    # L=6I-adjacency on interior with zero deficit at the boundary.
    v=2-2*np.cos(np.pi*np.arange(1,n+1)/(n+1))
    lam=v[:,None,None]+v[None,:,None]+v[None,None,:]
    f=np.zeros((n,)*3); f[index]=1.
    g=idstn(dstn(f,type=1,norm='ortho')/lam,type=1,norm='ortho')
    assert np.max(abs(lap(g)-f))<2.e-14 and g.min()>0
    return g

def lap(u,closed=False):
    z=np.pad(u,1,mode='edge' if closed else 'constant')
    return 6*u-(z[2:,1:-1,1:-1]+z[:-2,1:-1,1:-1]+z[1:-1,2:,1:-1]+
                z[1:-1,:-2,1:-1]+z[1:-1,1:-1,2:]+z[1:-1,1:-1,:-2])

def field(q,G,sites,feedback):
    q=np.array(q,float)
    g=np.array([[z[a] for z in G] for a in sites])
    # q = rate times cost at unit clock factor. Optional local factor exp(-U).
    d=q.copy()
    for i in range(100):
        new=q*np.exp(-g@d) if feedback else q
        if max(abs(d-new))<1e-15: break
        d=new
    else: raise AssertionError
    u=d[0]*G[0]+d[1]*G[1]
    sink=np.zeros_like(u)
    for j,a in enumerate(sites): sink[a]=d[j]
    assert np.max(abs(lap(u)-sink))<1.e-13
    assert abs(lap(u).sum()-d.sum())<1.e-11
    assert min(d)>=0
    return u,d

def static():
    n=31; L=(12,15,15); R=(18,15,15); probes=[(15,15,15),(15,21,15),(15,26,15)]
    G=[green(n,L),green(n,R)]
    print('diagonal, cross and symmetric probe responses to a unit sink',G[0][L],G[0][R],*[G[0][p] for p in probes])
    print('feedback, nominal strength, actual single / split, relative split excess percent, far probe gap')
    for f in (False,True):
        for q in (.001,.01,.05,.2,.5):
            l,dl=field([q,0],G,[L,R],f)
            r,dr=field([0,q],G,[L,R],f)
            s,ds=field([q/2,q/2],G,[L,R],f)
            for a in probes:
                assert abs(l[a]-r[a])<1e-14
                assert np.isclose(s[a]/l[a],ds.sum()/dl.sum())
            for d,c in [(dl,G[0][L]),(ds,(G[0][L]+G[0][R])/2)]:
                ref=brentq(lambda z:z-q*np.exp(-c*z*int(f)),0,q)
                assert np.isclose(ref,d.sum())
            if f: assert ds.sum()>dl.sum()
            else: assert np.allclose(s,(l+r)/2)
            print(f,q,*[f'{x:.10g}' for x in (dl.sum(),ds.sum(),100*(ds.sum()/dl.sum()-1),s[probes[-1]]-l[probes[-1]])])
    q=.2
    # Two resolved sources with no retuning. Compare to two copies of the single-source result.
    one,d=field([q,0],G,[L,R],True)
    two,d2=field([q,q],G,[L,R],True)
    print('two independent nominal sources, ratio to naive superposition',d2.sum()/(2*d.sum()))
    assert d2.sum()<2*d.sum()
    # Nondisturbing reference for wave interference; no gravitational reader built in.
    B=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    Z=np.eye(2); X=B.T
    assert np.allclose(Z.T@Z/2,X.T@X/2)
    for v in X:
        probs=abs(B@v)**2
        pre=abs(v)**2
        assert np.allclose(abs(B@(-v))**2,probs)
        assert np.allclose(abs(-v)**2,pre)
        assert np.allclose(pre,[.5,.5])
        print('before meeting, output probabilities',np.round(pre,8),np.round(probs,8))
    for f in (False,True):
        uL,_=field([q,0],G,[L,R],f)
        uR,_=field([0,q],G,[L,R],f)
        uS,_=field([q/2,q/2],G,[L,R],f)
        p=probes[0]; z=(uL+uR)/2
        # Two fresh independent location draws in one unchanged pure component.
        # Each supplies one half of the nominal weight over the sampling interval.
        gap=.5*(uS[p]-z[p])
        print('two-draw X minus Z midpoint gap',f,gap,'relative percent',100*gap/z[p])
        # Even fixed rate makes the full distribution readable off the symmetry plane.
        y=(13,15,15)
        vz=(uL[y]-uR[y])**2/4
        vx=vz/2+(z[y]-uS[y])**2/4
        if not f: assert np.isclose(vx/vz,.5)
        print('side variance ratio X/Z',vx/vz)
        # Use only the same unconditioned input, with no inaccessible outcome label.
        def common(states):
            weights=np.diag(states.T@states/2)
            return field(q*weights,G,[L,R],f)[0]
        assert np.allclose(common(X),common(Z),atol=1e-14)
        # Per-draw fields computed separately, then averaged, give equal mean.
        assert abs(.25*uL[p]+.5*z[p]+.25*uR[p]-z[p])<1e-14
    # Diagnostic weak path reader at an existing engagement, no added readout in CO.
    for eta in (0.,.5,.8,1.):
        K=[np.diag(np.sqrt([(1+i*eta)/2,(1-i*eta)/2])) for i in (1.,-1.)]
        rho=sum(np.outer(a@X[0],a@X[0]) for a in K)
        vis=2*rho[0,1]
        assert np.isclose(vis,np.sqrt(1-eta**2))
        print('path bias and surviving contrast',eta,round(vis,9))
        # Apply each outcome to the same local mixed input before computing
        # the field. The state of the probe depends on this record alone.
        def output(states):
            rho=states.T@states/2
            rows=[]
            for a in K:
                tmp=a@rho@a.T
                prob=np.trace(tmp)
                weights=np.diag(tmp)/prob
                u,d=field(q*weights,G,[L,R],True)
                rows.append([prob,u[probes[0]],u[13,15,15],sum(d)])
            return np.array(rows)
        ox=output(X); oz=output(Z)
        assert np.allclose(ox,oz,atol=1.e-13,rtol=0.)
        print('conditional midpoint, side gap between outcomes, max X-Z discrepancy',
              round(ox[0,1],9),round(ox[0,2]-ox[1,2],9),round(abs(ox-oz).max(),12))

def relax():
    # Explicit scalar comparison; F=1 at a surrounding boundary or no external flux.
    n=13; L=(4,6,6); R=(8,6,6); p=(6,6,6); y=(2,6,6)
    dt=.10; q=.2
    G=[green(n,L),green(n,R)]
    init,_=field([q/2,q/2],G,[L,R],True)
    final,_=field([q,0],G,[L,R],True)
    F0=np.exp(-init)
    # Switch nominal activity; no move of a mass or stress tensor is modeled.
    for closed in (False,True):
        F=F0.copy(); record=0.; incoming=0.; first=None
        for t in range(1,1201):
            u=-np.log(F)
            inflow=lap(u,closed)
            debit=q*F[L]
            incoming+=dt*inflow.sum()
            F+=dt*inflow
            F[L]-=dt*debit
            record+=dt*debit
            assert F.min()>0
            if first is None and abs(F[y]-F0[y])>1.e-12: first=t
        err=F.sum()+record-incoming-F0.sum()
        assert first==3 and abs(err)<1.e-9
        if not closed: assert np.max(abs(-np.log(F)-final))<1.e-7
        else: assert abs(incoming)<1.e-9
        print('closed, first change two links away, draw, supply, mean F loss, max difference from open solution',
              closed,first,*np.round([record,incoming,(F0-F).mean(),np.max(abs(-np.log(F)-final))],10))
if __name__=='__main__':
    static(); relax()
