"""Run F13: horizon radiation with places falling and born. See REGISTRATION.md."""
import numpy as np, sys
from scipy.special import jv
M=65536; G=3; N0=M>>G; r=0.5; b_out=0.2; J0=12000
ks=2*np.pi*np.fft.fftfreq(N0)
def spin(k):
    a=np.sin(k); c=r*(1-np.cos(k)); E=np.sqrt(a*a+c*c); Es=np.where(E==0,1e-300,E)
    up=np.stack([Es+c,a],-1); up[np.abs(up).sum(-1)<1e-12]=[1.,1.]; up=up/np.linalg.norm(up,axis=-1,keepdims=True)
    return E,up,np.stack([-up[:,1],up[:,0]],-1)
E0,UP0,UM0=spin(ks)
def Hmul(p,g):                 # open chain; g[n] on link (n,n+1)
    out=np.zeros_like(p); d=np.zeros(len(p)); d[:-1]+=g; d[1:]+=g
    up=g[:,None]*p[1:]; dn=g[:,None]*p[:-1]
    out[:-1,0]+=-0.5j*up[:,1]; out[:-1,1]+=-0.5j*up[:,0]; out[1:,0]+=0.5j*dn[:,1]; out[1:,1]+=0.5j*dn[:,0]
    w=0.5*d[:,None]*p; w[:-1]-=0.5*up; w[1:]-=0.5*dn
    out[:,0]+=r*w[:,0]; out[:,1]-=r*w[:,1]
    return out
def Hfull(p,lev):              # lev: list over levels of (stride, jmax, weights)
    out=np.zeros_like(p)
    for st,jm,g in lev:
        if jm>st: out[0:jm:st]+=Hmul(p[0:jm:st],g)
    return out
def expm(p,lev,h):
    mx=[np.abs(g).max() if len(g) else 0.0 for _,_,g in lev]+[0.0]      # only neighbouring levels overlap anywhere
    R=2.4*max(mx[i]+mx[i+1] for i in range(len(lev))); z=R*abs(h); sgn=-1j if h>0 else 1j
    n=int(z+6*z**(1/3.)+14); t0=p; t1=Hfull(p,lev)/R; out=jv(0,z)*t0+2*sgn*jv(1,z)*t1
    for m in range(2,n):
        t2=2*Hfull(t1,lev)/R-t0; out=out+2*sgn**m*jv(m,z)*t2; t0,t1=t1,t2
    return out
