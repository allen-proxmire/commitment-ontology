"""Work supply for a fixed rule and an energy-preserving recovery with a retained flag."""
from sector_maps import *
from allocation import split

def check_restriction(V,B,r):
    # Allow any mixing inside each total-energy and payment block.
    bl=list(blocks(V,r,'payment'))
    dims=[w.shape[1] for _,_,w in bl]
    H,t,L=system(V,B,bl,'input')
    x=0*H[0]
    for i in range(21):
        y=t-(H.conj()@x).real
        z=y@H
        if i==20:
            # Rebuild certificate directly from original amplitudes.
            co=(y@L).reshape(len(V),3)
            co/=abs(co).sum()
            from allocation import pauli
            D=np.einsum('sk,kij->sij',co,pauli[1:])
            W=flat(V)
            need=np.einsum('sij,sji->',D,-B-adj(W)@W/2).real
            upper=0.
            for _,_,w in bl:
                R=w[:,:,0]
                Z=(R@D@adj(R)).sum(0)
                upper+=abs(np.linalg.eigvalsh(Z)).sum()/2
            assert need>upper+1e-7
            print('no extra energy reference, required, allowed, gap',
                  *[round(v,10) for v in (need,upper,need-upper)])
            return
        sol=[]
        for A in split(x+z,dims):
            d,q=np.linalg.eigh(A)
            sol.append(((q*np.clip(d,-.499,.499))@adj(q)).ravel())
        x=np.concatenate(sol)

def calibrated(block,N):
    # Reference supported at 0..N-1. Restrict each conserved energy
    # shell to the available levels. Counts of common shells give the factor.
    level=np.arange(len(block))%3
    factor=1-abs(level[:,None]-level[None,:])/N
    return block/factor

def root(M):
    d,q=np.linalg.eigh(M)
    assert min(d)>-1e-10
    return (q*np.sqrt(np.maximum(d,0)))@adj(q)

def recover(effects):
    # One degenerate energy shell, auxiliary states all degenerate.
    d,q=np.linalg.eigh(effects)
    lo,hi=d[0],d[-1]
    pos=np.argmin(abs(d-.5))
    p=d[pos]
    a=(hi-p)/(hi-lo)
    code=np.column_stack((q[:,pos],np.sqrt(a)*q[:,0]+np.sqrt(1-a)*q[:,-1]))
    assert np.linalg.norm(adj(code)@effects@code-p*I)<1e-10
    no,yes=root(np.eye(len(d))-effects),root(effects)
    H=np.block([[no,yes],[yes,-no]])
    assert np.linalg.norm(adj(H)@H-np.eye(len(H)))<1e-10
    print('equal-energy code, persistent flag probabilities',round(1-p,10),round(p,10))
    # After the flag is copied, use an outcome-controlled unitary to
    # restore the two columns, keeping the flag readable.
    U=np.linalg.qr(code,mode='complete')[0]
    U[:,:2]=code
    overlap=[]
    for K,prob in ((no,1-p),(yes,p)):
        col=K@code/np.sqrt(prob)
        assert np.linalg.norm(adj(col)@col-I)<1e-10
        Q=np.linalg.qr(col,mode='complete')[0]
        Q[:,:2]=col
        R=U@adj(Q)
        assert np.linalg.norm(adj(R)@R-np.eye(len(R)))<1e-10
        assert np.linalg.norm(R@K@code-np.sqrt(prob)*code)<1e-10
        overlap.append(adj(code)@R@K@code)
    for phi in np.arange(100)*np.pi/50:
        v=np.array([1,np.exp(1j*phi)])/np.sqrt(2)
        rho=sum(np.outer(M@v,(M@v).conj()) for M in overlap)
        assert np.linalg.norm(rho-np.outer(v,v.conj()))<1e-10
    print('100 superpositions restored < 1e-10; code coherence retained, outcome independent of input')
    print('extreme eigenstates, unequal answer chance, maximum residual contrast',
          *[round(v,10) for v in (lo,hi,np.sqrt(lo*hi)+np.sqrt((1-lo)*(1-hi)))])

def main():
    V,B,r=cases()
    check_restriction(V,B,r)
    rule=fit(V,B,r,'payments','store','input')
    for n in range(3,101):
        values=[np.linalg.eigvalsh(calibrated(X,n)) for _,_,X in rule]
        radius=max(abs(x).max() for x in values)
        print('reference levels, peak shift',n,round(radius,10))
        if radius<.5-1e-10:
            break
    assert radius<.5
    rebuilt=[]
    for idx,name,X in rule:
        Y=calibrated(X,n)
        full=.5*np.eye(len(X))+Y
        level=np.arange(len(full))%3
        pulled=np.zeros_like(X)
        for e in range(n+2):
            ids=np.where((level<=e)&(e-level<n))[0]
            L=np.ix_(ids,ids)
            # A basis vector here has work level j and reference e-j.
            assert np.all(level[ids]+(e-level[ids])==e)
            pulled[L]+=full[L]/n
        assert np.max(abs(pulled-.5*np.eye(len(X))-X))<1e-10
        rebuilt.append((idx,name,pulled-.5*np.eye(len(X))))
    J=evaluate(V,B,rebuilt)
    assert np.ptp(np.linalg.eigvalsh(J),axis=-1).max()<1e-9
    print('all 67 input spans < 1e-9, initial mean reference energy in gap units',(n-1)/2)
    # Distinct demonstration inside a single shell (reference + store).
    recover(full)
if __name__=='__main__':
    main()
