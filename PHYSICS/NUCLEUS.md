# Nucleus

What the two primitives do not reach, and why. Results only; every route tried is in [`RECORD_OF_METHOD/`](../RECORD_OF_METHOD/).

## What is added

The quark and lepton masses and the strength of the electromagnetic coupling (1/137) are inputs, as in the standard theories. Colour needs something not in the two primitives; C9 adds it (candidate).

## Why the two primitives do not reach colour

*Colour is not space.* Colour is a three-component internal arrow whose orientation is a convention at each point. The only three-valued structure the primitives supply is spatial, the three lines through a place, and an SU(3) acting on that triad rotates with space: SO(3) is a subgroup of SU(3), not a factor. **The three lines of space are not colour.**

*The four carries only charge.* The matter sector's internal state is four-dimensional, an irreducible representation of the Clifford algebra. By Schur's lemma the only operators commuting with the walk's dynamics are scalars, so the only internal symmetry it supports is U(1), charge. Under rotations it splits as two spin-½ doublets, with no triplet. Colour would need a new factor, an internal three added to the inventory ([`clifford_commutant.py`](../RECORD_OF_METHOD/NUCLEUS_notes/clifford_commutant.py)).

*What is missing (the wall).* On the network, CO carries real quantities (held share, stretch, one-way part, shear, ratio) and one non-commuting matching, space's frame. On patterns it carries one complex phase (charge) and the four. Every three-valued thing in it is a spatial vector. The nucleus needs, on each quark, a three-component *complex* scalar that leaves space alone, and on each relation a unitary 3 × 3 matching between them. Two primitives supply neither. Six routes to that three were tried and closed, each finding the three had been put in by hand: possibility in sorts; the Clifford four; the three lines of space; tiles with a tile mass; one particle three times on a shared cycle (gives flavour, not colour); parallel relations (removed at formation).

**From the two primitives alone, CO's only non-abelian matching is space's; the nucleus needs one that is not. C9 (below) adds it.**

The earliest place the rules say "one" where the nucleus needs "three" is the amplitude rule: possibility in transit carries one complex amplitude. A pattern carrying a complex triplet would be the object; nothing in the two primitives supplies it, and nothing forbids it; C9 does.

The count is measured, not free: the e⁺e⁻ → hadrons ratio and the π⁰ → γγ rate both give three, with charges ⅔ and −⅓. Any route must give exactly three.

## Colour as a three-state kind (C9, chosen, candidate)

Matter comes in two kinds as to colour: colourless particles (leptons) and coloured patterns (quarks). A quark is a coloured pattern with no commitment of its own (it shares that of the smallest colour-neutral whole it is part of; chosen, candidate), whose internal state carries a complex three-component colour state at its place. The three colours are three orientations in an internal three-dimensional complex space, not in space (colour is not space, above). Turning that internal space by any unitary of unit determinant is an SU(3) redundancy at each place, carried on the relations as a matching. A quark carries the colour state and an antiquark its conjugate (3 and 3̄), so the two differ. The physical states are the colour-neutral combinations:

$$3\otimes\bar 3 = 8\oplus 1\ \ (\text{mesons}),\qquad 3\otimes3\otimes3 \ni 1\ \ (\text{baryons},\ \varepsilon^{abc}q_aq_bq_c),\qquad 3\otimes 3 = 6\oplus\bar 3\ \ (\text{no neutral pair of quarks}).$$

