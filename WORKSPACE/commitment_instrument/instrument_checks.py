"""Finite energy-resolved commitment comparator, normalized hbar=1."""
import numpy as np
from scipy.linalg import eigh
I2=np.eye(2); X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
A=np.array([1.,0.]); B=np.array([0.,1.])
plus=(A+B)/np.sqrt(2); minus=(A-B)/np.sqrt(2)
u=np.column_stack((plus,minus))
eps=4.; J=.7
def opnorm(X): return np.linalg.norm(X,ord=2)
def expect(rho,H): return np.trace(rho@H).real

def model(L,omega=J):
    """Ready basis (+,-) x ladder (0..L+1).
    Captured basis A,B x same ladder. Null returns unmodified ready sector.
    Reference support 1..L avoids both ineligible endpoint states."""
    N=L+2; n=np.arange(N)
    hin=np.diag(np.concatenate([eps-J+omega*n, eps+J+omega*n]))
    hout=np.diag(np.tile(eps+omega*n,2))
    W=np.zeros((2*N,2*N))
    for k,s in enumerate((1,-1)):
        for j in range(N):
            out=j-s
            if 0<=out<N:
                W[out,k*N+j]=u[0,k]
                W[N+out,k*N+j]=u[1,k]
    Q=W.T@W
    M0=np.eye(2*N)-Q
    RA=np.diag(np.r_[np.ones(N),np.zeros(N)]); RB=np.eye(2*N)-RA
    Ms=[RA@W,RB@W]
    assert np.allclose(Q@Q,Q) and np.allclose(M0@M0,M0)
    assert np.allclose(M0.T@M0+sum(M.T@M for M in Ms),np.eye(2*N))
    return hin,hout,W,M0,Ms

def metrics(L,b,verbose=False):
    hi,ho,W,M0,Ms=model(L); N=L+2
    b=np.array(b,dtype=complex); b=b/np.linalg.norm(b)
    assert b.shape==(N,) and abs(b[0])+abs(b[-1])<1e-12
    F=np.kron(u.T,b[:,None])  # maps two input site columns to ready basis
    E=[F.conj().T@M.T@M@F for M in Ms]
    eta=np.vdot(b[:-2],b[2:]).real
    assert np.allclose(E[0],(I2+eta*Z)/2) and np.allclose(E[1],I2-E[0])
    assert np.allclose(M0@F,0)
    if verbose:
        print(f"L={L:2}; overlap={eta:.9f}; correct site={E[0][0,0].real:.9f}")
    return eta,E
def uniform(L):
    return np.r_[0,np.ones(L)/np.sqrt(L),0]
def optimum(L):
    m=(L+1)//2; b=np.zeros(L+2)
    b[1:2*m:2]=np.sqrt(2/(m+1))*np.sin(np.pi*np.arange(1,m+1)/(m+1))
    return b
def density(v): return np.outer(v,v.conj())

print("Energy-resolved irreversible commitment instrument: conditional comparator")
print("1. Exact algebra of ready/terminal/null sectors")
L=8; N=L+2
hi,ho,W,M0,Ms=model(L)
assert np.allclose(ho@W,W@hi)
for M in Ms: assert np.allclose(ho@M,M@hi)
assert np.allclose(hi@M0,M0@hi)
assert np.allclose(M0@W.T,0)
# Consequence: every input energy eigenspace maps into identical output energy eigenspace.
# A reversible block swap on ready+terminal sectors, where eligible, gives the same W.
P=W.T@W; Q=W@W.T; zero=np.zeros_like(W); iden=np.eye(2*N)
SW=np.block([[iden-P,W.T],[W,iden-Q]])
Htotal=np.block([[hi,zero],[zero,ho]])
assert np.allclose(SW@SW,np.eye(4*N))
assert np.allclose(SW@Htotal,Htotal@SW)
print(f"isometry energy residual={opnorm(ho@W-W@hi):.3g}; swap commutator={opnorm(SW@Htotal-Htotal@SW):.3g}")
# Hold ħ then release 1-delta, with delta as example only; null does not write.
delta=.1; stock=3.0; record=2.0
assert np.isclose(stock+record,stock-delta+record+delta)
print(f"action ledger: ready free={stock:g}, archived R={record:g}; success free={stock-delta:g}, R={record+delta:g}, null unchanged (q=1, delta=.1 illustrative)")

print("\n2. Opposite energy exchange, common record amount")
n0=4
for k,s in enumerate((1,-1)):
    v=np.zeros(2*N); v[k*N+n0]=1
    for r,M in enumerate(Ms):
        out=M@v; p=np.vdot(out,out).real; state=out/np.sqrt(p)
        E0=np.vdot(v,hi@v).real; E1=np.vdot(state,ho@state).real
        resE=np.vdot(state,np.diag(np.tile(J*np.arange(N),2))@state).real
        assert np.isclose(E0,E1) and np.isclose(p,.5)
        assert np.linalg.norm((ho-E0*iden)@state)<1e-12
        print(f"energy sign s={s:+d}; outcome={'AB'[r]}; p={p:.3f}; pattern delta={s*J:+.3f}; reservoir delta={resE-J*n0:+.3f}; total={E1:.3f}")

