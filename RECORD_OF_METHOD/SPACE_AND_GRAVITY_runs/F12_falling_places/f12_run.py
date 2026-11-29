"""Run F12: horizon radiation with the places falling. See REGISTRATION.md."""
import numpy as np, sys
from scipy.special import jv
N=16384; r=0.5; b_out=0.2
ks=2*np.pi*np.fft.fftfreq(N); a_=np.sin(ks); c_=r*(1-np.cos(ks)); E=np.sqrt(a_*a_+c_*c_); Es=np.where(E==0,1e-300,E)
UP=np.stack([Es+c_,a_],-1); UP[np.abs(UP).sum(-1)<1e-12]=[1.,1.]; UP=UP/np.linalg.norm(UP,axis=-1,keepdims=True); UM=np.stack([-UP[:,1],UP[:,0]],-1)
def Hmul(p,g):                 # g[n] = 1/a on link (n,n+1), n = 0..N-2
    out=np.zeros_like(p); d=np.zeros(N); d[:-1]+=g; d[1:]+=g
    # sin k part: sx * (-i/2)(psi[n+1]-psi[n-1]) link by link
    up=g[:,None]*p[1:]; dn=g[:,None]*p[:-1]
    out[:-1,0]+=-0.5j*up[:,1]; out[:-1,1]+=-0.5j*up[:,0]
    out[1:,0]+=0.5j*dn[:,1]; out[1:,1]+=0.5j*dn[:,0]
    # r(1-cos k) part: sz * (0.5*(g_left+g_right) psi[n] - 0.5 g psi[n+1] - 0.5 g psi[n-1])
    w=0.5*d[:,None]*p; w[:-1]-=0.5*up; w[1:]-=0.5*dn
    out[:,0]+=r*w[:,0]; out[:,1]-=r*w[:,1]
    return out
def expm(p,g,h):               # exp(-i h H(g)) p, Chebyshev; |H| <= 2.4 max|g|
    R=2.4*np.abs(g).max(); z=R*abs(h); sgn=-1j if h>0 else 1j
    n=int(z+6*z**(1/3.)+14); t0=p; t1=Hmul(p,g)/R; out=jv(0,z)*t0+2*sgn*jv(1,z)*t1
    for m in range(2,n):
        t2=2*Hmul(t1,g)/R-t0; out=out+2*sgn**m*jv(m,z)*t2; t0,t1=t1,t2
    return out
