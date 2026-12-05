# The race read in ticks (desk)

From [`a0_relations.md`](../a0_relations.md), where MOND's law comes from a race between a settling time c/g and a renewal time 1/r, with the clause that a renewal restarts only established relations. The question: can the race posit be made to follow from CO's rules? Desk work; no run registered.

**Point.** Not derived. The race can be restated on time as a count: the settling time becomes one tick of slip between a relation's ends (a reading), and the clause about established relations is replaced by the posit that the ends' clocks run on through a renewal. Restated so, the law depends on one thing: whether the ticks of slip are regular. Random ticks give the "simple" law back; regular ticks give a sharper one, which fits the galaxies alike with its scale left free, at a scale 0.15 dex above cH₀/2π. Both fail Cassini's bound on the Solar System's quadrupole by 7 σ or more; a variant in which a renewal takes one tick passes it in a corner and fits the galaxies less well. Shape; no ruling.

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

and in general σ = (1 − L(r))/(r t̄), L the Laplace transform of the interval between ticks and t̄ its mean (simulation: 0.9752, 0.6319, 0.1984, 0.0499 at y = 0.05, 1, 5, 20 for regular ticks, the formula giving 0.9754, 0.6321, 0.1987, 0.0500; 0.9528, 0.5005, 0.1670, 0.0476 for random ticks, against 0.9524, 0.5000, 0.1667, 0.0476). The deep field is the same for any interval law: σ → g/a₀, g² = a₀g_N, v⁴ = GMa₀. So the two laws differ only in whether the ticks are regular. CO's free-share rule has a commitment's ticks regular, not by chance (posited, candidate; resting on the rule alone, no datum excluding chance ticks), which would pick the second.

**The regular law.** Between the limits its turn is sharper than the simple one's: g/g_N = 1.40 at g_N = a₀, against 1.62. Its approach to Newton, 1 − σ ≈ a₀/2g, is half the simple form's.

**Against the galaxies** (`a0_race_ticks_sparc.py`; SPARC, 2,803 points, the cuts and mass-to-light ratios of `a0_sparc/`; not registered).

| | simple, x/(1+x) | regular ticks, x(1 − e^(−1/x)) |
|---|---|---|
| at a₀ = cH₀/2π (H₀ = 68.25): mean offset, scatter about it, rms (dex) | +0.006, 0.144, 0.144 | +0.059, 0.146, 0.157 |
| a₀ left free: value, rms; divisor cH₀/a₀ | 1.10 × 10⁻¹⁰, 0.144; 6.0 | 1.50 × 10⁻¹⁰, 0.146; 4.4 |
| divisor as the disc's mass-to-light ratio goes 0.4 to 0.6 | 4.6 to 7.6 | 3.5 to 5.4 |
| disc mass-to-light ratio that cH₀/2π would need | 0.52 | 0.62 (bulge 0.87) |

With a₀ free the two fit alike (rms within 0.006 dex across mass-to-light 0.4 to 0.6); this check, one mass-to-light ratio for all galaxies and an unweighted rms, does not tell them apart. The regular law's scale sits 0.15 dex (a factor 1.4) above cH₀/2π; at cH₀/2π its accelerations are 0.06 dex low, and it would need a disc mass-to-light ratio of 0.62, just above the range used here. The divisor it wants is near 4.4 (4.7 at H₀ = 73), not 2π.

**The renewal rate.** a₀ = rc, so with regular ticks the galaxies ask r ≈ H₀/4.4 (H₀/3.5 to H₀/5.4). On hand: kT/ħ = H/2π for the bath of run D11 (one dimension); H/π if a bath quantum of energy kT renews at the rate light draws (2E/ħ, P6, whose draw "sets the held share and stretch of the places around it"); H for a relation split by births or for the decay of the bath's correlations. None is forced and none lands on 4.4: the nearest two sit 0.15 dex either side. How many bath quanta act on one relation is not counted. The second link stays a posit.

**In the Solar System** (`a0_cassini_q2.py`). The Galaxy's field g_e, acting through the law, adds to U = −Φ near the Sun a quadrupole ½Q₂r²(cos²θ − ⅓) along the Galaxy's direction; Cassini's ranging gives Q₂ = (3 ± 3) × 10⁻²⁷ s⁻² (Hees et al. 2014). Q₂ was computed for each law by solving ∇·[μ(|∇U|/a₀)∇U] = −4πGMδ with U → g_e z far away, for g_e = 1.9 and 2.4 × 10⁻¹⁰ m s⁻² (the range in use). The method was checked against Blanchet and Novak's table: 0.336, 0.196, 0.260, 0.366 against their 0.33, 0.19, 0.26, 0.36 for μ₁, μ₂, μ_exp, μ_TeVeS, and 0.063, 0.016 against 0.065, 0.018 for the sharp μ₅, μ₂₀ (smooth laws good to about 1%, sharp ones to about 10%). σ is counted from the measured value.

