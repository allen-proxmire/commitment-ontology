# Registration: radiation at a horizon with the places falling (run F12)

Written before the run.

**Why.** F10 and F11 enter the drift as a term on a lattice at rest. Here the places ride with the drift and the step has no drift term: hops to neighbours only. The falling lattice of Corley and Jacobson (arXiv:hep-th/9709166) and Jacobson and Mattingly (Phys. Rev. D 61, 024017), there for a scalar field, here with matter's step. The drift outside is set below 1/π of the hop speed, where F11's ingoing ancestors have no root short of the shortest wave, so the run shows what a wave does on reaching it.

**Set-up.** Places n at x_n(t), dx_n/dt = b(x_n), b(x) = −(0.85 − 0.65 tanh(x/w)): −0.2 outside, −1.5 inside, horizon where b = −1, κ the slope of b there (0.6154/w). Places pass a fixed point one every 5 time units, so the spacing is 1 outside and 7.5 inside; no places are born. H(t) = Σ over links of (1/a_link(t)) × [the flow step's hop: σ_x sin k + σ_z r(1 − cos k) written on that link], a_link = x_{n+1} − x_n, r = 0.5, massless; 16384 places, open ends. Time-ordered evolution by a fourth-order commutator-free Magnus step. An outgoing packet outside (positive-energy states, frequency ω = E(k) − 0.2k at rest outside) is evolved backward until clear of the horizon; the norm of its part on the negative-energy states is the occupation.

**Prediction to test:** 1/(e^{2πω/κ} + 1), averaged over the packet.

**Cases.** w = 30 and 60 (κ = 0.0205 and 0.0103); ω/κ = 0.5, 1, 2. Control: b from −0.2 to −0.9 (no horizon), ω over the gradient's slope at its steepest, 1.

**Pass.** For ω/κ ≤ 1 within 20% of the prediction at both κ; at ω/κ = 2 within a factor of two; control below 10⁻⁶.
**Fail.** Any case at ω/κ ≤ 1 below half or above twice the prediction; no fall with ω; or the control above 10⁻⁴.
**Not a test** (reported, not counted): at the end more than 10⁻⁶ of the weight within 8w of the horizon or within 300 places of either end; or the result at ω/κ = 1, w = 30 moving by more than 1% when the time step is halved (then no case counts).
**Reported, not scored:** where the final weight lies (share inside, mean x), and its wave number on each branch: whether the ancestors are short waves, or have passed the shortest wave and are ordinary ingoing waves (desk expectation for the latter: E(k) = 0.2(2π − |k|), |k| near 1.3, moving inward).

**Addendum, written after the first run and before the second.** The registered control (inside drift 0.9) was not a test: on places stretched 4.5 times its waves, a few places long, travel below 0.9 and are turned back without a horizon. A second control is registered: b from −0.2 to −0.5, w = 30, at the frequencies of the two ω/κ = 1 cases (0.0205 and 0.0103). Same lines: below 10⁻⁶ to pass, above 10⁻⁴ to fail, the same "not a test". One horizon case (w = 30, ω/κ = 1) is rerun with the weight's wave number logged every 250 time units, to show whether it passes the shortest wave; not scored. f12_run.py gained the logging and these two modes after the first run; the cases already run are unchanged.
