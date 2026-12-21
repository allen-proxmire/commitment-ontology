"""Restrictions from local records on a two-alternative channel."""
import numpy as np
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
P=[(I+a*Z)/2 for a in (1,-1)]
pauli=[X,Y,Z]

def comm(a,b):
    return a@b-b@a

def axes(ops):
    A=np.array([np.concatenate([comm(o,s).ravel() for o in ops]) for s in pauli]).T
    return 3-np.linalg.matrix_rank(np.vstack([A.real,A.imag]),tol=1e-11)

def unread(rho,k):
    return sum(b@rho@b.conj().T for b in k)

def bloch(k):
    return np.array([[np.trace(a@unread(b,k)).real/2 for b in pauli] for a in pauli])

def trace_inside(r):
    return np.trace(r.reshape(2,2,2,2),axis1=1,axis2=3)

if __name__=='__main__':
    rng=np.random.default_rng(314)
    print('independent traceless Hermitian operators commuting with all tested labels')
    for label,ops,n in [('equal rates',[I],3),('two local records',P,1),
                        ('collective records',[(I+X)/2,(I-X)/2],1),
                        ('local and mixing',[Z,X],0)]:
        print(label,axes(ops))
        assert axes(ops)==n
    # Local record = occupation of A or B. Rotate the candidate basis.
    # For an unread two-outcome projection, wrong local outcome is sin^2(theta)/2.
    for deg in (0,15,30,45,90):
        t=np.deg2rad(deg)
        op=X*np.sin(t)+Z*np.cos(t)
        k=[(I+a*op)/2 for a in (1,-1)]
        flip=np.trace(P[1]@unread(P[0],k)).real
        assert abs(flip-.5*np.sin(t)**2)<1e-14
        print('tilt deg, local flip, X and Z retained',deg,flip,*np.diag(bloch(k))[[0,2]])
    # Inside-only update leaves centre statistics invariant even for entangled states.
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    rho=A@A.conj().T
    rho/=np.trace(rho)
    assert np.linalg.norm(trace_inside(unread(rho,[np.kron(I,p) for p in P]))-trace_inside(rho))<1e-14
    # Equal effects on total rate, unequal channels. Real path overlap sets partial loss.
    for s in (1.,.874672514,.29773776,0.):
        k=[P[0]+s*P[1],np.sqrt(1-s*s)*P[1]]
        assert np.allclose(sum(b.T.conj()@b for b in k),I)
        assert np.allclose(bloch(k),np.diag([s,s,1]))
        print('unread marker overlap',s,'Bloch diagonal',np.diag(bloch(k)))
    # Ordinary hidden marker is indistinguishable on accessible observables
    # from site selection for every input, including an entangled spectator.
    V=np.kron(P[0],I)+np.kron(P[1],X)
    plus=(I+X)/2
    joint=V@np.kron(plus,P[0])@V.conj().T
    assert np.allclose(trace_inside(joint),unread(plus,P))
    restored=V.conj().T@joint@V
    projected=V.conj().T@unread(joint,[np.kron(p,I) for p in P])@V
    print('after inverse marker interaction, unitary and selected X',
          np.trace(X@trace_inside(restored)).real,np.trace(X@trace_inside(projected)).real)
    # Trace out an ordinary hidden marker after the controlled flip.
    U=np.kron(V,I)
    J=np.kron(rho,P[0]).reshape((2,)*6).transpose(0,2,1,3,5,4).reshape(8,8)
    out=(U@J@U.conj().T).reshape((2,)*6)
    assert np.allclose(np.trace(out,axis1=1,axis2=4).reshape(4,4),
                       unread(rho,[np.kron(p,I) for p in P]))
    # Explicit test of a rail-preserving controlled interaction and of a
    # noisy meter that can be read in either basis.
    H=np.kron(P[0],X)+np.kron(P[1],Z)
    for s in (X,Y,Z):
        direct=np.linalg.norm(comm(np.kron(s,I),H))
        factored=np.linalg.norm(comm(s,P[0]))*np.linalg.norm(X-Z)
        assert abs(direct-factored)<1e-12
    for k in (0.,.5,.9,1.):
        E=[(I+a*k*Z)/2 for a in (1,-1)]
        K=[np.diag(np.sqrt(np.diag(e))) for e in E]
        # Same two effects. A hidden path tag after the reading removes
        # additional interference while leaving those effects untouched.
        tag=[p@op for op in K for p in P]
        assert all(np.allclose(sum((p@op).conj().T@(p@op) for p in P),e)
                   for op,e in zip(K,E))
        assert abs(bloch(K)[0,0]-np.sqrt(1-k*k))<1e-12
        print('readout bias, square-root X, tagged X',k,bloch(K)[0,0],bloch(tag)[0,0])
