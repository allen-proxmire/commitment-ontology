# D11: registration (written before the run)

**Question.** On a line that grows by births, with the sea started in its lowest state, does a fixed place see the sea as a bath at k_BT = ħH/2π? (From `../a0_horizon_temperature.md`, part 1.)

**Why it qualifies.** The outcome is not known, and it decides whether the horizon temperature is a reading of CO's step with births or not.

**What the bath needs from births (desk).** A birth leaves n₀ quanta per born wave, and stretching keeps a wave's filling, so in a steady state every wave carries about n₀. Three bars:

| what must hold | n₀ |
|---|---|
| the bath is seen at energies near ħH, where its own filling is 1/(e^{2π} + 1) ≈ 2 × 10⁻³ | ≲ 10⁻³ |
| leftover quanta reach a place more rarely than the bath's (if any quantum renews a relation): n₀ c/ℓ ≲ H | ≲ Hτ ≈ 10⁻⁶¹ |
| the universe is cold (births_and_the_sea.md) | ≲ 10⁻¹²³ |

The filling at long wavelength is not simply the pairs per birth. With redshift k̇ = −Hk, dilution, and a source s(k) quanta per birth per dk, the steady filling is n(k → 0) = 2π ∫ s(k′) dk′/k′; for quanta born near the cutoff, n₀ ≈ 2π × (energy left per birth in ħc/ℓ). Births tried (one dimension, births_and_the_sea.md): a sudden birth leaves an energy 0.3–1 and fails all three bars; the best rearrangement within R places leaves about 0.014/R³; a join over a time T_j carrying its lift term leaves 0.021/T_j, so n₀ ≈ 0.13/T_j: about 4 × 10⁻³ at T_j = 32 and 0.03 at T_j = 4 (rough). So the bath can be tested with a gradual join without the cold bound being met, with a leftover near the first bar expected at T_j = 32.

**Set-up** (`d11_run.py`). One dimension, two components, the massless step, r = ½, the lower half filled at t = 0 with H = 0, births from t = 0. Each settled link splits at rate H; a new place joins over T_j with a smooth step (path B of F15/gradual_birth.py). A window of W ≥ 2/H_eff places each side of a fixed place x (the settled-links rule lowers the rate: H_eff/H about 0.87 in A, 0.77 in B, from the schedule alone); places beyond are dropped. Base time t₀ ≥ 8/H_eff, so that quanta born near the cutoff have reached ε ~ H. The two-time functions at x are followed for S = 42/H and Fourier-transformed with a Gaussian window σ_s = 12/H. Read: the filled share f(ε) = F<(ε)/(F<(ε) + F>(ε)) for |ε| ≤ 2H, fitted to a Fermi form at temperature T smoothed by the window. H_eff is the measured births per place per unit time.

Continuum expectation if births leave the sea calm: the massless field is conformal, its two-time function at a comoving point is H/(2 sinh(H s/2)), so f is the Fermi form at T = H/2π exactly.

**Runs.**
- A: H = 1/400, T_j = 32, W = 2.3/H, t₀ = 10/H, four seeds (primary).
- B: H = 1/200, T_j = 32, W = 2.6/H, t₀ = 11/H, four seeds (the temperature should scale with H).
- C: H = 1/400, T_j = 4, W = 2.3/H, t₀ = 10/H, two seeds (rough births; expectation: tail excess above 0.01, or T/(H_eff/2π) above 1.3).
- DA: as A with W = 3.5/H, one seed; DB: as B with W = 4/H, one seed (the window should not matter).
- Machinery, done before registering: no births, wide window: f is the step at T = 0 to 0.01 (fitted T/H_ref = 0.0025, the fit's grid); `d11_check.py`: the single-vector method agrees with a direct evolution of every filled state, births on, to 10⁻¹⁵.

**Criteria.**
- *The bath is seen:* in A and in B, fitted T within 15% of H_eff/2π, the rms misfit of f to the fitted Fermi form below 0.02, and the per-seed spread of T below 15%; DA within 10% of A and DB of B.
- *The leftover, read apart* (the fit alone cannot see a flat excess below about 0.02): the tail excess, the mean of f minus the bath's smoothed Fermi form over 1.5 ≤ ε/H_eff ≤ 2 (the bath alone gives about 4 × 10⁻⁴ at 2H after smoothing). A flat leftover n₀ shows as a tail excess of about n₀; its floor is the seed spread, reported.
- *Not the bath:* T/(H_eff/2π) outside 0.7–1.3 in A or B, or rms misfit above 0.05.
- *Otherwise:* inconclusive.

**Not tested here.** Three dimensions; an uneven web; interactions; a decelerating expansion; whether the bath renews relations.

## Second registration: path Q (written before its run, after the first result)

**The path.** The first run's path B left the sea with a mass (the half-joined place's lift term is not cancelled by its hops). The k = 0 states stay at zero energy through a join if, with links through the new place at strength α and every lift term kept at r, the bridge is at 1 − α² (not 1 − α): the new place then carries α times its neighbours' amplitude and each neighbour's hops still cancel its lift term. Path Q: α = λ(t), bridge 1 − λ². Nothing else changes.

