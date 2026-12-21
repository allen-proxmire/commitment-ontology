"""What one common set of reversible controls can recover."""
import numpy as np
from scipy.optimize import minimize
from itertools import product

def root(a):
    w,u=np.linalg.eigh(a)
    return (u*np.sqrt(np.maximum(w,0)))@u.conj().T

def polar(a):
    u,s,v=np.linalg.svd(a)
    return u@v,s.sum()

def recover(a,b):
    # State amplitudes are rows on controlled modes, columns on hidden modes.
    unit,f=polar(a@b.conj().T)
    left=root(a.conj().T@a)
    right=root(b.conj().T@b)
    assert abs(np.real(np.vdot(a,unit@b))-f)<1e-12
    assert abs(polar(left@right)[1]-f)<2e-7
    return unit,f

def test():
    rng=np.random.default_rng(702)
    def random(shape):
        a=rng.normal(size=shape)+1j*rng.normal(size=shape)
        return a/np.linalg.norm(a)
    a=random((4,5))
    for count in (2,7,50,100):
        states=[polar(random((4,4)))[0]@a for _ in range(count)]
        out=[recover(states[0],b)[0]@b for b in states]
        print('branches',count,'max common recovery error',max(np.linalg.norm(b-out[0]) for b in out))
        assert np.max(abs(np.array(out)-out[0]))<1e-12
    # Two local marginals can contain no path information while the pair is orthogonal.
    for name,a,b in [('copies',np.diag([1.,0.]),np.diag([0.,1.])),
                     ('joint',np.eye(2)/np.sqrt(2),np.diag([1.,-1.])/np.sqrt(2))]:
        f=[recover(a.reshape(k,-1),b.reshape(k,-1))[1] for k in (1,2,4)]
        print(name,'access to 0,1,2 bits',*f)
        assert np.allclose(f,[0.,float(name=='joint'),1.])
    # Three pure hidden states. Each individual overlap phase can be removed.
    v=np.array([[1.,0.],[1.,1.],[1.,1j]])
    v=v/np.linalg.norm(v,axis=1)[:,None]
    gram=v.conj()@v.T
    angle=np.angle(gram[0,1]*gram[1,2]*gram[2,0])
    def bright(x):
        u=np.exp(1j*np.r_[0.,x])
        return (u.conj()@gram@u).real/9
    res=max(-minimize(lambda x:-bright(x),x0).fun for x0 in product([-2.,0.,2.],repeat=2))
    bound=np.linalg.eigvalsh(gram)[-1]/3
    print('scalar loop phase, common port, separate-pair upper estimate',angle,res,(1+np.sqrt(2))/3)
    assert abs(bound-res)<1e-8 and abs(angle-np.pi/4)<1e-12
    # Full rank: optimal pair alignments need not compose to identity.
    I=np.eye(2)
    pauli=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    for radius in (0.,.4,.8,.99):
        a=[root((I+radius*x)/2) for x in pauli]
        uu,fs=zip(*(recover(a[i],a[(i+1)%3]) for i in range(3)))
        loop=np.linalg.norm(uu[0]@uu[1]@uu[2]-I)
        assert (loop>1e-10)==(radius>0)
        print('mixed radius, pair optimum, loop defect',radius,fs[0],loop)
    # Ready-state leakage bound, exact saturation. A maximally mixed marker
    # can have zero energetic signature and a vanishing path off-diagonal.
    for leak in (.001,.01,.1,.5):
        u,v=np.sqrt(1-leak),np.sqrt(leak)
        pair=np.array([[u,v],[u,-v]])
        assert np.isclose(pair[0]@pair[1],1-2*leak)
        print('leakage, worst contrast for pure reference',leak,1-2*leak)
    z=pauli[2]
    mix=I/2
    assert np.allclose(z@mix@z,mix) and np.trace(z@mix)==0
    print('unchanged mixed marker, contrast before and after inverse',np.trace(z@mix),np.trace(z@z@mix))

if __name__=='__main__': test()
