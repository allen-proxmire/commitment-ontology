"""Finite isometry on the two input paths, including the funding history.

Use orthogonal labels for unequal discrete states. B's fractional progress
is modeled separately as a movable pointer. A retained copy is another bit.
"""
import numpy as np
from echo import root,verify

H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
plus=np.array([1.,1.])/np.sqrt(2)

def states(x):
    # entries: free L/R, recorded L/R, destination of airborne packet
    # (0 absent, 1 left, 2 right), A count, B count, signed link progress.
    s=(1.75,1.75,0.,0.,0,0,0,0.)
    out=[s]
    for t,kind,f,c,pending in x.events:
        r=list(s[2:4])
        dest,n=s[4:6]
        if kind=='A':
            r[int(x.route[n]=='R')]+=.5
            n+=1
        elif kind=='send':
            dest=2 if s[0]>f[0] else 1
        elif kind=='arrive':
            assert dest and f[dest-1]==s[dest-1]+1
            dest=0
        else:
            raise AssertionError(kind)
        s=(*f,*r,dest,n,0,round(c,12)+0.)
        assert sum(s[:4])+int(bool(dest))==3.5 and int(bool(dest))==pending
        out.append(s)
    return out

def permutation(n,i,j):
    U=np.eye(n)
    U[[i,j]]=U[[j,i]]
    return U

def controlled(U,V):
    return np.kron(np.diag([1.,0.]),U)+np.kron(np.diag([0.,1.]),V)

def rotate(theta):
    c,s=np.cos(theta),np.sin(theta)
    return np.array([[c,-s],[s,c]])

def encode(d,copy=False,undo=False,remote=False,sigma=None,verbose=False):
    # Isometry from the two input paths to path x budget x log x copy x B
    x,y=verify(d)
    tracks=[states(w) for w in (x,y)]
    basis=list(dict.fromkeys(tracks[0]+tracks[1]))
    n=len(basis)
    assert tracks[0][0]==tracks[1][0] and tracks[0][-1]==tracks[1][-1]
    U=np.kron(I,np.eye(n)[:,[0]])
    for j in range(1,len(tracks[0])):
        steps=[permutation(n,basis.index(w[j-1]),basis.index(w[j])) for w in tracks]
        W=controlled(*steps)
        assert np.allclose(W.T@W,np.eye(2*n))
        U=W@U
        if verbose:
            env=(U@plus).reshape(2,n)
            print('step',j,x.events[j-1][1],'budget overlap',round(2*env[0]@env[1],10))
    z=np.array([[1.],[0.]])
    # Log the first side coherently. The log commutes with all route-controlled
    # steps, so its creation can be evaluated here. Optionally leave a copy.
    U=np.kron(U,z)
    if copy:
        U=controlled(np.eye(n*2),np.kron(np.eye(n),X))@U
    U=np.kron(U,z)
    if remote:
        assert copy
        U=np.kron(np.eye(2*n),controlled(I,X))@U
    if undo:
        assert copy
        U=controlled(np.eye(n*4),np.kron(np.eye(n),np.kron(X,I)))@U
    # Endpoint overlap of two pure equal-width Gaussian pointers.
    gap=abs(x.phase[1]-y.phase[1])
    assert sigma is not None or gap<1e-12
    theta=0. if sigma is None else np.arccos(np.exp(-gap**2/(8*sigma**2)))
    U=np.kron(U,z)
    U=controlled(np.eye(n*8),np.kron(np.eye(n*4),rotate(theta)))@U
    assert np.allclose(U.T@U,I)
    return U

def ports(U,phases):
    amplitudes=U@np.stack([np.ones(len(phases)),np.exp(1j*np.asarray(phases))])/np.sqrt(2)
    out=(H@amplitudes.reshape(2,-1)).reshape(2,-1,len(phases))
    P=(abs(out)**2).sum(axis=1)
    assert np.allclose(P.sum(axis=0),1.)
    return P

def check(U):
    p=np.linspace(0,2*np.pi,361)
    a=ports(U,p)[0]
    V=a.max()-a.min()
    left,right=U.T.reshape(2,2,-1)[[0,1],[0,1]]
    assert abs(V-abs(left@right))<1e-12
    # Check plus/minus and position preparations as complete joint states.
    assert np.allclose(U@U.T/2,(U@H)@(U@H).T/2)
    assert np.allclose((a[:180]+a[180:360])/2,.5)
    return a[0],a[90],a[180],V

if __name__=='__main__':
    print("joint two-port sweep. phase 0, pi/2, pi, visibility")
    for name,flags in [('totals only',{}),('stored order',dict(copy=True)),
                       ('order uncomputed',dict(copy=True,undo=True)),
                       ('another copy survives',dict(copy=True,undo=True,remote=True))]:
        U=encode(root(),verbose=not flags,**flags)
        print(name,*np.round(check(U),10))
    print('delay .15, assumed B progress width and output')
    for width in (.01,.001,.0005,.0001):
        print(width,*np.round(check(encode(.15,sigma=width)),10))
    print('conditional output after measuring order log in complementary basis')
    U=encode(root(),copy=True)
    n=U.shape[0]//16
    for phase in (0.,np.pi/2,np.pi):
        amp=U@np.array([1,np.exp(1j*phase)])/np.sqrt(2)
        joint=(np.abs(np.einsum('ij,kl,jnlbt->inkbt',H,H,amp.reshape(2,n,2,2,2)))**2).sum(axis=(1,3,4))
        assert np.allclose(joint.sum(0),.5) and np.allclose(joint.sum(1),.5)
        cond=joint[0]/joint.sum(axis=0)
        assert np.allclose(cond,(1+np.array([1,-1])*np.cos(phase))/2)
        print(round(phase,6),*np.round(cond,10),'pooled',round(joint[0].sum(),10))