**Screens** (`d11_screen.py`, static and one join; no detector run). The k = 0 gap times L: 0.058 mean on path B, below 10⁻¹² on path Q. One join on a ring of 240: energy left on Q 2.6 × 10⁻⁵ at T_j = 32 and 2.2 × 10⁻⁶ at 64 (B: 8.1 × 10⁻⁴, 4.1 × 10⁻⁴); pairs left at long wavelength (|E| < 0.2) on Q 8.8 × 10⁻⁵ and 2.1 × 10⁻⁵ (B: 3.5 × 10⁻³, 4.2 × 10⁻³, not falling).

**Runs.** QA: H = 1/400, T_j = 64, W = 2.6/H, t₀ = 11/H, four seeds (primary). QB: H = 1/200, T_j = 32, W = 2.6/H, t₀ = 11/H, four seeds. QC: H = 1/400, T_j = 32, W = 2.6/H, t₀ = 11/H, two seeds.

**Criteria.** As in the first registration, for QA and QB in place of A and B (no wide-window runs this time; the first run's reading on single seeds stands: averages of four seeds only). The tail excess is read apart as the leftover; expectation from the screens: smaller at T_j = 64 than at 32.

## Third registration: path Q, sixteen seeds (written before its run, after the second result)

**Why.** The second run was inconclusive: the width of the filled share is the bath's to 15–35%, with an excess of a few hundredths that may be leftover or noise. The per-seed spread line of the first registration cannot be met by single histories (one history of births is not steady), so the criteria here are on the mean and its error.

**Runs.** QA's kind (path Q, H = 1/400, T_j = 64, W = 2.6/H, t₀ = 11/H), sixteen new seeds (101–116), in four groups of four (R1–R4). Per-seed shares saved, on one fixed energy grid (in units of 0.00193, QA's H_eff) so that the groups can be pooled; the bath is taken at the measured H_eff of the sixteen seeds. Nothing else changes.

**Readings** (`d11_pool.py`, written before the run).
- *Temperature.* T fitted to the pooled share (F< and F> summed over the sixteen seeds; the same as the share from g averaged over them), against H_eff/2π at the measured H_eff; its error from a leave-one-out jackknife over the sixteen seeds.
- *Leftover.* The excess of the pooled share over the bath's (smoothed) averaged over the outer band, 1.5 ≤ ε ≤ 2 in grid units; its error from the sixteen values e_i = band mean of [F<_i − f_pool F_tot,i]/F_tot,pool × 16 (standard deviation over √16). The inner band, 0.5 to 1, is reported but not ruled on: a temperature a little high fills it too.

**Criteria.**
- *The bath is seen:* T within 10% of H_eff/2π with an error of at most 10%, rms misfit of the pooled share to the fitted Fermi form below 0.02, and the outer-band excess within three of its errors of zero.
- *The bath with a leftover:* the same for the temperature and the misfit, and an outer-band excess above three of its errors; its size is the leftover.
- *Near the bath, off by a stated amount:* T/(H_eff/2π) between 1.10 and 1.25, or between 0.75 and 0.90, with an error of at most 5%.
- *Not the bath:* T/(H_eff/2π) outside 0.75–1.25 by more than two of its errors, or rms misfit above 0.05.
- *Otherwise:* inconclusive.

## Fourth registration: joins that overlap (written before its run, after the third result)

**Why.** A new place's relations grow in gradually (chosen, candidate), and what sets the join's length is open. The one slow time in the rules is the expansion's, 1/H. The third run had joins short against it (H_eff T_j = 0.12, about one place in eight in mid-join). Does the bath survive when a join lasts a good part of the expansion time and a third of the places are in mid-join at once? If it does, a joining time tied to 1/H is not excluded by the bath; if not, joins must be short against 1/H.

**How slow a join can be (desk, `d11_growth_cap.py`).** In these runs only settled links split, since the path does not say how a link of a place in mid-join would split. A new place then blocks its two links for T_j, and however large the nominal rate the line cannot more than double in one joining time: the e-fold rate times T_j is 0.12, 0.27, 0.39, 0.48, 0.58, 0.66, 0.67 at H T_j = 0.16, 0.5, 1.06, 2, 5, 20, 100, tending to ln 2, with half the places in mid-join. So under this clause a join cannot last longer than 0.69 of the expansion time, and a join of 1/H itself is out of reach.