What C9 takes: the count, three (chosen; the measured count); unit determinant (posited: with U(3) a ninth massless vector would couple to baryon number, excluded at 10⁻⁴⁷); the matching's own quadratic cost and its coupling (posited, as in the standard theory, where Λ_QCD is an input; given the matching, Yang–Mills is the unique quadratic cost, Utiyama 1956); flavours (three quarks alike in everything give spin 3/2; a spin-½ nucleon needs two); the flavours' charges (+⅔, −⅓: they wait on a kind label with a one-handed field of its own, a shape; with it anomaly cancellation would fix them up to the neutrino's charge); and confinement (its shape from the fence and the bag, below; its strength an input). Without a hidden label, the walk's states are ordinary fermions; colour is the gauged form of what Greenberg's order-3 paraquarks first expressed. Colour's loops fall under the speed tuning (chosen). Prior art: partons (Jain 1989; Wen 1999, 2002).

*The split reading* (recorded alternative): a quark as one of three alike parts of a split whole, three because a fermion whole of fermion parts needs an odd number and three is the least; it gives the count and unit determinant a reason, at the price of quarks being parts rather than patterns. The contrast idea (`OPEN_DIRECTIONS_notes/contrast.md`) belongs to it.

## Quarks and gluons (chosen, candidate; the spectrum by identification)

*What commits.* Quarks are the coloured patterns, each in one of three colour states (C9); gluons are patterns of the colour field on the relations, as light is of the which-way field. A proton is three quarks bound by that field into a colour-neutral whole. It commits as a whole: one commitment, shared by the three, at the proton's own rate; a quark has none of its own (chosen, candidate). The line is colour cancelled (chosen, candidate): a part whose colour is not cancelled has no commitment of its own. Colour is cancelled by binding (confinement: its strength imported, its shape from the fence and the bag, below). Above the crossover the soup is patterns: no light set commits.

*What a whole is (chosen, candidate).* Among coloured parts, a whole is a set of fenced patterns whose flux closes on its own parts, unscreened, for at least about one repeat of its own mass, n = Mτ/ħ ≳ 1 (τ the expected time it stays joined). Colourless particles commit as themselves. So a nucleon, a meson, a stretched nucleon until its fence breaks, and a whole of glue alone (if its width is below about its mass) are wholes; a nucleus is many wholes, bound (no flux joins nucleon to nucleon); in the soup every quark's flux is screened by the medium, so no light set commits at any temperature, and the first set (C7) stays patterns until it binds near the crossover. A tightly bound heavy pair is a whole inside the soup while it is smaller than the screening length, and commits there (the Υ, surviving well above the crossover, makes of order a hundred repeats). A whole breaks in two once a pair starts in its fence, each part a whole by the same test; the break is a passing, settled at an engagement, and until then the unresolved state renews as one; where a piece is a baryon, the chain that carries the count goes on through it (C10). Open: dense quark matter (a neutron star's core), where quark and hadron matter may pass into each other smoothly; how the rates of a nucleus's wholes add ([`what_a_whole_is.md`](../WORKSPACE/nucleon_forward/what_a_whole_is.md), [`struck_whole.md`](../WORKSPACE/nucleon_forward/struck_whole.md)).

*Where it lands.* A whole's commitment is one event at one place, as every commitment is, and the place can differ from one commitment to the next (chosen, candidate). The place is drawn from the one-body density of the whole's parts,

$$\rho_1(x)=\tfrac13\sum_k\int |\Psi|^2\Big|_{x_k=x}$$

(the other places, colour and spin summed; chosen, candidate): the same law as the beats falling to the quarks by turns with which quark recorded nowhere, so a quark keeps no rate of its own, and a third of the whole's beats is a quark's share on average, not its mass. It is the whole's: it names no quark and resolves nothing about where the quarks are. A first commitment (C7) releases a colour-neutral set of three quark patterns at one place, never a lone quark or an antiquark, and makes one first place; the set binds into a whole near the QCD crossover, since no bound hadron exists at the beginning's heat. A probe's engagement, unlike a renewal, can land at one quark's place (C8); what commit afterwards are the hadrons made. In these terms a bound whole is a now that keeps being shared (reading).

*Binding and the spectrum.* The linear binding cost is the tube's (below), E = σL = (ħc/a²)L with a = √(ħc/σ) ≈ 0.45 fm, the QCD scale renamed; prior art: the strong-coupling flux string (Kogut–Susskind 1975). By identification (candidate; conditional on C9, the speed tuning (chosen), the colour field quantised with its posited cost and coupling, and the quark masses as inputs): CO's colour sector has lattice QCD's continuum limit (ℓ ≪ ħc/Λ_QCD, so it is effectively at it; real time against Euclidean does not matter, the spectrum belongs to the theory), so confinement and the hadron spectrum follow as lattice QCD computes them, the nucleon's mass included (about 940 MeV; the quark masses supply about 10%, and in the trace decomposition the rest is the gluon trace anomaly). Electromagnetic and isospin splittings (the neutron–proton difference) need the quarks' charges, which wait on the kind label. Confinement there is established numerically, not proved (compare the open Yang–Mills mass gap). CO adds nothing of its own to these numbers.

*The fence and the bag (chosen, candidate).* A quark's colour sends out one whole unit of the matching's flux. The unit begins and ends on the whole's quarks (it is fed by the whole) and cannot be split or shed. Fenced patterns act on patterns, not on free possibility: they displace the vacuum's settled colour background from the region they fill, and the vacuum presses back with the energy per volume it loses there, B. So a whole is a bag, and the fence is the bag stretched:

- *Inside the bag* the unit of flux spreads, and the short range is Coulomb-like, −kα_sħc/r (k = 4/3 for a quark and an antiquark, 2/3 for each pair in a three).
- *Pulled apart*, the vacuum squeezes the unit to a tube, where field energy and volume balance (borrowed: Johnson and Thorn 1976):

$$e(A)=\frac{g^2C_F}{2A}+BA,\qquad \sigma=\sqrt{8\pi\alpha_s C_F B},\qquad A=4\pi\alpha_sC_F\,a^2,\qquad a=\sqrt{\hbar c/\sigma}\approx 0.44\text{–}0.47\ \text{fm},$$

