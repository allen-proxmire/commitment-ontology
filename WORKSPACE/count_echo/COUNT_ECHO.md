# Can the count be read after an echo?

20 December 2026 · A conditional test following [which alternatives couple](../selection_charge/SELECTION_CHARGE.md), [C8 worked forward](../c8_forward/C8_FORWARD.md) and the [stopping-number proposal](../../TESTS_FOR_EXPERIMENTERS/stopping_number_echo.md). Research only. The existing tests, rules, grades and falsifiers stand.

**Plain result.** In this model a source can drain without oscillating back even though all its emitted light and the source together can be reversed. A sharper comparison is to read interference and the remaining energy level together. The level gives the number of emitted photons in a ladder with no skips. The angular information in the light changes smoothly from 49 photons to 50. If an actual event at 50 selects one of two distinct absorbing sites, the interference between them disappears. Choosing 50 illustrates the difference. No threshold was measured or derived.

![Interference by emitted count, and the effect of misses](contrast.svg)

## 1. Give the reversible test a broad opening

Keep the [C8 contact criterion](../../TECHNICAL_APPENDIX.md) and the last Q detector's released energy $B=.9573775377643681$. Use two identical, spatially distinct absorption paths L and R prepared with equal amplitudes. Each path has its own source state S, resonant excited collector C and $M$ downward transitions. The path label follows the system throughout. This is a symmetric two-path probe of the record, replacing the unequal input columns of the last analyzer. An ideal interferometer can recombine corresponding states of the two paths at each level. This is a substantial apparatus assumption.

Take gaps $\epsilon_j$ linearly spaced from $1.2B/M$ to $.8B/M$, first to last. Use radiative rates $\Gamma_j=.05\epsilon_j^3$ and fixed resonant coupling $V=2\times10^{-8}\sqrt2\, (.904)$ in cutoff units. The factor .904 approximates one of the previous capture amplitudes. No external drive supplies any of the emitted photons. Each transition emits one distinct photon in a separate line. Count these emissions, excluding preparation and the opening quantum. A different count origin could shift a claimed boundary by one. Ignore reabsorption during forward travel, skipped levels, other branches, support recoil and timing differences between paths. The closure below keeps the outgoing modes available for recovery.

In units of the first lifetime put $v=V/\Gamma_1$, $g_j=\Gamma_j/\Gamma_1$. Until emission the amplitudes satisfy

$$
\dot S=-iv C,\qquad \dot C=-ivS-C/2 .
$$

For $M=60$, $v=.072846<.25$ with real decay exponents $-.010848$ and $-.489152$. Starting from S, its amplitude decreases monotonically since its derivative is a negative multiple of the difference of the slow and fast exponentials. The broad opening absent from the previous finite spin-chain echo is present here at the effective-channel level. The width and dipole ladder are supplied inputs.

Let $p_0=|S|^2+|C|^2$. The first line feeds $p_1$ at rate $|C|^2$. Each subsequent flux is $g_{j+1}p_j$, ending at $M$. In this no-return model, reaching $N$ by $T$ has probability $F_N=\sum_{m\ge N}p_m(T)$. The final count is sufficient because it can only increase on the outgoing histories. This argument does not generalize to overlapping contact ancestries or repeated exchange.

### Retain and reverse the light

In each fresh time bin first rotate S and C by $v\,dt$. For each path $r$ and step $j$ rotate the pair of states

$$
|j-1,{\rm vac}\rangle,\quad |j,1_{rj}\rangle
$$

with cosine $e^{-g_j dt/2}$ and sine $\sqrt{1-e^{-g_j dt}}$. Level zero here denotes C. The output photon has the energy of the transition. Orthogonal mode combinations are left alone. The rotations preserve excitation energy in the resonant model. Time bins implement a unitary dilation of the rate process. They assume a fresh field, ideal routing, and frequency labels in a rotating-wave description. This is not a finite-bandwidth Maxwell solution or a construction of a clock from CO.

Capture every bin, reverse their order, and undo each rotation including the opening. This mathematically reabsorbs the outgoing quanta. In [the explicit check](reverse.py) all photon modes of a three-stage, five-bin example are stored, with $v=.18$, $dt=2$ for a finite rotation test. The state returns within $10^{-12}$ in norm. For the long chain use the exact orthogonality of distinct time and line records to propagate count weights without enumerating the radiation Hilbert space. At $M=60,T=150$ the finite-bin count distribution is within .000292 in total variation of the continuous-rate result for $dt=1/1024$. The ideal inverse is an identity at each bin size. No 60-photon laboratory reversal is claimed.

