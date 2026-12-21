"""Three tests for a process boundary: signal, joint effects, recipient state."""
import numpy as np
from routes import zero,one,plus,basis,ket,act,rho,distance
from exchange import gate

h=np.array([[1,1],[1,-1]])/np.sqrt(2)
cz=np.diag([1,1,1,-1])
cx=np.kron(np.eye(2),h)@cz@np.kron(np.eye(2),h)


def joint(a,b,mode):
    # Signal paths A and B (one photon each), one target R
    z=ket(a,b,zero)
    z=act(z,cx,[0,2])
    if mode=='toggle':
        return act(z,cx,[1,2])
    if mode=='loop':
        return act(act(z,cz,[1,2]),cx,[0,2])
    raise ValueError(mode)


def metrics(mode):
    z=joint(plus,plus,mode)
    ab=rho(z,[0,1])
    joint_difference=distance(ab,np.kron(rho(z,[0]),rho(z,[1])))
    conditional=[rho(joint(a,plus,mode),[1]) for a in basis]
    signal=distance(*conditional)
    mark=rho(z,[2])[1,1].real
    return signal,joint_difference,mark


def visits(order):
    # Two independently addressable recipients. Return each entire photon
    # for the second visit. All pulses on resonance in the ideal limit.
    psi=ket(zero,zero,zero,zero)
    now=[0]
    ever=set()
    dwell=np.zeros(2)
    for i in order:
        psi=act(psi,gate(0),[i,2+i])
        marked=[j for j in range(2) if np.isclose(rho(psi,[j])[1,1],1)]
        now.append(len(marked))
        ever.update(marked)
        dwell[i]+=2
    assert np.allclose(psi,ket(zero,zero,zero,zero))
    return now,max(now),len(ever),dwell


if __name__=='__main__':
    print('signal, distance from product, mark probability for ++')
    for mode in ('toggle','loop'):
        print(mode, np.round(metrics(mode),8))
    assert np.allclose(metrics('toggle'),[0,.5,.5])
    assert np.allclose(metrics('loop'),[1,.75,0])
    for a in basis:
        for b in basis:
            assert np.allclose(joint(a,b,'loop'),ket(cz@ket(a,b),zero))
    # For the toggle, any input at A induces the same channel on B
    # when only B is read. Full complex amplitudes in a numerical control.
    for t in np.linspace(0,2*np.pi,51):
        a=np.array([np.cos(t),1j*np.sin(t)])
        b=np.array([np.cos(2*t),np.exp(1j*t)*np.sin(2*t)])
        assert np.allclose(rho(joint(a,b,'toggle'),[1]),np.diag(abs(b)**2))
    print('route, current trajectory, peak, ever, kappa*local dwell')
    for order in ((0,0,1,1),(0,1,1,0),(0,0,0,0)):
        print(order,*visits(order))
