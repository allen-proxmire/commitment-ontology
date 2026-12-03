"""D12, after the run: what births alone give.  The same births (settled links only), no step: a new place takes the
midpoint coordinate of its neighbours and the packet exp(i k0 X) is read in k on the final line.  Forty histories a set."""
import numpy as np, sys
def one(N0,k0,sx,Tj,seed,H=0.0025,a=4,dt=0.125,x0=0.25):
    rng=np.random.default_rng(seed); X=np.arange(N0,dtype=float); tb=np.full(N0,-1e9); t=0.0; target=a*N0
    while X.size<target:
        s=(t-tb)>=Tj
        pick=np.nonzero((rng.random(X.size-1)<H*dt)&s[:-1]&s[1:])[0][:target-X.size]
        if pick.size:
            X=np.insert(X,pick+1,0.5*(X[pick]+X[pick+1])); tb=np.insert(tb,pick+1,t)
        t+=dt
    def meas(Xf):
        psi=np.exp(-(Xf-N0*x0)**2/(4*sx**2))*np.exp(1j*k0*Xf); n=Xf.size
        k=2*np.pi*np.fft.fftfreq(n); p=abs(np.fft.fft(psi))**2; p/=p.sum()
        m=(k>0)&(k<np.pi/2); kk=k[m]; pp=p[m]; cl=pp.sum(); o=np.argsort(kk); c=np.cumsum(pp[o])/cl
        q16,q50,q84=(kk[o][np.searchsorted(c,q)] for q in (.16,.5,.84))
        kc=(pp*kk).sum()/cl; ks=np.sqrt((pp*(kk-kc)**2).sum()/cl)
        return 0.5*(q84-q16)/q50, pp[(kk<.5*q50)|(kk>1.5*q50)].sum(), ks, 1-cl, q50, kc
    r=meas(X); r0=meas(np.arange(N0,dtype=float))
    return r[0], r[1], r[2]/(r0[2]/a), r[3], r[4]/(k0/a), r[5]/(k0/a)
if len(sys.argv) > 1 and sys.argv[1] == 'second':     # the second registration's settings
    for Tj in (64, 128, 256, 512):
        kw = dict(H=0.000625, dt=0.25, x0=0.375)
        R=np.array([one(8192,0.05,240,Tj,s,**kw) for s in range(1,21)])
        print('k0 0.05 Tj %3d  hw/med mean %.3f sd %.3f | share beyond mean %.4f sd %.4f | rms ratio %.2f | not-forward %.5f | med %.3f mean k %.3f'%(Tj,R[:,0].mean(),R[:,0].std(ddof=1),R[:,1].mean(),R[:,1].std(ddof=1),R[:,2].mean(),R[:,3].mean(),R[:,4].mean(),R[:,5].mean()),flush=True)
    sys.exit()
for k0,N0,sx in [(0.2,1024,60),(0.1,2048,120),(0.05,4096,240)]:
    for Tj in ([0,32,64,128] if k0==0.2 else [0,64]):
        R=np.array([one(N0,k0,sx,Tj,s) for s in range(1,41)])
        f4=np.array([one(N0,k0,sx,Tj,s) for s in (201,202,203,204)])
        print('k0 %.2f Tj %3d  hw/med mean %.3f sd %.3f [min %.3f max %.3f] | tail mean %.4f sd %.4f | rms ratio %.2f | not-forward %.5f | med %.3f mean k %.3f'%(k0,Tj,R[:,0].mean(),R[:,0].std(ddof=1),R[:,0].min(),R[:,0].max(),R[:,1].mean(),R[:,1].std(ddof=1),R[:,2].mean(),R[:,3].mean(),R[:,4].mean(),R[:,5].mean()),flush=True)
