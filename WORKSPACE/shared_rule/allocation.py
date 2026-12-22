"""A single binary effect designed on all schedules, with optional protected labels."""
from stages import np,I,flat,cases,pairs,to_site
from collections import defaultdict

pauli=np.array([I,[[1,0],[0,-1]],[[0,-1j],[1j,0]],np.diag([1.,-1.])])
def adj(x):
    return x.conj().swapaxes(-1,-2)

def parts(V,rows,keep,access):
    blocks=defaultdict(list)
    for j,(_,x,r,y) in enumerate(rows):
        k={'all':0,'dates':r,'payments':y['seq'],'last':r[-1]}[keep]
        blocks[k].append(j)
    for idx in blocks.values():
        M=V[:,idx]
        if access=='level':
            for j in range(3):
                yield idx,('level',j),M[:,:,j::3,:]
        elif access in ('by_site','left','store'):
            T=(to_site@M).reshape(len(M),len(idx),2,3,2)
            if access=='store':
                yield idx,'store',T.transpose(0,1,3,2,4).reshape(len(M),-1,2,2)
            else:
                for site in range(1 if access=='left' else 2):
                    yield idx,site,flat(T[:,:,site])[:,:,None,:]
        elif access=='memory':
            yield idx,None,M
        elif access=='joint':
            F=flat(M)
            u,s,_=np.linalg.svd(F.transpose(1,0,2).reshape(F.shape[1],-1),full_matrices=False)
            Q=u[:,s>1e-11]
            assert np.linalg.norm(F-Q@(adj(Q)@F))<1e-10
            yield idx,Q,(adj(Q)@F)[:,:,None,:]

def system(V,B,blocks,goal):
    # Unknown effect = I/2 + X in each block. Normalize independent equations.
    F=flat(V)
    D=B+adj(F)@F/2
    H=[]
    for idx,Q,M in blocks:
        n=M.shape[1]
        h=np.zeros((len(V),4,n,n),complex)
        for j in range(M.shape[2]):
            F=M[:,:,j]
            h+=F[:,None]@pauli@adj(F)[:,None]
        H.append(h.reshape(len(V),4,-1))
    a=np.concatenate(H,axis=2)
    t=np.einsum('sij,kji->sk',-D,pauli).real
    if goal=='input':
        a,t=a[:,1:],t[:,1:]
    elif goal=='constant':
        a[:,0]-=a[:,0].mean(0)
        t[:,0]-=t[:,0].mean()
    else:
        t[:,0]+=2*goal
    a=a.reshape(-1,a.shape[-1])
    t=t.ravel()
    e,v=np.linalg.eigh((a@adj(a)).real)
    ok=e>1e-12
    L=(v[:,ok]/np.sqrt(e[ok])).T
    assert np.linalg.norm(v[:,~ok].T@t)<1e-9
    return L@a,L@t,L

def split(z,dims):
    m=0
    for n in dims:
        yield z[m:m+n*n].reshape(n,n)
        m+=n*n
    assert m==len(z)

def fit(V,B,rows,keep,access,goal,limit=150,radius=.4999):
    blocks=list(parts(V,rows,keep,access))
    dims=[b[2].shape[1] for b in blocks]
    a,t,L=system(V,B,blocks,goal)
    x=np.zeros(a.shape[1],complex)
    for i in range(limit):
        y=t-(a.conj()@x).real
        z=y@a
        if i<4 or i%10==0:
            gap=y@t-.5*sum(abs(np.linalg.eigvalsh(Z)).sum() for Z in split(z,dims))
            # Any feasible effect would make this gap nonpositive.
            if gap>1e-8:
                # Rebuild the witness from the original (unwhitened) blocks.
                weights=y@L
                co=weights.reshape(len(V),-1)
                if goal=='input':
                    co=np.c_[np.zeros(len(V)),co]
                if goal=='constant':
                    co[:,0]-=co[:,0].mean()
                D=np.einsum('ik,kab->iab',co,pauli)
                rhs=(0 if isinstance(goal,str) else goal)*I-B-adj(flat(V))@flat(V)/2
                test=np.einsum('iab,iba->',D,rhs).real
                for _,_,M in blocks:
                    Z=sum((M[:,:,j]@D@adj(M[:,:,j])).sum(axis=0) for j in range(M.shape[2]))
                    test-=.5*abs(np.linalg.eigvalsh(Z)).sum()
                assert abs(test-gap)<1e-8
                print('excluded',i,'dual gap',round(test/np.linalg.norm(co.ravel(),1),9))
                return None
        clips=[]
        peak=0.
        for Z in split(x+z,dims):
            d,q=np.linalg.eigh(Z)
            peak=max(peak,abs(d).max())
            clips.append(((q*np.clip(d,-radius,radius))@adj(q)).ravel())
        if peak<.5-1e-8:
            rule=[(idx,Q,(Z+adj(Z))/2) for (idx,Q,_),Z in zip(blocks,split(x+z,dims))]
            J=evaluate(V,B,rule)
            ev=np.linalg.eigvalsh(J)
            residual={'input':np.ptp(ev,axis=1).max(),'constant':np.ptp(ev)}.get(goal)
            if residual is None:
                residual=np.max(abs(ev-goal))
            assert residual<1e-9
            print('found',i,'radius',round(peak,8),'max error < 1e-9, one-winner range',np.round([ev.min(),ev.max()],9).tolist())
            return rule
        x=np.concatenate(clips)
    raise RuntimeError(('unresolved',peak))

def evaluate(V,B,rule):
    F=flat(V)
    J=B+adj(F)@F/2
    for idx,Q,X in rule:
        if isinstance(Q,tuple):
            for j in (Q[1],Q[1]+3):
                M=V[:,idx,j]
                J+=adj(M)@(X@M)
        elif isinstance(Q,int):
            M=flat((to_site@V[:,idx])[:,:,3*Q:3*Q+3])
            J+=adj(M)@(X@M)
        elif isinstance(Q,str):
            for j in range(2):
                M=flat((to_site@V[:,idx])[:,:,3*j:3*j+3])
                J+=adj(M)@(X@M)
        elif Q is None:
            for j in range(6):
                M=V[:,idx,j]
                J+=adj(M)@(X@M)
        else:
            M=adj(Q)@flat(V[:,idx])
            J+=adj(M)@(X@M)
    return J
