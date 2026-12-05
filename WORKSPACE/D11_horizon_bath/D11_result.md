# D11: result

**Outcome by the registered criteria: not the bath.** In A and B the fitted temperature runs to the top of the fit's range (T/(H_eff/2π) = 6.3, the ceiling), the rms misfit to a Fermi form is 0.12 (A) and 0.14 (B) against the 0.05 line, and the per-seed readings scatter. The wide-window runs DA and DB fail the criteria the same way. With rough births (C) the filled share is one half at every energy read.

| run | H | T_j | H_eff | fitted T/(H_eff/2π) | rms misfit | tail excess |
|---|---|---|---|---|---|---|
| A | 1/400 | 32 | 0.00217 | ≥ 6.3 (the fit's ceiling) | 0.12 | 0.29 |
| B | 1/200 | 32 | 0.00386 | ≥ 6.3 (the fit's ceiling) | 0.14 | 0.27 |
| C | 1/400 | 4 | 0.00246 | ≥ 6.3 (the fit's ceiling) | 0.24 | 0.50 |
| DA | 1/400 | 32, W = 3.5/H | 0.00217 | ≥ 6.3 (the fit's ceiling) | not meaningful (one seed; the weight goes negative) | not meaningful |
| DB | 1/200 | 32, W = 4/H | 0.00386 | ≥ 6.3 (the fit's ceiling) | 0.29 | 0.47 |

*On the reading itself.* The transform uses s ≥ 0 and takes g(−s) = g(s)*, which holds for a steady state. One history of random births is not steady, so a single seed's weight is not positive everywhere (DA: −0.44 at ε = 0); averages over four seeds are (A, B). The numbers are rough for that reason, but they are far from the lines either way.

**What is seen instead (reading, after the run).**

- *Gentle joins (A, B): the sea is both heavy and excited.* The total weight at x, F< + F>, is not flat: it falls from about 4 at |ε| = 2H_eff (still rising there, where the grid ends) to about 0.25 at ε = 0. The dip is not the estimator's doing: the total weight depends only on the join history, and C, read the same way, is flat. The cause is the join path. A place in mid-join keeps its lift term r σ_z while its links are at part strength, so the term is not cancelled by its hops: a mass at that place, always of the same sign. A static check (`d11_mass.py`): one half-joined place per L places opens a gap at k = 0 of 0.058/L averaged over the join (largest 0.164/L near λ = 0.48), so births at rate H_eff with joining time T_j give a mean mass

  m ≈ 0.058 H_eff T_j,  1.9 H_eff at T_j = 32,

  consistent in order with the dip (the weight passes 1 at 1.05 H_eff in A and 1.4 in B; the edge is not resolved). The scaling with T_j is not tested: C, at 0.23 H_eff by the formula, shows no dip. The mass alone is not why the bath is missed: a massive field left calm would still show the Fermi share at H/2π, with a different weight. Where the weight is large (ε = ±2H_eff) the filled share is 0.22 and 0.78 against about 4 × 10⁻⁴ and 1: the sea is excited, a leftover of about 0.27 against the 0.004 estimated.
- *Rough joins (C): the sea is scrambled.* The weight is flat (1.8 to 2.0, as for the free step), but the filled share is 0.50 ± 0.03 at every energy read, |ε| ≤ 2H_eff: as many quanta as there is room for. The registration's estimate of the leftover (0.03 at T_j = 4) was too low by more than ten at least (one half is saturation). A conjecture for why, not checked: long waves weigh as 1/k in the steady filling, and a join's reflection makes long-wave pairs; the joining places are also a random mass in space and time.

**So.** At neither joining time tried does a place see the bath on this join path: at T_j = 4 the sea is scrambled, at T_j = 32 it is heavy and excited. The path is the one known from births_and_the_sea.md to stall (its passing phase shift); the mass found here may be that shift read as a mean mass (conjecture). The horizon temperature is not excluded: the test asks for a join that leaves no mass and little long-wave leftover, which this path is not.

**What would test it next (not registered).** A join whose uncancelled lift term is tuned away along the path, with T_j long; then the same reading. Two cheap screens for any path before a run: the gap at k = 0 stays closed through the join (`d11_mass.py`), and the long-wave leftover of one join is small. To read better: g(s) kept per seed, the weight read to ±6 H_eff, one run at T_j = 12.

## Second run: path Q (the step kept massless through a join)

**Outcome by the registered criteria: inconclusive.** Neither line is crossed: QB meets the lines for the temperature and the misfit; QA misses each narrowly; the per-seed spread is far above 15% in both.

| run | H | T_j | H_eff | fitted T/(H_eff/2π) | rms misfit | per-seed T/(H_eff/2π) | tail excess |
|---|---|---|---|---|---|---|---|
| QA | 1/400 | 64 | 0.00193 | 1.24 | 0.022 | 1.62, 0.97, 1.05, 1.35 | 0.019 |
| QB | 1/200 | 32 | 0.00385 | 0.96 | 0.019 | 1.85, 0.91, 1.46, 0.24 | 0.027 |
| QC (two seeds) | 1/400 | 32 | 0.00217 | 1.18 | 0.037 | 0.94, 1.43 | −0.020 |

Against the first run (path B: the fit at its ceiling, ≥ 6.3; misfit 0.12 to 0.14; tail 0.27 to 0.29), on the same reading.

**What is seen (reading, after the run).**

- *The weight is flat.* F< + F> stays at 1.8 to 2.2 (QA) and 1.9 to 2.1 (QB) over |ε| ≤ 2H_eff, as for the free massless step: no dip, so no mass, as the screen said.
- *The filled share has the bath's width.* f(0) = ½ and f(ε) + f(−ε) = 1 hold by symmetry, so the content is the width. At ε = 0.25 H_eff the share is 0.208 (QA) and 0.173 (QB) against the bath's 0.192; a sea at zero temperature gives 0.010. Read as a width, that is the bath's to about ±15% (QA) and ±35% (QB). Averaged over four seeds, against the bath at H_eff/2π smoothed by the window:

  | ε/H_eff | 0.25 | 0.5 | 0.75 | 1.0 | 1.5 | 2.0 |
  |---|---|---|---|---|---|---|
  | bath | 0.192 | 0.050 | 0.011 | 0.002 | 0.000 | 0.000 |
  | QA | 0.208 | 0.089 | 0.048 | 0.038 | 0.016 | 0.029 |
  | QB | 0.173 | 0.065 | 0.006 | −0.011 | 0.027 | 0.025 |

- *A possible excess in QA; the tails at the level of the seed noise.* QA's share is above the bath's at every energy read above zero; over 0.5 to 1 H_eff the mean excess is 0.037 against a four-seed error of about 0.014 (taken from the tail; per-seed shares were not saved), about 2.7σ. Beyond 0.75 H_eff it sits at 0.013 to 0.044 in QA and within ±0.03 of zero in QB, where single seeds range over ±0.06 (one history of births is not steady, so a single seed's share is not confined to 0 to 1). The tail excesses alone (0.019, 0.027) are within the noise. The registration expected less left over at T_j = 64 than at 32; that is not seen (QA 0.019, QB 0.027, QC −0.020, all inside the noise).

**So.** With the mass removed from the join, the place's reading moves from nothing like a bath to a Fermi-like share whose width is the bath's to within about 15% to 35%, with an excess of a few hundredths that may be leftover or noise. By the registered lines that is inconclusive. It is not shown that the excess is noise, and not shown that the temperature is H/2π to better than that.

**What would settle it (not registered).** More seeds, with a criterion on the error of the mean registered first: the per-seed spread (24% in QA, 63% in QB) does not shrink with more seeds, so the registered spread line cannot be met by one history. Sixteen seeds of QA's kind bring the error of the mean temperature to about 6% and the share's noise to about 0.007, enough to tell a leftover of 0.02 at 3σ (QB's kind would need about 75). Per-seed shares to be saved. Then the leftover against T_j.

## Third run: path Q, sixteen seeds

**Outcome by the registered criteria: the bath is seen.** Pooled over sixteen new seeds (H = 1/400, T_j = 64, H_eff = 0.00193):

| reading | value | line |
|---|---|---|
| T/(H_eff/2π) | 1.04 ± 0.08 (jackknife) | within 10%, error at most 10% |
| rms misfit to the fitted Fermi form | 0.010 | below 0.02 |
| excess over the bath, 1.5 ≤ ε/H ≤ 2 | 0.009 ± 0.011 | within three errors of zero |
| excess, 0.5 ≤ ε/H ≤ 1 (reported, not decided on) | 0.012 ± 0.012 | |
| total weight, \|ε\| ≤ 2H | 1.91 to 2.07 | flat (no mass) |

| ε/H | 0.25 | 0.5 | 0.75 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|
| bath at H_eff/2π | 0.192 | 0.050 | 0.011 | 0.002 | 0.000 | 0.000 |
| pooled share | 0.192 | 0.063 | 0.021 | 0.015 | 0.014 | 0.009 |

**Reading.** A place on a line that grows by births, with a join that keeps the step massless, sees the sea filled as a bath at k_BT = ħH/2π to about 8% (one error). The 2π is found, not put in: T is fitted freely and then compared with the measured birth rate, H_eff = 0.77 H, as registered (against the nominal H the ratio is 0.80). The fit discriminates: with T fixed at 0, at half and at twice the bath's, the rms misfit is 0.076, 0.047 and 0.065, against 0.010 at the bath's. A leftover is not seen above the noise; the excess is positive in both bands at about one error each, so a flat leftover up to about 0.04 (three errors) is not excluded; the pooled share is flat at 0.009 to 0.015 from ε = H outward, where the bath gives under 0.002 (0.9 errors; a fit of bath plus a flat floor, not registered, gives a floor of 0.012 and T = 0.98); against the 10⁻³ the first bar asks for the bath to be seen at ε ~ H and the far smaller bars beyond it.

**Limits.** Single histories scatter widely (the four groups of four give 0.96, 1.08, 0.82, 1.56); the result is the pooled one, and the 10% line depends on the seed set: dropping one group gives 0.95, 1.03, 1.08 or 1.15 (the last outside 10%), and the error line passed at 0.08 against 0.10. The window's width is comparable to the temperature (0.68 of it). By symmetry f(0) = ½ and f(ε) + f(−ε) = 1, so only the forty points above zero are independent. The outer-band test passes as much by its noise as by the excess being small. One dimension, one joining time and one birth rate at this precision (the second run's QB, at H = 1/200 and T_j = 32, gave 0.96 with four seeds), the massless step, no interactions, a constant birth rate. The join is a chosen path with links at part strength (not in the rules at the time of the run; since taken as chosen, candidate). Whether the bath renews relations, which the a₀ route needs, is not touched.

## Fourth run: joins that overlap (path Q, T_j = 200, sixteen seeds)

Registration: the fourth part of `D11_registration.md`, fixed before the run. Path Q, nominal H = 0.0053, T_j = 200 (H T_j = 1.06): a join lasts 0.39 of the expansion time 1/H_eff and about a third of the places are in mid-join at any moment. Window, start and read as the third run; seeds 401–416; pooled by `d11_pool.py S` (`d11_pool_S_out.txt`).

**Outcome by the registered criteria: the bath is seen.**

| reading | result | line |
|---|---|---|
| T ÷ (H_eff/2π), H_eff = 0.00193 | 1.037 ± 0.037 (jackknife) | within 10%, error at most 10% |
| rms misfit to the fitted Fermi form | 0.0014 | below 0.02 |
| outer-band excess (1.5 to 2) | 0.0004 ± 0.0034 | within three errors of zero |
| inner-band excess (0.5 to 1; reported) | 0.0038 ± 0.0067 | |
| total weight | 1.987 to 2.014 | flat (no mass) |

| ε/H | 0.25 | 0.5 | 0.75 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|
| bath at H_eff/2π | 0.192 | 0.050 | 0.011 | 0.002 | 0.000 | 0.000 |
| pooled share | 0.199 | 0.054 | 0.015 | 0.005 | 0.001 | 0.000 |

Single histories give 0.80 to 1.38 of the bath's temperature.

**Reading.** To about 10%, the bath does not need joins short against the expansion time: with a join of 0.39/H_eff and a third of the places in mid-join the temperature is the bath's, as it was with joins of 0.12/H_eff (third run, 1.04 ± 0.08). This run reads cleaner: the misfit is 0.0014 against 0.0098, the outer-band excess 0.0004 against 0.0094, the error half as large; the join is three times longer in ticks and the births more evenly spaced, and the run does not tell these apart. Both runs sit 4% above H_eff/2π, within one error in each: not distinguishable from zero. A joining time tied to 1/H, up to 0.39 of it at constant H, is not excluded by the bath.

**How slow a join can be (desk, `d11_growth_cap.py`).** With births on settled links only, a new place blocks its two links for T_j and the line cannot more than double in a joining time: the e-fold rate times T_j is 0.12, 0.27, 0.39, 0.48, 0.58, 0.66, 0.67 at H T_j = 0.16, 0.5, 1.06, 2, 5, 20, 100, tending to ln 2 with half the places in mid-join. Under that clause a join lasts at most 0.69 of the expansion time, and a fixed joining time caps the expansion's rate at ln 2/T_j.

**Limits.** One dimension; one birth rate and one joining time; a dependence on the join's length below some 15% would pass; the window is 1.6 horizon lengths against the third run's 1.85, with no wide-window check on this path; births on settled links only, so joins on the links of a place in mid-join, and joins longer than 0.39/H_eff, are not tested; no interactions; whether the bath renews relations is untouched.

## Fifth run: the sea's energy when the joining time follows the expansion

Registration: the fifth part of `D11_registration.md`, fixed before the run. `d11_sea_energy.py`; an open line of 300 places growing fourfold, H T_j = 1.06 (the growth rate times T_j is 0.39 to 0.41, a third of the places in mid-join), T_j = 10 to 160, two histories each (seeds 601, 602); table by `d11_sea_pool.py` (`d11_sea_pool_out.txt`). The script was given a pause and resume after registration (the cloud machine restarted during the run); a small case run straight through and paused fifteen times gives the same energy to the last digit.

**Outcome by the registered criteria: no stall.** The last two slopes are 3.31 and 3.12 (T_j = 40 to 80) and 2.95 and 2.73 (80 to 160) in the two histories, against lines of 1.8 and 1.5.

| T_j | 1/H_eff | energy per place above the lowest state (two histories) | per birth (mean) | ÷ thermal yardstick | slope d ln e / d ln H_eff |
|---|---|---|---|---|---|
| 10 | 25 | 1.370 × 10⁻², 1.377 × 10⁻² | 1.83 × 10⁻² | 630, 650 | |
| 20 | 50 | 4.42 × 10⁻⁴, 4.37 × 10⁻⁴ | 5.86 × 10⁻⁴ | 86, 80 | 4.75, 5.03 |
| 40 | 100 | 4.89 × 10⁻⁶, 5.18 × 10⁻⁶ | 6.72 × 10⁻⁶ | 3.6, 3.6 | 6.50, 6.40 |
| 80 | 200 | 5.14 × 10⁻⁷, 6.09 × 10⁻⁷ | 7.48 × 10⁻⁷ | 1.3, 1.5 | 3.31, 3.12 |
| 160 | 390 | 7.59 × 10⁻⁸, 9.33 × 10⁻⁸ | 1.13 × 10⁻⁷ | 0.9, 1.1 | 2.95, 2.73 |

- *Checks.* The step in time: T_j = 20 at dt = ⅛ gives 0.991 of the value at ¼. The line's size: on 150 places, 1.054 at T_j = 40 and 1.032 at T_j = 80. All within 10% and within the spread of the histories. Floor with no births: 2 × 10⁻¹⁶ a place.
- *Overlap.* Per birth, joins that overlap leave 1.05 (T_j = 20) and 0.96 (T_j = 40) of what sparse joins leave (H T_j = 0.16, the birth rate a third as great): no reinforcement.
- *Where the energy sits.* About a tenth of it lies in states below 3H_eff from T_j = 40 on, the rest above.

**One join alone, beside it (not registered; `d11_sea_one_join.py`).** A single place joining a still line of 480 leaves 1.80 × 10⁻², 6.13 × 10⁻⁴, 1.04 × 10⁻⁵, 1.25 × 10⁻⁶, 1.52 × 10⁻⁷, 1.74 × 10⁻⁸, 1.81 × 10⁻⁹ at T = 10 to 640: from 40 on it falls as T⁻³·⁰⁵, T⁻³·⁰⁴, T⁻³·¹³, T⁻³·²⁶ (the last join is longer than the line). On the growing line a birth leaves 1.02, 0.96, 0.65, 0.60, 0.74 of that at T_j = 10 to 160.

**Reading.** What a birth leaves is set by its joining time, not by the birth rate: it is the same at a third the rate (compared at T_j = 20 and 40 only), and no more than a single join alone leaves. With the joining time following the expansion, T_j = c/H, the energy left then falls as about H³ over the last factor of four in H (H²·⁷ to H³·³; against T_j the last step is 2.76 and 2.71), and no stall of the earlier path's kind (1/T_j) is seen over a factor of sixteen. Carried to today's rate (T_j = 0.39/H ≈ 3 × 10⁵⁹ ticks) the bound of 10⁻¹²³ a birth asks that the fall stay steeper than T_j⁻²·⁰³ from T_j = 160 on, over 57 orders.

**Limits.** One dimension; a factor of sixteen in H, carried over some sixty orders; two histories; the growing line's last slope (2.95, 2.73) is lower than the one before (3.31, 3.12), and in both histories the share of a single join's leftover rises from T_j = 80 to 160 (0.55 to 0.66, 0.65 to 0.82): a piece falling more slowly than T_j⁻³ is not excluded, a single join alone does not test it, and the reading ends where the energy reaches the thermal yardstick, which falls as H²; a fourfold stretch from a cold start, not a steady state; the test can show a stall and cannot show that nothing is left; the bound is three dimensions' number set beside one dimension's scaling.

## Sixth run: is there a piece of the leftover that falls more slowly?

Registration: the sixth part of `D11_registration.md`, fixed before the run. One step further (T_j = 320, two histories), sparse joins at T_j = 80 and 160, and a size check; table by `d11_sea_pool.py` (`d11_sea_pool_out.txt`).

**Outcome by the registered criteria: between.** The slope of the energy per birth against T_j from 160 to 320 is 3.27 and 3.23, above the line of 2.5 for "no slower piece seen"; the size check missed its line (1.25 against 1.10), which by the registration caps the outcome at between.

| T_j | energy per birth (two histories) | slope against T_j from the step before | share of one join alone |
|---|---|---|---|
| 80 | 6.85 × 10⁻⁷, 8.11 × 10⁻⁷ | 3.25, 3.09 | 0.55, 0.65 |
| 160 | 1.01 × 10⁻⁷, 1.24 × 10⁻⁷ | 2.76, 2.71 | 0.66, 0.82 |
| 320 | 1.05 × 10⁻⁸, 1.33 × 10⁻⁸ | 3.27, 3.23 | 0.60, 0.76 |

- *The paired slope.* The history at 320 is the history at 80 of the same seed stretched fourfold: from 80 to 320 the slope is 3.01 and 2.97.
- *The share of one join alone* does not go on rising: 0.60 and 0.76 at 320, after 0.66 and 0.82 at 160.
- *The size check.* T_j = 160 on 150 places gives 1.25 of the value on 300 (450 births, one history; the two histories on 300 differ by 23%). If the excess is the line's size, T_j = 320 on 300 places is read too high, and the slope from 160 to 320 too shallow: the miss tells against "a slower piece", not for it.
- *What it depends on.* Per birth, overlapping joins leave 1.23 (T_j = 80) and 1.31 (T_j = 160) of what sparse joins leave at a third the birth rate (single sparse histories, one history stretched; against seed 601 alone 1.12 and 1.18, against seed 602 alone 1.33 and 1.45), after 1.04 and 0.99 at 20 and 40 (against the mean of the two histories; the fifth run's 1.05 and 0.96 are against seed 601). By the registered lines, in between at 80 and above 1.3 at 160: a part that grows with the birth rate at a fixed joining time, the expansion's doing or the overlap's. Sparse joins themselves fall as T_j⁻²·⁸ from 80 to 160.

**Reading.** No piece falling more slowly than about T_j⁻³ shows up to T_j = 320: the fall from 80 to 320 is T_j⁻³·⁰ in both histories, and the rise in the share of one join alone seen at 160 does not continue. From T_j = 80 on a birth may leave more at three times the birth rate (1.23, 1.31; one sparse history, not told from the spread between histories). At a fixed c the measured fall already contains any such part; it would make the leftover depend on c, and costs about 0.1 in the slope (sparse 2.83 against 2.74 from 80 to 160). With T_j = c/H the leftover falls as about H³ over a factor of eight in H.

**Limits.** One dimension; two histories, differing by about a quarter; the size check missed, so the last point may be read up to a quarter high; at T_j = 320 the line holds few states below 3H_eff, which biases toward a steeper fall (the share of the energy below 3H_eff falls from 11% to 6% at 320, and the states above it alone give 3.19 and 3.15, so the steep step is not the missing long waves); sparse T_j = 160 runs on a line a quarter of a horizon length, beyond the size check; the sparse comparisons are single histories and cannot tell the overlap from the expansion's rate; a fourfold stretch from a cold start; the bound still asks a fall steeper than T_j⁻²·⁰³ over 57 orders from here.

Files: `D11_registration.md`, `d11_run.py`, `d11_check.py`, `d11_mass.py`, `d11_mass_out.txt`, `d11_screen.py`, `d11_screen_out.txt`, `d11_A.json` … `d11_QC.json`, `logA.txt`, `logB.txt`, `logQA.txt`, `logQB.txt`, `d11_R1.json` … `d11_R4.json`, `d11_pool.py`, `d11_pool_out.txt`, `d11_pool_out.json`, `logR13.txt`, `logR24.txt`, `d11_screen_long.py`, `d11_screen_long_out.txt`, `d11_join_rule.py`, `d11_growth_cap.py`, `d11_growth_cap_out.txt`, `runs16.sh`, `d11_S_401.json` … `d11_S_416.json`, `logS_401.txt` … `logS_416.txt`, `d11_pool_S_out.txt`, `d11_pool_S_out.json`, `d11_sea_energy.py`, `d11_sea_pool.py`, `d11_sea_pool_out.txt`, `d11_sea_one_join.py`, `d11_sea_one_join_out.txt`, `runsea.sh`, `runsea_queue.sh`, `runsea_queue6.sh`, `d11_sea_*.json`, `logsea_*.txt`.
