# D7: a field spread across the ring by a diffusion (2 Dec 2026)

Not registered: a desk run; no ruling rests on it. Question (walls_apart.md): can the flow that carries the kind field from one wall across the inner ring be read as a diffusion of CO's own kind, and does it give what the Grabowska–Kaplan proposal needs, a field that reaches the far wall exponentially weakened?

**Setup.** In steady state, ratio hopping makes the carried quantity harmonic on the web (for possibility, ln P; SPACE_AND_GRAVITY, the static field). Take a field φ held at its source value A on the wall at s = 0 and harmonic everywhere else on the ring of 2L places, with spatial momentum k. On the lattice,

φ(s + 1) + φ(s − 1) − 2φ(s) = W₂(k) φ(s), W₂ = 2Σ_j(1 − cos k_j),

φ(s) = A cosh(κ(L − s)) / cosh(κL), cosh κ = 1 + W₂/2,

and the share reaching the far wall is T(k) = 1/cosh(κL) ≈ 2e^{−κL} for κL ≫ 1, with κ ≈ |k| for |k| ≪ 1. Checked against a direct solve (agreement to 10⁻¹⁵). For comparison, the gradient flow gives T_GK = e^{−W₂t}, t the flow time at the far wall.

**Results.**

| k (lattice units) | \|k\|L, L = 16 | T, steady diffusion | T_GK, t = L²/4 (transverse part) |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 0.05 | 0.8 | 0.75 | 0.85 |
| 0.1 | 1.6 | 0.39 | 0.53 |
| 0.2 | 3.2 | 0.082 | 0.078 |
| 0.5 | 8 | 7.9 × 10⁻⁴ | 1.6 × 10⁻⁷ |
| π | 50 | 1.1 × 10⁻¹² | 7 × 10⁻¹¹² |

Real time, with the source oscillating at ω (D = 1 place² per tick, k = 0, L = 8): T = 1, 0.97, 0.34, 0.006 at ω = 0, 0.01, 0.1, 1 per tick.

**Reading.**
1. Right form. A field sourced on one wall and spread by a diffusion reaches the far wall weakened exponentially in |k|L, as the gradient flow's does. It is softer than the flow at long wavelength and harder at short (e^{−|k|L} against e^{−k²t}). It is sourced on one wall and it is dissipative, so it breaks Π, C and Π with time reversal together, the condition walls_apart.md sets. For an abelian field taken as non-compact, the extension is gauge covariant with the extended parameter: a gauge change λ on the wall becomes ext(λ) inside, so it shifts along the ring too. Unlike the flow, which keeps the same λ at every flow time and leaves the far-wall field pure gauge, the extension damps pure-gauge modes as well. A nonabelian field needs a covariant form of the diffusion, not written here.
2. Wrong size on a short ring. Both forms pass every wavelength longer than the ring unweakened (T → 1 as k → 0). On a ring of tens of places, that is every physical field. Mirrors would then feel the gauge fields at full strength, and with hypercharge they would feel long-range forces. Grabowska and Kaplan reach decoupling by taking the flow time to infinity, so the far-wall field becomes pure gauge apart from topology. In steady diffusion that is |k|L → ∞: to weaken fields down to energy E, Lℓ must exceed a few ħc/E. That is about 2 × 10¹³ places for 100 GeV and 2 × 10¹⁸ for 1 MeV (ℓ = 2.4 × 10⁻³¹ m).
3. Speed is not the obstacle. At the bound D ≤ 4 × 10⁻¹⁷ m²/s (OPEN_DIRECTIONS, What carries the field) and ℓ = 2.4 × 10⁻³¹ m, Dτ/ℓ² ≈ 6 × 10⁵ places² per tick. If D is near its bound, the profile across a short ring is set within a tick, and the steady form applies to every field slower than the hop scale. On the long ring reading 2 needs it does not: across 2 × 10¹³ places the settling rate is D/L² ≈ 1.5 × 10⁻²¹ per tick, about 1 keV, and faster fields are not steady, so the real-time weakening takes over. D is an upper bound only.
4. Even with decoupling, the published proposal is not settled: Okumura and Suzuki found the mirrors are not completely decoupled, and radiative corrections can induce local couplings between the original and flowed fields (Makino, Morikawa and Suzuki 2017). Grabowska and Kaplan's own claim is decoupling except through nontrivial topology.

**Question to carry (no ruling).** The steady profile depends only on the ratio of conductances: if relations along the ring conduct κ_s and relations in space κ_x, the far wall's share is ≈ 2 exp(−|k| L √(κ_x/κ_s)). A ring whose relations conduct far worse than space's, by about (10¹³/L)² for 100 GeV, would decouple the mirrors on a short ring. P1's conductance κ is one number for every relation now. A second number for the inner direction is a posit, and it would have to be justified by something else it does.

Files: `d7_run.py`, `d7_out.json`.
