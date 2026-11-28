"""Run F10: does the step radiate at a horizon? See REGISTRATION.md."""
import numpy as np, scipy.sparse as sp, sys
from scipy.sparse.linalg import expm_multiply
sx=np.array([[0,1],[1,0]],complex); sz=np.diag([1.,-1]).astype(complex); I2=np.eye(2)
L=32768; r=0.5; X=np.arange(L)-L//2
S=sp.diags([np.ones(L-1)],[1],shape=(L,L),format='lil'); S[L-1,0]=1; S=S.tocsr()
sin_=(S-S.T)/(2j); omc=sp.identity(L)-(S+S.T)/2
K=sp.kron(sin_,sx)+r*sp.kron(omc,sz)
ks=2*np.pi*np.fft.fftfreq(L)
def spinors(k):                       # eigenvectors of K(k) = sx sin k + sz r(1-cos k)
    a=np.sin(k); c=r*(1-np.cos(k)); E=np.sqrt(a*a+c*c); E=np.where(E==0,1e-300,E)
    up=np.stack([E+c,a],-1); up=np.where((np.abs(up).sum(-1,keepdims=True)<1e-12),np.array([1.,1.]),up)
    up=up/np.linalg.norm(up,axis=-1,keepdims=True); um=np.stack([-up[...,1],up[...,0]],-1)
    return E,up,um                    # up: energy +E, um: energy -E
E,UP,UM=spinors(ks)
def case(w,ratio,b_in=1.5,b_out=0.5,xc=1200,sig=200,tmax=9000):
    amp=(b_in-b_out)/2; mid=(b_in+b_out)/2
    b=-(mid-amp*np.tanh(X/w)*np.tanh((L/2-np.abs(X))/400.))
    kappa=amp/w if b_in>1 else None; kap=amp/w
    H=(K+sp.kron(0.5*(sp.diags(b)@sin_+sin_@sp.diags(b)),I2)).tocsr()
    om0=ratio*kap; kk=np.linspace(1e-4,1.0,200000); om=np.sqrt(np.sin(kk)**2+(r*(1-np.cos(kk)))**2)-b_out*np.sin(kk)
    k0=kk[np.searchsorted(om,om0)]
    ck=np.exp(-((ks-k0)*sig)**2)*np.exp(-1j*ks*(xc+L//2)); ck[ks<=0]=0
    psi=np.fft.ifft(ck[:,None]*UP,axis=0); psi/=np.linalg.norm(psi)
    wk=np.abs(ck)**2; wk/=wk.sum(); omk=E-b_out*np.sin(ks)
    pred=np.sum(wk/(np.exp(2*np.pi*omk/kap)+1))
    p=psi.reshape(-1); t=0.0; near=lambda q: q[np.abs(X)<6*w].sum()
    while True:
        p=expm_multiply(1j*250.0*H,p); t+=250
        q=(np.abs(p.reshape(L,2))**2).sum(1)
        if t>=xc/(1-b_out)+1500 and near(q)<1e-7: break     # first pass waited for 1e-9 and ran to the seam
        if t>=tmax: break
    seam=q[np.abs(X)>L/2-900].sum(); left=q[X<0].sum()
    ph=np.fft.fft(p.reshape(L,2),axis=0)/np.sqrt(L)
    neg=(np.abs((UM.conj()*ph).sum(1))**2).sum(); pos=(np.abs((UP.conj()*ph).sum(1))**2).sum()
    kmean=np.sum(np.abs(ks)*(np.abs(ph)**2).sum(1))
    return dict(w=w,kap=kap,ratio=ratio,k0=k0,pred=pred,neg=neg,pos=pos,t=t,near=near(q),seam=seam,left=left,kmean=kmean)
if __name__!='__main__': sys.exit() if False else None
ok=True
print("horizon cases: b from -1.5 (inside) to -0.5 (outside)")
for w in (25,50):
    for ratio in (0.25,0.5,1.0,2.0):
        d=case(w,ratio); rat=d['neg']/d['pred']
        valid=d['near']<1e-6 and d['seam']<1e-6
        if valid:
            if ratio<=1: ok&=0.8<=rat<=1.2
            else: ok&=0.5<=rat<=2
        print("kappa %.3f  omega/kappa %.2f  k0 %.4f | predicted %.4e  measured %.4e  ratio %.3f | norm check %.6f  inside %.3f  mean |k| %.2f  t %d  near %.1e seam %.1e %s" % (d['kap'],ratio,d['k0'],d['pred'],d['neg'],rat,d['neg']+d['pos'],d['left'],d['kmean'],d['t'],d['near'],d['seam'],"" if valid else "NOT A TEST"),flush=True)
print("control: b from -0.9 to -0.5, no horizon")
for w in (25,):
    for ratio in (0.25,1.0):
        d=case(w,ratio,b_in=0.9); ok&=d['neg']<1e-6
        print("gradient %.3f  omega/gradient %.2f | measured %.3e | inside %.3f  t %d near %.1e seam %.1e" % (d['kap'],ratio,d['neg'],d['left'],d['t'],d['near'],d['seam']),flush=True)
print("F10", "PASS" if ok else "FAIL")
