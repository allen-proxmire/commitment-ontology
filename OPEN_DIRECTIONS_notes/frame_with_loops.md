# The frame with loops

**The problem.** CO's matter walks on a lattice with a bounded number of neighbours, and any such lattice picks a frame (Bombelli–Henson–Sorkin 2009; the finite-group argument in the matter record). Gravity's nonlinear rule rests on the same question: Einstein's equations come back by consistent deformation (Wald; Boulanger–Damour–Gualtieri–Henneaux), which assumes Lorentz-invariant interactions. Matter's loops do see it: on a frame-picking lattice they give each species its own top speed at order α/π ≈ 2 × 10⁻³ (Collins et al. 2004, by analogy for QED), against bounds near 5 × 10⁻²⁰. With number change in (C6, the walk read as a field), loops come with it; the frame is kept and the speeds tuned (chosen).


## Technical statement

**Setup.** Each species i propagates on the network with low-energy dispersion

E² = p²c_i² + m_i²c_i⁴ + O(p³c²ℓ/ħ),

where the c_i are Coleman and Glashow's dimension-four parametrisation and the p³ term is dimension five (Myers–Pospelov 2003). On CO's palindromic Wilson walk (the earlier step; on the flow step a massive particle no longer outruns light: [`prediction_map.md`](prediction_map.md)) all species hop on the same network with the same hop rule, so at tree level c_i = c for every species, and the leading Lorentz-violating term is dimension five, a massive particle outrunning a massless pattern by s ≈ ½ sin w·mcℓ/ħ (run L1b), which the Crab's PeV electrons bound to ℓ ≲ 3 × 10⁻³² m (with π/4 < w < 3π/8).

**The loop problem.** With interactions, self-energies computed with the network as regulator shift each species' limiting speed at dimension four:

δc_i/c ~ (α_i/π) ξ_i,

with ξ_i of order one and set by the regulator's shape, not suppressed by ℓ (Collins, Pérez, Sudarsky, Urrutia and Vucetich, PRL 93, 191301 (2004), shown for Yukawa theory). The Crab's PeV electrons bound c_e − c_γ < ~3 × 10⁻²⁰ c (Li and Ma, PLB 829, 137034 (2022)); the opposite sign, from photon decay, is weaker, near 10⁻¹⁹. Then |ξ_e − ξ_γ| ≲ 10⁻¹⁷: a tuning, not an approximation.

**CO's own fork.** CO's G formula, G = δc³ℓ²/(4πħ) with δ ≤ 1 (a kept fraction), gives ℓ = ℓ_P√(4π/δ) ≥ √(4π) ℓ_P ≈ 3.5 ℓ_P: the network's scale sits at or below the Planck energy, never above it. The suppressions open to matter need the Lorentz-violating scale far above the scale where light and gravity take their low-energy form (below); the one that works the other way (frame only in gravity) is not open to CO.

**Exits** (record, 2026-11-10):

