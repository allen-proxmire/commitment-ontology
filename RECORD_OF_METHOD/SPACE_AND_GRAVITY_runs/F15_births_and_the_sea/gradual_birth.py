"""One place joined gradually on a long ring: the energy left in the sea against the joining time (desk).
Ring of N places, two components, massless step, r = 1/2, lowest state filled; antiperiodic. A new place sits between two
neighbours, joined to nothing at first, its lower state (sz = -1) filled. Over a time T the direct link between the two
neighbours fades as 1 - lam and the two links through the new place grow as lam, lam = sin^2(pi t / 2T).
H(t) = (1 - lam) H_old + lam H_new, on-site lift terms scaled with their links. The filled states are carried by H(t)
(Crank-Nicolson steps), and the energy above the grown ring's lowest state is read at the end, in hbar c / l."""
import numpy as np, sys
r=0.5; sx=np.array([[0,1],[1,0]],complex); sz=np.diag([1.,-1.]).astype(complex)
def build(N):
    # places 0..N-1 old in ring order, place N the new one, between old p and p+1 (p = N//2 - 1); wrapped link between N-1 and 0 (antiperiodic)
    D=2*(N+1); p=N//2-1
    def link(H,a,b,w,s=1.0):
        hop=s*(-0.5j*sx-0.5*r*sz)
        H[2*a:2*a+2,2*b:2*b+2]+=w*hop; H[2*b:2*b+2,2*a:2*a+2]+=w*hop.conj().T
        H[2*a:2*a+2,2*a:2*a+2]+=0.5*w*r*sz; H[2*b:2*b+2,2*b:2*b+2]+=0.5*w*r*sz
    Hc=np.zeros((D,D),complex)                               # links common to both
    for n in range(N):
        m=(n+1)%N
        if n==p: continue
        link(Hc,n,m,1.0,-1.0 if m==0 else 1.0)
    Ho=np.zeros((D,D),complex); link(Ho,p,p+1,1.0)           # the direct link
    Hn=np.zeros((D,D),complex); link(Hn,p,N,1.0); link(Hn,N,p+1,1.0)
    Hl=np.zeros((D,D),complex); Hl[2*N:2*N+2,2*N:2*N+2]=r*sz   # the new place's own lift term at its final size
    return Hc,Ho,Hn,Hl
def run(N,T,dt=0.05,own_lift=False):
    Hc,Ho,Hn,Hl=build(N); D=2*(N+1)
    w,v=np.linalg.eigh(Hc+Ho); occ=v[:,w<-1e-9]              # old ring's filled states (new place decoupled: two zero modes excluded)
    e=np.zeros(D,complex); e[2*N+1]=1; occ=np.column_stack([occ,e])
    assert occ.shape[1]==N+1
    steps=max(1,int(round(T/dt))); h=T/steps; I=np.eye(D)
    for i in range(steps):
        lam=np.sin(0.5*np.pi*(i+0.5)/steps)**2; H=Hc+(1-lam)*Ho+lam*Hn+((1-lam)*Hl if own_lift else 0)
        occ=np.linalg.solve(I+0.5j*h*H,(I-0.5j*h*H)@occ)
    Hf=Hc+Hn; wf=np.linalg.eigvalsh(Hf); E0=wf[wf<0].sum()
    q,_=np.linalg.qr(occ); return np.trace(q.conj().T@Hf@q).real-E0
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 240
    print("ring of %d places"%N)
    for own,name in ((False,"A: the new place joined from nothing (its two states start level)"),(True,"B: the new place carries its own lift term from the start (its states split by 2r before it is joined)")):
        print(name); prev=None
        for T in (0.01,1,2,4,8,16,32,64):
            e=run(N,T,own_lift=own); s="" if prev is None or T<=1 else "  (falls by %.1f per doubling of the time: power %.2f)"%(prev/e,np.log2(prev/e)); prev=e
            print("  joining time %6.2f: energy left %.3e%s"%(T,e,s),flush=True)
