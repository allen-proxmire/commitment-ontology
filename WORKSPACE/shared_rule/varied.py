"""Fit the coefficients in the tangent of a pair of equal pulse angles."""
from stages import *
from allocation import adj,pauli
from scipy.linalg import eigh

def basis():
    # Singles use the -iS convention. The inverse pulse contributes the opposite.
    settings=pairs+[(i,) for i in range(1,13)]
    V,G,rows=propagate(12,settings)
    W=flat(V[:,[i for i,r in enumerate(rows) if r[-1]['waiting'][0]!=None]])
    B=flat(V[:,[i for i,r in enumerate(rows) if r[-1]['bank']!=None]])
    u,s,_=np.linalg.svd(W.transpose(1,0,2).reshape(W.shape[1],-1),full_matrices=False)
    Q=u[:,s>1e-10]
    assert np.linalg.norm(W-Q@(adj(Q)@W))<1e-10
    return Q,adj(Q)@W,B

def coeff(F):
    zero=F[:1]
    middle=np.stack([F[i-13]-F[j-13] for i,j in pairs[1:]])
    full=F[1:67]
    return zero,middle,full

def terms(F,op):
    a,b,c=coeff(F)
    q=lambda u,v: u@op@adj(v)
    return np.concatenate([q(a,a),q(b[:11],a)+q(a,b[:11]),q(b,b)+q(a,c)+q(c,a),
                            q(b,c)+q(c,b),q(c,c)])

def solve(Q,W,B,goal,steps=120):
    axes=pauli if goal!='input' else pauli[1:]
    n=W.shape[1]
    def product(X):
        a,b,c=coeff(X)
        q=lambda u,v:adj(u)@v
        return np.concatenate([q(a,a),q(b[:11],a)+q(a,b[:11]),q(b,b)+q(a,c)+q(c,a),
                                q(b,c)+q(c,b),q(c,c)])
    D=product(B)+product(W)/2
    weight=np.repeat([1,0,2,0,1],[1,11,66,66,66])
    A=np.empty((len(axes),len(D),n*n),complex)
    for j,p in enumerate(axes):
        A[j]=terms(W,p).reshape(len(D),-1)
    t=np.einsum('sij,kji->ks',-D,axes).real
    if goal=='constant':
        t[0]-=weight*(weight@t[0])/(weight@weight)
        A[0]-=weight[:,None]*(weight@A[0])[None,:]/(weight@weight)
    elif goal!='input':
        t[0]+=2*goal*weight
    A=A.reshape(-1,n*n)
    t=t.ravel()
    e,v=eigh((A@adj(A)).real)
    L=(v[:,e>1e-12]/np.sqrt(e[e>1e-12])).T
    assert np.linalg.norm(v[:,e<=1e-12].T@t)<1e-10
    print('independent constraints, dimension',len(L),n)
    H=L@A
    b=L@t
    del A
    x=np.zeros(n*n,complex)
    for i in range(steps):
        y=b-(H.conj()@x).real
        z=(y@H).reshape(n,n)
        if i%10==0 or i==1:
            gap=(y@b-.5*abs(np.linalg.eigvalsh(z)).sum())/np.linalg.norm(y@L,1)
            
            if gap>1e-8:
                co=(y@L).reshape(4,-1)
                co[0]-=weight*(weight@co[0])/(weight@weight)
                return co
        u,q=np.linalg.eigh(x.reshape(n,n)+z)
        if max(abs(u))<.5-1e-8:
            print('found',i,'extreme shifts',u[[0,-1]].round(9).tolist())
            return x.reshape(n,n)+z
        x=((q*np.clip(u,-.49999,.49999))@adj(q)).ravel()
    raise RuntimeError('unresolved')

def audit(Q,X,co):
    # Independent check using the actual walk at five physical angles.
    theta=np.linspace(0,np.pi/2,5)
    T=np.stack([np.cos(theta)**(4-i)*np.sin(theta)**i for i in range(5)],axis=1)
    coeffs=np.zeros((5,66,4))
    coeffs[0,0]=co[:,0]
    coeffs[1,:11]=co[:,1:12].T
    coeffs[2:]=co[:,12:].T.reshape(3,66,4)
    v=np.linalg.solve(T.T,coeffs.reshape(5,-1)).reshape(5,66,4)
    v/=abs(v).sum()
    assert abs(v[:,:,0].sum())<1e-11
    Y=np.zeros_like(X)
    rhs=0.
    samples=[]
    for i,angle in enumerate(theta):
        V,B,_=cases(pairs[1:],angle)
        W=adj(Q)@flat(V)
        assert np.linalg.norm(flat(V)-Q@W)<1e-9
        D=B+adj(W)@W/2
        J=D+adj(W)@X@W
        ev=np.linalg.eigvalsh(J)
        samples.append(np.einsum('sij,kji->sk',J,pauli[1:]).real.ravel())
        print('angle, one-winner range, max input span',round(np.rad2deg(angle),2),
              round(ev.min(),9),round(ev.max(),9),round(np.ptp(ev,axis=1).max(),11))
        K=np.einsum('sk,kij->sij',v[i],pauli)
        Y+=(W@K@adj(W)).sum(axis=0)
        rhs-=np.einsum('sij,sji->',K,D).real
    err=abs(np.linalg.solve(T,np.array(samples))).max()
    assert err<1e-9
    ceiling=.5*abs(np.linalg.eigvalsh(Y)).sum()
    assert rhs>ceiling+1e-6
    print('traceless coefficient errors < 1e-9')
    print('required, attainable ceiling, gap',*[round(x,10) for x in (rhs,ceiling,rhs-ceiling)])
    # Zero coefficient of the common unknown target, regardless of its value.
    # Each row of this witness multiplies the four Pauli traces of J.
    return v

if __name__=='__main__':
    Q,W,B=basis()
    X=solve(Q,W,B,'input')
    co=solve(Q,W,B,'constant')
    assert X.shape==(158,158) and co.shape==(4,210)
    witness=audit(Q,X,co)