| exit | mechanism | for CO |
|---|---|---|
| frame-free substrate | random sprinkling (Bombelli–Henson–Sorkin 2009) | excluded (births, degree, locality: matter moves on persistent places with bounded neighbours; a causal-set-style kernel on events, fading along the invariant interval, would avoid the degree argument but has no events to live on: the vacuum holds no commitments, and birth events at Λ ≈ 2 × 10⁻⁵⁷ per place per tick are spaced about 5 × 10¹⁴ ℓ apart, a grain at 10⁻¹⁷–10⁻¹⁶ m that colliders exclude); Way B with quantum values keeps a frame-picking regulator; with a quantum graph, unsettled |
| infrared flow | Chadha–Nielsen 1983; Anber–Donoghue 2011 | too slow for QED |
| frame only in gravity | Pospelov–Shang 2012, suppression (M_LV/M_Pl)² | not available: matter walks on the network |
| fermion–boson symmetry | Groot Nibbelink–Pospelov 2005; breaking below about 10⁷ GeV by the (M_SUSY/M)² scaling against CO's hop scale | no partners in CO |
| common origin, two scales | Klinkhamer–Volovik 2005 (hep-ph/0505033); Volovik, *The Universe in a Helium Droplet* (2003): light and gravity induced by the same fermions near a Fermi point are Lorentz invariant up to (E_Pl/E_LV)² | needs E_LV ≫ E_Pl; CO has E_LV = ħc/ℓ ≤ E_Pl/3.5 (about 1.4 × the reduced Planck energy at most) |
| common origin, gauge side (12 Nov) | fields made from the walk's parts | closed: induced speed splits at O(1/ln(1/mℓ)) ~ 1/40; CO's fields need their own cost (weak coupling at the hop scale) |
| no backdrop held exactly on the lattice | would conserve the total energy current, forcing equal speeds | excluded for interacting matter: periodic dispersion makes the energy current a non-invariant of 2 → 2 scattering (matter record, 2026-11-11) |
| walk–link cancellation | matter and light break no backdrop in matching ways | unsupported: on anisotropic lattices the gauge and fermion speeds renormalise differently and are tuned separately (Klassen 1998; Morrin et al. 2006); matter record, 2026-11-11 |
| deformed (tick–hop) symmetry (12 Nov) | Bisio, D'Ariano, Perinotti 2016: nonlinear Lorentz action on walks, DSR-type | free particles near long wavelength only; additive lattice momentum allows no continuous boosts (GL(3,ℤ)); open loophole: boosts acting on pairs with backreaction; beyond, non-commuting coordinates (κ-Poincaré, relative locality) |
| pair boosts with backreaction (12 Nov) | Gubitosi–Mercati-type coproduct for boosts | maps exist, but the loophole is equivalent to equal one-loop speed shifts across species; Wilson-type anisotropic lattices (Hamiltonian limit included) show unequal shifts needing tuning; closed on the evidence |
| an uneven, growing web (11 Dec) | places born and riding with the stuff, so the web is not the same everywhere; places without a tick | closed on the reading: no exact boosts on a web not the same everywhere; an even-handed scatter needs infinitely many neighbours (Bombelli–Henson–Sorkin); the loop terms need a frame, not a regular grain; a spread of local frames multiplies them |
| tuning | \|ξ_e − ξ_γ\| ≲ 10⁻¹⁷ | permitted, unexplained; chosen (12 Nov; kept as a standing choice 16 Nov) |

**What a CO-shaped protecting symmetry must do.** Act exactly on a finite-degree network in real time; relate the walk (matter) and the link (light), since the dangerous difference is between them; survive the Wilson term; and force equal dimension-four speeds as a consequence, as hypercubic symmetry does on a Euclidean lattice. None is known. Failing one, the next route is Way B (discreteness in values, not places), which reverses the classical-amounts ruling and with it the falsifier.

## In plain words

**The exits, priced** (matter record, 2026-11-10).
- A substrate that picks no frame: not available (sprinkling excluded; Way B with quantum values does not reach the loop problem; with a quantum graph, unsettled and costs the substrate as posited).
- Flow to Lorentz invariance at low energy (Chadha–Nielsen 1983; Anber–Donoghue 2011): too slow for QED.
- The frame only in gravity (Pospelov–Shang 2012): not available; matter walks on the substrate.
- A symmetry pairing fermions and bosons (Groot Nibbelink–Pospelov, PRL 94, 081601 (2005)): works for breaking below about 10⁷ GeV, but needs partners CO does not have. Shape, outside CO.
- Tuning the bare speeds to about 1 part in 10¹⁷: permitted.

CO stands where any real-time lattice field theory stands: permitted with a tuning.

**The CO-shaped exit, if there is one.** A real-time discrete structure with a symmetry that ties species' speeds together, without a frame-free substrate. None is known. What it would have to do:
- act in real time, step by step, not only in a Euclidean (imaginary-time) lattice, where hypercubic symmetry already rules out frame-picking terms up to dimension four;
- relate the walk (matter) and the link (light), since the dangerous speed difference is between them;
- survive the walk's Wilson term and its doublers.

