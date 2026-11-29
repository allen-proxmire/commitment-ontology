"""Run F11: horizon radiation with the drift entered as (1/2){b, k}. See REGISTRATION.md."""
import numpy as np, sys
from scipy.special import jv
L=32768; r=0.5; X=np.arange(L)-L//2; ks=2*np.pi*np.fft.fftfreq(L); ksaw=ks.copy(); ksaw[L//2]=0.0
a=np.sin(ks); c=r*(1-np.cos(ks)); E=np.sqrt(a*a+c*c); Es=np.where(E==0,1e-300,E)
UP=np.stack([Es+c,a],-1); UP[np.abs(UP).sum(-1)<1e-12]=[1.,1.]; UP=UP/np.linalg.norm(UP,axis=-1,keepdims=True); UM=np.stack([-UP[:,1],UP[:,0]],-1)
R=6.0                                   # bound on |H|: 1.16 + 1.5 pi = 5.87
def Hmul(p,b):
    P=np.fft.fft(p,axis=0); BP=np.fft.fft(b[:,None]*p,axis=0)
    kin=np.stack([a*P[:,1]+c*P[:,0], a*P[:,0]-c*P[:,1]],-1)
    return np.fft.ifft(kin+0.5*ksaw[:,None]*BP,axis=0)+0.5*b[:,None]*np.fft.ifft(ksaw[:,None]*P,axis=0)
def back(p,b,T):                        # exp(+i H T) p by Chebyshev
    n=int(R*T+12*(R*T)**(1/3.)+30); t0=p; t1=Hmul(p,b)/R
    out=jv(0,R*T)*t0+2j*jv(1,R*T)*t1
    for m in range(2,n):
        t2=2*Hmul(t1,b)/R-t0; out=out+2*(1j)**m*jv(m,R*T)*t2; t0,t1=t1,t2
    return out
def case(w,ratio,b_in=1.5,b_out=0.5,xc=1200,sig=200,tmax=14000):
    amp=(b_in-b_out)/2; mid=(b_in+b_out)/2; kap=amp/w
    b=-(mid-amp*np.tanh(X/w)*np.tanh((L/2-np.abs(X))/400.))
    kk=np.linspace(1e-4,1.0,200000); om=np.sqrt(np.sin(kk)**2+(r*(1-np.cos(kk)))**2)-b_out*kk
    k0=kk[np.searchsorted(om,ratio*kap)]
    ck=np.exp(-((ks-k0)*sig)**2)*np.exp(-1j*ks*(xc+L//2)); ck[ks<=0]=0
    p=np.fft.ifft(ck[:,None]*UP,axis=0); p/=np.linalg.norm(p)
    wk=np.abs(ck)**2; wk/=wk.sum(); omk=E-b_out*ksaw
    pred=np.sum(wk/(np.exp(np.minimum(2*np.pi*omk/kap,700))+1))
    t=0.0; near=lambda q: q[np.abs(X)<6*w].sum()
    while True:
        p=back(p,b,50.0); t+=50; q=(np.abs(p)**2).sum(1)
        if t>=xc/(1-b_out)+1500 and near(q)<1e-7: break
        if t>=tmax: break
    ph=np.fft.fft(p,axis=0)/np.sqrt(L); wkf=(np.abs(ph)**2).sum(1)
    neg=(np.abs((UM.conj()*ph).sum(1))**2).sum(); pos=(np.abs((UP.conj()*ph).sum(1))**2).sum()
    return dict(kap=kap,k0=k0,pred=pred,neg=neg,norm=neg+pos,t=t,near=near(q),seam=q[np.abs(X)>L/2-900].sum(),inside=q[X<0].sum(),
                kmean=np.sum(np.abs(ks)*wkf)/wkf.sum(),edge=wkf[np.abs(ks)>np.pi-0.3].sum(),xmean=np.sum(X*q)/q.sum())
if __name__=='__main__':
    which=sys.argv[1]
    if which=='control':
        d=case(25,1.0,b_in=0.9)
        print("control: b -0.9 to -0.5, gradient %.3f, omega/gradient 1 | measured %.3e | norm %.6f inside %.3f mean x %.0f mean |k| %.2f t %d near %.1e seam %.1e edge %.1e" % (d['kap'],d['neg'],d['norm'],d['inside'],d['xmean'],d['kmean'],d['t'],d['near'],d['seam'],d['edge']),flush=True)
    else:
        w=int(which)
        for ratio in (0.5,1.0,2.0):
            d=case(w,ratio); valid=d['near']<1e-6 and d['seam']<1e-6 and d['edge']<1e-6
            print("kappa %.3f omega/kappa %.2f k0 %.4f | predicted %.4e measured %.4e ratio %.3f | norm %.6f inside %.3f mean x %.0f mean |k| %.2f t %d near %.1e seam %.1e edge %.1e %s" % (d['kap'],ratio,d['k0'],d['pred'],d['neg'],d['neg']/d['pred'],d['norm'],d['inside'],d['xmean'],d['kmean'],d['t'],d['near'],d['seam'],d['edge'],"" if valid else "NOT A TEST"),flush=True)