def case(w,om0,b_in=1.6,xc=1800,sig=200,T=7000,dt=2.0,log=True):
    mid=(b_in+b_out)/2; amp=(b_in-b_out)/2
    bf=lambda x: -(mid-amp*np.tanh(x/w)); a0=lambda x: -bf(x)/b_out
    xg=np.linspace(-60000,120000,3600001); S=np.concatenate([[0],np.cumsum(0.5*(1/bf(xg[1:])+1/bf(xg[:-1]))*np.diff(xg))])
    xh=w*np.arctanh((mid-1)/amp) if b_in>1 else 0.0
    kap=(amp/w)*(1-((mid-1)/amp)**2) if b_in>1 else None
    S-=np.interp(xh,xg,S); Xof=lambda s: np.interp(-s,-S,xg)
    s_j=-(np.arange(M)-J0)*(1.0/b_out)/2**G; pos=lambda t: Xof(s_j+t)
    lam=lambda g,x: np.ones_like(x) if g==0 else (np.zeros_like(x) if g>G else np.sin(0.5*np.pi*np.clip((a0(x)/2**(g-1)-1.1)/0.8,0,1))**2)
    def levels(t):
        x=pos(t); out=[]
        for g in range(G+1):
            st=2**(G-g); xs=x[::st]; xm=0.5*(xs[1:]+xs[:-1]); out.append(lam(g,xm)*(1-lam(g+1,xm))/np.diff(xs))
        return out
    def combo(ga,gb,ca,cb):
        lev=[]
        for g in range(G+1):
            st=2**(G-g); wgt=ca*ga[g]+cb*gb[g]; nz=np.nonzero((ga[g]!=0)|(gb[g]!=0))[0]
            nl=nz[-1]+1 if len(nz) else 0                    # links 0..nl-1 used; they run from the inside outward
            lev.append((st,nl*st+1 if nl else 0,wgt[:nl]))
        return lev
    x0=pos(0.0)[::2**G]; nc=np.argmin(np.abs(x0-(xh+xc)))
    kk=np.linspace(1e-4,1.0,200000); om=np.sqrt(np.sin(kk)**2+(r*(1-np.cos(kk)))**2)-b_out*kk; k0=kk[np.searchsorted(om,om0)]
    ck=np.exp(-((ks-k0)*sig)**2)*np.exp(-1j*ks*nc); ck[ks<=0]=0
    p=np.zeros((M,2),complex); p[::2**G]=np.fft.ifft(ck[:,None]*UP0,axis=0); p/=np.linalg.norm(p)
    wk=np.abs(ck)**2; wk/=wk.sum(); pred=np.sum(wk/(np.exp(np.minimum(2*np.pi*(E0-b_out*ks)/kap,700))+1)) if kap else 0.0
    a1=(3+2*np.sqrt(3))/12; a2=(3-2*np.sqrt(3))/12; c1=0.5-np.sqrt(3)/6; c2=0.5+np.sqrt(3)/6
    first=(np.arange(M)%2**G)==0
    def measure(t):
        x=pos(t); q=(np.abs(p)**2).sum(1); out_=x>xh+8*w; in_=x<xh-8*w
        near=q[~out_&~in_].sum(); ends=q[:300].sum()+q[first][-300:].sum()
        pa=np.where((out_&first)[:,None],p,0)[::2**G]; ph=np.fft.fft(pa,axis=0)/np.sqrt(N0)
        an=np.abs((UM0.conj()*ph).sum(1))**2; ap=np.abs((UP0.conj()*ph).sum(1))**2
        unb=out_&~first; um=(np.abs(p[unb,1])**2).sum(); upl=(np.abs(p[unb,0])**2).sum()
        pb=np.where(in_[:,None],p,0); nb=nbp=0.0; kin=0.0
        if q[in_].sum()>1e-14:
            kf=2*np.pi*np.fft.fftfreq(M); Ef,UPf,UMf=spin(kf); phb=np.fft.fft(pb,axis=0)/np.sqrt(M)
            bn=np.abs((UMf.conj()*phb).sum(1))**2; bp=np.abs((UPf.conj()*phb).sum(1))**2; nb=bn.sum(); nbp=bp.sum(); kin=np.angle(np.sum((bn+bp)*np.exp(1j*kf)))
        kp=np.angle(np.sum(ap*np.exp(1j*ks))) if ap.sum()>0 else 0; kn=np.angle(np.sum(an*np.exp(1j*ks))) if an.sum()>0 else 0
        return dict(near=near,ends=ends,outneg=an.sum(),outpos=ap.sum(),unb_minus=um,unb_plus=upl,inneg=nb,inpos=nbp,kp=kp,kn=kn,kin=kin,norm=q.sum())
    t=0.0; h=-dt
    while True:
        g1=levels(t+c1*h); g2=levels(t+c2*h)
        p=expm(p,combo(g1,g2,a1,a2),h); p=expm(p,combo(g1,g2,a2,a1),h); t+=h
        if (-t)%250<dt/2:
            d=measure(t)
            if log: print("   t %5d | outside joined +: %.3e -: %.3e | not yet born sz-: %.3e sz+: %.3e | inside +: %.3e -: %.3e | near %.1e" % (-t,d['outpos'],d['outneg'],d['unb_minus'],d['unb_plus'],d['inpos'],d['inneg'],d['near']),flush=True)
            if -t>=xc/(1-b_out)+1000 and d['near']<1e-7: break
            if -t>=T: break
    d.update(kap=kap,pred=pred,k0=k0,t=-t,occ=d['outneg']+d['inneg']+d['unb_minus']); return d
if __name__=='__main__':
    which=sys.argv[1]
    line=lambda d: "occupation %.4e = outside %.4e + inside %.4e + not yet born (sz-) %.4e ; not yet born sz+ %.3e | norm %.6f | k outside + %+.2f - %+.2f, inside %+.2f | t %d near %.1e ends %.1e %s" % (d['occ'],d['outneg'],d['inneg'],d['unb_minus'],d['unb_plus'],d['norm'],d['kp'],d['kn'],d['kin'],d['t'],d['near'],d['ends'],"" if d['near']<1e-6 and d['ends']<1e-6 else "NOT A TEST")
    if which=='control':
        d=case(30,0.0229,b_in=0.4); print("control: b -0.2 to -0.4, omega 0.0229 | "+line(d),flush=True)
    elif which=='half':
        d=case(30,0.6857/30,dt=1.0,log=False); print("half step: kappa %.4f omega/kappa 1 | predicted %.4e ratio %.4f | "%(d['kap'],d['pred'],d['occ']/d['pred'])+line(d),flush=True)
    else:
        w=int(which)
        for ratio in (1.0,2.0):
            d=case(w,ratio*0.6857/w); print("kappa %.4f omega/kappa %.0f k0 %.4f | predicted %.4e ratio %.4f | "%(d['kap'],ratio,d['k0'],d['pred'],d['occ']/d['pred'])+line(d),flush=True)
