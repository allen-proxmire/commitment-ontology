"""Free C6 beat -> conserved discrete source -> linear field -> P1 ledger."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'relation_variation'))
from relation_variation import analytic,spinors,hsymbol


def vertex(a,b,m):
    # Spin average in a fixed two-spinor frame. Momenta along x.
    a,b=[np.array([k,0.,0.]) for k in (a,b)]
    u,e=spinors(a,m)
    v,f=spinors(b,m)
    H,J,S,*_=analytic(a,b,m)
    def val(mat):
        return np.trace(u.conj().T@mat@v)/2
    assert np.max(abs(hsymbol(b,m)@v-f*v))<1e-12
    rho=val(H)
    j=np.array([val(z) for z in J])
    s=np.array([[val(S[i,k]) for k in range(3)] for i in range(3)])
    w=f-e
    q=b-a
    k=2*np.sin(q/2)
    assert np.max(abs(s-s.T))<1e-12
    assert abs(w*rho-k@j)<1e-12 and np.max(abs(w*j-s@k))<1e-12
    # J at half time steps, rho and S at integer time steps.
    a0=np.sinc(w/(2*np.pi))
    om=2*np.sin(w/2)
    j*=a0
    s*=a0*a0
    assert abs(om*rho-k@j)<1e-12 and np.max(abs(om*j-s@k))<1e-12
    assert np.max(abs(s[1:]))<1e-12 and np.max(abs(j[1:]))<1e-12
    return rho.real,j[0].real,s[0,0].real,w


def run(n=64,m=.3,p0=8.,momenta=(1,3),strength=1.e-5,T=800,supply=True):
    a,b=2*np.pi*np.array(momenta)/n
    q=b-a
    r,j,s,w=vertex(a,b,m)
    aa,bb=vertex(a,a,m),vertex(b,b,m)
    # Positive mass shell. Two-step C6 subdivision is inside the
    # stated phase window and composes to one unit of evolution.
    assert .5*(3+m)<np.pi
    base=np.mean([aa[0]+aa[2],bb[0]+bb[2]])
    meanE=np.mean([aa[0],bb[0]])
    mix=.8
    # Equal diagonal weights and 80% coherence between momenta.
    d0=strength*base
    replacement=d0 if supply else 0.
    d1=strength*mix*(r+s)
    assert base>mix*abs(r+s) and meanE>mix*abs(r)
    L=4*np.sin(q/2)**2
    om=2*np.sin(w/2)
    assert L>om**2
    amp=d1/(L-om**2)
    def phase(t):
        return q*np.arange(n)-w*t
    def field(t):
        return 2*amp+amp*np.cos(phase(t))
    def lap(x):
        return 2*x-np.roll(x,1)-np.roll(x,-1)
    # Particular travelling solution without a free incoming wave.
    prev,U=field(-1),field(0)
    P=np.full(n,p0,dtype=float)
    record=np.zeros(n)
    signed=[]
    for t in range(T):
        d=d0+d1*np.cos(phase(t))
        x=np.log(P/p0)
        du=np.roll(U,-1)-U
        jnet=du+x-np.roll(x,-1)
        signed.append(np.stack([du,jnet]))
        P+=-jnet+np.roll(jnet,1)-d+replacement
        record+=d
        assert min(P)>0 and min(d)>0
        assert abs((P-p0).sum()+record.sum()-n*(t+1)*replacement)<1.e-9
        # Exact analytic mode for subsequent ticks avoids secular drift
        # of the unsourced constant and alternating roots.
        assert np.max(abs(2*U-prev-lap(U)+d-d0-field(t+1)))<1.e-12
        prev,U=U,field(t+1)
    v=np.array(signed)/(amp*2*np.sin(q/2))
    window=v[T//2:]
    reverse=window[:,0]*window[:,1]<0
    idx=np.argmax(np.where(reverse,np.minimum(abs(window[:,0]),abs(window[:,1])),0))
    t,i=np.unravel_index(idx,reverse.shape)
    transfer=1-om**2/(L+p0*(np.exp(-1j*w)-1))
    prediction=abs(np.angle(transfer))/np.pi
    assert reverse.any()
    return dict(mode=(q,w,r,j,s),draw=(d0,d1),amp=amp,measured=reverse.mean(),
                predicted=prediction,example=(t+T//2,i,*window[t,:,i]),trace=v)


if __name__=='__main__':
    for m,ks in ((.3,(1,3)),(.3,(0,2)),(.3,(1,5)),(.6,(2,4))):
        z=run(m=m,momenta=ks)
        print('modes',ks,'mass',m,'q omega rho J S',np.round(z['mode'],9))
        print('draw mean, amplitude, field amplitude',*['%.8g'%x for x in (*z['draw'],z['amp'])])
        print('reverse fraction measured, linear phase estimate %.7f %.7f'%(z['measured'],z['predicted']))
        print('tick, edge, normalized dU, normalized J',*z['example'][:2],*np.round(z['example'][2:],8))
    print('no replacement, reverse fraction',run(supply=False)['measured'])
    for p0 in (8,16,32):
        z=run(p0=p0,strength=1.e-7)
        print('smaller input, stock',p0,'reverse fraction %.8f'%z['measured'])
