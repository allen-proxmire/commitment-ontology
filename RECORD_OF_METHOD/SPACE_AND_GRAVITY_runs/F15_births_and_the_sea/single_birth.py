"""One birth on a long ring: the least energy a rule of reach R can leave in the sea (desk).
Ring of N places, two components, matter's massless step H = sx sin k + sz r(1 - cos k), r = 1/2, lowest state filled
(antiperiodic ends, so no zero mode). One place is born between two neighbours; after it the ring has N+1 places.
A rule of reach R may rearrange, in any way (any unitary on one-pattern states), the born place and the R old places each
side of it; everything farther is left as it was. Least energy above the lowest state of the grown ring, in hbar c/l."""
import numpy as np, scipy.linalg as sl, sys
r=0.5
def ring(N):
    H=np.zeros((2*N,2*N),complex); sx=np.array([[0,1],[1,0]]); sz=np.diag([1.,-1.])
    for n in range(N):
        m=(n+1)%N; s=-1 if m==0 else 1                       # antiperiodic
        hop=s*(-0.5j*sx-0.5*r*sz)                            # term psi_n^dag hop psi_{n+1}: sin k -> (T - T^dag)/(2i), cos k -> (T+T^dag)/2
        H[2*n:2*n+2,2*m:2*m+2]+=hop; H[2*m:2*m+2,2*n:2*n+2]+=hop.conj().T
        H[2*n:2*n+2,2*n:2*n+2]+=r*sz
    return H
def vac(H):
    w,v=np.linalg.eigh(H); vn=v[:,w<0]; return vn@vn.conj().T, w[w<0].sum()
def least(N,R,iters=4000):
    HN=ring(N); G,_=vac(HN); H1=ring(N+1); G1,E1=vac(H1)
    # the wrapped link is moved to the middle of the order, where the born place goes, in the old ring and the grown one alike (consistent)
    def shift(M,n): idx=np.concatenate([(np.arange(n)+n//2)%n]); ii=np.concatenate([[2*i,2*i+1] for i in idx]); return M[np.ix_(ii,ii)]
    G=shift(G,N); H1=shift(H1,N+1)                        
    p=(N+1)//2
    G0=np.zeros((2*N+2,2*N+2),complex); old=[i for i in range(N+1) if i!=p]; io=np.concatenate([[2*i,2*i+1] for i in old])
    G0[np.ix_(io,io)]=G; G0[2*p+1,2*p+1]=1.0                 # born place: sz = -1 state filled (the rule may change it)
    B=np.concatenate([[2*i,2*i+1] for i in range(p-R,p+R+1)]); O=np.setdiff1d(np.arange(2*N+2),B)
    A=H1[np.ix_(B,B)]; Gb=G0[np.ix_(B,B)]; M=H1[np.ix_(B,O)]@G0[np.ix_(O,B)]
    const=np.trace(H1[np.ix_(O,O)]@G0[np.ix_(O,O)]).real
    f=lambda U: (np.trace(A@U@Gb@U.conj().T)+2*np.trace(M@U.conj().T)).real
    U=np.eye(len(B),dtype=complex); fo=f(U); eta=0.5
    for it in range(iters):
        D=A@U@Gb+M                                           # d f / d U^*
        Z=D@U.conj().T; Z=Z-Z.conj().T                       # skew-Hermitian direction
        nz=np.linalg.norm(Z)
        if nz<1e-11: break
        while True:
            Un=sl.expm(-eta*Z)@U; fn=f(Un)
            if fn<fo-1e-4*eta*nz**2/2 or eta<1e-12: break
            eta*=0.5
        U=Un; fo=fn; eta=min(eta*1.5,2.0)
    return f(np.eye(len(B)))+const-E1, fo+const-E1, it
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 400
    print("ring of %d places; with no rearranging the born place (sz = -1 filled, old places as they were) leaves %.3f"%(N,least(N,1,iters=1)[0]))
    prev=None
    for R in (1,2,4,8,16,32):
        e0,e,it=least(N,R,iters=20000); s="" if prev is None else "  (falls by %.1f per doubling of the reach: power %.2f)"%(prev/e,np.log2(prev/e)); prev=e
        print("  reach %2d: least energy left %.3e%s"%(R,e,s),flush=True)
