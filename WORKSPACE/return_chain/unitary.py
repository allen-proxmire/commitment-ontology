"""Small full-state controls. Keep all recipient alternatives and all exit modes."""
import numpy as np
from chain import gate,law
from histories import orders,successful
from memory import design,amplitudes


def interact(y,j,g):
    z=np.moveaxis(y,j,-2)
    z[...]=np.einsum('ik,...k->...i',g,z.reshape(z.shape[:-2]+(4,))).reshape(z.shape)


def initial(n):
    y=np.zeros((2,)*(n+1),complex)
    y.flat[0]=1
    return y


def straight(n,w,swap):
    y=initial(n)
    g=gate(2*w)
    for j in range(n):
        interact(y,j,g)
        if swap:
            y=y[...,::-1].copy()
    weights=abs(y.reshape(-1,2))**2
    dist=np.bincount([i.bit_count() for i in range(2**n)],weights=weights.sum(axis=1))
    assert np.allclose(dist,law(n,1/(1+4*w*w),'swap' if swap else 'direct'))
    for j in reversed(range(n)):
        if swap:
            y=y[...,::-1].copy()
        interact(y,j,g.conj().T)
    assert np.allclose(y,initial(n))


def stopped(n,w,route):
    y=initial(n)
    g=gate(2*w)
    exits=[]
    for j in route:
        flip=route[:len(exits)].count(j)%2
        if flip:
            y=y[...,::-1].copy()
        interact(y,j,g)
        if flip:
            y=y[...,::-1].copy()
        # V is now the successful port. Swap H failure to a fresh empty
        # output. Put the successful V back on H for the next stage.
        exits.append(y[...,0].copy())
        y[...,0]=y[...,1]
        y[...,1]=0
    assert np.isclose(sum(np.linalg.norm(t)**2 for t in exits)+np.linalg.norm(y)**2,1)
    if len(route)==n:
        p=1/(1+4*w*w)
        assert np.allclose([np.linalg.norm(t)**2 for t in exits],[(1-p)*p**j for j in range(n)])
        assert np.isclose(abs(y.reshape(-1,2)[-1,0])**2,p**n)
    else:
        assert np.allclose(y,successful(route,w)[0]*initial(n))
    for j in reversed(route):
        y[...,1]=y[...,0]
        y[...,0]=exits.pop()
        flip=route[:len(exits)].count(j)%2
        if flip:
            y=y[...,::-1].copy()
        interact(y,j,g.conj().T)
        if flip:
            y=y[...,::-1].copy()
    assert np.allclose(y,initial(n))


def shared(n,w):
    y=initial(n)
    width,b=design(n)
    stages=[gate(2*w/k,q) for k,q in zip(width,b)]
    for j,g in enumerate(stages):
        interact(y,j,g)
    a=amplitudes(w,width,b)
    assert np.allclose(y.flat[0],a[0])
    for j in range(n):
        assert np.isclose(y.reshape(-1,2)[2**(n-j-1),1],a[1+j])
    # Route V through the reversed list, retaining the H bypass.
    bypass=y[...,0].copy()
    y[...,0]=0
    for j in reversed(range(n)):
        interact(y,j,stages[j])
    assert np.isclose(y.flat[0],a[1:]@a[1:])
    assert np.isclose(np.linalg.norm(y)**2+np.linalg.norm(bypass)**2,1)


if __name__=='__main__':
    for n in range(1,8):
        for w in (-.24,0,.025,.27,1.2):
            straight(n,w,False)
            straight(n,w,True)
            stopped(n,w,list(range(n)))
            for route in orders(n).values():
                stopped(n,w,route)
            shared(n,w)
    print('Full-state checks passed: n=1..7, five detunings, seven configurations.')
