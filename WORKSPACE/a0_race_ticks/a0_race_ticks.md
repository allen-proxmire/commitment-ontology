# The race read in ticks (desk)

From [`a0_relations.md`](../a0_relations.md), where MOND's law comes from a race between a settling time c/g and a renewal time 1/r, with the clause that a renewal restarts only established relations. The question: can the race posit be made to follow from CO's rules? Desk work; no run registered.

**Point.** Not derived. The race can be restated on time as a count: the settling time becomes one tick of slip between a relation's ends (a reading), and the clause about established relations is replaced by the posit that the ends' clocks run on through a renewal. Restated so, the law depends on one thing: whether the ticks of slip are regular. Random ticks give the "simple" law back; regular ticks give a sharper one, which fits the galaxies alike with its scale left free, at a scale 0.15 dex above cH₀/2π. Shape; no ruling.

**The settling time as one tick of slip (reading).** In a field g two places one hop apart differ in clock rate by gℓ/c² (a = c²∇h). For a clock ticking once each ℓ/c at each place and slowed by h, the counts slip apart at

  (c/ℓ)·(gℓ/c²) = g/c ticks per unit time,

one tick every t_g = c/g. The ℓ cancels for that pairing only. A commitment's own clock, mc²/ħ, slips at mgℓ/ħ; ends N hops apart slip N times faster; a tick counted as a full cycle and not as CO counts repeats (at the rate E/ħ) gives 2πc/g. And c/g is the only time g and c make, so what the reading fixes is the coefficient, one, by those choices. On this reading a difference in rate that has not yet made a difference in the count is not yet a fact, and c/g is the time a relation needs to hold one tick of difference.

**The race, in counts.** Posited, in place of the race posit:
1. a relation carries the field while it holds at least one whole tick of difference, and in full once it holds one;
2. a renewal sets the held difference back to none; renewals come at random, at a rate r;
3. the clocks at the two ends run on through a renewal (it resets what the relation holds, not the clocks).

Under item 3 a renewal of a relation that holds nothing changes nothing; this is the earlier clause, carried by item 3 and not derived (if a renewal reset the slip as well, the share carrying would be e^(−y), with no MOND limit). The share of time a relation carries is then, with y = r t_g = a₀/g and a₀ = rc,

| ticks of slip | share carrying σ | strong field |
|---|---|---|
| at random, rate g/c | 1/(1 + y) = x/(1 + x): the simple law | g → g_N + a₀ |
| regular, every c/g | (1 − e^(−y))/y = x(1 − e^(−1/x)) | g → g_N + a₀/2 |

and in general σ = (1 − L(r))/(r t̄), L the Laplace transform of the interval between ticks and t̄ its mean (simulation: 0.9752, 0.6319, 0.1984, 0.0499 at y = 0.05, 1, 5, 20 for regular ticks, the formula giving 0.9754, 0.6321, 0.1987, 0.0500; 0.9528, 0.5005, 0.1670, 0.0476 for random ticks, against 0.9524, 0.5000, 0.1667, 0.0476). The deep field is the same for any interval law: σ → g/a₀, g² = a₀g_N, v⁴ = GMa₀. So the two laws differ only in whether the ticks are regular. CO's free-share rule has a commitment's ticks regular, not by chance (posited, candidate), which would pick the second.

**The regular law.** Between the limits its turn is sharper than the simple one's: g/g_N = 1.40 at g_N = a₀, against 1.62. Its approach to Newton, 1 − σ ≈ a₀/2g, is half the simple form's and still slower than that of forms Cassini's ranging is reported to exclude through the external-field quadrupole (Hees et al.), so it is expected to fail the same test; not computed here.

**Against the galaxies** (`a0_race_ticks_sparc.py`; SPARC, 2,803 points, the cuts and mass-to-light ratios of `a0_sparc/`; not registered).

| | simple, x/(1+x) | regular ticks, x(1 − e^(−1/x)) |
|---|---|---|
| at a₀ = cH₀/2π (H₀ = 68.25): mean offset, scatter about it, rms (dex) | +0.006, 0.144, 0.144 | +0.059, 0.146, 0.157 |
| a₀ left free: value, rms; divisor cH₀/a₀ | 1.10 × 10⁻¹⁰, 0.144; 6.0 | 1.50 × 10⁻¹⁰, 0.146; 4.4 |
| divisor as the disc's mass-to-light ratio goes 0.4 to 0.6 | 4.6 to 7.6 | 3.5 to 5.4 |
| disc mass-to-light ratio that cH₀/2π would need | 0.52 | 0.62 (bulge 0.87) |

With a₀ free the two fit alike (rms within 0.006 dex across mass-to-light 0.4 to 0.6); this check, one mass-to-light ratio for all galaxies and an unweighted rms, does not tell them apart. The regular law's scale sits 0.15 dex (a factor 1.4) above cH₀/2π; at cH₀/2π its accelerations are 0.06 dex low, and it would need a disc mass-to-light ratio of 0.62, just above the range used here. The divisor it wants is near 4.4 (4.7 at H₀ = 73), not 2π.

**The renewal rate.** a₀ = rc, so with regular ticks the galaxies ask r ≈ H₀/4.4 (H₀/3.5 to H₀/5.4). On hand: kT/ħ = H/2π for the bath of run D11 (one dimension); H/π if a bath quantum of energy kT renews at the rate light draws (2E/ħ, P6, whose draw "sets the held share and stretch of the places around it"); H for a relation split by births or for the decay of the bath's correlations. None is forced and none lands on 4.4: the nearest two sit 0.15 dex either side. How many bath quanta act on one relation is not counted. The second link stays a posit.

**What it rests on.** Items 1 to 3 are posits in CO's terms, not consequences of the rules; so are the choices in the reading of the settling time (which clock, ends one hop apart, a tick as CO counts repeats) and the regularity of the ticks. Something must renew every relation at a cosmic rate, bound regions included. The costs listed in a0_relations.md stand (the backdrop, the rest frame, the cost's form, lensing, clusters, the early universe), and MOND stays excluded within CO as it stands.

**Grade.** Shape. The settling time a reading; the clause about established relations carried by item 3; regular ticks give x(1 − e^(−1/x)), random ticks the simple law; the regular law fits SPARC with a divisor near 4.4.
