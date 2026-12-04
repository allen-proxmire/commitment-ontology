# D13 — the expansion history against DESI's distances (result)

Registration: [`D13_registration.md`](D13_registration.md), fixed before the fits; validation passed before M1 or M2 was run. Output `d13_all_out.txt`, `d13_all.json`.

| model | parameters more | D1: BAO + CMB prior, χ² | Δχ², ΔAIC | D2: + supernovae, χ² | Δχ², ΔAIC | H₀ | Ω_m | its own (D2) |
|---|---|---|---|---|---|---|---|---|
| M0, a constant birth chance | 0 | 15.01 | | 1420.80 | | 68.25 ± 0.29 | 0.3019 ± 0.0037 | |
| M1, the chance follows the birth rate always | 0 | 224.67 | +209.7 | 1684.69 | +263.9 | 60.71 | 0.350 | |
| M2, the same with the switch | 2 | 8.82 | −6.2, −2.2 | 1411.43 | −9.4, −5.4 | 67.65 ± 0.59 | 0.3111 ± 0.0057 | z_q = 0.82 ± 0.22, Δz_q = 0.73 ± 0.18 |
| M3, w₀w_a | 2 | 7.11 | −7.9, −3.9 | 1413.30 | −7.5, −3.5 | 67.50 ± 0.59 | 0.3109 ± 0.0057 | w₀ = −0.85 ± 0.06, w_a = −0.52 ± 0.22 |

(H₀ in km/s/Mpc; H₀, Ω_m and the last column on D2; errors from the curvature of χ² at the best fit. D2 holds 13 + 3 + 1,590 points with the supernovae's magnitude marginalised.)

**By the registered criteria.**
- *M1 against M0:* excluded. Δχ² = +264 on D2 (+210 on D1), against a line of +9. A birth chance that follows the birth rate at all times fits neither the distances (χ² of 94 for 13 points) nor the acoustic angle.
- *M2 against M0:* favoured, on the line. ΔAIC = −5.4 on D2 against a line of −4, within the pipeline's tolerance of 1.5; on D1, −2.2, not told apart.
- *M3 against M0:* not told apart, on the line. ΔAIC = −3.5 on D2 and −3.9 on D1.
- *The constant chance (M0):* under pressure, on the line. It fits in absolute terms (χ² = 1420.8 for 1,605 points less three parameters; 15.1 for the 16 distance and CMB points, the supernovae's share being below their count for nearly any model); the two models with a changing dark energy fit better by 7.5 to 9.4 for two parameters each.
- *Checks.* χ²(M2) ≤ χ²(M1) on both sets. Validation: BAO alone Ω_m = 0.2972, h r_d = 101.55 (DESI: 0.2975, 101.54); on D1, M3 − M0 = −7.90 with w₀ = −0.45, w_a = −1.63 (DESI: −8.0; −0.43, −1.72).

**Beside the paper's own fit** (arXiv:2606.20036; full CMB spectra and its own supernova sets). Here, on D2: H̄ = 57.1 km/s/Mpc, the switch at z_q = 0.82 ± 0.22 (profile: +0.16, −0.33) with width 0.73 ± 0.18 (profile: +0.21, −0.16; the two correlated at −0.87, and z_q = 0 only 2.8 worse), H̄ = 57.1 ± 4.5, dark energy crossing w = −1 at z = 0.62, Δχ² = −9.4. The paper's Pantheon+ fit: H̄ = 59.1 (+3.8, −4.4), z_q = 0.66 (+0.32, −0.16), width 0.83 (+0.14, −0.18), a crossing near 0.67, Δχ² = −10.8 (its w₀w_a −11.0). A compressed prior and no Boltzmann code give the same background fit within its errors.

**In CO's terms.** The chance in empty space agrees within the fit's error: 5.54 × 10⁻¹⁸ per place per second from M0 (H_Λ = 57.0 km/s/Mpc) and (5.5 ± 0.4) × 10⁻¹⁸ from M2 (3H̄), the latter an extrapolation of the switch's form to the far future (today the switch stands at 0.82). The data do not ask CO to change its final birth chance, and do not fix it more tightly than 8%. What the data lean toward, weakly, is a chance that was different on the way: in M2 the dark energy density is 1.08 and 1.04 of today's at z = 0.5 and 1 and 0.65 of it at z = 2, and w today is −0.93.

**Reading.** CO's expansion as it stands, a constant birth chance, is the standard flat fit and stands or falls with it: a good fit in absolute terms, under the same mild pressure from DESI's distances as ΛCDM. The outside shape without its switch is excluded outright: if the chance follows the birth rate at all, it cannot at all times. With the paper's switch, one form that fits, it fits a little better than the constant chance, by a margin that sits on the registered line, with two parameters whose form is chosen by hand and which CO has no reason for.

**Limits.** Background only; a compressed CMB prior; fitting formulas for the two redshifts with a fixed calibration; one supernova set (the preference for a changing dark energy is known to depend on the set); best-fit χ² and AIC with no evidence computed; ΛCDM is not inside M2, so no significance is read from its AIC; flatness, radiation, neutrinos and recombination are taken as standard.
