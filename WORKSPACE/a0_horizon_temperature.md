# A horizon temperature without entropy, and the 2π in a₀

From a0_factor.md, which found that a₀ = cH/2π comes out of the race in a0_relations.md only if relations are renewed on the horizon's thermal time, 2π/H, while settling stays plain, c/g. Two questions: can CO have a horizon temperature without a horizon entropy? And is there a reason, not a choice, for one side of the race to be thermal and the other plain? Desk work; no run.

**Point.** Plausibly yes to the first, and there is a candidate reason for the second. (1) A temperature of the form k_BT = ħκ/2π follows from kinematics alone: any wave whose frequency is redshifted exponentially at rate κ ends with a Planckian spectrum at that temperature, with no entropy, area law or trapped region needed. CO's step carries waves, and births stretch them at rate H, so a bath at k_BT = ħH/2π is a candidate consequence of the rules, provided births leave empty space in its calmest state, which births_and_the_sea.md leaves open. (2) The asymmetry: renewal of a relation is driven from outside, by something arriving, and the only cosmic-scale driver is that bath, whose natural period is ħ/k_BT = 2π/H. Settling is a relation's own response to the local field, with no bath in it, so its time stays c/g. Besides, at g near a₀ the local (Unruh) bath reduces to the cosmic one. This yields a₀ = cH/2π. The 2π is not removed but moved: it now sits in the renewal posit (renewal once per thermal time), where the bath gives it a physical source. It rests on that posit and on the race posit, neither in CO's rules. Milgrom (1999) reached the same scale from the same bath by another route. Shape; no ruling.

**(1) The temperature from stretching alone.** A wave whose frequency falls as ω(t) = ω₀e^(−κt), seen by a fixed detector, carries a spectrum whose mixing of positive and negative frequencies gives

|β_ω|² = 1/(e^(2πω/κ) − 1),  so  k_BT = ħκ/2π.

The β here mixes the quantum vacuum of short modes: modes that start in their calmest state and are stretched to long wavelength come out thermally filled. One classical wave stretched alone gives no |β|². The 2π is the Fourier transform of an exponential: it comes from e^(−κt), not from any count of states. The result needs only that the redshift stays close to exponential for a few e-folds (the adiabatic condition |κ̇|/κ² ≪ 1); Barceló, Liberati, Sonego and Visser show that it holds without an event horizon. On a fixed lattice around a black hole it survives the lattice's dispersion at short wavelength (Corley and Jacobson). A lattice that grows by births is a different case: Foster and Jacobson find that local births of modes put too much energy into the vacuum to model cosmological mode birth, and the result hangs on the state new sites are born in. That is the same open item as births_and_the_sea.md, where no sudden birth tried leaves the sea cold.

In CO, expansion is the shift b = H(x − x₀) and births add 3Hτ places per place per tick, so a long wave on the step is stretched at rate H, and κ = H:

k_BT_H = ħH/2π ≈ 2.8 × 10⁻³⁰ K today (H₀ = 70 km s⁻¹ Mpc⁻¹).

No entropy enters, so this does not reopen the horizon entropy CO lacks (mond_transactions.md). Two cautions: today the redshift is only roughly exponential, since −Ḣ/H² = 1.5Ω_m ≈ 0.45 in the present era (it tends to 0 as dark energy takes over), so the bath is only roughly thermal now; and whether CO's step with births gives this spectrum is a check, not yet a result, and waits on how births treat the sea.

**(2) Why one side is thermal and the other plain.** In the race, a relation spends a time t_g settling and then carries until it is renewed:

σ = 1/(1 + r t_g).

- *Renewal* is an event that happens to a relation from outside. The candidate posit: relations are renewed by the horizon bath, at its natural rate r = k_BT_H/ħ = H/2π. Its quanta have wavelengths of the horizon's size, so they reach every place alike, inside galaxies too, and the bath is the same for every freely falling observer (it is de Sitter invariant), so it picks out no frame beyond the expansion's own. That invariance holds for exact de Sitter only, so strictly in the late era, with H_Λ = H₀√Ω_Λ; today it holds roughly.
- *Settling* is the relation's own response to the local field, the time the field takes to bring a body to c: t_g = c/g. Nothing arrives, so there is no bath and no 2π.
- *Supporting:* in de Sitter a body with acceleration g sees k_BT = (ħ/2πc)√(g² + c²H²) (Deser and Levin). For g ≪ cH this reduces to the cosmic bath; the local part matters only where c²/g is well inside c/H. At g = a₀ = cH/2π, c²/g = 2πc/H, beyond the cosmic horizon, so near a₀ a body's own acceleration adds little to the bath. Milgrom (1999) built MOND inertia from T(g) − T(0) in this formula; the race here uses the bath differently, as the renewal clock.

With r = H/2π and t_g = c/g:

