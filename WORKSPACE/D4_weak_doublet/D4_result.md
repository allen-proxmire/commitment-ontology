# D4: Gioia–Thorngren's doublet charges on the step (2 Dec 2026)

Not registered: a desk run; no ruling rests on it. Question: can the step carry the pair of quantized, non-commuting charges of Gioia and Thorngren's Weyl doublet (arXiv:2503.07708), which close into an su(2) at low energy, and is that su(2) a candidate for the weak interaction's?

**Their construction.** Double the step into particles and holes (the BdG form). If the one-particle generator obeys h(k) = −C† h(−k)* C for a fixed unitary C (charge conjugation), the doubled generator is 1_τ ⊗ h(k), and two charges commute with it:

S₀ = τ^z (fermion number, on-site),  S₁(k) = cos k_z τ^z + sin k_z τ^x (nearest-neighbour along z).

Both square to 1 (quantized); they do not commute. At a light node at k_z = K they become τ^z and cos K τ^z + sin K τ^x, which span su(2) unless K = 0 or π.

**The step.** h(k) = s·α + (m + rW)β + bΣ_z, with s_j = sin k_j, W = Σ_j(1 − cos k_j), r = ½, and Σ_z = −iα_xα_y. The last term, a fixed direction in space at each place, is added only to move the light species off k = 0.

**Results.**

| check | result |
|---|---|
| (a) charge conjugation C for the step, Wilson term, mass and b included | one solution, unitary; holds to 1.8 × 10⁻¹⁵ at m = 0.3, b = 0.4 |
| (b) S₁ commutes with the doubled step; S₁² = 1; [S₀, S₁] ≠ 0 | 1.8 × 10⁻¹⁵; 2.2 × 10⁻¹⁶; 1.68 at k_z = 1 |
| (c) b = 0, m = 0 | one light node, at k = 0, where S₁ = S₀ exactly: the pair collapses to fermion number, no su(2) |
| (d) b > 0, m = 0 | two Weyl nodes at k_z = ±K, sin²K + r²(1 − cos K)² = b² (K = 0.100 at b = 0.1, 0.304 at b = 0.3), opposite handedness; at the nodes S₀ and S₁ span su(2) |
| (e) what the su(2) pairs | the zero-energy states at +K carry fermion number +1 (two) and −1 (two). The hole components at +K are holes of the −K node, so the su(2) pairs a particle at +K with a hole of the opposite-handed −K node; the two have the same handedness |

**Reading.**
1. The step carries Gioia and Thorngren's two quantized charges, since charge conjugation holds for the Wilson step. With its one light species at k = 0, though, the second charge equals fermion number there, and there is no su(2) at low energy. That is the case their paper names as the one where the generators align.
2. An su(2) appears only when the light species is split into two Weyl nodes at ±K. On the step that takes a fixed direction in space at each place (bΣ_z). Such a term breaks rotation and time reversal, and electron tests of Lorentz symmetry bound terms of this form tightly. It is not CO's open "direction in kind space" (weak_interaction.md), which is internal, not spatial.
3. The su(2) is a particle–hole one, the Pauli–Gürsey SU(2) of one Dirac species. Its doublet is the Weyl particle at +K and the hole of the −K node, two states of the same handedness, so on its face it looks like a left-handed doublet. Two things keep it from being the weak SU(2). Its diagonal generator is the step's own fermion number, so the doublet's members carry opposite fermion number; the weak doublet (ν, e) or (u, d) has equal lepton or baryon number and differs in charge. And S₁ is not on-site, so this SU(2) cannot be gauged on the lattice as it stands; the anomaly in their construction is exactly what forbids an on-site version.
4. The protection in their doublet comes from Witten's global SU(2) anomaly, which needs an odd number of doublets. The weak SU(2) is anomaly-free for a full generation: 3 colours + 1 lepton = 4 doublets, even. With N_c odd the lepton doublet is what makes the total even (OPEN_DIRECTIONS, Up and down charges). For an anomaly-free chiral theory the lattice programme is mirror-fermion decoupling or symmetric mass generation: gapping the mirror partners by interactions without breaking the symmetry (Wang and You, Symmetry 14, 1475 (2022)). That is the route weak_interaction.md already names (Grabowska–Kaplan on the inner ring), and it is under active debate (Golterman and Shamir, arXiv:2603.15985, 2026).

**Net.** The Gioia–Thorngren doublet does not reach the weak interaction from the step: it needs a spatial direction CO does not want, its SU(2) has fermion number as its diagonal generator, and it is not on-site, so it cannot be gauged as it stands. The step's charge-conjugation structure is confirmed along the way (a). For the weak interaction the next door is symmetric mass generation on the inner ring.

Files: `d4_run.py`, `d4_out.json`.
