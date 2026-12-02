# D1: learned-map calibration of the free walk against Dirac (2 Dec 2026)

Not registered: a calibration with a known answer (the walk is lattice Dirac by identification). Method from the learned-duality literature (Ferrari, Gupta, Iqbal, arXiv:2411.04838): fit a map from one model's couplings to another's so their correlation functions agree, on a training set, and score it on held-out ones.

**Setup.** Model A, the step: H(k) = Σ_j α_j sin k_j + β(m + r Σ_j(1 − cos k_j)), r = ½, units ħ = c = ℓ = 1. Model B, continuum Dirac on the same momentum grid. Observable, the positive-energy Euclidean two-point function on a 32³ torus,

G(x, t) = (2/V) Σ_k e^{ik·x} e^{−E(k)t},

at 25 displacements (axis, face diagonal, body diagonal, |x| up to 12). Map (m, r) → (m_B, c_B, Z). Training: t = 12–30. Held out: t = 1–6. Prediction from E² = m² + k²(1 + rm) + O(k⁴): m_B = m, c_B = √(1 + rm), Z = 1.

**Results.**

| m | fitted m_B | fitted c_B | predicted c_B | Z | training error, predicted map (median) | held-out error, t = 1 / 3 / 6 (median) |
|---|---|---|---|---|---|---|
| 0.1 | 0.1001 | 1.017 | 1.025 | 0.999 | 0.6% | 51% / 14% / 5.5% |
| 0.2 | 0.2003 | 1.042 | 1.049 | 1.004 | 0.9% | 50% / 18% / 6.1% |
| 0.4 | 0.4005 | 1.089 | 1.095 | 1.011 | 1.2% | 49% / 26% / 6.6% |

1. At long times and distances the map exists and is fixed by the step's own constants: the unfitted map m_B = m, c_B = √(1 + rm), Z = 1 matches to about 1%. The fitted speed sits 0.6–0.7% below the prediction, the size of the O(k⁴) term (c₂ < 0) at the training scales.
2. It breaks at the hop scale: the error grows from about 6% at t = 6 to about 50% at t = 1, the same at every mass.
3. Extra heavy species at the zone corners (rest energies m + 2rn, n = 1, 2, 3; one term per corner, seven in all), weights fitted on the held-out set itself (in-sample): the worst-point error falls from 50× to 0.84×, the median barely moves (10.6% → 9.4%), and the weights come out signed and large (−6.9 to +6.0), not near 1 per corner. Ill-posed as built: each corner term sums over the whole zone, so the terms overlap the light species and each other, and the corner dispersion leaves out the Wilson term's fall away from the corner. The short-time error likely includes the corners (at (π, 0, 0) the walk gives E ≈ 1.2 where the Dirac map gives about 3.3); separating them needs each species restricted to its own corner cell.

**Reading.** Calibration passes: the method recovers the identification with no free knob below the hop scale and shows its edge at the hop scale, as the dispersion predicts. It says nothing about whether the copies are particles; that rests on C1, C4 and run F1d.

**D1b: the copies kept to their own corners** (`d1b_corners.py`, `d1b_out.json`). The zone split into eight cells, each k assigned to its nearest corner; in each cell a continuum species with the step's own quadratic expansion about that corner, E² = M₀² + (1 + rM₀)q_u² + (1 − rM₀)q_f², M₀ = m + 2rn (q_u, q_f the momentum along unflipped and flipped directions); m = 0.2.

| model B | median error, t = 3–6 | median error, t = 1–2 (held out) |
|---|---|---|
| light species over the whole zone (D1's map, unfitted) | 9.2% | 32% |
| light species in its own cell only | 8.8% | 72% |
| all eight, weights 1 | 7.7% | 66% |
| all eight, weights fitted on t = 3–6 | 6.1% | 83% |

The fitted weights again come out signed and large (light 1.01, the others −17.7 to +9.0).

1. The corners carry much of the short-time signal: in the step's own correlator at x = 0 the corner cells give 73% at t = 1, 40% at t = 3 and 6% at t = 6. That is their share of the signal, not of the mismatch. Control: the light species against the step's own light cell only, corners left out on both sides, misses by 31% at t = 1 and 33% at t = 2, as large as D1's whole short-time mismatch (32%). The light cell's own quadratic expansion is off by that much at short times.
2. No cell, light or corner, is described by a continuum species using the step's quadratic expansion over its whole cell; the expansion fails well inside each cell. Adding the corners makes the held-out fit worse, and fitted weights do not settle near 1. Two corner types are not particle-like at all: for n = 2 and 3, 1 − rM₀ = −0.1 and −0.6, so those corners are energy maxima along their flipped directions (saddles and a maximum, as in run C8).
3. Neutral for "the copies are not particles". That ruling is about commitment (C1, C4, F1d). This result is about continuum descriptions of the corner bands.

Files: `d1_run.py`, `d1_out.json`, `d1b_corners.py`, `d1b_out.json`.
