"""C8 broad optical contact and autonomous hand-on history-sector desk model.
Python 3; numpy/scipy. Units ħ=c=1.
Two polarization rails carry an already correlated marker, wholly inside D.
Finite lossless lead, no stochastic threshold collapse or full microscopic QED.
"""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import simpson
from math import sqrt, log, cos, pi

L=1200                 # finite chain; ends well outside the main packet in this run
OMEGA=20.              # positive carrier energy
J=5.                   # lead hopping; half bandwidth 2J
G=sqrt(2.5)            # surface self-energy at line center gives Gamma=2G^2/J=1
GAMMA=2*G*G/J
DETUNING=.10           # final contact state detuned from input
times=np.linspace(0,80,3201)
thresholds=(1,4,16,50)
U=100.                 # remote equal-energy alternatives
# contact s=0, e=1, fresh records through history prefix j-1 at site j>=2.
# Every history carries one optical trigger in a distinct mode; fresh
# degenerate material record labels are appended at each local hand-on.
# Count is a record-prefix proxy, not a claim of exact C8 N counting.

def model(V):
    diag=np.zeros(L+2)
    diag[1]=DETUNING
    hops=np.full(L+1,J)
    hops[0]=V
    hops[1]=G
    H0=diags([hops,diag,hops],[-1,0,1],format='csr')
    H=H0+OMEGA*diags(np.ones(L+2),format='csr')
    psi0=np.zeros(L+2,complex); psi0[0]=1
    # Subtract the carrier identity only in evolution (global phase).
    states=expm_multiply(-1j*H0,psi0,start=times[0],stop=times[-1],
                         num=len(times),endpoint=True)
    amps=states.T
    Hpsi=(H@amps).T
    # H_i={Pi_i,H}/2; local energy, with bonds counted half at each end.
    E=np.real(states.conj()*Hpsi)
    norms=np.sum(abs(states)**2,axis=1)
    total=E.sum(axis=1)
    # Components of H_i psi: at i, and at i+/-1. J_ij=-2 Im <H_i psi|H_j psi>.
    center=(diag+OMEGA)*states
    center[:,1:]+=0.5*hops*states[:,:-1]
    center[:,:-1]+=0.5*hops*states[:,1:]
    right=0.5*hops*states[:,:-1]
    left=0.5*hops*states[:,1:]
    F1=-2*np.imag(center[:,:-1].conj()*left+right.conj()*center[:,1:])
    F2=-2*np.imag(right[:,:-1].conj()*left[:,1:])
    div=np.zeros_like(E)
    div[:,:-1]+=F1; div[:,1:]-=F1
    div[:,:-2]+=F2; div[:,2:]-=F2
    dpsi=(-1j*H0@amps).T
    Hdpsi=(H@dpsi.T).T
    dE=np.real(dpsi.conj()*Hpsi+states.conj()*Hdpsi)
    diffres=np.max(abs(dE+div))
    intres=np.max(abs(E[-1]-E[0]+simpson(div,x=times,axis=0)))
    normerr=np.max(abs(norms-1))
    energydrift=np.max(abs(total-OMEGA))
    farend=np.max(np.sum(abs(states[:,-20:])**2,axis=1))
    ps=abs(states[:,0])**2
    rate=log(ps[400]/ps[1600])/(times[1600]-times[400])
    predicted=4*V*V/GAMMA*((GAMMA/2)**2/(DETUNING**2+(GAMMA/2)**2))
    assert normerr<1e-9 and energydrift<1e-8 and diffres<1e-10 and intres<1e-5
    assert farend<1e-12
    print(f"V={V:.3f}, Gamma~{GAMMA:.3g}, limit={GAMMA/4:.3g}, source decay observed {rate:.6f}, weak C8 approximation {predicted:.6f}")
    print(f"  max norm error {normerr:.3e}; total detector energy drift {energydrift:.3e}")
    print(f"  local differential residual {diffres:.3e}; integrated residual {intres:.3e}; far-end occupation {farend:.3e}")
    probs={N:np.sum(abs(states[:,N+1:])**2,axis=1) for N in thresholds}
    for t in (10,40,80):
        i=int(round(t/(times[1]-times[0])))
        print(f"  t={t}, threshold occupancies [N=1,4,16,50]: "+", ".join(f"{probs[N][i]:.6f}" for N in thresholds))
    # Projecting across the active bond may change detector total energy;
    # external threshold readout energy is NOT included by this projection.
    i=1600; N=50
    st=states[i]
    mask_yes=np.arange(len(st))>=N+1
    yes=np.where(mask_yes,st,0); no=np.where(~mask_yes,st,0)
    unread=np.vdot(yes,H@yes).real+np.vdot(no,H@no).real
    cut=-2*np.real(hops[N]*st[N].conj()*st[N+1])
    assert abs(unread-np.vdot(st,H@st).real-cut)<1e-12
    print(f"  threshold projector commutator norm = {abs(hops[N]):.6f}; unread threshold projection delta E = {cut:+.3e}")
    for side,mask in (("reached",mask_yes),("not reached",~mask_yes)):
        sel=np.where(mask,st,0)
        prob=np.vdot(sel,sel).real
        if prob>1.e-12:
            post=np.vdot(sel,H@sel).real/prob
            print(f"  t=40 N=50 {side}: conditional detector energy {post:.9f}, difference from 20 {post-OMEGA:+.3e}")
    return probs

print("Closed optical history-sector lead, two rails, carrier energy 20.")
print("The width is a band-center approximation, threshold is a prefix occupation, not a first-passage measurement.")
A=model(.08); B=model(.16)
print("\nMarker-only selection: rail projectors commute with full block Hamiltonian; each rail started with same energy 20.")
for p in (.1,.5,.9):
    before=np.array([p*U,(1-p)*U,OMEGA])
    ra=np.array([U,0.,OMEGA])-before
    rb=np.array([0.,U,OMEGA])-before
    assert max(abs(ra.sum()),abs(rb.sum()),np.max(abs(p*ra+(1-p)*rb)))<1.e-12
    print(f"p_A={p:.1f}: local residual A result {ra}, B result {rb}, total zero in each")
print("\nTerminal threshold measurement N=50, p_A=1/2, conditional A weights:")
for t in (10,40,80):
    i=int(round(t/(times[1]-times[0])))
    fa,fb=A[50][i],B[50][i]
    p_yes=(fa+fb)/2; p_no=1-p_yes
    py=fa/(fa+fb); pn=(1-fa)/(2-fa-fb)
    assert abs(p_yes*py+p_no*pn-.5)<1e-12
    print(f"  t={t}: reached probability {p_yes:.6f}, A|reached {py:.6f}, A|not reached {pn:.6f}, unconditional A=.5")
print("Identical rails would give A|reached=A|not reached=.5 (whenever defined).")
print("\nExact kinematic checks for a photon absorbed by a free rest detector, then forward re-emitted.")
for M,epsilon in ((100.,1.),(100.,20.),(1000.,20.)):
    Mstar=sqrt(M*M+2*M*epsilon)
    P=epsilon
    E=sqrt(Mstar*Mstar+P*P)
    assert abs(E-M-epsilon)<1e-10
    assert abs(E-epsilon-M)<1e-10 and P-epsilon==0
    print(f"  M={M:g}, photon energy={epsilon:g}, rest excitation={Mstar-M:.9f}, kinetic recoil={E-Mstar:.9f}, momentum={P:g}")
print("Forward emission of the same-energy photon returns the station to its initial rest mass and momentum.")
print("Rail degeneracy and forward geometry are idealizations; recoil dynamics not simulated in the finite lead.")
print("All desk checks passed.")