so the tube's radius is R = 2√(α_sC_F) a, 0.6 to 0.8 fm at α_s = 0.3 to 0.5, and a is the tension's own length. The cost grows with length, E = σL. The two ranges together are the form fitted to the heavy-quark mesons (Eichten et al. 1975).

Three quarks further apart than the tube is wide are joined at one point (the Y, length L_Y = √3 d for an equilateral triangle of side d; the junction is C9's colour-neutral three; flux on all three sides of a triangle would need fractional units). Closer than that they sit in one bag: a nucleon in its ground state, about 0.8 fm across against a tube 0.9 to 1.5 fm wide (α_s = 0.19 to 0.5), has no Y (reading). A fence holding enough to make two wholes breaks into two. Light's flux also comes in whole units; nothing presses on it, so it spreads at every range.

σ stays the input, and the balance is a check on the B it needs: B = 3σ²/(32πα_s) ≈ 0.25–0.47 GeV/fm³ at α_s = 0.3–0.5, against the background's energy, (9/32)⟨(α_s/π)G²⟩ ≈ 0.44 GeV/fm³ (Shifman, Vainshtein and Zakharov 1979; uncertain by a factor of two, and an upper size: how much of the background is expelled is unsettled), and bag fits from 0.06 to about 0.4. A meson's fence spinning end over end with light ends gives J = E²/2πσ: with σ ≈ 0.18–0.19 GeV² the slope is 0.84–0.88 GeV⁻², against 0.88–0.94 measured for the ρ and a₂ families (reading; the spinning string is Nambu's; [`meson_spin.md`](../WORKSPACE/nucleon_forward/meson_spin.md)).

What a whole holds is pattern: its quarks are fenced patterns (chosen, candidate), and its flux, being the whole's own feed, likewise (reading); whether the pairs inside a whole count is open. The flux is a stock, not refilled each beat (C1 unchanged).

*Wholes of glue alone (chosen, candidate).* A closed unit of flux with no quarks has no ends, so it is neutral without a junction. It commits as a whole: colour-neutral with a mass, it repeats at that mass's rate, its place drawn from the one-body density of its parts (what the parts of a closed unit of flux are, open; they are fenced patterns); a mixture of such a whole and a quark–antiquark whole then has one rate. Having no charge, it opens no chain of its own (C8) and engages only through what it mixes with or decays to (reading). Its least mass and its spins are open: a ring cannot be smaller than its own tube, so the lightest are balls of glue, not thin rings (the lattice's lightest two are 3.4√σ with no spin and 4.9√σ with spin 2; [`glue_loops.md`](../WORKSPACE/nucleon_forward/glue_loops.md)). No whole of glue alone is established by experiment.

Open: the tube's width against the lattice (the balance puts a Y's onset at 0.9 to 1.5 fm, lattice studies near 0.7 fm). Not supplied: how one pattern displaces another beyond exclusion, B itself, α_s, and the field energy's form. Work: [`inside_the_bag.md`](../WORKSPACE/nucleon_forward/inside_the_bag.md), [`fenced_patterns.md`](../WORKSPACE/nucleon_forward/fenced_patterns.md), [`WORKSPACE/nucleon_forward/`](../WORKSPACE/nucleon_forward/).

*On the step, in one dimension.* With the which-way field (one charge, not three colours) in place of colour, chains of 8 and 10 places show the same pattern: charges with no bare mass leave a neutral bound state of mass 0.68g, 21% above the exact 0.564g; with heavy charges a held whole charge's string holds for four links, then breaks into two neutral things; a held half charge keeps its string (runs C16; reading; [`OPEN_DIRECTIONS_notes/how_patterns_combine.md`](../OPEN_DIRECTIONS_notes/how_patterns_combine.md)).

## Three kinds of wall

- **Silences.** Nothing selects three colours. Passable only by a new rule; C9 is that rule, and three is chosen.
- **Representation theorems.** The four carries only U(1) (Schur). No lattice premise; not passable from inside.
- **Continuum no-gos.** Nielsen–Ninomiya and Coleman–Mandula assume premises that fail at the hop, so they have loopholes; using the Coleman–Mandula loophole lands on Schur. Hold-and-release is chirality-blind (checked to 10⁻¹⁴, [`hold_chirality_check.py`](../RECORD_OF_METHOD/NUCLEUS_notes/hold_chirality_check.py)).

## Entanglement (candidate)

An entangled pair is two particles with one undivided stock: two point commitments, one joint law. Each end's commitment finds the stock as it stands in its own past cone, conditioned on the commitments there (Tumulka's structure, with Born on the pair). Inherited, not supplied: the joint law, the commutation of spacelike engagements, the marginal at one place. A foliation fixed by the state is not excluded by relativity; setting it aside is CO's choice.

References: Gell-Mann (1964), Zweig (1964), Kogut and Susskind (1975), Wilson (1974), Lee and Yang (1955), Utiyama (1956), Tumulka (2006), Dürr et al. (2014), Bedingham et al. (2014).
