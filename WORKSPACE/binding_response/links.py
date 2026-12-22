"""Cubic U(1) electrostatic energy at fixed integer charges in a periodic box."""
import numpy as np

def pack(n,axis=0):
    # A charge and its opposite. Each source is fixed in lattice coordinates.
    q=np.zeros((n,)*3)
    q[0,0,0]=1
    q[(3,0,0) if axis==0 else (2,2,1)]=-1
    return q

def solve(q,N,W,Z):
    # Minimize N/(2 W Z) sum(link flux^2) subject to divergence=charge.
    # The gauge zero mode is left out. Length unit is the reference spacing.
    assert q.sum()==0
    n=q.shape[0]
    eps=Z*W/N
    k=4*np.sin(np.pi*np.fft.fftfreq(n))**2
    lap=k[:,None,None]+k[None,:,None]+k[None,None,:]
    lap[0,0,0]=1.
    u=np.fft.ifftn(np.fft.fftn(q)/(eps*lap)).real
    flux=[eps*(u-np.roll(u,-1,axis=j)) for j in range(3)]
    div=sum(d-np.roll(d,1,axis=j) for j,d in enumerate(flux))
    assert np.max(abs(div-q))<2e-13
    E=sum(np.sum(d*d) for d in flux)/(2*eps)
    assert abs(E-.5*np.sum(q*u))<1e-12
    return E

if __name__=='__main__':
    print('box N W Z | energy differences (axis rotation, separation change) relative to flat | N/(W Z)')
    for n in (16,32,64):
        a=pack(n)
        b=pack(n,1)
        c=pack(n)
        c[3,0,0]=0.
        c[5,0,0]=-1
        def differences(N,W,Z):
            e=solve(a,N,W,Z)
            return np.array([solve(b,N,W,Z)-e,solve(c,N,W,Z)-e])
        base=differences(1,1,1)
        for N,W,Z in [(.9,1/.9,1.),(.9,1/.9,.9),(.95,1.13,1.),(.99,1/.99,1.)]:
            ratio=differences(N,W,Z)/base
            assert max(abs(ratio-N/(W*Z)))<1e-11
            print(n,N,W,Z,*np.round(ratio,11),round(N/(W*Z),11))
