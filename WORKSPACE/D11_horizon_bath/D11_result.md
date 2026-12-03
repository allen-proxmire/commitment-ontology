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

Files: `D11_registration.md`, `d11_run.py`, `d11_check.py`, `d11_mass.py`, `d11_mass_out.txt`, `d11_A.json` … `d11_DB.json`, `logA.txt`, `logB.txt`.