**Directions, ungraded.**
- *Exact lattice supersymmetry.* Some lattice theories keep part of a fermion–boson symmetry exactly at finite spacing (twisted constructions; Catterall, Kaplan and Ünsal, Phys. Rep. 484, 71 (2009)). They are Euclidean, and they need partners, but they show such a symmetry can live on a lattice.
- *A common origin for walk and link.* If light were made from the same walk as matter rather than carried separately on links, both would inherit one light cone at tree level. Whether loops would keep them together is the question; in condensed matter, emergent gauge fields inherit the light cone of the fermions that make them, but several species share one only if their Fermi points share a metric, which needs extra symmetry (Volovik 2003).
- *A discrete real-time analogue of hypercubic symmetry.* Discrete spacetime point sets can carry integral Lorentz transformations (Schild 1948), but no finite-degree graph keeps them. A structure in between, finite-degree but with a symmetry that mixes the tick with the hops, is the unexplored case.

## Symmetry search, step one: supersymmetry on a lattice (after cold reading)

**What exists.** Exact supersymmetry does live on lattices, in three forms:
- *Hamiltonian, real time, any graph:* H = {Q⁺, Q⁻} with nilpotent fermionic Q (Nicolai 1976; Fendley, Schoutens and de Boer, PRL 90, 120402 (2003)). Time is continuous; space is any graph, in any dimension.
- *Euclidean:* twisted constructions keep a nilpotent scalar part of the algebra exactly (Catterall, Kaplan and Ünsal 2009).
- *Discrete time:* supersymmetric quantum cellular automata have been written down (McGuigan, quant-ph/0307176), with doubling as a stated barrier; and every chirally symmetric one-particle walk has a supersymmetric structure (Suzuki 2019), which is a property of one walk, not a fermion–boson pairing.

**What a lattice can keep, and what that protects.** A lattice cannot keep the part of the algebra that closes on momentum, {Q, Q̄} ~ P_μ, because lattice translations are discrete. What it can keep is a charge that commutes with the step (or with H) and with lattice translations, carrying no crystal momentum. That forces partners in one multiplet to have the same energy at every lattice momentum, so their dispersions, and their top speeds, agree exactly, loops included, while the symmetry is unbroken.

**Why that does not reach the dangerous pair.** The speed difference that the data constrain hardest is between the electron and the photon. A supercharge that commutes with electric charge maps the electron (charge −1, spin ½) to a boson of charge −1, never to the photon (charge 0). So, for a supercharge carrying no electric charge, the electron and the photon cannot be partners in one multiplet (in the continuum this is forced for global supersymmetry, Haag–Łopuszański–Sohnius; on a lattice it is an assumption). In the continuum, supersymmetry protects them anyway, through the full algebra that closes on momentum (Groot Nibbelink–Pospelov 2005); that is exactly the part a lattice cannot keep exactly. A lattice-exact supersymmetry would protect electron against its scalar partner, and photon against its fermion partner, but not electron against photon.

**Grade.** Excluded, for a charge-neutral supercharge, as the CO-shaped protection in its direct form: the electron and the photon cannot share a multiplet. The indirect form is a silence on a lattice (whether a partial lattice supersymmetry with the point group forbids an electron–photon speed difference has no known result) and needs partners CO does not have. Step one of the search finds nothing for CO.

## The fork: can CO's lattice be finer than Planck?

