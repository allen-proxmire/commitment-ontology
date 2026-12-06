# Capacity and admissibility

*Written under the earlier P2 (P_free ≤ P_max); kept as written. P2 is since restated (appendix §1, Capacity restated): a place's local energy above the vacuum's, the least over observers of T_μν u^μ u^ν times ℓ³, is at most (P_max − P_b)c/ℓ, field energy counted as T_μν.*

**Point.** Lattice constructions of one-handed matter (Lüscher's, and Craig's arXiv:2610.09093) hold only for "admissible" gauge fields: every plaquette's field below a cap at the grid scale. CO has a cap at the grid scale of its own, capacity (P2: P_free ≤ P_max; above it the place commits). The two have the same form. On the sizes available they do not match: capacity at about ħc/ℓ per place (a reading; P_max is not given) allows fields roughly ten times stronger than the proven admissibility bounds, and the field's own zero-point motion already exceeds those bounds. Reading, candidate.

**The admissibility bound.** For every plaquette p, with U(p) the product of link phases around it,

‖1 − U(p)‖ < ε.

It keeps the lattice kernel gapped, which keeps the overlap operator local and its handedness well defined. Proven sufficient values: ε = 1/30 (Hernández, Jansen and Lüscher 1999), improved to ε = 1/(6(2 + √2)) ≈ 0.049 (Neuberger 2000). These are sufficient, not necessary, and were proven for four Euclidean dimensions with a Wilson kernel at r = 1, m₀ = 1; CO's step has three space directions and r = ½. Craig's own constant is in the paper's body and has not been read here.

**Capacity as a field cap.** Two conditions: field energy at a place counts against capacity (the appendix lists field energy as an amount as a separate choice), and P_max corresponds to an energy E_max per place. For light, a plaquette with phase θ has

‖1 − U‖² = 2(1 − cos θ), E_p = (ħc/ℓ)(1 − cos θ)/e², e² = 4πα,

so ‖1 − U‖² = 2e² E_p ℓ/(ħc), and E_p ≤ E_max gives

‖1 − U(p)‖ ≤ √(2e² E_max ℓ/(ħc)).

| | needed E_max ℓ/(ħc) for ε = 1/30 | for ε = 0.049 | ‖1 − U‖ allowed at E_max = ħc/ℓ |
|---|---|---|---|
| α = 1/137 (e² = 0.092) | 0.0061 | 0.013 | 0.43 |
| g² = 0.3 (couplings near the hop scale, rough) | 0.0019 | 0.0040 | 0.77 |

Zero-point motion: for the free field in four dimensions ⟨1 − cos θ⟩ ≈ e²/4, so a typical plaquette has ‖1 − U‖ ≈ e/√2 ≈ 0.21 at α = 1/137 and E_p ≈ 0.25 ħc/ℓ at any coupling.

**Reading.**
1. Same form: a cap on what a place holds is a cap on each plaquette's field, of the admissibility kind. If the two conditions hold, admissibility is a consequence of capacity for some ε, not a separate assumption.
2. Not the same size. The beginning ends at about ħc/ℓ (OPEN_DIRECTIONS, Doublers); read per place, E_max ≈ ħc/ℓ, which allows ‖1 − U‖ up to 0.4–0.8, against proven bounds of 0.03–0.05. Capacity would have to be about a hundredth of ħc/ℓ to imply the proven bounds. P_max is not given, so this is a mismatch with the one estimate there is, not an exclusion.
3. The proven bounds are sufficient only. The checkable version is on the step itself: the plaquette field at which the wall-bound light sector (B4) stops being one-handed. If that is of order 0.4 or more, capacity at ħc/ℓ is enough.
4. Zero-point motion sits between the two. A typical plaquette's fluctuation (0.21) is above the proven bounds (0.03–0.05) and below what capacity at ħc/ℓ allows (0.43). So the proven bounds are not met by the quantum field at α = 1/137 under any reading of capacity; the bounds restrict which fields a construction is proven for, they are not a property of typical fields. A capacity near a quarter of ħc/ℓ per plaquette would cut into the zero-point motion itself.
5. Classical mean fields today are below any of these caps by many orders. In CO the places over capacity are those of the beginning (C7). No rule joins over-capacity to a failure of handedness.

**Not answered.** Whether field energy is held at a place in P2's sense (it is spread over plaquettes and links). The electric part of the field energy. Nonabelian norms beyond the rough row. Whether an over-capacity place commits in a way that lowers the plaquette field.

References: Lüscher, Nucl. Phys. B549 (1999); Hernández, Jansen and Lüscher, Nucl. Phys. B552 (1999); Neuberger, Phys. Rev. D61 (2000) 085015; Craig, arXiv:2610.09093 (2026).