### Which outcome is selected?

The alternatives below use the **same** forward emission rates.

* Under reversible evolution the full inverse returns the preparation with probability one.
* If the only projection distinguishes completion from noncompletion, it can remove coherence between different counts while preserving L/R interference within each count.
* If the first completion selects L or R, an unread local Lüders event destroys L/R coherence in the reached histories. Keep the unreached component coherent. This is the tested interpretation of an eligible C8 site outcome. It is inappropriate for a purely internal commitment that leaves the path unresolved.

For an illustrative single projection at readout onto pending, reached-L and reached-R followed by the full inverse, the probability of returning to the entire initial state is $(1-F_N)^2+F_N^2/2$. This follows by summing squared projection weights. Resolving first-event times as additional outcomes can lower this joint return. Even a mere count projection gives $(1-F_N)^2+F_N^2$. The joint return and the path contrast below are **different observables**. The count projection, for example, can leave the latter equal to one.

## 2. Compare count and information in both directions

### A joint readout that needs no reabsorption

Use the last detector's ideal $x$ dipole, separation $d$ along $y$ and angular cosine $\mu$ along that separation. For a fixed emission history the only path dependence in the light is the phase

$$
\Phi=d\sum_{j=1}^{m}\epsilon_j\mu_j,\qquad
s_j=\frac38\int_{-1}^{1}(1+\mu^2)\cos(d\epsilon_j\mu)\,d\mu .
$$

If directions are ignored, ordinary contrast at count $m$ is $|\prod_{j\le m}s_j|$. The optimal success in identifying the path from the pure directional states alone is $(1+\sqrt{1-|\prod s_j|^2})/2$. This omits the orthogonal collector locations themselves.

One can undo the relative photon phase by a path-controlled operation on the modes. Alternatively record photon directions and randomly choose the X or Y interference basis of the path, with the sign convention that a state $(L+e^{i\Phi}R)/\sqrt2$ has means $\cos\Phi,\sin\Phi$. For a binary outcome $b=\pm1$, score $2b\cos\Phi$ on X trials or $2b\sin\Phi$ on Y trials. With equal basis probabilities the mean score is one for that coherent state and zero after complete path selection. This is a joint correlation reconstructed from data. It does not restore an individual collapsed state. Statistical estimates can slightly exceed one. A phase calibration and interference readout that does not leak the path are required.

If unobserved directions are independent with missing fraction $f$, replace each $s_j$ by $1-f+fs_j$ in the corrected mean. Denote these residual factors by $r_j$. The mean without site selection and the mean with site selection are respectively

$$
C_{\rm rev}=\sum_{m=0}^M p_m\prod_{j=1}^m r_j,\qquad
C_{\rm site}=\sum_{m<N} p_m\prod_{j=1}^m r_j .
$$

With perfect phase calibration and collection these are 1 and $1-F_N$. This uses an unchanged distribution of later emissions following site selection. Additional time resolution of an already selected path does not restore its coherence. The [explicit inverse](reverse.py) checks the distinction between phase correction and reversing the whole evolution after an intervening projection.

| $T$ in first lifetimes, $M=60,N=50$ | Mean emitted | Reached 50 | Corrected contrast with site selection |
| ---: | ---: | ---: | ---: |
| 100 | 36.17 | .27674 | .72326 |
| 150 | 51.27 | .74912 | .25088 |
| 200 | 57.05 | .91521 | .08479 |
| 300 | 59.66 | .99032 | .00968 |

A sharp microscopic threshold gives a smooth time curve. Using the mean count in a step function gives a wrong prediction even with perfect detection.

### Two controls and one fixed-device comparison