From the sink's strength with a fixed amount q per hop, G = δc³ℓ²/(4πq) in general, so ℓ = ℓ_P√(4πq/(δħ)). A lattice finer than Planck (ℓ < ℓ_P) needs q < δħ/(4π) ≤ ħ/(4π): hops carrying less than 1/(4π) ≈ 0.08 of a quantum. The ruling q = ħ (hops move one quantum; it settles the degree of the network against R5) and δ ≤ 1 (a kept fraction) both forbid it. So ℓ ≥ √(4π) ℓ_P is structural, not a choice made along the way: in CO the lattice scale is tied to gravity's strength, and the two-scale protection (Lorentz-violating scale far above Planck) is closed unless gravity's strength comes from somewhere other than the sink's conductance. Induced gravity (Sakharov 1967) is one such source, but there 1/G ~ NΛ², so more species push the cutoff below Planck, not above.

**So.** The two direct routes found so far (lattice supersymmetry; a lattice finer than Planck) are closed for CO as it stands. By plan, the next route was Way B: read 2026-11-10 (space and gravity record), it does not reach the loop problem with quantum values on a fixed graph, and with a quantum graph its status is unsettled and it costs the substrate as posited. As posited, CO's network picks a frame that matter's loops would see; no exit read so far removes it without tuning or a change of ruling.


**Sketch, ungraded (2026-11-11): the frame is where space is being made.** New places are born at the same rate everywhere in one frame, the one in which the expansion looks the same in every direction: the frame the microwave background picks out (Earth moves through it at about 370 km/s). So the lattice's rest frame has a physical home, and any speed differences between species would line up with motion through the microwave background. Dark energy alone picks no frame (empty space with only Λ looks the same to every observer); matter, radiation and the making of places do. This names the frame; it does not shrink the loop-induced speed differences, which remain the problem.

## The common-origin exit, tested (12 Nov; reading)

**The question** (from the negative-space map). If the gauge fields are made from the walk's parts (the parton poke for colour; induced fields generally), do they inherit the walk's light cone, so that walk and link speeds cannot split?

**At tree level, yes; past that, no.** A gauge field with no cost of its own gets one from the loops of the fermions that make it:

1/e²_ind ≈ Σ_i (q_i² / 6π²) ln(1/(m_i ℓ)) for a U(1) field (with 1/12π² per flavour for colour, T_F = ½).

The coefficients of the electric and magnetic parts (E² and B²), whose ratio is the field's speed, each carry this logarithm with the same weight. The logarithm is fed equally by every scale up to the hop scale, though, and near the hop scale the walk's dispersion is not Lorentz invariant, so the two coefficients pick up different finite parts of order one. The induced field's speed then differs from the walk's by

|c_γ − c_f|/c ~ O(1)/ln(1/(mℓ)) ≈ 1/40 (electron, ℓ ~ 10⁻³¹ m),

far worse than the α/π split it was meant to cure, against bounds near 10⁻²⁰. The finite parts could be equal only under a symmetry that swaps time and space (the hypercubic symmetry of a Euclidean lattice); a real-time unitary walk has none, and the integer Lorentz group O(3,1;ℤ), which does map the lattice to itself, sends nearest-neighbour hops to distant sites and so breaks finite degree. Volovik's induced light gets the fermions' speed only with logarithmic accuracy; his (E_Pl/E_LV)² protection is for gravity. This is the frame table's "common origin" row seen from the gauge side: Volovik's protection needs the Lorentz-violating scale far above the scale at which the field's cost is made, and CO has one scale.

**A second, lower scale does not rescue it.** If the fields formed only below some Λ ≪ ħc/ℓ, loops would be cut at Λ and the split would fall to α(Λℓ)². But the fermions that induce the field exist, with their coupling, all the way to the hop scale; the redundancy is exact at every scale, so the induced cost is still fed from there. It would fail only for a truly composite field with no degrees of freedom above Λ, and CO's links are there at every scale.

