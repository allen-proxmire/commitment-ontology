# Three quarks in a fence: the quantum spread (desk)

**Asked.** With the fence (chosen, candidate) and σ as the only input, what mass and size does a quantum treatment give a baryon of three light quarks, and a meson of a quark and an antiquark?

Numbers: [`three_in_fence.py`](three_in_fence.py), output [`three_in_fence_out.txt`](three_in_fence_out.txt).

## Set-up

Light quarks moving near light's speed, joined by the fence:

H_baryon = |p₁| + |p₂| + |p₃| + σ L_Y, H_meson = |p₁| + |p₂| + σ r,

with L_Y the shortest network joining the three (the Y; two sides when one angle of the triangle is 120° or more). Quark masses set to zero (the up and down masses are a few MeV). A Gaussian trial state of width β in the internal coordinates; the energy

E(β) = A ħc/β + σ c_L β, minimised at E = 2√(A ħc σ c_L),

is an upper bound on the lowest level. Monte Carlo over 4 × 10⁵ samples gives A = 2.764, c_L = 2.627 for the baryon and A = 2.257, c_L = 1.129 for the meson. An optional short-range colour attraction, −(2/3)α_s Σ 1/r_ij for the baryon and −(4/3)α_s/r for the meson, needs α_s, a second input; it enters as A → A − k·c_inv with k = (2/3)α_s, c_inv = 2.397 (baryon) and k = (4/3)α_s, c_inv = 1.129 (meson); shown for α_s = 0.3 and 0.5.

The continuum form stands in for the step: at these sizes (a fraction of a fm, against a hop of 10⁻¹⁷ fm) the step is the Dirac flow at long wavelengths (C6). Three bodies in three dimensions on the step itself are out of reach here.

## Results

σ = 0.9 to 0.96 GeV/fm (0.18 to 0.19 GeV²):

| α_s | Baryon | Meson | Baryon ÷ meson | Baryon rms radius |
|---|---|---|---|---|
| 0 (σ only) | 2.27 to 2.35 GeV | 1.35 to 1.39 GeV | 1.69 | 0.46 to 0.48 fm |
| 0.3 | 2.07 to 2.13 | 1.20 to 1.24 | 1.72 | 0.42 to 0.44 fm |
| 0.5 | 1.92 to 1.98 | 1.10 to 1.13 | 1.74 | 0.39 to 0.40 fm |

**The mass.** Too heavy. Spin is left out, so the fair comparison is the spin-weighted baryon mass, (2N + 4Δ)/6 = 1.134 GeV: the fence gives 1.7 to 2.1 times that. The trial state only bounds from above. What brings string models down to the hadron masses is not in the fence: a negative constant per hadron (the quarks' own self-energy at short range), the fence's own quantum jitter (a −π/12r term for a line), and a better trial state. With σ alone the fence does not set the nucleon's mass.

**The size.** The trial state's rms radius comes out at 0.4 to 0.5 fm from the centre. The proton's charge radius, 0.84 fm, includes the cloud of pions round it (triangles_and_gears.md, the bubble), which this treatment does not have.

**The ratio.** Baryon over meson, a number with no σ in it, is 1.69 to 1.74. Spin is left out here, so the fair comparison is with masses weighted by their spin states: (2N + 4Δ)/6 ÷ (π + 3ρ)/4 = 1134/616 = 1.84. The fence's ratio is 5 to 8% under it. A ratio of two upper bounds is not itself a bound, and the Gaussian may fit the three-body Y worse than the line; a common overshoot cancels in a ratio only if it scales both alike, and a constant per quark would not. So the ratio is suggestive, not a test.

## What is CO's and what is not

- **CO's part.** The Y (a fence of whole quanta, C9's junction) and the line, both from the fence; massless quarks moving at light's speed on the step's long-wavelength form.
- **Borrowed.** The relativistic potential-model method (Hamiltonians of this form are standard: the relativised quark model, Godfrey and Isgur 1985 for mesons and Capstick and Isgur 1986 for baryons, which also uses quark masses of about 220 MeV, a negative constant and smeared potentials), and the short-range attraction if used.
- **Not given.** The absolute mass (a factor of two high), the spin splittings (N against Δ, π against ρ), the pion's lightness, the cloud.

## Grade

Reading. With σ alone the fence gives hadrons of the right size scale but 1.7 to 2.1 times too heavy, upper bounds from a simple trial state; the baryon-to-meson ratio, which has no σ in it, comes out 1.7 against 1.84 for the spin-weighted masses. The fence does not yet set the nucleon's mass; what is missing is named above.
