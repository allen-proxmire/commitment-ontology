# String theory, read against CO

Two questions: where string theory's tools answer something CO leaves open, and where the two face the same wall. Both are ontologies: string theory takes strings and branes as what exists, CO takes possibility and commitment. Neither derives the masses or 1/137.

## In plain words

- **Same starting split, in one corner.** String theory's matrix models keep time and have no space. Space shows up only where the matrices nearly commute (applying them in either order gives nearly the same result). CO also keeps time (as a count) and builds space from relations. That is the closest the two come.
- **No way round CO's frame wall.** A fuzzy sphere (a solution of some matrix models) gives exact turning symmetry with a finite number of states and no extra copies, at a price paid elsewhere. It gives no way round the preferred frame, which is CO's real wall.
- **Black holes.** String theory counts a hole's entropy exactly for special holes and computes it for some hot ones; one of its tools puts entropy on ties across a surface. CO's candidate puts it on the vacuum's ties cut by the horizon. CO's is a condition on δ, not a count.
- **The sharpest difference is a test.** String theory, like any account where gravity is quantum, says gravity should entangle two masses; CO says it never does. Entanglement seen would rule CO's gravity out. None seen, with the apparatus shown able to see it, would count against every quantum account of gravity, string theory included, though it would not single out CO. The experiments are decades away.

## Same split: time kept, space made

The BFSS model (Banks, Fischler, Shenker and Susskind 1997) has a time and nine M × M Hermitian matrices X_a(t), with energy

  H = Tr( ½ P_a² − ¼ [X_a, X_b]² ) + fermion terms.

Where the matrices commute, their diagonal entries are the positions of M objects. The off-diagonal entry (i, j) belongs to the pair and costs energy growing with the distance between i and j. Space is where the commutators vanish. The IKKT model (Ishibashi, Kawai, Kitazawa and Tsuchiya 1997) has no time either: ten matrices, one of which (in its Lorentzian form) can play time.

In CO's terms: matter's step is already a matrix (the hop matrix between places), and the lattice assumes the three position matrices are diagonal together. The matrix-model move is to drop that assumption: relations (off-diagonal entries) are the data, and a place is where the position matrices nearly commute. This fits CO's ontology (the web is real, the lattice a stand-in) and is the network with non-commuting coordinates that the frame note leaves as its one open door ([`frame_with_loops.md`](frame_with_loops.md)). Reading: a language, not a result.

## The frame wall: no new exit

**What comes cheaply: turning, and no copies.** On the fuzzy sphere (Madore 1992), X_a = (R/j) J_a with M = 2j + 1 states and [X_a, X_b] = i (R/j) ε_abc X_c. A field is an M × M matrix (M² states, one per pair); turning acts as L_a Φ = [J_a, Φ]. A desk check at M = 4, 8, 12 (run C19, [`fuzzy_step.py`](../RECORD_OF_METHOD/MATTER_runs/C19_fuzzy_sphere/fuzzy_step.py)):

- the plain field's levels are l(l + 1), l = 0 … M − 1, each 2l + 1 times: the round sphere's, cut off at the top;
- the two-state Dirac operator D = σ·L + 1 has eigenvalues ±k, each 2k times, for k = 1 … M − 1, plus +M (2M times) without a partner of opposite sign; it commutes with the total turning to 10⁻¹⁴;
- every eigenvalue has |D| ≥ 1: no doubled states, so nothing needs lifting and no r.

The price: chirality is broken instead, at the top level (the unpaired +M), as the Wilson term breaks it on the lattice. The doubling obstruction moves; it does not vanish (Grosse and Prešnajder 1995; Balachandran, Govindarajan and Ydri 2000).

**What does not come.** The wall is boosts, not turning. A preferred frame that looks the same in every direction still lets each kind keep its own top speed; the dimension-four terms behind the α/π split (Collins et al. 2004) are turning-invariant. Boosts form a non-compact symmetry, which has no non-trivial unitary action on a finite number of states; Snyder's form needs infinitely many. BFSS itself is written in one frame (the light-cone frame), and its full Lorentz symmetry is expected back only as M → ∞, with supersymmetry keeping the flat directions flat, so separated objects feel no force at rest. Exact lattice supersymmetry was read as CO's exit and excluded in its direct form (a charge-neutral supercharge cannot pair the electron with the photon); the continuum route needs partners CO does not have ([`frame_with_loops.md`](frame_with_loops.md)).