* **Fixed 50 photons and energy.** Changing separation from 6 to 18 to 30 changes directional path identification from 74.24% to 97.73% to 99.97%. Complete phase correction gives the same ideal contrast at every separation.
* **Fixed directional distinguishability and released energy.** At 49, 50 and 51 stages use effective separations 5.93962, 6 and 6.05977, respectively. The directional success stays at 74.2357%. All three opening ratios are below .045. The calculation uses continuously adjustable optical distances and matched final packets. Rates, spectra and durations differ. It matches one information measure, not the whole environment.
* **Same 60-stage apparatus, $T=150$, $d=6$.** Compare consecutive counts as outcomes of the very same preparation. Count 49 occurs in 1.439% of trials and 50 in 1.565%. Directional success changes from 71.05% to 71.18%. Ordinary uncorrected contrast changes from .90708 to .90583. Corrected contrast stays at one in the ideal unitary model. An actual site selection at 50 changes the corrected prediction from one to zero. The energy emitted so far differs by one line. The [synthetic check](coincidence.py) samples 60,000 trials per conditional case and tests both separations 6 and 30. These are simulated trials.

### The count can be a larger error than the phase

At $T=150$ and independent photon detection efficiency $\eta$, the chance that a reported count $j$ has already crossed 50 is obtained by weighting $p_m$ with $\binom mj\eta^j(1-\eta)^{m-j}$ and normalizing. For $j=49$ this gives 5.30% contamination at 99.9% efficiency, 42.13% at 99% and 93.95% at 95%. The values depend on the forward distribution.

Instead, measure residual ladder energy jointly with the path interference result or after it. In this model each remaining level uniquely identifies the count. Even at 95% photon collection, predicted ordinary direction-corrected contrasts in the 49 and 50 level bins are .99514 and .99507. The assumed site-selection version gives .99514 and zero. This requires a faithful level measurement, no skipped or lost transitions, and a means of ending forward evolution at the chosen time. With imperfect level readout its confusion matrix must be included. The level alone does not certify C8 eligibility or ancestry in a general device.

## 3. Does the proposed free memory edge constrain an interacting measurement?

The [previous bare-current test](../selection_charge/SELECTION_CHARGE.md) omitted energy denominators and a probe. Test an actual transition channel in perturbation theory. Work in a charged sector with boundary flux allowed, at $p=.4$ along $x$. A uniform time-dependent vector potential along $x$ supplies energy $\nu$ and zero spatial momentum. Measure the connected response into a recoiling charge and an $x$-polarized photon of momentum $(0,u,0)$. A uniform applied electric field can supply this energy. This is a driven spectroscopy calculation separate from the autonomous C8 count.

Write $h=h(p,0)$, $b=h(p,-u)$ for the C6 or Q44 Hamiltonian, $E,R$ for the positive energies, $P,Q$ for positive projectors. Let $J=\partial_p h$, $K=\partial_p^2 h$. The axial links separate, so the same derivatives apply to $b$. Use $\hat u=2\sin(u/2)$ and $\omega=\hat u\sqrt{1+\hat u^2/12}$ or $\hat u$. Set $F=R+\omega$ and $\nu=F-E$. Expand the gauged Hamiltonian to first order in each external and emitted field. After stripping charges, photon normalization and probe amplitude the two time orderings and mixed contact give

$$
\mathcal T=Q\left[K+J(F-h)^{-1}J+J(E-\omega-b)^{-1}J\right]P .
$$

Each inverse includes both energy signs. In this formula scalars in matrix sums multiply the identity. The first intermediate line carries the incoming energy plus the probe, the second the incoming energy less the emitted photon. The contact is the cross term in the second-order link expansion. For a check, replace the outgoing vertex by $\omega I-\hat u J_y$ where $\hat u J_y=h-b$. The mixed $xy$ contact vanishes. On the final and initial spinors the two terms then cancel. Replacing the uniform incoming vertex by its temporal gauge variation also cancels. Both Ward residuals are below $10^{-10}$ in the sample. An independent energy-sign sum checks the matrix inversions.

| Massless input, improved photon | Optional free edge | $u$ | Final energy | Probe energy | $\mathrm{tr}(\mathcal T^\dagger\mathcal T)/2$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| C | .60310 | .02 | .41193 | .02052 | .067119 |
| C | .60310 | .10 | .50420 | .11278 | .002860 |
| Q | .63266 | .02 | .40993 | .02051 | .110741 |
| Q | .63266 | .10 | .50201 | .11259 | .012959 |

The connected amplitude is nonzero on open neighborhoods below the proposed edge. The code also varies mass and photon dispersion. Extrapolating three small positive momenta gives squared weights .099235 and .151153, consistent with squared band curvature. These are stripped transition weights, not absolute probabilities or an inclusive infrared calculation.