**Run.** Path Q, T_j = 200, nominal H = 0.0053 (H T_j = 1.06), chosen so that the measured rate is the third run's (H_eff ≈ 0.00193 by the birth schedule alone; H_eff T_j ≈ 0.39, about a third of the places in mid-join). Window, start and read as the third run in ticks (W = 1040, t₀ = 4400, window width 4800: Href = 1/400), the energy grid in units of 0.00193, sixteen new seeds (401–416), one file a seed. Nothing else changes. By the static spectrum signals cross places in mid-join a little faster (1.25 places a tick against 1.08 at T_j = 64), so the window is 1.6 horizon lengths against the third run's 1.85; the total weight at the detector is reported.

**Readings and criteria.** Those of the third registration, unchanged (`d11_pool.py S`): the bath is seen; the bath with a leftover; near the bath, off by a stated amount; not the bath; otherwise inconclusive.

**What each outcome would say.** Seen: to about 10%, the bath does not need joins short against 1/H, at least up to 0.39 of it (a dependence on the join's length below some 15% would pass). The third run passed its error line at 0.08 against 0.10, so with sixteen seeds inconclusive is a likely outcome even if the bath holds, and "off by a stated amount" (error at most 5%) is probably out of reach. Not the bath, or off by a stated amount: the temperature depends on the join's length, and the third run's result holds only for joins short against 1/H. Inconclusive: reported as such.

**Not tested here.** As before; also joins on the links of a place in mid-join; a join longer than 0.39/H_eff.

## Fifth registration: the sea's energy when the joining time follows the expansion (written before its run)

**Why.** The fourth run shows the bath with a join of 0.39 of the expansion time. The join exists for the cold sea (needed: births leave the filled states in their lowest state, to about 10⁻¹²³ ħc/ℓ a birth in three dimensions), and that is not yet tested for joins tied to 1/H. A single join on a still ring leaves an energy falling as T⁻³ to T⁻³·⁵ (T ≤ 128); the earlier gradual path stalled at 1/T. If the joining time is T_j = c/H, a leftover falling as T_j⁻³ falls as H³, faster than anything the expansion itself leaves; a stall at 1/T_j would fall only as H and, carried to Hτ ≈ 10⁻⁶⁰, would miss the bound by some sixty orders. The expansion itself should leave nothing here: the massless step is conformal in one dimension at long waves, so a cold line stretched and then stopped returns to its lowest state, and the bath at H/2π is what a place sees during the expansion, not energy left afterwards. What is read is then the joins' own leftover, expected to fall as H³ or faster if the join is clean. A thermal sea at H_eff/2π, whose energy per place goes as H², is kept beside it as a yardstick and as the line a stall would cross.

**Set-up** (`d11_sea_energy.py`; the step and path Q of `d11_run.py`). An open line of N₀ = 300 places, the lower half filled, growing fourfold by births on settled links; a new place enters decoupled with its lower state filled. When the last join has settled the energy of the sea above the lowest state of the final line is read, state by state: per place, per birth, split at |E| = 3H_eff, beside a thermal sea at H_eff/2π on the same line. Flow by Taylor series, order 14.

**Runs.** *Following the expansion:* H T_j = 1.06 (the growth rate times T_j is then 0.385, a third of the places in mid-join), T_j = 10, 20, 40, 80, 160, so H_eff ≈ 1/25, 1/50, 1/100, 1/200, 1/400; two histories each (seeds 601, 602); dt = ¼ for T_j = 10 and 20, ½ from 40 on. T_j = 160 is added because at 10 and 20 a single join's leftover is hundreds of times the thermal yardstick and a 1/T_j piece could hide under it; there the line is only 0.7 horizon lengths at the start. *Sparse joins, for comparison:* H T_j = 0.16, T_j = 20 and 40, one history each (seed 601). *Checks:* no births (floor, done: 2 × 10⁻¹⁶ a place); T_j = 20 at dt = ⅛ (the step in time); T_j = 40 and T_j = 80 on N₀ = 150 (the line's size: the horizon ratios of T_j = 80 and 160 on N₀ = 300).

**Criteria, fixed before the run.** With e the energy per place above the lowest state and the slope taken between neighbouring joining times, d ln e / d ln H_eff, each history's slopes given:
- *No stall:* the last two slopes (T_j = 40 to 80, 80 to 160) are at least 1.8 in both histories. The earlier slopes are reported; they test little.
- *A stall:* either of the last two slopes is below 1.5 in both histories. Then a joining time tied to 1/H does not meet the cold sea.
- A thermal sea on the final line of 1,200 places would itself give a last slope of 1.81, so the 1.8 line is where the leftover would fall no faster than the yardstick.
- *Between:* otherwise, reported as found.
- *Overlap:* the energy per birth with overlapping joins (H T_j = 1.06) against sparse joins (H T_j = 0.16) at the same T_j, reported; more than twice would be reinforcement.
- *Checks hold* if the dt check and the size checks move e by less than 10% (10% moves a slope by 0.14), or by less than the spread between the two histories, the checks being other histories; if not, the slopes are reported with that caveat and the outcome is at most "between".