print("\n3. Site information needs coherent reservoir energy")
b=np.zeros(N); b[n0]=1
metrics(L,b,True)
print("uniform coherent reference")
for L in (1,3,8,31,101):
    e,_=metrics(L,uniform(L),True)
    assert np.isclose(e,max(0,(L-2)/L))
print("optimal finite-support coherent reference (one parity chain)")
for L in (1,3,8,31,101):
    e,_=metrics(L,optimum(L),True)
    m=(L+1)//2
    assert np.isclose(e,np.cos(np.pi/(m+1)))
    T=np.diag(np.ones(max(0,L-2)),2)+np.diag(np.ones(max(0,L-2)),-2) if L>=3 else np.zeros((L,L))
    assert np.isclose(e,eigh(T/2,eigvals_only=True)[-1])
L=8; N=L+2; hi,ho,W,M0,Ms=model(L)
b=uniform(L); rho_s=density(u.T@A)
pure=np.kron(rho_s,density(b)); incoh=np.kron(rho_s,np.diag(abs(b)**2))
p_pure=expect(pure,Ms[0].T@Ms[0]); p_incoh=expect(incoh,Ms[0].T@Ms[0])
assert np.isclose(p_pure,.875) and np.isclose(p_incoh,.5)
assert np.allclose(np.diag(pure),np.diag(incoh))
print(f"identical incoming energy populations: coherent correct={p_pure:.6f}; dephased correct={p_incoh:.6f}")
# Local CP instrument: compare remote marginal, using the effective reservoir ready isometry.
F=np.kron(u.T,b[:,None]); kraus=[M@F for M in Ms]
bell=np.array([1.,0.,0.,1.])/np.sqrt(2); rho=density(bell)
after=sum(np.kron(K,I2)@rho@np.kron(K,I2).conj().T for K in kraus)
remote=np.trace(after.reshape(2*N,2,2*N,2),axis1=0,axis2=2)
assert np.allclose(remote,I2/2)
print("nonselective local instrument preserves remote Bell marginal")

print("\n4. Energy conservation by sector is not conditional expectation conservation")
b=np.zeros(N); b[[1,3,5]]=np.sqrt([.1,.4,.5])
v=np.kron(u.T@A,b); rin=density(v)
mu=expect(rin,hi)
print(f"initial energy expectation={mu:.9f}")
pall=[]; ee=[]
for r,M in enumerate(Ms):
    out=M@v; p=np.vdot(out,out).real; st=out/np.sqrt(p)
    E=np.vdot(st,ho@st).real; var=np.vdot(st,ho@ho@st).real-E**2
    print(f"outcome={'AB'[r]}; p={p:.9f}; conditional E={E:.9f}; variance={var:.9f}; difference={E-mu:+.9f}")
    pall.append(p); ee.append(E)
assert np.isclose(np.dot(pall,ee),mu) and max(abs(np.array(ee)-mu))>1e-4
# Verify preservation of each total-energy spectral weight nonselectively.
energy_bins=np.unique(np.round(np.diag(hi),10))
for eng in energy_bins:
    pin=np.sum(abs(v[np.isclose(np.diag(hi),eng)])**2)
    pout=sum(np.sum(abs((M@v)[np.isclose(np.diag(ho),eng)])**2) for M in Ms)
    assert np.isclose(pin,pout)
print(f"weighted E={np.dot(pall,ee):.9f}; all total-energy spectral weights preserved")

print("\n5. Eligibility boundary, null without debit")
v=np.kron(u.T@A,np.eye(N)[0])
for name,M,H in [('null',M0,hi),('A',Ms[0],ho),('B',Ms[1],ho)]:
    out=M@v; p=np.vdot(out,out).real; E=np.vdot(out,H@out).real/p
    print(f"{name}: p={p:.6f}; conditional total energy={E:.6f}; retained delta={'0' if name=='null' else 'delta'}")
assert np.isclose(np.vdot(M0@v,M0@v).real,.5)
assert np.allclose(M0@v,np.kron(np.array([1/np.sqrt(2),0]),np.eye(N)[0]))
print("null state inferred energy changes although no positive record is written in this comparator")

print("\n6. Resonance under strain; independently chosen reservoir spectrum")
for omega in (.7,.72,.8):
    hi,ho,W,_,_=model(8,omega)
    defect=opnorm(ho@W-W@hi)
    assert np.isclose(defect,abs(omega-J))
    print(f"reservoir gap={omega:.2f}, link gap/2={J:.2f}, energy-intertwining defect={defect:.6f}")
print("\n7. Record-free transit with identical endpoint pattern phase")
# E=hbar*omega, action units hbar; compare fixed-energy histories spanning whole periods.
for cycles in (1,2,10):
    phase=np.exp(-2j*np.pi*cycles)
    required=4*np.pi*cycles  # total P6 light draw / (delta*hbar)
    assert np.isclose(phase,1)
    print(f"cycles={cycles:2}; endpoint phase={phase.real:.3f}; literal P6 draw/(delta*hbar)={required:.6f}; single C3-sized debit=1")
print("All assertions passed.")
