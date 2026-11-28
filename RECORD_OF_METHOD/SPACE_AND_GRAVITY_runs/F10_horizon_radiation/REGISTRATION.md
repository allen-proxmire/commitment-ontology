# Registration: does the step radiate at a horizon? (run F10)

Written before the run.

**Question.** Matter's step read as a field with its negative-energy states filled (C6), on a drift with a horizon: does an outgoing mode come out occupied, with the thermal weight of the standard result?

**Set-up.** The 1D flow step of F1 and F6, H = σ_x sin k + σ_z r(1 − cos k) + ½{b(x), sin k}, r = 0.5, massless, the step U = exp(−iτH). A model horizon, not a whole hole: b(x) = −1 + 0.5 tanh(x/w), running from −1.5 (inside) to −0.5 (outside), horizon at x = 0, surface gravity κ = 0.5/w. An outgoing packet outside the horizon, built from positive-energy states of the step as carried by the drift, is evolved backward until it has left the horizon. The norm of its part in the filled (negative-energy, in the drift's frame) states is the number of patterns the horizon puts into that mode.

**Prediction to test (the standard result for a fermion):** occupation 1/(e^{2πω/κ} + 1), ω the conserved frequency, averaged over the packet.

**Cases.** κ = 0.02 and 0.01 (w = 25, 50); ω/κ = 0.25, 0.5, 1, 2. Control: the same drift scaled to stay below the hop speed everywhere (b from −0.9 to −0.5, no horizon).

**Pass.** For ω/κ ≤ 1 the measured norm within 20% of the prediction at both κ; at ω/κ = 2 within a factor of two; the control below 10⁻⁶.
**Fail.** Any case at ω/κ ≤ 1 below half or above twice the prediction; no fall with ω; or the control above 10⁻⁴.
**Not a test:** weight still near the horizon, or reaching the lattice's far seam, at the end of a case (reported, case not counted).

**After the run (not part of the registration).** The lines used for "not a test" (weight near the gradient or at the seam above 10⁻⁶ at the end) were set in the script after an aborted first pass on a shorter lattice (f10_out_firstpass.txt), not here. The script scored a control case that was not a test and printed FAIL. f10_run.py was given a time-cap argument after it ran (default unchanged) which f10_rerun.py, carrying its own copy of the case routine, does not use; the folder was first named F8, a name already taken.
