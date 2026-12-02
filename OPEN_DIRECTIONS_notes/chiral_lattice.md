# The chiral lattice: Craig's measure and CO's walls

**Point.** CO's walls (two mass walls in an inner ring of 2L places, runs B4–B7) are Kaplan's wall–antiwall construction: one handedness on each wall, so the whole is vector-like. Craig's candidate lattice definition of the Standard Model (arXiv:2610.09093, Oct 2026) starts from the overlap operator, the Euclidean limit of domain-wall fermions. Run D2: as the ring grows, CO's walls share the overlap's structure (one light handed species per sign, the same edge of the light region, no light copies) but do not become the overlap operator, and the Euclidean bridge from walls to overlap (integrating the extra direction out of an action) has no counterpart on a real-time step, where integrating out the ring gives an energy-dependent wall Hamiltonian. So Craig's measure does not carry over directly. Carrying any chiral gauge measure into a real-time lattice Hamiltonian is open in lattice field theory generally. Reading, candidate.

**What Craig's construction does.** A lattice with one-handed fermions needs a phase for the fermion measure that stays unchanged under gauge transformations. Lüscher built one for abelian chiral theories; the nonabelian case, which includes the Standard Model, was open for over 25 years. Craig carries the gauge fields onto successively finer auxiliary grids, compares the allowed fermion states on neighbouring grids to get local pieces of the phase, and sums them back on the original grid. By OpenAI's account (15 Nov 2026), GPT-6 Astra built the construction and led the proof. Limits: it holds for fields under a bound on field strength at the grid scale; it is a candidate; reflection positivity at finite spacing is open; not yet peer reviewed.

**Where it meets CO.**

| CO | Craig | relation |
|---|---|---|
| walls in an inner ring of 2L places, mass ±0.5, r = ½ (B4) | overlap operator | shown for Shamir's boundary form in Euclidean time (Neuberger 1998; Kikukawa and Noguchi 1999). On CO's ring (D2) the limit is a light sector living only where W(k) < 1, with dispersion \|sin k\|: same structure as the overlap Hamiltonian of Creutz, Horváth and Neuberger, not the same operator |
| leftover mass ∝ e^{−κL}, κ = −ln(√7 − 2) = 0.437 per place (B7) | exact Ginsparg–Wilson chirality | the leftover mass is how far a finite ring is from its own L → ∞ limit (exact handedness inside W(k) < 1, D2) |
| free fermions; no gauge fields (B4–B7) | gauge-invariant measure for nonabelian chiral gauge fields | the missing piece on CO's side; not carried over directly to a real-time step (D2) |
| copies at the corners lifted to 2r, 4r, 6r; not particles (needed) | no light copies in the overlap spectrum | neutral: "not particles" is a claim about commitment (C1, C4, F1d), which no lattice measure addresses |

**What does not carry over.**
- Gauging one wall of a wall–antiwall pair failed in the 1990s: the gauge field spreads into the extra direction and the light states pair up across it (the waveguide problem; Golterman, Jansen, Petcher and Vink 1993). In the Euclidean setting the way round is the overlap limit; CO's real-time ring has no direct counterpart of that limit (D2).
- Craig's measure is for a Euclidean path integral. CO's step is a real-time flow, U = e^{−iτ_f H}. No lattice Hamiltonian yet has exact Ginsparg–Wilson chirality together with a gauge-invariant chiral measure (Clancy, arXiv:2312.08647); exact chiral symmetries of 3+1-dimensional lattice Hamiltonians exist with symmetries that are not on-site (Gioia and Thorngren, arXiv:2503.07708), a route worth checking against the step. The Creutz–Horváth–Neuberger Hamiltonian keeps a chiral charge that commutes with the fermion part but not with the electric-field term.
- The finer grids are a device for defining the phase, not places. In CO, ℓ is the hop scale (ℓ ≲ 2.4 × 10⁻³¹ m) and nothing lies beneath it; the measure the device produces lives on the original grid, so the device does not conflict with that.
- The weak interaction is a shape in CO (a two-way kind label and a field for its left-handed turn). The measure applies only once that shape has a rule.

**The step's own chirality (run D3).** With no walls, the massless step carries an exact chiral symmetry analogous to Gioia and Thorngren's, for a vector-like Dirac species: γ₅ projected onto the step's two energy bands (the obvious construction, which commutes with the step automatically),

S(k) = γ₅ (s² + M (s·α)β) / E², S² = s²/E²,

with s_j = sin k_j, M = rW(k), E² = s² + M². It is the ordinary handedness at the light species and exactly zero on all seven copies. It is not on-site and not quantized, quasi-local with a power-law tail d^{−6}. Gauge fields untested. It cannot be gauged as an ordinary U(1): it generates the real line, it is not on-site, and the axial charge of a Dirac species carries the ABJ anomaly. The wall above stands. Reading, candidate.

**Question to carry: the weak doublet (no ruling).** Gioia and Thorngren's second construction, a Weyl doublet, has two quantized charges. They do not commute: they generate an Onsager algebra on the lattice and an su(2) flavour symmetry at low energy, and a global SU(2) anomaly protects the pair. The weak interaction is an SU(2) acting on left-handed doublets. Their construction needs a Weyl doublet; the step's light species is a Dirac fermion. Whether the step's two kinds (CO's shape for the weak interaction), taken one-handed, can be given such a pair of quantized charges is open.

**Question to carry: admissibility and capacity (no ruling).** Craig's bound on field strength at the grid scale, the admissibility condition, keeps each plaquette's field small. CO has its own cap at the grid scale, P_max, a place's capacity. Whether the admissibility bound can be read as a consequence of capacity is open; a yes would make the bound a result rather than an assumption on CO's side.

References: Creutz, Horváth and Neuberger (2001, hep-lat/0110009); Clancy (2023, arXiv:2312.08647); Gioia and Thorngren (2025, arXiv:2503.07708); Kaplan (1992); Golterman, Jansen, Petcher and Vink (1993); Narayanan and Neuberger (1993, 1995); Neuberger (1998); Kikukawa and Noguchi (1999); Lüscher (1999); Craig, arXiv:2610.09093 (2026).
