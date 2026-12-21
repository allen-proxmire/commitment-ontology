"""Signed reversible scattering vs a positive walk on a cubic torus."""
import numpy as np
from scipy.fft import fftn,ifftn,ifft

def grad(a):
    return np.array([a-np.roll(a,-1,axis=i) for i in range(3)])
def div(g):
    return sum(g[i]-np.roll(g[i],1,axis=i) for i in range(3))
def poisson(a):
    k=2-2*np.cos(2*np.pi*np.arange(len(a))/len(a))
    L=k[:,None,None]+k[None,:,None]+k[None,None,:]
    L[0,0,0]=1.
    z=fftn(a); z[0,0,0]=0.
    phi=ifftn(z/L).real
    assert np.allclose(div(grad(phi)),a-a.mean())
    return phi

def step(v):
    # v[2*i] is incoming from +i. Reflect amplitudes about the local mean.
    out=v.mean(axis=0)*2-v
    w=np.empty_like(v)
    for i in range(3):
        w[2*i+1]=np.roll(out[2*i],1,axis=i)
        w[2*i]=np.roll(out[2*i+1],-1,axis=i)
    return w
def flow(w):
    # Compare the two arrivals on a given undirected link.
    return np.array([np.roll(w[2*i+1],-1,axis=i)-w[2*i] for i in range(3)])
def ports(a):
    return np.repeat(a[None]/6.,6,axis=0)

def test():
    a=np.zeros((5,5,5)); a[0,0,0]=1.
    v=ports(a)
    target=grad(poisson(a))
    acc=np.zeros_like(target); sums=acc.copy()
    acc2=acc.copy(); sums2=acc.copy()
    walk=a.copy(); ac=acc.copy(); sc=acc.copy()
    mean=0*a; mean2=0*a
    def error(g): return np.linalg.norm(g-target)/np.linalg.norm(target)
    print('steps, relative error of signed, positive intensity, classical vs Poisson, residual origin intensity, uniform background')
    for t in range(1,2049):
        v=step(v)
        assert abs(6*np.sum(v*v)-1)<1.e-11
        acc+=flow(v); sums+=acc
        acc2+=flow(6*v*v); sums2+=acc2
        mean+=v.sum(axis=0); mean2+=(6*v*v).sum(axis=0)
        j=grad(walk)/6; ac+=j; sc+=ac; walk=walk-div(j)
        if t in (8,32,128,512,2048):
            assert np.allclose(sums/t,grad(poisson(a-mean/t)),atol=1.e-11)
            assert np.allclose(div(sums2/t),a-mean2/t,atol=1.e-10)
            print(t,*np.round([error(sums/t),error(sums2/t),error(sc/t),mean2[0,0,0]/t,a.mean()],8))
    assert error(sums/t)<.002 and error(sc/t)<.002 and error(sums2/t)>.01
    # Check an independent static response via the finite directed walk's
    # exact time-averaged squared amplitudes: project onto each frequency.
    p=sum(np.cos(2*np.pi*g/5) for g in np.indices(a.shape))/3
    # For a pure point with symmetric ports, each nonconstant Fourier
    # frequency has two conjugate eigenvalues. Isolate the equal-p modes.
    vv=np.zeros_like(v)
    power=np.zeros_like(a)
    for value in np.unique(p.round(10)):
        mask=p.round(10)==value
        init=ports(ifftn(mask*fftn(a)).real)
        vv+=init
        if np.isclose(value,1):
            power+=6*(init*init).sum(axis=0); continue
        c=p[mask].mean(); s=np.sqrt(1-c*c)
        partner=(step(init)-c*init)/s
        assert np.allclose(step(partner),-s*init+c*partner)
        power+=3*(init*init+partner*partner).sum(axis=0)
    assert np.allclose(vv,ports(a)) and np.isclose(power.sum(),1.)
    assert power[0,0,0]>2*a.mean()
    print('asymptotic positive intensity at source, ratio to uniform',power[0,0,0],power[0,0,0]/a.mean())
    # Incoming from opposite directions on x. Read one initially unused y port.
    for sign in (1,-1):
        signal=np.zeros_like(v)
        signal[0,0,0,0]=1/np.sqrt(2); signal[1,0,0,0]=sign/np.sqrt(2)
        y=step(signal)
        prob=y[3,0,1,0]**2
        print('relative sign, outgoing transverse intensity, total',sign,round(prob,9),round(np.sum(y*y),9))
        assert np.isclose(prob,(1+sign)/9)
    print('incoherent equal mixture in same port',1/9)
    # The entire signed response changes sign when the initial amplitude is negated.
    assert np.allclose(grad(poisson(-a)),-target)
    assert np.allclose(step(ports(-a))**2,step(ports(a))**2)

def radial(N):
    # Sum transverse modes in blocks. Remove periodic zero mode.
    k=2-2*np.cos(2*np.pi*np.arange(N)/N)
    d=k[:,None]+k[None,:]
    g=np.zeros(N)
    for i,x in enumerate(k):
        D=x+d
        if i==0: D[0,0]=np.inf
        g[i]=np.mean(1/D)
    phi=ifft(g).real
    for r in (1,2,4,8,16,32):
        s=8*np.pi*r*(phi[r]-phi[2*r])
        print(N,r,round(s,8))
if __name__=='__main__':
    test()
    print('box, distance, potential difference between r and 2r divided by inverse-distance prediction')
    for n in (128,256,384): radial(n)
