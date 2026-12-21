"""Operational distinction between resetting the junction and erasing a record."""
import numpy as np
from scipy.linalg import svdvals
from timing import time_modes

def density(v):
    return np.outer(v,v.conj())

def td(a,b):
    return .5*sum(svdvals(a-b))

def tests():
    # The emissions include time and any coherently aligned downstream outputs.
    # Numerical check in the orthogonal radiation mode basis.
    t,modes=time_modes(120)
    gram=modes.conj().T@modes
    assert np.linalg.norm(gram-np.eye(2))<1e-9
    print('collected-mode Gram error',np.linalg.norm(gram-np.eye(2)))
    plus=np.array([1.,1.])/np.sqrt(2)
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    # Coordinates are outgoing program, path and a hidden marker.
    I=np.eye(2)
    projectors=[density(b) for b in I]
    X=np.array([[0.,1.],[1.,0.]])
    mark=np.kron(projectors[0],I)+np.kron(projectors[1],X)
    ctrl=np.kron(projectors[0],mark)+np.kron(projectors[1],np.eye(4))
    assert np.allclose(ctrl.conj().T@ctrl,np.eye(8))
    for i in range(2):
        pulse=modes[:,i]
        probs=abs(H@modes.conj().T@pulse)**2
        assert np.allclose(probs,.5)
        # Same retained plus-mode conditional on success, opposite phase on minus.
        print('input, eraser probabilities',i,probs)
        def visibility(p):
            z=np.kron(p,np.kron(plus,I[:,0]))
            out=ctrl@z
            return (out.conj()@np.kron(I,np.kron(X,I))@out).real
        print('path contrast when returned, plus selected, or opposite program',
              visibility(I[:,i]),visibility(plus),visibility(X@I[:,i]))
    # If the mode leaves and is ignored, the path is exactly the same for
    # either preparation. A local unitary on the departing light cannot change it.
    for W in (I,H,X):
        path=[]
        for i in range(2):
            psi=np.kron(W@I[:,i],plus).reshape(2,2)
            path.append(psi.T@psi.conj())
        assert td(*path)<1e-14
    # Faithful recovery partly transfers the record to a return port.
    # Erasure into vacuum occurs with probability 1-eta, independently of the input.
    for eta in (0.,.5,.9,.99,1.):
        states=[np.diag([eta,0,1-eta]),np.diag([0,eta,1-eta])]
        print('eta, optimal classification, contrast gap with noninverting response',
              eta,(1+td(*states))/2,eta)
    # Single fixed processor implements identity or path dephasing. For d
    # alternatives, orthonormal output tags and their equal superposition
    # saturate the overlap bound 1/sqrt(d).
    for d in (2,3,4,8):
        S=np.eye(d)
        f=np.ones(d)/np.sqrt(d)
        u,v=S[0],f
        programs=np.array([u,v])
        columns=[]
        for i in range(d):
            y=np.array([S[i],f])
            assert np.allclose(y@y.T,programs@programs.T)
            # Householder swap of 0 and i fixes f and carries tag 0 to tag i.
            m=S.copy()
            m[[0,i]]=m[[i,0]]
            columns.append(m@programs.T)
        assert np.allclose([x[:,0] for x in columns],S)
        assert np.allclose([x[:,1] for x in columns],np.tile(f,(d,1)))
        print('paths, maximum pure overlap for dephase vs untouched',d,u@v)
    # A coherent relative sign is detectable in the pulse superposition
    # even though the two supports of the detection-time distribution coincide.
    out=modes@H
    assert np.max(abs(abs(out[:,0])**2-abs(out[:,1])**2))<1e-14
    assert abs(np.vdot(out[:,0],out[:,1]))<1e-9
    print('plus/minus arrival probability max difference',max(abs(abs(out[:,0])**2-abs(out[:,1])**2)))

    # Same program density I/2 prepared as a mixture of basis states or
    # superpositions. Affinity rules out maximum and mean count triggers.
    assert np.allclose(H@H.T/2,I/2)
    for count_pair in ((54,27),(54,47)):
        for name,func in [('effect',lambda p:p),('any',lambda p:float(p>0.)),
                          ('mean',lambda p:float(p*count_pair[0]+(1-p)*count_pair[1]>=50))]:
            direct=(func(1.)+func(0.))/2
            rotated=func(.5)
            print('counts, rule, trigger via basis/rotated ensembles',count_pair,name,direct,rotated)
            assert (direct==rotated)==(name=='effect')

if __name__=='__main__': tests()
