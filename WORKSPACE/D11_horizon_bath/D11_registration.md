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
