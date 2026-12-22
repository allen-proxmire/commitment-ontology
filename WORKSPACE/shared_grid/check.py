"""Reconstruct a four-component spinor and apply the unreduced operator."""
import numpy as np
from cube import reduce_index,operators,matrix,green

pauli=[np.array(z) for z in ([[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]
alpha=[np.kron(pauli[0],s) for s in pauli]
beta=np.diag([1,1,-1,-1])

def expand(R,v):
    K,signs,x,bits,w,lookup=operators(R)
    coords=np.indices((2*R+1,)*3).reshape(3,-1).T-R
    y=np.zeros((len(coords),4),complex)
    for mask in range(8):
        b=np.array([(mask>>i)&1 for i in range(3)])
        pair,s=reduce_index(coords,np.tile(b,(len(coords),1)))
        ind=lookup[tuple(pair.T)]
        spin=np.array([1.,0.,0.,0.],complex)
        for j in (2,1,0):
            if b[j]:
                spin=-1j*alpha[j]@spin
        y+=((s*v[ind]/np.sqrt(w[ind]))[:,None])*spin
    return y.reshape((2*R+1,)*3+(4,))

def full(R,y,M,a,spread,N):
    r=np.abs(np.indices((2*R+1,)*3)-R)
    g=green(R)[tuple(r)]-spread/6*(r.sum(axis=0)==0)
    out=N*M*(y@beta)-4*np.pi*a*N*N*y*g[...,None]
    for j in range(3):
        f=np.roll(y,-1,j)
        back=np.roll(y,1,j)
        f.swapaxes(0,j)[-1]=0
        back.swapaxes(0,j)[0]=0
        out+=N*N*((f-back)@alpha[j].T/(2j)+.5*(y-(f+back)/2)@beta)
    return out

if __name__=='__main__':
    rng=np.random.default_rng(125)
    for R in (2,4,7):
        for spread,N in ((0.,1.),(.5,.9)):
            pars=(R,1.2,.5,spread,N)
            H=matrix(*pars)
            u=rng.normal(size=H.shape[0])+1j*rng.normal(size=H.shape[0])
            u/=np.linalg.norm(u)
            y=expand(R,u)
            residual=np.linalg.norm(full(R,y,*pars[1:])-expand(R,H@u))
            print(R,spread,N,np.linalg.norm(y),residual)
            assert abs(np.linalg.norm(y)-1)<1e-12 and residual<1e-12

def check_axial(R):
    from move import axial
    H,V,x,bx,c=axial(R)
    # Explicit map without x parity restriction.
    dims=(2*R+2,2*R+1,2*R+1)
    yz=[(i,j) for i in [0]+list(range(2,2*R+2)) for j in [0]+list(range(2,2*R+2))
        if i<=j and (i!=j or i%2==0)]
    slots={pair:k for k,pair in enumerate(yz)}
    def reconstruct(u):
        Y=np.zeros((*dims,4),complex)
        for a in np.ndindex(*dims):
            i,j,k=a
            j-=R
            k-=R
            for mask in range(8):
                bits=[(mask>>s)&1 for s in range(3)]
                if (not j and bits[1]) or (not k and bits[2]):
                    continue
                m=2*abs(j)+bits[1]
                n=2*abs(k)+bits[2]
                if m==n and m%2:
                    continue
                idx=(2*i+bits[0])*len(yz)+slots[tuple(sorted([m,n]))]
                sign=(-1)**(bits[1]*(j<0)+bits[2]*(k<0)+bits[1]*bits[2]*(m>n))
                weight=2**(int(j!=0)+int(k!=0)+int(m!=n))
                y=np.array([1.,0.,0.,0.],complex)
                for d in (2,1,0):
                    if bits[d]:
                        y=-1j*alpha[d]@y
                Y[a]+=sign*u[idx]*y/np.sqrt(weight)
        return Y
    u=np.random.default_rng(R).normal(size=H.shape[0])
    u/=np.linalg.norm(u)
    y=reconstruct(u)
    r=np.indices(dims)-R
    g=green(R+1)
    v=-4*np.pi*.5*(.6*g[tuple(abs(r))]+.4*g[tuple(abs(r-np.array([1,0,0])[:,None,None,None]))])
    z=1.8*(y@beta)+y*v[...,None]
    for j in range(3):
        f=np.roll(y,-1,j)
        back=np.roll(y,1,j)
        f.swapaxes(0,j)[-1]=0
        back.swapaxes(0,j)[0]=0
        z+=(f-back)@alpha[j].T/(2j)+.5*(y-(f+back)/2)@beta
    err=np.linalg.norm(z-reconstruct(H@u+(.6*V[0]+.4*V[1])*u))
    print('axial',R,err)
    assert err<1e-12

if __name__=='__main__':
    check_axial(3)
