# Registration: radiation at a horizon when the drift carries every wavelength inward (run F11)

Written before the run.

**Why.** In F10 the drift entered as ½{b, sin k} carries a wave at b cos k, which reverses for waves shorter than four hops; the outgoing mode's ancestors were such waves, travelling outward inside the horizon. On a fixed lattice any drift built from hops of bounded range, b f(k) with f periodic, carries some wavelengths the wrong way, f′ changing sign. Here the drift is entered as ½{b, k}, k the wave number itself on (−π, π): every wavelength is carried at b, at the price of hops of every range (weights falling as one over the distance). A probe of what F10 rests on, not a proposed step.

**Question.** Does the thermal occupation survive, and where do the outgoing mode's ancestors then lie?

**Set-up.** As F10 except the drift: H = σ_x sin k + σ_z r(1 − cos k) + ½{b(x), k}, r = 0.5, massless, the same b(x) (−1.5 inside, −0.5 outside, κ = 0.5/w), L = 32768. An outgoing packet outside, of positive-energy states, evolved backward until clear of the horizon; the norm of its part on the negative-energy states of the drift's frame is the occupation. Conserved frequency outside: ω = E(k) − 0.5 k.

**Prediction to test:** 1/(e^{2πω/κ} + 1), averaged over the packet.

**Cases.** κ = 0.02 and 0.01; ω/κ = 0.5, 1, 2. Control: b from −0.9 to −0.5 (no horizon), ω over the gradient 1.

**Pass.** For ω/κ ≤ 1 the measured norm within 20% of the prediction at both κ; at ω/κ = 2 within a factor of two; the control below 10⁻⁶.
**Fail.** Any case at ω/κ ≤ 1 below half or above twice the prediction; no fall with ω; or the control above 10⁻⁴.
**Not a test** (case reported, not counted): at the end, more than 10⁻⁶ of the weight within 6w of the horizon, or within 900 places of the seam, or within 0.3 of k = ±π (where k jumps).
**Reported, not scored:** the share of the final weight inside the horizon and its mean |k|.