| law | a₀ (10⁻¹⁰ m s⁻²) | Q₂ (10⁻²⁷ s⁻²), g_e = 1.9 to 2.4 | against Cassini |
|---|---|---|---|
| simple (random ticks) | 1.055 to 1.2 | 36 to 47 | 11 to 15 σ above |
| regular ticks | 1.055 to 1.50 | 25 to 39 | 7 to 12 σ above |

Both fail, at either g_e. No interval law carries more than the regular one at any g (σ ≤ (1 − e^(−y))/y, since L(r) ≥ e^(−r t̄)), and in the strong field 1 − σ ≈ (1 + CV²)a₀/2g; that every such law fails Cassini is expected from this, not proved.

**A renewal that takes one tick, not all** (`a0_one_tick_per_renewal.py`, `a0_capped_ticks.py`). Change item 2 so that a renewal removes one held tick, and let a relation hold at most N. With renewals at random and a renewal of an empty relation lost, the share carrying is, for random ticks,

  σ_N = x(1 − x^N)/(1 − x^(N+1)),  x = g/a₀,  a₀ = rc:

the simple law at N = 1, and for N without limit min(1, g/a₀) whatever the ticks' statistics (above a₀ a relation gains ticks faster than it loses them and never empties; simulation 0.0999, 0.5009, 0.9006, 1.0000 at g/a₀ = 0.1, 0.5, 0.9, 1.5): Newton exactly above a₀, g² = a₀g_N below. Against SPARC with a₀ free, and Cassini at that a₀:

| N | disc mass-to-light | a₀ (10⁻¹⁰) | divisor | SPARC rms (dex) | Cassini, g_e = 1.9 / 2.4 |
|---|---|---|---|---|---|
| 1 (simple) | 0.5 | 1.10 | 6.0 | 0.144 | 11 / 14 σ above |
| 2 | 0.5 | 1.51 | 4.4 | 0.148 | 10 / 11 |
| 4 | 0.5 | 1.69 | 3.9 | 0.154 | 8 / 7 |
| 8 | 0.5 | 1.74 | 3.8 | 0.158 | 6 / 3.5 |
| 16 | 0.5 | 1.76 | 3.8 | 0.159 | 4 / 1.5 |
| 64 | 0.5 | 1.76 | 3.8 | 0.160 | 3 / 0.7 |
| 16 | 0.6 | 1.48 | 4.5 | 0.152 | 1.3 / 0.0 |
| 64 | 0.6 | 1.48 | 4.5 | 0.152 | 0.6 / −0.3 |
| 16, 64 | 0.4 | 2.18 | 3.0 | 0.173, 0.174 | 10 / 4 to 6 |

As N grows the Solar System side eases and the galaxy side worsens: the sharp turn leaves a trend along the acceleration axis (medians from −0.06 to +0.14 dex at mass-to-light 0.5; −0.05 to +0.10 at 0.6), where the simple law leaves none.

**Reading.** The laws that fit the galaxies best (random or regular ticks, a renewal taking all) fail in the Solar System by 7 σ or more at any g_e in the range. A renewal taking one tick, with a cap of sixteen or more, passes there in a corner: a disc mass-to-light ratio of 0.6, or the larger g_e, with a₀ near 1.5 to 1.8 × 10⁻¹⁰ (divisor 3.8 to 4.5), and it fits the galaxies less well (rms 0.152 to 0.160 against 0.144, with a trend). None passes both cleanly. This is the known squeeze on interpolating functions (Hees et al. 2016, which leaves some sharp-turning families viable), reached here from the count. It rests on the Bekenstein–Milgrom form of the field equation (the same law gives another Q₂ in the quasi-linear form), on one mass-to-light ratio for all galaxies and an unweighted rms, and on the range of g_e. Not tried: a renewal taking a fraction, or regular ticks with a cap.

**What it rests on.** Items 1 to 3 are posits in CO's terms, not consequences of the rules; so are the choices in the reading of the settling time (which clock, ends one hop apart, a tick as CO counts repeats) and the regularity of the ticks. Something must renew every relation at a cosmic rate, bound regions included. The costs listed in a0_relations.md stand (the backdrop, the rest frame, the cost's form, lensing, clusters, the early universe), and MOND stays excluded within CO as it stands.

**Grade.** Shape. The settling time a reading; the clause about established relations carried by item 3; regular ticks give x(1 − e^(−1/x)), random ticks the simple law, a renewal taking one tick, up to a cap N, x(1 − x^N)/(1 − x^(N+1)), min(x, 1) without a cap; the laws that fit the galaxies best fail Cassini's quadrupole, and the capped law passes it only in a corner (N ≥ 16, mass-to-light 0.6 or the larger g_e), fitting the galaxies less well.