**Decision.** The onset in a particular free overlap kernel is not a universal lower bound on these interacting transitions of ordinary CO carriers. Do not introduce a rule discarding them to match that kernel. An exact representation of the original free kernel would still have to reproduce its own spectral weight. The observable here is different. Computing the full dressed spectrum of an interacting replacement remains open.

## 4. Screen a positive single-species candidate before matching speeds

Test the continuous-time tangent Hamiltonian in the ordinary site norm, motivated by the [tangent-fermion construction](https://doi.org/10.1002/andp.202300081). Its spatial derivative is $D(k)=2\tan(k/2)$, obtained from $-2i(T-I)(T+I)^{-1}$ for a unitary covariant shift $T$ without eigenvalue $-1$. The sum $\sum_j\alpha_j D_j$ is Hermitian and commutes with the fixed massless chirality generator where defined. The free symbol has a single zero. This is ordinary unitary dynamics with positive Fock weights on the nonsingular finite boxes. The [code](tangent.py) tests Hermiticity, gauge covariance and joint charge/translation weights. This does not supply a prescription for a gauge history crossing a pole.

**Locality fails in the chosen implementation.** For a ring $T^n=e^{i\phi}I$, the inverse of $I+T$ is the alternating finite geometric sum divided by $1-(-1)^ne^{i\phi}$. All offsite couplings of $D$ have the same magnitude on that ring. A boundary phase can make the denominator vanish. The actual continuous-time step also has a long tail. Restrict to an axial momentum line with positive $\alpha_x$ eigenvalue. With $z=e^{-ik}$,

$$
e^{-2it\tan(k/2)}=e^{-2t}\exp[4tz/(1+z)]
=\sum_{n\ge0}(-1)^n e^{-2t}[L_n(4t)-L_{n-1}(4t)]z^n ,
$$

using $L_{-1}=0$ and the [Laguerre generating function](https://dlmf.nist.gov/18.12). Take radial boundary values from inside the disk. The modulus is one almost everywhere on the circle. Parseval gives the omitted squared norm beyond any finite distance by subtraction. At $t=1$ about **4.00%** remains beyond 256 sites and **2.81%** beyond 512. A direct midpoint Fourier sum checks coefficients through 512 to within $3\times10^{-6}$. This is a one-dimensional axial test, enough to exclude a uniformly fast-decaying three-dimensional step since such a bound would survive restriction. The momentum symbol has no continuous limit at the pole, excluding even an absolutely summable axial kernel.

Smoothing to $(2+\delta)\sin k/(1+\cos k+\delta)$ keeps the slope at zero equal to one but restores a zero at the zone boundary for every $\delta>0$. More generally a continuous odd periodic scalar derivative must vanish at $\pi$. This argument concerns separable odd kinetic terms. It does not exclude other formulations, including generalized eigenproblems or changing the time step. Stop before an extensive speed sweep. The model fails the current short-reach and regular-link requirements.

## Next decision

1. **Specify the physical projector before reading an echo.** Distinguish two different external absorbing sites from an internal excitation of a single object. State which alternative becomes definite, whether the primary contact counts, and which downstream emissions qualify. Either interpretation must be fixed independently of the measured contrast.
2. **Test the level counter against realistic failures.** Include recoil, a missed intermediate transition, a dark decay and finite readout resolution. Quantify how accurately both the count and the phase can be calibrated using an independent preparation. Only then compare a fixed threshold with a continuous loss model across devices.
3. **Keep the spectroscopy and particle tests separate.** Use the probe response as a benchmark for any local positive single-species replacement. Require a regular coupling to the full link field and a bounded spatial step before a new speed calculation.

## Reproduction

Run with Python 3, NumPy, SciPy and Matplotlib in this directory with the sibling selection_charge directory present. No experimental data are used. The random seed for synthetic outcomes is fixed.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in echo reverse coincidence response tangent; do
    python "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[echo.py](echo.py) · [echo.txt](echo.txt) · [reverse.py](reverse.py) · [reverse.txt](reverse.txt) · [coincidence.py](coincidence.py) · [coincidence.txt](coincidence.txt) · [response.py](response.py) · [response.txt](response.txt) · [tangent.py](tangent.py) · [tangent.txt](tangent.txt) · [figure.py](figure.py) · [contrast.svg](contrast.svg)
