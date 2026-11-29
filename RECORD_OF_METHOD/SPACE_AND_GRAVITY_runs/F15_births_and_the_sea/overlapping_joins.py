"""Many places joined gradually, overlapping in time and reach, on a ring (desk).
As gradual_birth.py's entry B (the new place carries its own lift term from the start), with M links of a ring of N places
each given a new place, join j running from its start time t_j over a time T, lam_j = sin^2(pi s/2).
Energy left above the grown ring's lowest state, per born place, against one join alone at the same T."""
import numpy as np, sys, time
r=0.5; sx=np.array([[0,1],[1,0]],complex); sz=np.diag([1.,-1.]).astype(complex)
def link(H,a,b,w,s=1.0):
    hop=s*(-0.5j*sx-0.5*r*sz)
    H[2*a:2*a+2,2*b:2*b+2]+=w*hop; H[2*b:2*b+2,2*a:2*a+2]+=w*hop.conj().T
    H[2*a:2*a+2,2*a:2*a+2]+=0.5*w*r*sz; H[2*b:2*b+2,2*b:2*b+2]+=0.5*w*r*sz
def run(N,split,starts,T,dt=0.05):
    M=len(split); D=2*(N+M); Hc=np.zeros((D,D),complex); parts=[]
    sset={p:i for i,p in enumerate(split)}
    for n in range(N):
        m=(n+1)%N; s=-1.0 if m==0 else 1.0
        if n in sset:
            j=N+sset[n]; Ho=np.zeros((D,D),complex); link(Ho,n,m,1.0,s)
            Hn=np.zeros((D,D),complex); link(Hn,n,j,1.0); link(Hn,j,m,1.0,s)
            Hl=np.zeros((D,D),complex); Hl[2*j:2*j+2,2*j:2*j+2]=r*sz
            parts.append((Ho,Hn,Hl))
        else: link(Hc,n,m,1.0,s)
    H0=Hc+sum(Ho+Hl for Ho,Hn,Hl in parts); w,v=np.linalg.eigh(H0); occ=v[:,w<0]      # new places: lower state at -r, filled
    assert occ.shape[1]==N+M
    Ttot=max(starts)+T; steps=int(round(Ttot/dt)); h=Ttot/steps; I=np.eye(D)
    dO=[Hn-Ho-Hl for Ho,Hn,Hl in parts]
    for i in range(steps):
        t=(i+0.5)*h; H=H0.copy()
        for j in range(M):
            s=min(max((t-starts[j])/T,0.0),1.0)
            if s>0: H+=np.sin(0.5*np.pi*s)**2*dO[j]
        occ=np.linalg.solve(I+0.5j*h*H,(I-0.5j*h*H)@occ)
    Hf=Hc+sum(Hn for Ho,Hn,Hl in parts); wf=np.linalg.eigvalsh(Hf); E0=wf[wf<0].sum()
    q,_=np.linalg.qr(occ); return (np.trace(q.conj().T@Hf@q).real-E0)/M
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 240
    rng=np.random.default_rng(5)
    for T in (8,16,32):
        one=run(N,[N//2],[0.0],T)
        print("joining time %d: one join alone leaves %.3e"%(T,one),flush=True)
        for frac in (0.1,0.25,0.5):
            M=int(frac*N)
            sp=sorted(rng.choice(N,M,replace=False).tolist()); st=(rng.random(M)*2*T).tolist()
            e=run(N,sp,st,T); near=2*T*frac*0.5
            print("   %3d joins on random links, starts spread over 2T (about %.0f others under way within reach): %.3e per born place, %.2f of one alone"%(M,near,e,e/one),flush=True)
        M=N//4; sp=list(range(0,N,4)); e=run(N,sp,[0.0]*M,T)
        print("   every fourth link at once, all together: %.3e per born place, %.2f of one alone"%(e,e/one),flush=True)
