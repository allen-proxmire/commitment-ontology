# Registration: radiation at a horizon with places falling and born (run F13)

Written before the run.

**Why.** In F12 the places spread as they fall (spacing 1 outside, 7.5 inside) and none are born: the known flaw of the falling lattice. Here a place is born between two that have spread apart, so the spacing stays between about 1 and 2 everywhere. A trial of one way to enter births, not a posit.

**Set-up.** Places ride the drift b(x) = −(0.9 − 0.7 tanh(x/w)): −0.2 outside, −1.6 inside, horizon where b = −1, κ the slope there (0.6857/w). The first places pass a fixed point one every 5 time units (spacing a₀ = |b|/0.2: 1 outside, 8 inside). Three generations of further places sit at the midpoints (in flow time) of the generation before. Generation g is joined in smoothly as a₀/2^(g−1) goes from 1.1 to 1.9: λ_g = sin²(πu/2), u = (a₀/2^(g−1) − 1.1)/0.8 cut to [0, 1]; before that a place of generation g is joined to nothing. Links at level g join neighbours among the places of generation ≤ g, with weight λ_g(1 − λ_(g+1))/(their distance), λ₀ = 1, λ₄ = 0, each link carrying the flow step's hop (σ_x sin k + σ_z r(1 − cos k) on that link, r = 0.5, massless). No drift term. Inside, all places are joined at spacing 1; outside, only the first.
**State of a place at birth:** the lower state of its own first coupling (σ_z = −1) filled, the upper empty: what the filled negative-energy states (C6) go over to if a place is joined in slowly. Stated as the rule used; the weight ending on unborn places is reported split by σ_z so that other rules can be read off.
An outgoing packet outside, on the first places (positive energy, ω = E(k) − 0.2k), is evolved backward until clear of the horizon. Occupation = its negative-energy part on joined places (outside and inside separately) + its σ_z = −1 part on places not yet born.

**Prediction to test:** 1/(e^{2πω/κ} + 1), averaged over the packet.

**Cases.** w = 30 and 60 (κ = 0.0229 and 0.0114); ω/κ = 1 and 2. Control: b from −0.2 to −0.4 (one generation born, no horizon), w = 30, ω = 0.0229.

**Pass.** ω/κ = 1 within 20% of the prediction at both κ; ω/κ = 2 within a factor of two; control below 10⁻⁶.
**Fail.** A case at ω/κ = 1 below half or above twice the prediction; no fall with ω; or the control above 10⁻⁴.
**Not a test** (reported, not counted): at the end more than 10⁻⁶ of the weight within 8w of the horizon, or within 300 places of either end; or the w = 30, ω/κ = 1 result moving by more than 1% when the time step is halved (then no case counts).
**Reported, not scored:** how the occupation divides between ancestors outside, ancestors inside and places not yet born; the ancestors' wave numbers.
