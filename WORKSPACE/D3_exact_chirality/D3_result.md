# D3: an exact chiral symmetry of the massless step (2 Dec 2026)

Not registered: a desk run; no ruling rests on it. Question, after Gioia and Thorngren (arXiv:2503.07708): does the step itself, with no walls, carry an exact chiral symmetry that is not on-site?

**The generator.** At m = 0 the step's generator is H(k) = s(k)·α + M(k)β, with s_j = sin k_j, M = rW(k), W = Σ_j(1 − cos k_j), r = ½, E² = s² + M². Here γ₅ = iα₁α₂α₃ commutes with every α_j and anticommutes with β. Projecting γ₅ onto H's two energy bands, P± = (1 ± H/E)/2, gives

S(k) = P₊γ₅P₊ + P₋γ₅P₋ = γ₅ (s² + M (s·α)β) / E²,  S² = (s²/E²)·1.

This is the obvious construction. Since H² = E², P₊OP₊ + P₋OP₋ commutes with H, and with the step, for any operator O, so commuting is automatic. The content is what S does at the light species and at the copies, and how far it reaches in real space.

**Results** (2000 random k; 48³ and 32³ tori for the real-space kernel).

| check | result |
|---|---|
| [S, H] = 0, [S, U] = 0 (automatic; code check) | max 4.7 × 10⁻¹⁶ and 1.3 × 10⁻¹⁵ |
| closed form against the projection | agree to 1.7 × 10⁻¹⁵ |
| at the light node, k → 0 | S → γ₅, ‖S − γ₅‖ = M/E ≈ (r/2)\|k\| = 0.25\|k\| |
| at the seven corners | S = 0 (to 10⁻¹²) |
| spectrum | S² = s²/E²: from 1 at the node to 0 at the corners, continuous, not quantized |
| range in real space, m = 0 | the kernel falls by 10⁻⁷ over 18 places along an axis (48³ torus); the asymptotic tail is a power law, d^{−6}. Fits over d = 4–19 give steeper slopes (−7.8, −7.2) because the tail has not settled; a 160³ torus settles at −6.0 along the axis and the body diagonal. The leading non-analytic term at k = 0, k_iΣ_j k_j⁴/k² (degree 3), gives d^{−(3+3)} |
| range, m = 0.2 | exponential, 0.40 per place; but S(0) = 0, since the mass breaks chirality |

**Reading.**
1. The massless step has an exact chiral symmetry that is not on-site and not quantized. It is the ordinary handedness at the light species and exactly zero on all seven copies at the corners. It is analogous to Gioia and Thorngren's generators, but for a vector-like Dirac species, not their single Weyl fermion. Their single-Weyl charge (equal to the ordinary charge at the light node, zero at the gapped node, S² = cos²(k_z/2), not quantized) comes from a Hamiltonian built for it and is nearest-neighbour.
2. Locality is weaker: quasi-local, with a power-law tail d^{−6} coming from the band touching at the light node, not finite range.
3. The copies carry no handedness under this symmetry. That is a statement about S, not about commitment. It sits beside the needed ruling that the copies are not particles (C1, C4, F1d) and does not decide it.
4. Gauge fields not tested. Three obstructions stand in the way of gauging it: a charge that is not quantized generates the real line, not U(1); it is not on-site; and for a Dirac species the axial charge carries the ABJ anomaly. With link phases the projection gives a symmetry that depends on the field, and at m = 0 nothing keeps it local. The wall named in D2 (a chiral gauge measure on a real-time step) stands.

Files: `d3_run.py`, `d3_out.json`.
