# D13 — the expansion history against DESI's distances (registration, before the fits)

**Question.** CO's expansion is births at the constraint's rate with Λ as a constant birth chance: in births per place per tick, b = 3Hτ, b² = b_m² + λ_b². Its background is that of flat ΛCDM, and it has not been set against distance data in this repo. An outside shape ([`lambda_from_the_sea.md`](../../OPEN_DIRECTIONS_notes/lambda_from_the_sea.md)) would make the Λ part follow the birth rate, b² = b_m² + λ̄βb. Three things are asked: how the constant chance stands against today's distances; whether a chance that follows the birth rate at all times (no switch) is allowed; and what the switch buys.

**Models** (`d13_model.py`; flat; background only; one massive neutrino of 0.06 eV, N_eff = 3.044; parameters h, ω_bc, ω_b and the model's own).
- **M0**, a constant birth chance: H² = (8πG/3)ρ + Λc²/3. CO as it stands.
- **M1**, the chance follows the birth rate at all times: H² = (8πG/3)ρ + H̄H, with H̄ fixed by flatness today. No parameter more than M0.
- **M2**, the same with the switch of arXiv:2606.20036: H² = (8πG/3)ρ + H̄β(z)H, β = A/(1 + exp((z − z_q)/Δz_q)), β(−1) = 1; z_q in 0 to 3, Δz_q in 0.05 to 3. Two parameters more.
- **M3**, w₀w_a: the usual two-parameter reference (w₀ in −3 to 1, w_a in −3 to 2, w₀ + w_a < 0).

**Data.**
- DESI DR2 BAO, the thirteen distances and their covariance (`data/`, from github.com/CobayaSampler/bao_data, commit bb0c1c9).
- The compressed CMB prior of DESI's DR2 paper (arXiv:2503.14738, Appendix A) on (θ*, ω_b, ω_bc): mean (0.01041, 0.02223, 0.14208), covariance 10⁻⁹ × [[0.006621, 0.12444, −1.1929], [0.12444, 21.344, −94.001], [−1.1929, −94.001, 1488.4]].
- Pantheon+ supernovae (github.com/PantheonPlusSH0ES/DataRelease, commit 82af144; not copied here, 33 MB): z > 0.01 (the standard cut, 1,590 light curves), the statistical and systematic covariance, the absolute magnitude marginalised analytically.
- Sets: **D1** = BAO + CMB prior; **D2** = D1 + supernovae.

**How θ* and r_d are computed.** The sound horizon by direct integration, with the redshifts of last scattering and of the drag epoch from the Hu–Sugiyama and Eisenstein–Hu formulas, and one fixed factor on each (1.0011 and 0.9757) set so that the Planck 2018 ΛCDM best fit gives 100θ* = 1.04110 and r_d = 147.09 Mpc. No Boltzmann code is used.

**Validation first, before any other model is fitted** (`d13_fit.py validate`). The pipeline must give, against DESI's published figures: (V1) M0 on BAO alone, Ω_m within 0.003 of 0.2975 and h r_d within 0.3 Mpc of 101.54; (V2) on D1, χ²(M3) − χ²(M0) within 1.5 of −8.0, with w₀ and w_a inside DESI's one-sigma ranges (−0.43 ± 0.22, −1.72 ± 0.64). (Run in the pre-check: Ω_m = 0.2972, h r_d = 101.55; Δχ² = −7.90, w₀ = −0.45, w_a = −1.63. Passed.) If either fails, the pipeline is mended and validated again before M1 or M2 is run.

**Readings and criteria, fixed before the fits.** χ² at the best fit by repeated simplex searches from several starts; Δχ² against M0; ΔAIC = Δχ² + 2 for each parameter more. No Bayesian evidence is computed.
- *M1 against M0* (no parameter more): excluded if Δχ² ≥ +9 on D2; preferred if Δχ² ≤ −9 on D2; otherwise not told apart. D1 reported beside.
- *M2 against M0* (two more): favoured if ΔAIC ≤ −4 on D2; disfavoured if ΔAIC ≥ +4; otherwise not told apart. D1 reported beside, and M3 on the same footing.
- A result within 1.5 of a line (the pipeline's own tolerance, from the validation) is reported as on the line.
- ΛCDM is not inside M2 (the paper says so), so "two parameters more" is a count for the AIC and no significance is read from it; M1 is M2's corner (a late, sharp switch), so χ²(M2) ≤ χ²(M1) is a check on the search.
- *The constant chance (M0)* is said to stand on these data if neither M2 nor M3 is favoured on D2 by that line, and to be under pressure if either is.

**Known in advance.** M0's and M3's results are DESI's own, to the accuracy of this pipeline: M0 is the standard flat fit and M3's preference over it is published (2.4σ on D1 with this prior, 2.8σ with Pantheon+ and the full CMB). The paper's own fit of M2 used the full CMB, a second supernova set and DESI, and gave Δχ² = −11.2. The paper's like-for-like figure for M2 is Δχ² = −10.8 with Pantheon+ and the full CMB. M1's background is not new either: a term linear in H is the background of the flat self-accelerating braneworld model and of "ghost dark energy" (Urban and Zhitnitsky 2009; later work), both known to fit worse than ΛCDM, so M1's exclusion is expected. What is not known here: M1's size of misfit on these data, and M2 through this pipeline.

**Limits known in advance.** Background only; a compressed CMB prior in place of the spectra; fitting formulas with a fixed calibration for the two redshifts; one supernova set; best-fit χ² and AIC, no evidence; the switch's form is the paper's, chosen by hand; nothing here tests whether CO has a reason for M1 or M2; flatness, the radiation and neutrinos and the physics of recombination are taken as standard, and CO's birth rule is itself chosen, candidate.