def case(w,ratio,b_in=1.5,xc=1800,sig=200,T=7000,dt=1.0,log=False):
    mid=(b_in+b_out)/2; amp=(b_in-b_out)/2
    bf=lambda x: -(mid-amp*np.tanh(x/w))
    xg=np.linspace(-60000,120000,3600001); S=np.concatenate([[0],np.cumsum(0.5*(1/bf(xg[1:])+1/bf(xg[:-1]))*np.diff(xg))])  # S(x), decreasing
    xh=w*np.arctanh((mid-1)/amp) if b_in>1 else 0.0
    kap=(amp/w)*(1-((mid-1)/amp)**2) if b_in>1 else amp/w
    S-=np.interp(xh,xg,S)
    Xof=lambda s: np.interp(-s,-S,xg)                    # x at flow time s; x = xh at s = 0
    Delta=1.0/b_out; n0=4000; s_n=-(np.arange(N)-n0)*Delta   # place n0 at the horizon at t = 0
    pos=lambda t: Xof(s_n+t)
    g_at=lambda t: 1.0/np.diff(pos(t))
    x0=pos(0.0); nc=np.argmin(np.abs(x0-(xh+xc)))
    kk=np.linspace(1e-4,1.0,200000); om=np.sqrt(np.sin(kk)**2+(r*(1-np.cos(kk)))**2)-b_out*kk
    k0=kk[np.searchsorted(om,ratio*kap)]
    ck=np.exp(-((ks-k0)*sig)**2)*np.exp(-1j*ks*nc); ck[ks<=0]=0
    p=np.fft.ifft(ck[:,None]*UP,axis=0); p/=np.linalg.norm(p)
    wk=np.abs(ck)**2; wk/=wk.sum(); pred=np.sum(wk/(np.exp(np.minimum(2*np.pi*(E-b_out*ks)/kap,700))+1))
    a1=(3+2*np.sqrt(3))/12; a2=(3-2*np.sqrt(3))/12; c1=0.5-np.sqrt(3)/6; c2=0.5+np.sqrt(3)/6
    t=0.0; h=-dt
    while True:
        g1=g_at(t+c1*h); g2=g_at(t+c2*h)
        p=expm(p,a1*g1+a2*g2,h); p=expm(p,a2*g1+a1*g2,h); t+=h
        if (-t)%250<dt/2:
            x=pos(t); q=(np.abs(p)**2).sum(1); near=q[np.abs(x-xh)<8*w].sum()
            if log:                    # added after the first run: where the weight sits in wave number, along the way
                ph=np.fft.fft(p,axis=0)/np.sqrt(N); ap=np.abs((UP.conj()*ph).sum(1))**2; an=np.abs((UM.conj()*ph).sum(1))**2
                band=lambda wt:[wt[(ks>lo)&(ks<=hi)].sum() for lo,hi in ((0,np.pi/2),(np.pi/2,np.pi),(-np.pi,-np.pi/2),(-np.pi/2,0))]
                print("   t %5d mean x %6.0f | + branch weight in k bands (0,pi/2] (pi/2,pi] (-pi,-pi/2] (-pi/2,0]: %.3f %.3f %.3f %.3f | - branch total %.2e" % ((-t,np.sum(x*q))+tuple(band(ap))+(an.sum(),)),flush=True)
            if -t>=xc/(1-b_out)+1000 and near<1e-7: break
            if -t>=T: break
    ends=q[:300].sum()+q[-300:].sum()
    ph=np.fft.fft(p,axis=0)/np.sqrt(N); an=np.abs((UM.conj()*ph).sum(1))**2; ap=np.abs((UP.conj()*ph).sum(1))**2
    kpos=np.angle(np.sum(ap*np.exp(1j*ks))); kneg=np.angle(np.sum(an*np.exp(1j*ks))) if an.sum()>0 else 0
    spread=lambda wt: np.sqrt(max(0,-2*np.log(abs(np.sum(wt*np.exp(1j*ks)))/wt.sum())))
    return dict(kap=kap,k0=k0,pred=pred,neg=an.sum(),norm=an.sum()+ap.sum(),t=-t,near=near,ends=ends,inside=q[x<xh].sum(),xmean=np.sum(x*q),kpos=kpos,kneg=kneg,spos=spread(ap),sneg=spread(an))
if __name__=='__main__':
    which=sys.argv[1]; fmt="| norm %.6f inside %.3f mean x %.0f | k on + branch %+.2f (spread %.2f), on - branch %+.2f (spread %.2f) | t %d near %.1e ends %.1e"
    tail=lambda d:(d['norm'],d['inside'],d['xmean'],d['kpos'],d['spos'],d['kneg'],d['sneg'],d['t'],d['near'],d['ends'])
    if which=='control':
        d=case(30,1.0,b_in=0.9); print(("control: b -0.9 to -0.2, slope %.4f, omega/slope 1 | measured %.3e "+fmt)%((d['kap'],d['neg'])+tail(d)),flush=True)
    elif which=='control2':            # addendum control: inside drift 0.5, at the frequencies of the two omega/kappa = 1 cases
        for om_ in (0.0205,0.0103):
            d=case(30,om_/0.005,b_in=0.5,log=True); v="" if d['near']<1e-6 and d['ends']<1e-6 else "NOT A TEST"
            print(("control: b -0.5 to -0.2, omega %.4f | measured %.3e "+fmt+" %s")%((om_,d['neg'])+tail(d)+(v,)),flush=True)
    elif which=='klog':
        d=case(30,1.0,log=True); print(("logged: kappa %.4f omega/kappa 1.00 | predicted %.4e measured %.4e ratio %.4f "+fmt)%((d['kap'],d['pred'],d['neg'],d['neg']/d['pred'])+tail(d)),flush=True)
    elif which=='half':
        d=case(30,1.0,dt=0.5); print(("half step: kappa %.4f omega/kappa 1.00 | predicted %.4e measured %.4e ratio %.4f "+fmt)%((d['kap'],d['pred'],d['neg'],d['neg']/d['pred'])+tail(d)),flush=True)
    else:
        for ratio in (0.5,1.0,2.0):
            d=case(int(which),ratio); v="" if d['near']<1e-6 and d['ends']<1e-6 else "NOT A TEST"
            print(("kappa %.4f omega/kappa %.2f k0 %.4f | predicted %.4e measured %.4e ratio %.4f "+fmt+" %s")%((d['kap'],ratio,d['k0'],d['pred'],d['neg'],d['neg']/d['pred'])+tail(d)+(v,)),flush=True)
