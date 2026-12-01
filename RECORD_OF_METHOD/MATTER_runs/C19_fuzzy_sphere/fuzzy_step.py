"""A two-state step on a fuzzy sphere (desk check of known results, for the comparison with CO's lattice step).
Places are not points: three N x N matrices X_a = J_a (spin (N-1)/2) do not commute. A field is an N x N matrix Phi
(one entry per pair of the N states). Turning: L_a Phi = [J_a, Phi]. Two-state Dirac operator: D = sigma . L + 1."""
import numpy as np
def spin(N):
    j=(N-1)/2; m=j-np.arange(N); Jz=np.diag(m).astype(complex); Jp=np.zeros((N,N),complex)
    for i in range(1,N): Jp[i-1,i]=np.sqrt(j*(j+1)-m[i]*(m[i]+1))
    return (Jp+Jp.conj().T)/2,(Jp-Jp.conj().T)/(2j),Jz
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex)
for N in (4,8,12):
    J=spin(N); I=np.eye(N)
    L=[np.kron(Ja,I)-np.kron(I,Ja.T) for Ja in J]            # [J_a, .] on vec(Phi), N^2 x N^2
    lap=sum(La@La for La in L); ev=np.round(np.linalg.eigvalsh(lap),8)
    vals,cnt=np.unique(ev,return_counts=True)
    ok=all(abs(v-l*(l+1))<1e-6 and c==2*l+1 for l,(v,c) in enumerate(zip(vals,cnt)))
    D=sum(np.kron(s,La) for s,La in zip((sx,sy,sz),L))+np.eye(2*N*N)
    dv,dc=np.unique(np.round(np.linalg.eigvalsh(D),8),return_counts=True)
    # exact turning symmetry: D commutes with total turning K_a = L_a + sigma_a/2
    K=[np.kron(np.eye(2),La)+np.kron(s,np.eye(N*N))/2 for s,La in zip((sx,sy,sz),L)]
    comm=max(abs(D@Ka-Ka@D).max() for Ka in K)
    print("N = %2d: %d field states. Scalar: energies l(l+1), l = 0..%d, each 2l+1 times: %s. Two-state step: energies %s with counts %s; turning symmetry broken by %.0e" % (N,N*N,N-1,ok,", ".join("%+g"%v for v in dv),[int(c) for c in dc],comm))
# for contrast: CO's lattice step on a ring of 2N places: number of zero-crossings of sin k (states the lift term must remove)
print("lattice ring for contrast: sin k vanishes at k = 0 and k = pi: one extra low state per direction unless lifted (r = 0.5 in CO)")
