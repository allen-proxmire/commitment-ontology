# D2: the mass walls as the ring grows, against the overlap Hamiltonian (2 Dec 2026)

Not registered: a desk run; no ruling rests on it. Question: does the step's wall construction (B4) tend, as the ring grows, to an overlap-type operator, the starting point of Craig's chiral measure (arXiv:2610.09093)?

**Setup.** Model A: B4's step, three space directions × an inner ring of 2L places, mass walls ±0.5, r = ½ in all four directions, L = 8, 16, 24. For each 3-momentum k on the path Γ → X → M → R → Γ: the lowest positive-energy pair (degenerate), with γ₅ diagonalised inside it, its handedness and its weight within four places of a wall. Model B: the overlap Hamiltonian of Creutz, Horváth and Neuberger (hep-lat/0110009), the only overlap-based lattice Hamiltonian in the literature, built from the same three-direction Wilson kernel:

D_w = A(k) + iγ·s(k), A(k) = −M + r W(k), W = Σ_j(1 − cos k_j), s_j = sin k_j
V = D_w (D_w† D_w)^{−1/2}, D = 1 + V, h = γ₀D, q₅ = γ₅(1 − D/2), q₅² + h²/4 = 1

with M = ½, r = ½, so both models put the edge of the light region at A(k) = 0, that is W(k) = 1. B's energies are scaled by M, so both give |E| → |k| at small k. Free fermions.

**Results.**

| region | step's walls, L = 24 | overlap Hamiltonian |
|---|---|---|
| W < 1 (A < 0) | a state on each wall, ⟨γ₅⟩ = ±1 to e^{−κL}; E = \|s(k)\| to 4–5 digits (0.3827, 0.7071, 0.9239, 1.2251 against \|s\| = 0.383, 0.707, 0.924, 1.225); wall weight 0.52–0.98 (0.52 at W = 0.88, near the edge) | one light species per handedness; q₅ falls smoothly from 1 (0.999 at \|k\| = 0.05, 0.85 at W = 0.29); E below \|s\| (0.339, 0.526, 0.631) |
| W = 1 (A = 0) | wall weight 0.36: the wall state leaves | q₅ = 0.707, E = 0.707 |
| W > 1, including every corner | no wall state; lowest states spread through the ring (wall weight ≤ 0.17), handedness below 1, \|E\| ≥ 0.52 (0.52 at X, 1.51 at M, 2.51 at R) | still defined; q₅ → 0 and E → 1 at the corners |

The rate at which handedness becomes exact falls toward the edge: 1 − |⟨γ₅⟩| ∝ e^{−κL} with κ = 0.87, 0.69, 0.51 per place at W = 0.04, 0.35, 0.52 (clean exponentials, L = 4–24).

**Reading.**
1. Same structure. Both give one light, handed species per sign, the same edge (A(k) = 0) and no light copies at the corners.
2. Not the same operator. As L grows the walls give a light sector that exists only inside W < 1, with the plain lattice dispersion |sin k|. The overlap Hamiltonian acts on the whole zone, keeps a modified handedness q₅ everywhere and has a different dispersion. No limit of the ring produces the overlap operator on its own.
3. Why the Euclidean bridge does not carry over. Domain-wall fermions become overlap fermions by integrating the extra direction out of an action: a fermion determinant with a Pauli–Villars subtraction (Neuberger 1998; Kikukawa and Noguchi 1999). The extra coordinate is not physical time there either; what matters is the determinant. On a real-time step there is no such determinant. Integrating the ring out of the step's Hamiltonian gives an effective Hamiltonian for the walls that depends on the energy, not a fixed lattice operator.
4. Craig's measure is built for a Euclidean overlap operator. No lattice Hamiltonian yet has exact Ginsparg–Wilson chirality together with a gauge-invariant chiral measure (Clancy, arXiv:2312.08647, 2023). Exact chiral symmetries of 3+1-dimensional lattice Hamiltonians have been found with symmetries that are not on-site (Gioia and Thorngren, arXiv:2503.07708, 2025). In the Creutz–Horváth–Neuberger Hamiltonian, the chiral charge commutes with the fermion part but not with the electric-field term. So carrying a chiral gauge measure into a real-time step is an open problem for lattice field theory generally, not CO's alone.

Files: `d2_run.py`, `d2_out.json`.