Reading: no new exit from the tuning. One gain (exact turning, and no doubling without a lift term, chirality paying instead), in a setting (a sphere, two space dimensions) that is not yet CO's. Its cost for CO: a place no longer definite in every direction, M² field states (pairs) for M places, and capacity and births per place (P2) restated per pair or per cell.

## Black holes: entropy on relations

In BFSS a black hole is a hot bound state in which the matrices do not commute (a black 0-brane in ten dimensions; Itzhaki, Maldacena, Sonnenschein and Yankielowicz 1998). Its entropy grows as M², the count of matrix entries, nearly all of them off-diagonal. Monte Carlo of the matrix model reproduces its energy–temperature law (Anagnostopoulos, Hanada, Nishimura and Takeuchi 2008; Hanada et al. 2014). Strominger and Vafa (1996) count the entropy of special (extremal, supersymmetric, five-dimensional) holes at large charge, coefficient included: S = A/4ℓ_P². Horowitz and Polchinski (1997) reach ordinary holes' entropy up to factors of order one. Holography puts entropy on entanglement across a surface (Ryu and Takayanagi 2006), the closest match to CO's reading.

CO's candidate puts the entropy in the vacuum's ties severed by the horizon ([`black_holes.md`](black_holes.md)): s ≈ 0.45 per hop² per four-component kind on the free step and a flat cut, so

  S = A/4ℓ_P² holds if δ = π/(n s), ℓ/ℓ_P = 2√(n s).

That reading is the species-bound argument (Dvali 2007; Dvali and Solodukhin 2008): with more kinds of field, gravity must be weaker for a given cutoff; in CO it reads δ = π/(n s) ≈ 7/n. Open in CO: whether the severed ties alone or the outside's whole entropy counts (n s from about 12 to 27), whether either is the whole of a hole's entropy, and the horizon's varying drift (not run).

The difference: string theory's is an exact state count for special holes and a computed thermodynamics for some hot ones. CO's would hold for any hole above the hop scale, if the severed ties are the whole entropy; it is a condition on δ, not a count.

## Shared silences

- **Constants.** String theory's vacua number, by one widely quoted estimate, 10⁵⁰⁰ (Bousso and Polchinski 2000; Douglas 2003), and the masses depend on which one; none is picked. In CO the masses and 1/137 are inputs, with δ, P_max, Λ and the engagement count N as CO's own constants. Neither picks the masses.
- **Dimensions.** String theory derives ten (eleven in M-theory) from its own consistency and must hide six (seven). CO's graph is three-dimensional by construction; three is the only count in which every rule holds (no transverse modes below three, signal tails in even counts, no stable orbits above), a check against what is observed, not a reason.
- **Expanding space from matrices.** Lorentzian IKKT numerics have been read as three of nine spatial directions growing large (Kim, Nishimura and Tsuchiya 2012); later work finds the expansion Pauli-matrix-like and is less clear (Aoki, Hirasawa, Ito, Nishimura and Tsuchiya 2019; complex-Langevin studies since). CO's births make new space with a requirement still unmet ([`births_and_the_sea.md`](births_and_the_sea.md)). Open on both sides.

## The difference that is a test

String theory makes gravity a quantum interaction. Two masses each put in two places and left to interact by gravity alone then come out entangled, with phases φ = G m₁ m₂ τ/(ħ r) for each pair of branches (Bose et al. 2017; Marletto and Vedral 2017). In CO gravity's source is what a body has engaged, and the field is classical, so the masses never entangle, at any mass, separation or time ([`../TESTS_FOR_EXPERIMENTERS/gravity_no_entanglement.md`](../TESTS_FOR_EXPERIMENTERS/gravity_no_entanglement.md)). Any account in which gravity is quantum predicts entanglement here, string theory included; CO is on the other side. Entanglement seen through gravity alone, at the rate and with the m₁m₂/r scaling above, would make CO's gravity wrong. None seen, with the apparatus shown able to see it, would count against every quantum account of gravity, though not single out CO among classical ones. The masses reached so far are seven to eight orders short; the test is decades away at the present pace.

## Open

- A place as where position matrices nearly commute, on CO's own step: whether it can keep the near-term tests (the photon and neutrino tests rest on the frame).
- Boosts acting on pairs with backreaction (the frame note's pair-boost loophole, closed on the evidence by analogy; CO's own one-loop run not done), read in matrix language.
- A matrix-model hole on CO's step: whether the severed-ties count and the matrix-entry count are the same count.
