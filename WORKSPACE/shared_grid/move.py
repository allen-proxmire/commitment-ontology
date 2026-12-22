"""Move the source by one link. The state evolves in the original site basis."""
import numpy as np
from itertools import combinations_with_replacement
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import LinearOperator,eigsh
from cube import green

def axial(R,M=1.8,a=.5):
    # The source moves along x from 0 to 1. Keep both x parities at
    # every x. Only y,z reflections and y-z exchange are used.
    pairs=np.array(list(combinations_with_replacement([0]+list(range(2,2*R+2)),2)))
    pairs=pairs[(pairs[:,0]!=pairs[:,1])|(pairs[:,0]%2==0)]
    p=np.column_stack([np.repeat(np.arange(4*R+4),len(pairs)),np.tile(pairs,(4*R+4,1))])
    n=len(p)
    x=p//2
    x[:,0]-=R
    b=p%2
    beta=(-1)**b.sum(axis=1)
    mult=(1+(p[:,1]!=p[:,2]).astype(int))*2**(x[:,1:]!=0).sum(axis=1)
    lookup=np.full((4*R+6,2*R+4,2*R+4),-1,int)
    lookup[tuple(p.T)]=np.arange(n)
    rows,cols,vals=[],[],[]
    def push(xx,bb,coef):
        yz=2*abs(xx[:,1:])+bb[:,1:]
        sign=np.prod(np.where(bb[:,1:],np.sign(xx[:,1:]),1),axis=1)
        sign*=np.where(bb[:,1]*bb[:,2],np.sign(yz[:,1]-yz[:,0]),1)
        idx=2*(xx[:,0]+R)+bb[:,0]
        k=lookup[idx,*np.sort(yz,axis=1).T]
        ok=np.where((idx>=0)&(k>=0))[0]
        rows.append(ok)
        cols.append(k[ok])
        vals.append((coef*sign)[ok]*np.sqrt(mult[ok]/mult[k[ok]]))
    for j in range(3):
        bb=b.copy()
        bb[:,j]=1-bb[:,j]
        s=(-1)**b[:,:j].sum(axis=1)*(2*b[:,j]-1)
        for d in (-1,1):
            xx=x.copy()
            xx[:,j]+=d
            push(xx,b,-.25*beta)
            push(xx,bb,.5*d*s)
    K=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsr()
    H=K+diags((M+1.5)*beta)
    assert max(abs((H-H.T).data),default=0)<1e-14
    G=green(R+1)
    V=[-4*np.pi*a*G[tuple(abs(x-[site,0,0]).T)] for site in (0,1)]
    return H,V,x[:,0],b[:,0],lookup[2*R,0,0]

def start(R):
    H,(v0,v1),x,bx,center=axial(R)
    A=H+diags(v0)
    vec=np.zeros(len(x))
    vec[center]=1.
    e,u=eigsh(LinearOperator(H.shape,matvec=lambda t:A@(A@t),dtype=float),k=1,which='SA',tol=1e-11,v0=vec)
    E=np.sqrt(e[0])
    initial=u[:,0]
    target=initial.reshape(2*R+2,-1)[::-1].ravel()*(-1)**bx
    assert max(np.linalg.norm(A@initial-E*initial),
               np.linalg.norm(H@target+v1*target-E*target))<1e-8
    return A,v1-v0,x,initial,target,E

def evolve(data,T,dt):
    A,dv,x,initial,target,E=data
    state=initial.astype(complex)
    n=round(T/dt)
    dt=T/n
    for j in range(n):
        s=(j+.5)/n
        # Charge fraction at the right endpoint. Its derivative is the
        # current through the link in units of one source charge.
        v=(s-np.sin(2*np.pi*s)/(2*np.pi))*dv
        term=state
        out=state.copy()
        for k in range(1,19):
            term=(-1j*dt/k)*(A@term+v*term)
            out+=term
        state=out
    err=abs(np.linalg.norm(state)-1)
    assert err<1e-8
    return abs(target@state)**2,x@(abs(state)**2)-x@(initial**2),err

if __name__=='__main__':
    for R in (6,9,12):
        data=start(R)
        _,_,x,u,v,E=data
        print('R E initial-x target-x sudden-overlap-squared',R,E,x@(u**2),x@(v**2),(v@u)**2,flush=True)
        print('T dt final-fidelity mean-displacement norm-error')
        for T in (2,8,32,128):
            for step in (.25,.125) if R==9 else (.25,):
                print(T,step,*(f'{z:.9g}' for z in evolve(data,T,step)),flush=True)
