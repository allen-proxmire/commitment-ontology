"""First-order responses with the repository F4 and F5 packet conventions."""
import numpy as np
from gravity_displacement import R, symbol, ALPHA, BETA, norm


def source(k,m,k0,skip_zero):
    """Spin-up projection of the first basis vector as in F4/F5."""
    M,E,_=symbol(k,m)
    delta=(k-np.array([0,k0,0])+np.pi)%(2*np.pi)-np.pi
    weight=np.exp(-18*np.sum(delta**2,axis=-1))
    weight[np.max(abs(delta[...,:2]),axis=-1)*6>5]=0
    weight[weight<1e-8]=0
    if skip_zero:
        weight[E<1e-9]=0
    denom=np.where(E>0,E+M,1.)
    u=np.stack([np.ones_like(E),np.zeros_like(E),np.sin(k[...,2])/denom,
                (np.sin(k[...,0])+1j*np.sin(k[...,1]))/denom],axis=-1)
    u/=norm(u,axis=-1,keepdims=True)
    if not skip_zero:
        # Match the original eigendecomposition at the isolated zero mode.
        # Its projector on the first component is zero there.
        weight[E==0]=0.
    return weight/norm(weight),u


def matched_lens():
    dims=(64,128,64)
    p=.5
    vel=symbol(np.array([0.,p,0.]),0.)[2][1]
    time=112/vel
    x,y,z=np.ogrid[:64,:128,:64]
    mi=lambda x,n: (x+n//2)%n-n//2
    # Coordinate origin at packet position. Mass relative to it is (-16,56,0).
    pot=-.05/np.sqrt(mi(x+16,64)**2+mi(y-56,128)**2+mi(z,64)**2+9.)
    phi=np.fft.fftn(pot)/np.prod(dims)
    k=np.stack(np.meshgrid(*[2*np.pi*np.fft.fftfreq(n) for n in dims],indexing="ij"),axis=-1)
    with np.errstate(invalid="ignore"):
        w,u=source(k,0.,p,True)
    idx=np.array(np.where(w>0)).T
    k,u,w=k[w>0],u[w>0],w[w>0]
    M,e,_=symbol(k,0.)
    sine=np.sin(k)
    W=np.column_stack([w, np.where(w>1e-4,w,0.)])
    W/=norm(W,axis=0)
    total=np.zeros((3,2))
    # Each pair and its conjugate are included once via the factor 2.
    # In this spin basis only components 0,2,3 of u are nonzero.
    for lo in range(0,len(k),32):
        hi=min(lo+32,len(k))
        o=np.arange(lo,hi)[:,None]
        i=np.arange(hi)[None,:]
        x,y,z=[idx[o,j]-idx[i,j] for j in range(3)]
        f=phi[x,y,z]*time*np.sinc((e[o]-e[i])*time/(2*np.pi))*np.exp(.5j*time*(e[o]-e[i]))
        fac=2*(k[o,0]-k[i,0])*f*(o>i)/p
        a=u[o,0].real
        b=u[i,0].real
        c=u[o,2].real
        d=u[i,2].real
        l=u[o,3].conj()
        r=u[i,3]
        beta=a*b-c*d-l*r
        lapse=(e[o]+e[i])/2*(a*b+c*d+l*r)
        stress=0.
        for j,alpha in enumerate([a*r+l*b,1j*(l*b-a*r),a*d+c*b]):
            mid=(k[o,j]+k[i,j])/2
            sm,cm=np.sin(mid),np.cos(mid)
            C=(sine[o,j]+sine[i,j])*cm/2+R*(M[o]+M[i])*sm/2
            stress+=C*(cm*alpha+R*sm*beta)
        d2=sum(4*np.sin((k[o,j]-k[i,j])/2)**2 for j in range(3))
        for j,X in enumerate([lapse,lapse+stress,2*d2*lapse]):
            total[j]+=np.sum(W[lo:hi]*((fac*X).imag @ W[:hi]),axis=0)
    print(f"F5 geometry and packet, linear in field, {len(k)} occupied momentum modes, T={time:.8f}")
    for j,tag in enumerate(["original cutoff","reduced set (normalized weight above 1e-4)"]):
        a,g,correction=total[:,j]
        print(f"  {tag}: clock={a:.9g} P7f={2*a:.9g} G4={g:.9g}, ratios=2,{g/a:.9f}")
        print(f"  curvature control slope={correction:.10g}, coefficient to match P7f={(2*a-g)/correction:.9g}")
    assert abs(total[0,0]+.001877)<.000012
    assert 1<total[1,0]/total[0,0]<2


def matched_fall(m,p):
    n=64
    axis=2*np.pi*np.fft.fftfreq(n)
    k=np.stack(np.meshgrid(axis,axis,axis,indexing="ij"),axis=-1)
    with np.errstate(invalid="ignore"):
        weight,spin=source(k,m,p,False)
    transverse=np.any(weight>0,axis=0)
    k=k[:,transverse].transpose(1,0,2)
    wave=(weight[:,transverse,None]*spin[:,transverse,:]).transpose(1,0,2)
    inc=np.flatnonzero(np.any(abs(wave)>0,axis=(0,2)))
    x=np.arange(n)-n//2
    # Translating origin to the packet center absorbs the original roll.
    xf=np.fft.fft(np.fft.ifftshift(x))/n
    X=xf[(np.arange(n)[:,None]-np.arange(n))%n]
    t=np.arange(9)*2.
    delta=np.zeros((len(t),4))
    gamma=np.array([*ALPHA,BETA])
    for start in range(0,len(k),16):
        cut=slice(start,start+16)
        K=k[cut]
        w=wave[cut]
        with np.errstate(invalid="ignore"):
            M,e,_=symbol(K,m)
        h=np.concatenate([np.sin(K),M[:,:,None]],axis=-1)
        H=h@gamma.reshape(4,16)
        H=H.reshape(*e.shape,4,4)
        mid=(K[:,:,None,:]+K[:,None,inc,:])/2
        c,s=np.cos(mid),np.sin(mid)
        avg=(h[:,:,None,:]+h[:,None,inc,:])/2
        C=avg[...,:3]*c+R*avg[...,3:]*s
        stress=np.concatenate([C*c,R*np.sum(C*s,axis=-1,keepdims=True)],axis=-1)
        # Three vertices acting on each incoming spinor.
        d2=4*np.sin((K[:,:,None,0]-K[:,None,inc,0])/2)**2
        cols=np.stack([avg,2*avg-np.array([0.,0.,0.,m]),avg+stress,2*d2[...,None]*avg],axis=-2)
        gw=np.einsum("jkl,ail->aijk",gamma,w[:,inc])
        src=-np.einsum("aoicj,aijk->aoick",cols,gw)*X[None,:,inc,None,None]
        srcH=np.einsum("aokl,aoicl->aoick",H,src)/np.where(e>0,e,1.)[:,:,None,None,None]
        for j,T in enumerate(t):
            free=np.exp(-1j*T*e)[:,:,None]*w
            obs=np.einsum("oi,aik->aok",X,free)
            tangent=0.
            for sign in [-1,1]:
                eo=sign*e[:,:,None]
                ei=e[:,None,inc]
                f=-.5j*T*np.exp(-.5j*T*(eo+ei))*np.sinc(T*(eo-ei)/(2*np.pi))
                tangent+=np.einsum("aoi,aoick->aock",f,src+sign*srcH)
            delta[j]+=2*np.einsum("aok,aock->c",obs.conj(),tangent).real
    acc=2*np.polyfit(t,delta,2)[0]*.0002
    print(f"F4 linear axis, m={m} ky={p}, clock, P7f, G4: "
          +", ".join(f"{v:.10g}" for v in acc[:3])+f", full/clock={acc[1]/acc[0]:.9f},{acc[2]/acc[0]:.9f}",flush=True)
    print(f"  curvature control slope={acc[3]:.10g}, coefficient to match P7f={(acc[1]-acc[2])/acc[3]:.9g}",flush=True)
    assert abs(acc[1]-{.25:1.9455e-4,.5:2.3131e-4,0.:3.024e-4}[m])<2e-7


if __name__=="__main__":
    matched_fall(.25,0.)
    matched_fall(.5,0.)
    matched_fall(0.,.3)
    matched_lens()
    print("All matched packet checks passed.")
