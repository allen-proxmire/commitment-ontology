"""Which degrees of freedom must be restored? Two qubits and one path qubit."""
import numpy as np

I=np.eye(2)
Z=np.diag([1,-1])
plus=np.ones(2)/np.sqrt(2)
bell=np.array([1.,0,0,1])/np.sqrt(2)
cz=np.diag([1,1,1,-1])


def state(z):
    return np.outer(z,z.conj())


def local(r):
    a=r.reshape(2,2,2,2)
    return a.trace(axis1=1,axis2=3),a.trace(axis1=0,axis2=2)


def dist(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def entropy(r):
    v=np.linalg.eigvalsh(r)
    v=v[v>1.e-13]
    return -v@np.log(v)


def mutual(r):
    return sum(map(entropy,local(r)))-entropy(r)


if __name__=='__main__':
    a=state(bell)
    b=cz@a@cz
    assert np.allclose(local(a),local(b))
    assert np.isclose(dist(a,b),1)
    print('Bell signs: max local distance, joint distance, mutual information (nats)')
    print(max(dist(x,y) for x,y in zip(local(a),local(b))),round(dist(a,b),9),round(mutual(a),9))
    # The conditional physical environment can look unchanged even globally
    # while the path is correlated with it.
    path=state(plus)
    before=np.kron(path,I/2)
    after=cz@before@cz
    p,e=local(after)
    assert np.allclose(e,I/2) and np.allclose(p,I/2)
    assert np.allclose(cz@after@cz,before)
    print('thermal tag: environment distance, visibility before/after/undo',
          round(dist(e,I/2),9),*(round(2*abs(local(r)[0][0,1]),9) for r in (before,after,cz@after@cz)))
    # Mixed product, entropy preserved, local states exactly preserved.
    r=np.kron(np.diag([.3,.7]),np.diag([.8,.2]))
    assert np.allclose(cz@r@cz,r) and abs(mutual(r))<1.e-12
    # Example of small single-part errors with a large collective effect.
    for n in (4,32,128):
        # Compare all blank with one delocalized excitation.
        print('n, per-site distance, joint distance',n,1/n,1)
