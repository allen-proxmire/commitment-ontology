# MOND's scale from loosened relations

From edge_global.md, which named two posits a route to a₀ would need. The question: is there one rule, in CO's terms, that gives both MOND's law (v⁴ = GMa₀) and a definite factor in a₀ = k·cH, with k forced rather than chosen? Desk work; no run.

**Point.** One posit gives the law cleanly. A relation carries the field less well when the time the field takes to bring a body to c is long against the time over which relations are renewed at the birth rate. This turns CO's lapse equation into AQUAL's equation, with the "simple" interpolating function, and gives v⁴ = GMa₀ exactly in weak fields. It does not force the factor. Natural ways of counting the birth rate give a₀ = 3cH, cH or cH/2. Milgrom's cH/2π comes out only if the local length c²/g is set against the horizon's circumference, 2πc/H, rather than its radius, and nothing in the rules picks the circumference. It also relaxes premises of CO's exclusion of MOND (no backdrop, Lorentz invariance, the Einstein–Hilbert cost), and its simplest form fails Solar System tests, so it is a candidate posit, not a reading of the present rules. Shape; no ruling.

**The posit.** CO's field obeys a conductance equation on the network, ∂_i(ψ²∂_i N) = (source) (SPACE_AND_GRAVITY), with a = c²∇h. Let each relation carry the field with a conductance σ, set by a race between two times:

- t_g = c/g, the time the local field g takes to bring a body to c (equivalently, the local length c²/g crossed at c);
- t_b = 1/r, the time over which a relation is renewed, at a rate r of the birth rate's order (r ∝ H).

Let each relation run a cycle: after a renewal it takes t_g to be established, and once established it carries the field until its next renewal, which comes on average after 1/r. The share of time a relation carries is then

σ(g) = (1/r)/(1/r + t_g) = 1/(1 + r t_g) = x/(1 + x),  x = g/a₀,  a₀ = rc.

The order matters. If renewals could strike at any time, including while a relation is being established, the share established would be e^(−r t_g) = e^(−a₀/g), which falls too fast at low g and gives no g² = a₀g_N limit. So the posit needs renewal to restart only established relations.

**The law.** In the weak, static limit the field equation becomes