**Limits known in advance.** One dimension; the line is 1.4 to 12 horizon lengths long at the start and four times that at the end; a fourfold stretch is 1.4 e-folds from a cold start, not a steady state; joining times of 10 to 80 ticks, where a single join's leftover is not small, so the slope is expected to be read where the join's leftover and the expansion's are comparable; the criteria speak of scaling over a factor of sixteen in H, carried over sixty orders; the test can show a stall, and cannot show that nothing at all is left.

## Sixth registration: is there a piece of the leftover that falls more slowly? (written before its run, after the fifth result)

**Why.** The joining time follows the expansion, T_j = c/H (chosen, candidate). In the fifth run the energy a birth leaves fell against T_j as T_j⁻³·² and then T_j⁻²·⁷ (80 to 160), and in both histories its share of a single join's leftover rose from 80 to 160 ticks (0.55 to 0.66, 0.65 to 0.82). Carried to today's rate the bound asks a fall steeper than T_j⁻²·⁰³. A piece falling more slowly than T_j⁻³ is not excluded, and the sparse comparison was made only at 20 and 40 ticks, where the join's own steep piece rules.

**Runs** (`d11_sea_energy.py`, unchanged; N₀ = 300, a fourfold stretch).
- *One step further:* H T_j = 1.06, T_j = 320, two histories (seeds 601, 602), dt = 2, order 26 (160 samples a join).
- *Sparse joins at the longer times:* H T_j = 0.16, T_j = 80 (dt = 1, order 18) and T_j = 160 (dt = 2, order 26), one history each (seed 601), against the fifth run's overlapping joins at the same T_j, where the birth rate is three times as great.
- *Checks.* The step in time, on one join alone on a line of 240 (done, no births at random): at T = 160, dt = 2 with order 26 gives 0.994 and dt = 1 with order 18 gives 0.999 of the value at dt = ½ with order 14. The line's size: T_j = 160 on N₀ = 150 (dt = 2, order 26, seed 601), the horizon ratio of T_j = 320 on N₀ = 300, against the fifth run's value on 300.

**Readings and criteria, fixed before the run.** With ε the energy per birth and the slope taken against T_j from 160 to 320, d ln ε / d ln T_j, for seed 601 and for seed 602 (the histories at 160 and 320 are independent draws; by the birth schedule the history at 320 is the history at 80 of the same seed stretched fourfold, so the slope from 80 to 320 of each seed is a paired one and is reported beside):
- *No slower piece seen:* the slope is at least 2.5 in both histories.
- *A slower piece:* the slope is below 2.2 in both histories. Then, as read, joins that follow the expansion do not meet the cold sea by this scaling, and the rule's standing is to be looked at again.
- *Between:* otherwise, reported as found.
- *What it depends on:* the energy per birth with overlapping joins (mean of seeds 601 and 602) over that with sparse joins at T_j = 80 and at 160 (the two sparse histories are one history stretched, that of the fifth run's sparse T_j = 20, so the two ratios are not independent; its paired slope against T_j is reported). Within 15% of one: what a birth leaves is set by its joining time there too. Above 1.3: a piece that grows with the birth rate at a fixed joining time (the expansion's doing, or the overlap's). In between: reported.
- *The share of a single join's leftover* (one join alone on a still line of 480: 1.74 × 10⁻⁸ at T = 320) is reported at T_j = 320 beside 0.60 and 0.74 at 80 and 160.
- *The size check holds* if N₀ = 150 gives within 10% of N₀ = 300 at T_j = 160; if not, the slope is reported with that caveat and the outcome is at most "between".

**Limits known in advance.** One dimension; one more factor of two in T_j; the line is 0.4 horizon lengths at the start for T_j = 320; two histories, whose spread was 19% and 23% at 80 and 160, so a slope from one step carries about ± 0.4; the sparse comparisons are single histories, and their 15% and 1.3 lines sit inside the spread between histories (about 20%), so "in between" is likely whatever is true; sparse joins change the overlap and the expansion's rate together; the gap between the 2.2 and 2.5 lines is narrower than the ± 0.4, so "between" is likely there too; at T_j = 320 the line holds few states below 3H_eff, which biases toward a steeper fall, so "a slower piece" would mean more than "none seen"; the size check has 450 births and may miss its 10% line by chance; a fourfold stretch from a cold start with births switched on and off at once, which may itself leave a piece that scales otherwise.
