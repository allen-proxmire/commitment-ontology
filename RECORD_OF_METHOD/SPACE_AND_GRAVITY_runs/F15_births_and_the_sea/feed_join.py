"""A join whose links strengthen as their feed fills (desk, one dimension).
As gradual_birth.py entry B, but the ramp is lam(t) = 1 - exp(-t/tau): a link's strength tracking a feed that fills
at a fixed rate 1/tau. Run to t = 12 tau (lam = 1 - 6e-6), then energy above the grown ring's lowest state."""
import os, numpy as np, sys, importlib.util
spec=importlib.util.spec_from_file_location("g",os.path.join(os.path.dirname(os.path.abspath(__file__)),"gradual_birth.py")); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
def run(N,tau,kind,dt=0.05):
    Hc,Ho,Hn,Hl=g.build(N); D=2*(N+1)
    w,v=np.linalg.eigh(Hc+Ho+Hl); occ=v[:,w<0]; assert occ.shape[1]==N+1
    Ttot=12*tau if kind=='exp' else tau; steps=max(1,int(round(Ttot/dt))); h=Ttot/steps; I=np.eye(D)
    for i in range(steps):
        t=(i+0.5)*h
        lam=1-np.exp(-t/tau) if kind=='exp' else np.sin(0.5*np.pi*t/tau)**2
        H=Hc+(1-lam)*(Ho+Hl)+lam*Hn
        occ=np.linalg.solve(I+0.5j*h*H,(I-0.5j*h*H)@occ)
    Hf=Hc+Hn; wf=np.linalg.eigvalsh(Hf); E0=wf[wf<0].sum(); q,_=np.linalg.qr(occ)
    return np.trace(q.conj().T@Hf@q).real-E0
N=160
print("ring %d; energy left (hbar c / l)"%N)
for tau in (1,2,4,8,16,32):
    print("  feed time tau = %2d: exponential fill %.3e   | smooth sin^2 join over T = 4 tau for comparison %.3e"%(tau,run(N,tau,'exp'),run(N,4*tau,'sin')),flush=True)