**And the fields need their own cost anyway.** The gluon needs its own quadratic cost to be weak at the hop scale, by asymptotic freedom (the parton poke's cold read). The photon needs one for a different reason: the known charges' loops from the electron mass up to the hop scale supply only about 60 of α⁻¹ = 137, about 45% of 1/e². A field mostly carried by its own cost is a carrier beside the walk, and its speed is free again.

**Result.** The common-origin exit closes for CO: induced fields split at O(1/ln), and the fields CO needs carry their own cost. The exits table now has one unexplored entry, a real-time symmetry mixing the tick with the hops, plus tuning (permitted; chosen since). Literature for that entry: Bialynicki-Birula 1994 (Dirac and Weyl automata); Destri and de Vega 1987 (light-cone lattices); Arrighi, Facchini and Forets 2014 (discrete Lorentz covariance in 1+1); D'Ariano and Perinotti 2014 (Weyl and Dirac automata in 3+1); and, closest, Bisio, D'Ariano and Perinotti 2016, where in 3+1 the Lorentz group acts on the automaton in a deformed, nonlinear way that keeps the cutoff invariant, shown for free fields. Whether that deformed symmetry survives interactions and constrains the loop split is the open question. Grade: reading, after cold reading.

## The tick–hop exit: a deformed Lorentz symmetry (12 Nov; reading, after cold reading)

**What exists.** Quantum cellular automata (walks) in 3+1 dimensions carry a Lorentz symmetry that acts nonlinearly at the hop scale and linearly at long wavelength. It keeps an invariant energy scale, as in doubly special relativity (Bibeau-Delisle, Bisio, D'Ariano, Perinotti and Tosini, "Doubly special relativity from quantum cellular automata", EPL 109, 50003 (2015); Bisio, D'Ariano and Perinotti, "Special relativity in a discrete quantum universe", PRA 94, 042120 (2016), and "Quantum walks, deformed relativity and Hopf algebra symmetries", Phil. Trans. A 374, 20150232 (2016)). A boost acts as T_β = D⁻¹ ∘ L_β ∘ D, with D a nonlinear map of (ω, k). This is the real-time symmetry mixing tick and hops that the exits table left unexplored. If it held exactly for interacting matter, loops could not pick a frame.

**For one free particle it is available only near long wavelength.** A D exists on a neighbourhood of k = 0, below the first change in the topology of the dispersion surfaces (van Hove energies; the Wilson doublers' shells). There the boosts act locally, not as a global representation of the Lorentz group. The Brillouin zone and the quasi-energy shells are compact; hyperboloids are not. For free fields the symmetry is then a choice of coordinates in momentum space, valid in a region. Its content comes with interactions.

**For interactions on CO's network: broken, on the evidence so far.** CO's network is translation invariant, and its translations commute. So every local vertex conserves lattice momentum additively, k₁ + k₂ = k₃ (mod the reciprocal lattice G). A deformed boost keeps that conservation only if each T_β is additive mod G. The continuous additive maps of the torus form the discrete group GL(3, ℤ), so no continuous family of boosts survives; working mod G (umklapp) does not help. Strictly the argument binds on the on-shell scattering surface (2 → 2), where it agrees with the 11 Nov energy-current check (matter record: exact no backdrop fails for interacting lattice matter by collision kinematics).

**One loophole is not closed.** Additive composition fixes how momenta combine, not how boosts act on pairs. A boost can act on a two-particle state with "backreaction": each particle's transformation depends on the other's momentum, a non-trivial coproduct for the boosts (Gubitosi and Mercati, relative locality and κ-Poincaré). So the deformed symmetry is not excluded for interactions; it is unsupported, and closing the loophole needs a further step.

**What the remaining door is.** In κ-Poincaré the translations still commute ([P_μ, P_ν] = 0); what is deformed is how momenta combine (a coproduct that is not symmetric), with non-commuting coordinates (quantum-group translations). Any group of network translations, abelian or not, gives a symmetric coproduct and cannot supply this. A non-abelian network with polynomial growth is, by Gromov's theorem, either virtually abelian (and the argument returns on the abelian subgroup) or not flat at large scales (D'Ariano, Erba, Perinotti and Tosini, "Virtually abelian quantum walks", 2017). So the door is a network whose coordinates do not commute, not one whose translations do not commute. Its cost is the soccer-ball problem: deformations scale like N·E/E_scale, so composite bodies need the scale to grow with their constituent count (Hossenfelder, "The Soccer-Ball Problem", SIGMA 10, 074 (2014); Carmona, Cortés, Relancio and Reyes, "A new perspective on doubly special relativity", 2023).

**Result.** For CO as it stands, with commuting network translations and local vertices, the tick–hop exit is unsupported: exact for free particles near long wavelength, and broken by additive momentum conservation unless boosts act on pairs with backreaction (not excluded). Beyond that, the door is non-commuting coordinates (quantum-group translations, relative locality), with the soccer-ball cost. Grade: reading.

## The pair-boost loophole (12 Nov; reading)

**The loophole.** Boosts might act on pairs with backreaction, so that additive momentum survives while a deformed Lorentz symmetry still holds for interactions.

**Formally, maps exist.** For a two-particle state of total momentum P, the on-shell pairs with total P and those with total T_β(P) are both two-spheres (massive case). So maps that boost the pair while keeping each particle on its own shell and the sum boosted by T_β can always be written down. As in the free case, the existence of a map is cheap. The content is whether the dynamics respects it.

**What it would imply, and the test.** An exact symmetry of the interacting walk that reduces to ordinary Lorentz boosts at long wavelength forbids, at long wavelength, every dimension-four term that picks a frame. So every species' renormalized limiting speed would equal every other's, to all orders. The loophole therefore implies a checkable necessary condition: **the interacting walk's one-loop speed renormalizations are equal across species.** If they are not, the loophole is closed.

**What the lattice record shows.** In lattice field theory with Wilson-type fermions on anisotropic lattices, the fermion's "speed of light" is renormalized at one loop and must be tuned to restore Lorentz symmetry, separately from the glue. This includes the Hamiltonian limit, temporal spacing to zero, the case nearest to a real-time walk (Groote and Shigemitsu, hep-lat/0001021; Harada et al., hep-lat/0302012; TrinLat, hep-lat/0410005). Had a hidden deformed symmetry protected those actions, the one-loop shifts would have come out equal; they do not. CO's walk is of the same kind (Wilson-type, local vertices, a separate gauge carrier), though those lattices are Euclidean or Hamiltonian-limit, not a unitary discrete tick, and were not built to carry a deformed boost: evidence by analogy.

**Result.** The pair-boost loophole is closed on the evidence for walks of CO's kind. One check would close it for CO's own walk: a one-loop computation of the electron's and the photon's speed shifts on the flow step with its U(1) links. Its outcome is expected (unequal), so by the run rule it is not registered unless the loophole is to be shut by CO's own numbers. Grade: reading.

**Where the frame problem stands.** For CO with commuting translations and local vertices, every exit read is closed: tuning is permitted (chosen 12 Nov; kept as a standing choice 16 Nov), and the one remaining door is a network with non-commuting coordinates (κ-Poincaré-type, relative locality), with the soccer-ball cost.

**The non-commuting door, looked at (desk, 16 Nov 2026).** Two forms are on record in the literature, and neither fits CO's network as it stands.

- *Snyder's space (1947).* Coordinates are operators whose spatial spectra are discrete, with Lorentz symmetry kept exactly, not deformed (unlike the Moyal and κ-Minkowski cases). Exact Lorentz symmetry forbids species-dependent speeds, so the Collins problem should not arise (not yet shown beyond scalar one-loop). Its field theory is incomplete (scalar φ⁴, one loop): nonassociative products, a partial regularization of ultraviolet divergences, and infrared divergences fed by them (UV/IR mixing; Meljanac, Mignemi, Trampetić and You, arXiv:1711.09639). Momentum space is curved (de Sitter), not the lattice's torus.
- *κ-Poincaré / relative locality.* Already read above: translations commute, momenta combine non-symmetrically, coordinates do not commute; the cost is the soccer-ball problem.

**What taking the door would cost CO.**
1. *Its places.* A place could be an eigenvalue of one position operator at a time: no point is definite in all three directions at once. P7 (space as relations between places), P2 (a capacity per place), births per place (Λ) and the cubic graph the step runs on all assume places definite in every direction. The door is a re-foundation, not a repair.
2. *Its tests.* The photon ceiling and the neutrino flavour term are the lattice's frame showing at high energy (c₂ and the speed excess s). With Lorentz symmetry exact (Snyder) both vanish. With it deformed (κ-Poincaré), photon decay into electron pairs and vacuum Cherenkov are generically absent, since a relativity principle forbids at every energy a decay that is forbidden at low energy (any photon can be boosted down); energy-dependent speeds may survive there, depending on the choice of momentum basis. CO's two near-term tests and its frame problem are the same feature seen from two sides.
3. *Its gravity's premise, gained.* The nonlinear rule assumes Lorentz-invariant interactions; Snyder's form could supply them.

**Reading.** The one open exit from tuning is a different ontology of place, and it would remove the photon test (both forms) and the neutrino term (Snyder's), the tests that make CO falsifiable soon. Keeping the frame keeps the places and the tests at the cost of the tuning; taking the door trades both for exact symmetry. Grade: shape (the door named and its costs mapped; no construction).

## An uneven, growing web (11 Dec; reading)

**The question.** The tick–hop exit closed on one premise: the network is the same everywhere, so its vertices conserve lattice momentum additively. The web CO describes is not the same everywhere: places are born of the expansion and ride with the stuff, and on the picture taken here a place keeps no time (it may hold a record from its making; it does not tick). Does the closure survive on such a web?

**What carries a frame.** Possibility carries none: it is a pre-thing, with no identity over time and so no state of motion, and it acts only through ratios between places, so an even stock of it shows no wind (P1). Places do, by lasting: a place that lasts has a history, and the wake a moving body leaves in the free stock (OPEN_DIRECTIONS, What carries the field) is the places' frame showing. The frame has two sources (the_web.md): the common tick, and places that last with a bounded number of neighbours. Whether the common tick is the stand-in's alone is not settled here: the appendix's working forms use it (births per place per tick; the river in the web's common tick), against places that keep no time. This entry is about the second source.

**It closes, on this reading, three ways.**
1. *No exact symmetry.* Boosts about one place need no translations, but boosts about every place generate the moves between places, commuting or not (de Sitter space has exact boosts with translations that do not commute). A web that is not the same everywhere has no such moves, so the torus argument has nothing to bind on, and for the same reason there is no exact boost symmetry for it to forbid or allow.
2. *No even-handed scatter with bounded neighbours.* For a Poisson sprinkling of Minkowski space no measurable rule that respects the symmetry picks a direction (Bombelli, Henson and Sorkin 2009); a corollary is that each element has infinitely many neighbours, since any finite set of them would pick one. CO's bound on neighbours comes from the vacuum's stock and the quantum each relation needs (P7a). The sprinkling is graded excluded for CO's commitments (matter record).
3. *The loop terms do not need a regular grain.* The frame-picking terms the loops make are of dimension four: they do not shrink with ℓ and need only a frame and a cut-off, not regular axes (Collins et al. 2004, above). So an uneven web that still has a frame keeps them, as the_web.md already has it. The web's regularity is itself not given: births are 3Hℓ/c ≈ 2 × 10⁻⁵⁸ per place per tick (ℓ = 10⁻³² m), but they accumulate, and nearly every place today was born of the expansion, with no record and no tick. And local frames that differ from place to place do not average the terms away: for velocities u spread about a mean, the traceless part of ⟨u_μu_ν⟩ is multiplied by (4⟨γ²⟩ − 1)/3 ≥ 1.

**What it leaves.** With the tick set aside, the frame rests on a place that lasts with a bounded number of neighbours. The one open exit is the one above: a place not definite in every direction at once (non-commuting coordinates), a change in what a place is. Tuning stands.

Grade: reading. The uneven, growing web as CO has it does not reopen the tick–hop exit.