∇·[σ(g) g] = 4πGρ, so σ(g) g = g_N (with symmetry, by Gauss's law).

- For g ≫ a₀, σ → 1 and g = g_N (Newton).
- For g ≪ a₀, σ → g/a₀, so g² = a₀ g_N. With g_N = GM/r² and g = v²/r: v⁴ = GMa₀, with flat rotation curves. This is the slope-4 law, exact, from the posit alone.

σ = x/(1 + x) is the interpolating function called "simple" in MOND work, which is commonly reported to fit rotation curves well.

**The factor.** a₀ = rc, and r depends on how the birth rate is counted:

| count of births | r | a₀ | value (H₀ = 70) | against 1.2 × 10⁻¹⁰ m s⁻² |
|---|---|---|---|---|
| new places per place (volume) | 3H | 3cH | 2.0 × 10⁻⁹ | 17× too large |
| per axis | H | cH | 6.8 × 10⁻¹⁰ | 5.7× too large |
| per relation (two per axis) | H/2 | cH/2 | 3.4 × 10⁻¹⁰ | 2.8× too large (Schlatter–Kastner's value) |
| local length against the horizon's circumference | H/2π | cH/2π | 1.08 × 10⁻¹⁰ | about 10% low |

Read as lengths: setting the local length c²/a₀ against the Hubble radius c/H gives cH (the second row); setting it against the circumference 2πc/H gives cH/2π (the last row). That is a clean statement of Milgrom's number and of the book's "the largest reach and the fastest speed meet". But the circumference is a choice. The rules count births per place, per axis or per relation, and each of those gives a factor of order one, not 1/2π. The data (H₀ between 67 and 73, a₀ between about 1.1 and 1.3 × 10⁻¹⁰) put the divisor cH/a₀ at about 5 to 6.4, central 5.7. 6 fits a little better than 2π, and neither is ruled out by the number alone.

**What it costs.**
- *A backdrop.* The rule needs every relation, inside bound regions too, to be renewed at a rate set by H. As the rules stand, bound regions add no places and births make no field (dark_matter.md, MOND's scale (2)). So the posit adds a renewal of relations at the cosmic rate everywhere: a cosmic clock felt locally. That relaxes "no backdrop at every order", one of the premises behind CO's exclusion of MOND. A renewal rate set by H also picks out the cosmic rest frame, against Lorentz invariance, and a σ(g) in the lapse equation moves the relations' cost away from Einstein–Hilbert. Three premises of the exclusion are relaxed, not one.
- *Light.* AQUAL is nonrelativistic. Lensing, which shows the same extra pull as rotation curves, needs a relativistic completion (as TeVeS and AeST supply); CO would need the loosened relations to act on the stretch as well as the lapse.
- *Clusters and the early universe.* As for every MOND-like law: clusters show missing mass at accelerations above a₀, and the CMB's acoustic peaks need dark matter before galaxies form.
- *The tail.* With the simple form, σ = 1 − a₀/g + … at high g, so g ≈ g_N + a₀: a constant extra pull of about a₀ even deep in the Newtonian regime. Planetary ephemerides and Cassini's ranging are reported to exclude the simple form (Hees et al., MNRAS 2016). The race would need a σ that saturates faster at high g, for example from a sharper establishment step than one time t_g.

**What it predicts, if taken.** a₀ tracks H at every epoch: a₀(z) = a₀(0)·H(z)/H₀, about 1.8 a₀(0) at z = 1 and 3.0 a₀(0) at z = 2 (Ω_m = 0.3). A 2026 study of galaxies at z ≈ 0.3–1.4 finds a₀ ≈ 2.4 × 10⁻¹⁰ m s⁻² at z ~ 1, about twice the local value (Ciocan et al., arXiv:2604.22613); the posit gives 2.1 × 10⁻¹⁰. ΛCDM simulations with baryons also give an apparent scale rising to about 3a₀ by z = 2 (Magneticum; arXiv:2206.04333), so a rising a₀ alone does not decide between them. The shape of the rise, and whether the slope-4 law stays tight at high redshift, would.

**Grade.** Shape. The slope-4 law follows from one posit (with renewal restarting only established relations); the factor is not forced; the posit relaxes three premises of the exclusion; its simplest form fails Solar System tests. MOND stays excluded within CO as it stands. If the posit is ever taken, the first thing it needs is a reason in the rules for the circumference, or a count of births that gives a divisor near 6.

**Set against the galaxies (desk; `a0_sparc/`, not registered).** The posit's law with nothing left to adjust, σ = x/(1 + x) and a₀ = cH₀/2π (1.055 × 10⁻¹⁰ m s⁻² at H₀ = 68.25, run D13's value), was laid on SPARC's radial acceleration relation: 2,803 points in 164 galaxies, stellar mass-to-light ratios at the survey's own 0.5 (disc) and 0.7 (bulge), points with velocity errors under 10%. Mean offset +0.006 dex, scatter 0.144 dex (the survey's own cuts give 0.13; not checked here), with no trend along the acceleration axis (medians within ±0.022 dex in six bins; fitted slope −0.003 dex per dex). The usual empirical form at 1.2 × 10⁻¹⁰ gives −0.008 and 0.144 on the same points. Left free, a₀ with the simple law is 1.10 × 10⁻¹⁰, a divisor cH₀/a₀ of 6.0; but it runs from 0.87 to 1.44 × 10⁻¹⁰ (divisors 7.6 to 4.6) as the disc's mass-to-light ratio goes from 0.6 to 0.4 (the bulge's at 1.4 times it), so the galaxies do not tell 2π from 6 or from 5. If the H that counts is the late era's, H_Λ = H₀√Ω_Λ (as the bath strictly is), a₀ = 0.88 × 10⁻¹⁰ and the divisor against H₀ is 7.6, at the edge of that range. The number fits; it is Milgrom's coincidence, known since 1983, and fitting it shows nothing about the posit. Not applied: the survey's cuts on inclination and quality (that table was not at hand). The costs above stand: the simple form's Solar System tail, lensing, clusters, and CO's own exclusion.

**Where the chain stands.** Three links: a horizon temperature ħH/2π; relations renewed on its thermal time, 2π/H, with settling kinematic; the race. The first is no longer absent: CO's step with births gives the bath, on a line, for a join that keeps the step massless (run D11; [`a0_horizon_temperature.md`](a0_horizon_temperature.md)). The second and third are posits, untested; the second is chosen so that the 2π lands exactly. With them the law follows and the number is cH/2π, which fits the galaxies no better than 6 or 5 would.

**The race read in ticks (desk).** Restated on time as a count ([`a0_race_ticks/`](a0_race_ticks/a0_race_ticks.md)): c/g can be read as the time two places one hop apart take to slip by one tick; with a relation carrying only whole ticks of difference, renewals resetting what it holds, and the clause about established relations replaced by the posit that the ends' clocks run on through a renewal, random ticks of slip give the simple law above and regular ticks give σ = x(1 − e^(−1/x)), a₀ = rc. Against SPARC the two fit alike with a₀ free; the regular law's divisor is near 4.4 (at a₀ = cH₀/2π its accelerations are 0.06 dex low, a₀ itself 0.15 dex low). Not a derivation of the posit: its items are posits in CO's terms.

**In the Solar System (desk).** The external-field quadrupole computed for the race's laws ([`a0_race_ticks/`](a0_race_ticks/a0_race_ticks.md)), for g_e = 1.9 to 2.4 × 10⁻¹⁰: 36 to 47 × 10⁻²⁷ s⁻² for the simple law and 25 to 39 for the regular-tick law, against Cassini's (3 ± 3) × 10⁻²⁷: both fail by 7 σ or more, as is expected of any form in which a renewed relation carries nothing until its next tick. If a renewal takes one held tick, up to a cap N, the law is x(1 − x^N)/(1 − x^(N+1)) (min(1, x) without a cap); with N of sixteen or more it passes Cassini in a corner (disc mass-to-light 0.6 or the larger g_e; a₀ near 1.5 to 1.8 × 10⁻¹⁰) and fits SPARC less well (rms 0.152 to 0.160 against 0.144, with a trend). None passes both cleanly.
