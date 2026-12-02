"""D10: which engager takes a pattern: a race at C8's contact rates, against C8's draw clause as written.

C8's contact: a source coupled by V to a final state of width Gamma; for |V| < hbar Gamma/4 the
slow eigenvalue is lambda ~ -2V^2/(hbar^2 Gamma) (hbar = 1). Here each engager i is a final state f_i
of width Gamma_i, coupled by V_i to the pattern's amplitude at its site. The flux into engager i is
J_i(t) = Gamma_i |c_fi(t)|^2.
 Race: engager i fires first with chance  P_race(i) = int J_i dt  (hazard = flux / survival; the Born
       identification, chance = possibility share, applied to rates).
 C8 as written: the time of engagement from the total hazard, then the engager drawn from |a|^2 at the
       engagers' places at that time: P_C8(i) = int J_tot(t) w_i(t) dt, w_i = |a(e_i,t)|^2 / sum_j |a(e_j,t)|^2.
 C8 with line weight: the engager drawn from R_i |a(e_i,t)|^2, R_i = 4V_i^2/Gamma_i (C8's two clauses read together).
 Standard quantum mechanics with absorbing detectors gives P_race.
Model: 1D step H = sin k sigma_x + (m + r(1 - cos k)) sigma_z on a ring of N places (r = 1/2), each
engager a two-component final state coupled to both components at its site.
Cases: A frozen pattern (no step), equal and unequal engagers; B a packet moving past three engagers;
C a packet split over two engagers then moving.
"""
import json
import numpy as np
from scipy.linalg import expm

sx = np.array([[0, 1], [1, 0]], complex); sz = np.diag([1., -1]).astype(complex)
r = 0.5


def step_H(N, m, hop=True):
    H = np.zeros((2 * N, 2 * N), complex)
    for s in range(N):
        H[2*s:2*s+2, 2*s:2*s+2] = (m + r) * sz
        if hop:
            t = (s + 1) % N
            T = sx / (2j) - (r / 2) * sz          # sin k sigma_x + r(1 - cos k) sigma_z in place form
            H[2*t:2*t+2, 2*s:2*s+2] += T; H[2*s:2*s+2, 2*t:2*t+2] += T.conj().T
    return H


def run(N, m, engagers, psi0, T_end, dt, hop=True):
    """engagers: list of (site, V, Gamma). Returns P_race, P_C8, leftover norm."""
    ne = len(engagers); D = 2 * N + 2 * ne
    H = np.zeros((D, D), complex); H[:2*N, :2*N] = step_H(N, m, hop)
    for i, (s, V, G) in enumerate(engagers):
        f = 2 * N + 2 * i
        for c in range(2):
            H[2*s+c, f+c] += V; H[f+c, 2*s+c] += V
            H[f+c, f+c] += -0.5j * G + (m + r) * (1 if c == 0 else -1)   # final state centred on the pattern's level
    U = expm(-1j * H * dt)
    psi = np.zeros(D, complex); psi[:2*N] = psi0
    Prace = np.zeros(ne); PC8 = np.zeros(ne); PC8w = np.zeros(ne)
    R = np.array([4 * V**2 / G for (s, V, G) in engagers])   # C8's contact rate per unit |a|^2
    for _ in range(int(T_end / dt)):
        J = np.array([G * np.sum(np.abs(psi[2*N+2*i:2*N+2*i+2])**2) for i, (s, V, G) in enumerate(engagers)])
        a2 = np.array([np.sum(np.abs(psi[2*s:2*s+2])**2) for (s, V, G) in engagers])
        Prace += J * dt
        if a2.sum() > 0:
            PC8 += J.sum() * (a2 / a2.sum()) * dt
            PC8w += J.sum() * (R * a2 / (R * a2).sum()) * dt
        psi = U @ psi
    return Prace, PC8, PC8w, float(np.sum(np.abs(psi)**2))


def packet(N, x0, k0, w, m):
    x = np.arange(N); env = np.exp(-(x - x0)**2 / (2 * w**2)) * np.exp(1j * k0 * x)
    # positive-energy spinor at k0
    h = np.sin(k0) * sx + (m + r * (1 - np.cos(k0))) * sz; e, v = np.linalg.eigh(h); u = v[:, 1]
    psi = np.zeros(2 * N, complex)
    for s in range(N): psi[2*s:2*s+2] = env[s] * u
    return psi / np.linalg.norm(psi)


out = {}
N = 60
# Case A: frozen pattern on three engager sites, amplitudes sqrt(0.5), sqrt(0.3), sqrt(0.2)
amps = np.sqrt([0.5, 0.3, 0.2]); sites = [10, 20, 30]
psi0 = np.zeros(2 * N, complex)
for a, s in zip(amps, sites): psi0[2*s] = a
for label, VG in (("equal (V=0.05, Gamma=1)", [(0.05, 1.0)] * 3), ("unequal (V=0.05,0.02,0.08; Gamma=1,0.5,2)", [(0.05, 1.0), (0.02, 0.5), (0.08, 2.0)])):
    eng = [(s, V, G) for s, (V, G) in zip(sites, VG)]
    Pr, Pc, Pw, left = run(N, 0.3, eng, psi0, 8000, 0.5, hop=False)
    out[f"A frozen, {label}"] = {"|a|^2": [0.5, 0.3, 0.2], "race": Pr.round(4).tolist(), "C8 as written": Pc.round(4).tolist(), "C8 with line weight R_i": Pw.round(4).tolist(), "left": round(left, 5)}

# Case B: packet moving right past three equal engagers
psiB = packet(N, 8, 0.6, 3.0, 0.2)
eng = [(20, 0.05, 1.0), (30, 0.05, 1.0), (40, 0.05, 1.0)]
Pr, Pc, Pw, left = run(N, 0.2, eng, psiB, 120, 0.1)
out["B moving packet, three equal engagers"] = {"race": Pr.round(4).tolist(), "C8 as written": Pc.round(4).tolist(), "C8 with line weight R_i": Pw.round(4).tolist(), "left": round(left, 4)}

# Case C: packet split in two (left and right movers) onto two unequal engagers
psiC = (packet(N, 30, 0.6, 3.0, 0.2) + packet(N, 30, -0.6, 3.0, 0.2)); psiC /= np.linalg.norm(psiC)
eng = [(18, 0.05, 1.0), (42, 0.10, 1.0)]
Pr, Pc, Pw, left = run(N, 0.2, eng, psiC, 60, 0.1)
out["C split packet, two unequal engagers (V=0.05, 0.10)"] = {"race": Pr.round(4).tolist(), "C8 as written": Pc.round(4).tolist(), "C8 with line weight R_i": Pw.round(4).tolist(), "left": round(left, 4)}
print(json.dumps(out, indent=1)); json.dump(out, open("d10_out.json", "w"), indent=1)
