"""Exact state and operation tests for shared recipients and coherent routes."""
from itertools import product
import numpy as np
from exchange import gate,hit

basis=np.eye(2,dtype=complex)
zero,one=basis
plus=(zero+one)/np.sqrt(2)


def ket(*args):
    out=np.array([1.])
    for a in args:
        out=np.kron(out,a)
    return out


def act(psi,u,axes):
    n=psi.size.bit_length()-1
    order=list(axes)+[j for j in range(n) if j not in axes]
    arr=psi.reshape((2,)*n).transpose(order).reshape(len(u),-1)
    return (u@arr).reshape((2,)*n).transpose(np.argsort(order)).ravel()


def rho(psi,axes):
    n=psi.size.bit_length()-1
    order=list(axes)+[j for j in range(n) if j not in axes]
    a=psi.reshape((2,)*n).transpose(order).reshape(2**len(axes),-1)
    return a@a.conj().T


def distance(a,b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def revisit(x):
    # A route qubit selects a marked or blank recipient for an H photon.
    # Tensor order: route, old, new, photon.
    state=ket(plus,one,zero,zero)
    def step(psi,s):
        return np.concatenate([act(z,s,[i,2]) for i,z in enumerate(psi.reshape(2,-1))])
    final=step(state,gate(x))
    back=step(final,gate(-x))
    assert np.allclose(back,state)
    p=abs(gate(x)[3,0])**2
    visibility=2*abs(rho(final,[0])[0,1])
    assert np.isclose(visibility,np.sqrt(max(0.,1-p)))
    assert np.isclose(rho(final,[2])[1,1],p/2)
    # Unread projection onto the fresh recipient's two sectors, then undo.
    parts=[act(final,np.outer(z,z),[2]) for z in basis]
    returned=sum(abs(state.conj()@step(z,gate(-x)))**2 for z in parts)
    assert np.isclose(returned,(p/2)**2+(1-p/2)**2)
    # Append an independent spatial path. It remains coherent.
    assert np.isclose(2*abs(rho(ket(plus,final),[0])[0,1]),1)
    return p,visibility,returned


def histories():
    # Two signals with fixed time slots A and B to each of three recipients.
    # H in an active slot. Absent slots have an idle register with no gate.
    # Subsets are routing settings, not memory supplied to the recipient.
    m=3
    cases=0
    for bits in product(range(2),repeat=2*m):
        state=ket(*([zero]*(3*m)))
        for i,on in enumerate(bits):
            if on:
                state=act(state,gate(0),[i%m,m+i])
        idx=int(np.argmax(abs(state)))
        labels=list(map(int,format(idx,'09b')))
        union=[max(bits[i],bits[m+i]) for i in range(m)]
        assert np.isclose(abs(state[idx]),1)
        assert labels[:m]==union
        assert sum(labels[m:])==sum(union)
        for i in range(m):
            assert labels[m+i]==bits[i] and labels[2*m+i]==bits[m+i]*(1-bits[i])
        for i in reversed(range(2*m)):
            if bits[i]:
                state=act(state,gate(0).conj().T,[i%m,m+i])
        assert np.isclose(state[0],1)
        cases+=1
    return cases


def shared(x):
    # Two incident H photons, same initially blank recipient in slot order.
    s=gate(x)
    z=ket(zero,zero,zero)
    ab=act(act(z,s,[0,1]),s,[0,2])
    ba=act(act(z,s,[0,2]),s,[0,1])
    p=abs(s[3,0])**2
    assert np.allclose(rho(ab,[0]),rho(ba,[0]))
    assert np.isclose(rho(ab,[0])[1,1],1-(1-p)**2)
    # Operational A -> B influence. A either bypasses or interacts.
    skip=act(z,s,[0,2])
    d=distance(rho(ab,[2]),rho(skip,[2]))
    assert np.isclose(d,p*p)
    return d,abs(ab.conj()@ba)


if __name__=='__main__':
    print('verified routing patterns', histories())
    print('x  p(fresh) route_visibility projected_return A->B_distance order_overlap')
    for x in (0,.1,.5,1,2,5):
        print(f'{x:g}',*(f'{z:.8f}' for z in (*revisit(x),*shared(x))))
    print('kappa/Gamma=1 independent packets, two visits per shared recipient')
    p=hit(1)
    print('A->B difference in V probability',p*p)
    # Distribution for two overlapping footprints: A reaches 0,1 and B 1,2.
    marks=np.array([1.])
    for q in (p,1-(1-p)**2,p):
        marks=np.convolve(marks,[1-q,q])
    print('0,1,2,3 marked:',marks)
    assert np.isclose(np.arange(4)@marks,4*p-p*p)