r t_g = cH/(2πg),  σ = x/(1 + x),  x = g/a₀,  a₀ = cH/2π ≈ 1.08 × 10⁻¹⁰ m s⁻².

The deep-field law is as before: g² = a₀g_N, v⁴ = GMa₀.

**What it does not settle.**
- *Births and the sea.* Part (1) needs births that leave empty space calm. In one dimension no sudden birth tried does (births_and_the_sea.md), and Foster and Jacobson find the same trouble on a growing lattice. If births heat the sea, the bath is not the clean ħH/2π.
- *The renewal posit.* That relations are renewed at the bath's natural rate is a posit. The natural rate is the inverse thermal time, ħ/k_BT; a count of quanta reaching a relation per unit time would carry its own factors (for one channel in one dimension, a quantity like ln 2/2π for fermions), so "renewal once per thermal time" is the choice that gives exactly cH/2π.
- *The race.* The race posit itself is not in CO's rules, and its simplest form leaves an extra pull of about a₀ in strong fields, which Solar System tests are reported to exclude (a0_relations.md).
- *Premises.* A bath felt locally is still a cosmic quantity acting on every relation, though one CO would produce rather than add; the field equation still leaves Einstein–Hilbert.
- *Its epoch.* Since the bath is only roughly thermal today, a₀ = cH/2π would hold only roughly now and better in the future; a₀(z) would track H(z) with corrections at high z.

**What would check it.** A run on the step with births: start the sea in its calmest state, stretch at constant H for several e-folds, and read the response of a detector at a fixed place (a two-level system coupled to the field there). If the response is thermal at k_BT = ħH/2π, part (1) is a reading of CO's rules. The run needs a choice of how births treat the sea, so it comes after that open item. Its outcome would change the standing of the route, so it qualifies for registration.

**Grade.** Shape. (1) is a candidate consequence of the rules, to be checked by the run above; (2) gives a reason for the mismatch in a0_factor.md, resting on two posits (the race, and renewal by the bath). If both posits were taken, the 2π would have a physical source, the bath, though its placement in the renewal posit is still a choice.

References: C. Barceló, S. Liberati, S. Sonego, M. Visser, JHEP 02 (2011) 003; S. Corley, T. Jacobson, Phys. Rev. D 57, 6269 (1998); S. Deser, O. Levin, Class. Quantum Grav. 14, L163 (1997); B. Z. Foster, T. Jacobson, JHEP 08 (2004) 024; G. W. Gibbons, S. W. Hawking, Phys. Rev. D 15, 2738 (1977); M. Milgrom, Phys. Lett. A 253, 273 (1999).

**Tried (D11, 3 Dec 2026).** The check above was run in one dimension with gradual joins (`D11_horizon_bath/`). What the bath needs from births is less than the cold bound: a leftover per long wave below about 10⁻³ to be seen at ε ~ ħH, and below about Hτ ≈ 10⁻⁶¹ if any quantum can renew a relation, against 10⁻¹²³ for a cold universe. Outcome by the registered criteria: not the bath. At joining time 4 the sea at the place is scrambled (filled share one half at every energy read); at 32 it is heavy (a mean mass of about 0.058 H T_j from the joining places' uncancelled lift term) and excited. The route is not excluded; it needs a join that leaves no mass and little long-wave leftover. Grade unchanged: shape, part (1) not shown.

**Tried again with the mass removed (D11, path Q, 3 Dec 2026).** A join that keeps the k = 0 states at zero energy (links through the new place at α, bridge at 1 − α²) leaves the weight at the place flat and a Fermi-like filled share whose width is the bath's at H/2π to about 15% to 35%, with an excess of a few hundredths that may be leftover or noise. By the registered criteria: inconclusive. More seeds, on a criterion for the mean, would settle it.

**Sixteen seeds (D11, third run, 3 Dec 2026).** On the criteria registered for the mean: the bath is seen. T/(H_eff/2π) = 1.04 ± 0.08, misfit 0.010, the weight flat, no leftover above the noise (up to about 0.04 not excluded). So part (1) holds in one dimension for a join that keeps the step massless: the temperature ħH/2π, with its 2π, comes out of the step with births; it is not put in. Still open: three dimensions and c's value in T_j = c/H (the gradual join and T_j = c/H chosen, candidate, since); whether the bath renews relations (part 2's posit); the race posit. Grade: (1) shown in one dimension for one join path; the route to a₀ still a shape.

**Joins that overlap (D11, fourth run, 3 Dec 2026).** With a join lasting 0.39 of the expansion time and a third of the places in mid-join at once: T/(H_eff/2π) = 1.037 ± 0.037, misfit 0.0014, no leftover seen (0.0004 ± 0.0034), the weight flat. The bath is seen, and it reads cleaner than in the third run (the join longer in ticks, the births more evenly spaced; not told apart). So part (1) does not rest on joins being short against 1/H (to about 10%; one dimension). Part (2), whether the bath renews relations, and the race posit are as they were.

