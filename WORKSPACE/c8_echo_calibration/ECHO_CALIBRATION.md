# Calibrating the C8 echo against secular dipolar dynamics

19 December 2026. Baseline [cf488ee9e33c8bc8b4a6ffc4d1542e5d446171ec](https://github.com/allen-proxmire/commitment-ontology/commit/cf488ee9e33c8bc8b4a6ffc4d1542e5d446171ec).
Follow-up to [distinct-quantum count audit](../c8_count_audit/COUNT_AUDIT.md)
and [the cascade register](../comprehensive_review/CASCADE_REGISTER.md).
**Analytical calibration and exact finite-cluster checks, not a fit to
adamantane, a C8 simulation, or a new rule. Existing grades remain.**

## 1. What was actually measured

The relevant primary experiment is Sánchez et al.,
[Phys. Rev. Lett. 124, 030601 (2020)](https://doi.org/10.1103/PhysRevLett.124.030601)
([published PDF](https://web.mit.edu/pcappell/www/pubs/Sanchez20.pdf),
Fig. 3 and pp. 3–4; [preprint](https://arxiv.org/abs/1902.06628)).
It reports recovery of information correlated across roughly 100 spins
in solid adamantane using scaled secular dipolar dynamics. Fig. 3
reports an effective correlation size versus scaled evolution time,
with a fitted growth exponent about 1.49. It also reports an
echo decay rate floor, in units of the characteristic interaction
rate, of about 0.15. Neither observation is a measurement of the number
of distinct quanta in an individual history, nor evidence by itself
that an objective C8 threshold exists.

Sánchez, Chattah & Pastawski,
[Phys. Rev. A 105, 052232 (2022)](https://doi.org/10.1103/PhysRevA.105.052232)
([arXiv:2112.00607](https://arxiv.org/abs/2112.00607), Eqs. 1–7;
discussion of OTOCs, Sec. VI) improve and compare scaling schemes;
the paper discusses the earlier scale of roughly 100 correlated spins
for dipolar dynamics. The 2020 paper is the primary source for the
correlation-size result, not an independent second measurement of
the count in 2022. Wei, Ramanathan & Cappellaro
[PRL 120, 070501 (2018)](https://doi.org/10.1103/PhysRevLett.120.070501)
([preprint](https://arxiv.org/abs/1612.05249), App. C) explain
phase encoding, Fourier extraction and that the distribution is an
incomplete measure of many-spin correlations. Their system and
Hamiltonian engineering differ from adamantane; we use the
measurement identity, not their material-specific growth law.

The existing [echo proposal](../../TESTS_FOR_EXPERIMENTERS/stopping_number_echo.md)
and [N signature note](../../RECORD_OF_METHOD/MATTER_notes/N_signature_note.md)
already recognize several apparent ceilings in standard dynamics,
demand perturbation characterization and exclude drive-supplied
double-quantum steps. They use correlation breadth as a surrogate for
distinct reached quanta (roughly half the spins in the warm-sample
reading). The question is whether that surrogate has a physical
calibration under the actual secular interaction, not whether the
published spin-counting analysis is valid on its own terms.
The authors' notation and fit convention should be preserved in a
reanalyzed experiment. The paper writes a second moment Q², a
combinatorial/Gaussian width and a plotted correlation size N(t)
in its own notation. We use the explicitly normalized observables
below rather than identify any of those symbols with CO's N or
silently recalculate the published size.

## 2. Match the Hamiltonian and encoding

Set ħ=1 and use the conventional spin-1/2 I operators. Rotate
the axes so the secular quantization axis is z and the initial
transverse deviation operator and encoding axis are x. This is
equivalent by a common rotation of axes to the corresponding
transverse preparation and encoding in the primary experiment.

    H = Σ_(i<j) d_ij [2 I_i^z I_j^z - I_i^x I_j^x - I_i^y I_j^y]
      = (1/4) Σ_(i<j) d_ij (2 Z_i Z_j - X_i X_j - Y_i Y_j).
    Gz = Σ_i Z_i/2, G = Σ_i X_i/2.
    O(0) = G, O(t) = exp(-itH) G exp(itH).

This is the ideal leading secular Hamiltonian, including both
longitudinal and flip-flop parts at their **fixed physical ratio**,
not a freely tunable XXZ anisotropy. The full spin-space trace is
appropriate for the high-temperature deviation operator, not an
assumption that the NMR ensemble is a pure state. Effective scale k
merely reparametrizes time in ideal leading-order dynamics; pulse
errors, bath, motion, and higher Floquet terms are not included.

The normalized echo with a collective encoding rotation is

    F(φ,t) = Tr[O(t) exp(-iφG) O(t) exp(iφG)] / Tr[O(t)^2].
    F(φ,t) = Σ_q I_q(t) exp(-iqφ).
    M2(t) = Σ_q q² I_q(t) = ||[G,O(t)]||_HS² / ||O(t)||_HS².

Here I_q are normalized coherence-order intensities, sum I_q=1 in
the ideal unitary calculation. The symbol M2 in this note refers to
the coherence-order moment, not the Hamiltonian moment used in the
published T2 definition. At φ=0 exact reversal gives F=1. The
experimental imperfect reversal does not generally have that
normalization, so report total signal and normalized intensities
separately in a real run. Full phase spectra in the code are
checked against both a discrete Fourier transform and the
commutator expression. Encoding about Gz instead gives M2=1 for
the chosen uniform transverse O, at every time, since [H,Gz]=0
and the initial operator consists only of q=±1. Thus there is no
growth in that encoding. A uniform longitudinal initial
operator Gz would not evolve at all under H; it is not an
appropriate transverse scrambling preparation.

The conventional width model has weight proportional to
binomial(2K,K+q) (or the Gaussian approximation exp(-q²/K)).
On explicitly normalizing the binomial law, its variance is K/2.
Define K_var=2 M2 as a **variance-equivalent width**, without
asserting that real correlated operators obey this binomial law.
We check this identity for K=2,5,50,100. K_var is not the
published experiment's raw fitted size, and not yet CO's distinct
quanta. Only if the specific width model, calibration and
appropriate convention all hold could it be used for that purpose.

## 3. An independent transport calibration with an exact identity

Compare the coherence observable with an endpoint transport
observable measurable in a different ensemble of runs (or calculated
from transition probabilities). At infinite temperature, sample
uniformly over z-occupation bitstrings b. Measure the initial
occupations and final occupations c in a two-point measurement
protocol; p(c|b)=|⟨c|U|b⟩|². Define

    D(t) = (1/2^L) Σ_(b,c) p(c|b) Hamming(b,c)/2.

The half Hamming distance counts the number of newly occupied sites
(or formerly occupied sites emptied) between those two readings,
because H conserves excitation number. It is the minimum number of
excitations whose positions must differ between endpoints in a
classical labelled history with those occupations. It is not a count
of all transfers, nor of distinct quanta ever reached, nor of
the quantum histories of the transverse preparation. Reversals and
interference are not counted by it. Measuring occupations at the
start of the actual transverse echo would change the state: these
are separate endpoint calibration runs, not a tagging protocol in
the interference experiment.

There is an equivalent, simpler longitudinal autocorrelation:

    C_z(t) = (1/(L 2^L)) Σ_i Tr[ Z_i(t) Z_i ],
    D(t) = (L/4)[1-C_z(t)].

Proof: write the diagonal eigenvalues z_i(b)=±1.
The indicator for a changed bit at i is
(1-z_i(c)z_i(b))/2. Sum over i, average over b,c,
and divide by two for the two endpoints of a moved excitation.
The transition matrix identity is exact for any excitation-
conserving unitary, independent of thermalization, geometry
or rate approximation. It provides a nonhistory-dependent
transport check with an independently observable longitudinal
correlation, useful for experimental controls. It does not
make the C8 ancestry count observable in the same run.
At the ideal inverse, D returns to zero; that cannot tell us
whether or how many distinct quanta were reached *during*
the forward evolution.

### A genuine universal short-time identity for fixed secular ratio

Expand O(t)=G-it[H,G]+... . Since [G,G]=0,

    M2(t) = t² ||[G,[H,G]]||_HS² / ||G||_HS² + O(t^4).

For one edge (i,j) let a=d_ij/2 and b=-d_ij/4 be
its ZZ and XX/YY Pauli coefficients. Using
[X/2,Y]=iZ and [X/2,Z]=-iY,

    [H_ij,G] = i(a-b)(Y_i Z_j + Z_i Y_j),
    [G,[H_ij,G]] = -2(a-b)(Z_i Z_j - Y_i Y_j).

Pauli strings from different edges are Hilbert-Schmidt orthogonal,
and ||G||_HS² = 2^L L/4. Therefore, with unrestricted
real d_ij and S=Σ_(i<j) d_ij²,

    M2(t) = (18 S/L) t² + O(t^4).

In the endpoint transport calibration, each edge connects
opposite occupations by the flip matrix element -d_ij/2.
At infinite temperature half the initial pairs are opposite.
The probability of this elementary transfer at leading order
is d_ij² t²/4 for an opposite pair and zero for an equal pair;
each possible final state differs on exactly those two sites.
Different edges give different endpoint bitstrings.
Thus

    D(t) = (S/8) t² + O(t^4).

The Hamiltonian and G are real in this basis, so these observables
are even in t; omitted terms start at fourth order for finite
clusters. For S>0 the ratio is

    lim_(t->0) M2(t)/(D(t)/L) = 144.

Equivalently, in this limit K_var/D = 288/L. This is a real
parameter-free, geometry-independent leading-order relation
given the conventions and preparation above. It depends on the
fixed secular ratio: if independent diagonal and exchange
coefficients were used it would not be the same. It does not
make the two quantities equal or identify the factor of roughly
one half of correlated spins with distinct quanta. Neither
D nor K_var is itself the defined microscopic history count.
Do not extrapolate this result to a macroscopic echo threshold.
It is not an empirical confirmation of the primitives: both
results follow from ordinary secular spin dynamics.

## 4. Numerical calibration at finite time

Exact dense Hamiltonian diagonalization, full Hilbert space,
spin-1/2 clusters of sizes L=4,6,8. Geometries:
- nearest-neighbor open chains, equal edge strengths;
- open dipolar lines including every pair, field perpendicular to
  chain, d_ij proportional to 1/r³;
- eight vertices of a unit cube, all magnetic dipole pairs,
  d_ij=(1-3 cos²θ_ij)/r³, field direction proportional to
  (0.23,0.46,1).

These are ideal fixed spin configurations, not a model of molecular
rotation in adamantane, its crystal lattice, orientation distribution,
or the exact RF pulse sequence. Normalize evolution time by
sqrt(S/L), independently set by each geometry, not fitted;
the displayed time is that dimensionless variable. This fixes the
leading short-time coefficients at M2/t²=18 and (D/L)/t²=0.125
for every geometry. All seven models agree to the printed precision.
The checks include exact magnetization conservation, autocorrelation
identity, phase-rotation echo, DFT recovery, and inverse echo=1.

At later evolution times the ratio of M2 to transport per spin
varies substantially with time and geometry:

| RMS-scaled time | Ratio, NN chain L=8 | Ratio, dipolar cube L=8 |
|---:|---:|---:|
| 0.10 | 141.108 | 141.071 |
| 0.25 | 126.797 | 126.722 |
| 0.50 | 86.251 | 87.515 |
| 1.00 | 24.738 | 33.114 |
| 2.00 | 21.386 | 25.225 |
| 3.00 | 24.645 | 20.843 |
| 4.00 | 27.709 | 21.914 |

At matched endpoint displacement D/L=0.05, using independently
determined couplings and selecting the first crossing in an
early-time bracket (no fit of the Hamiltonian), M2=2.75086218
for the NN chain and 2.92305899 for the cube. More strongly,
within the **same** eight-spin chain, M2=2.19145039 occurs at
t=0.44075597 and t=1. At these two equal measured second moments,
D=0.18123050 and D=0.70868661, respectively, a ratio 3.91042.
The script finds the early time by root finding, and verifies
equality of M2 to numerical precision. Therefore no single-
valued function of the transverse second moment alone
recovers even this endpoint displacement for all times in
the same finite secular Hamiltonian. Recurrences are possible
in finite clusters, and this does not establish the finite-time
behavior of a bulk crystal. Full coherence spectra, time,
geometry and independent transport measurements can contain
additional information beyond M2. This result does not rule
out a more informative calibrated experimental observable.

## 5. What can be tested without assuming a new CO rule?

The connection between correlation and transport is real but
not a constant conversion across all evolution regimes. Also
even the exact D observable lacks lineage/current-vs-ever
information, and occupation marking cannot be inserted into a
coherent passage without accounting for its effect (the
[prior audit](../c8_count_audit/COUNT_AUDIT.md)).
Thus the present evidence for N≳50 remains conditional on
the correspondence between approximately 100 correlated spins
and the distinct hand-on count; it is not a rigorously
established numerical lower bound on a defined physical N.
The original numeric estimate and grades are retained as
conditional, not revised to another number. This is now a
calibration obligation pinned to the existing echo proposal.

A practical calibration design, before testing a universal ceiling:

1. Use the same transverse initial/encoding axis perpendicular
   to the effective conserved spin axis, same calibrated secular
   couplings, same forward/reverse times and material.
   Record full phase-dependent signal, normalized Fourier
   intensities, raw echo at zero encoding and the moment.
   Verify correct leading short-time coefficient using the
   independently calibrated interaction scale; encoding along
   the conserved axis is a no-growth control for uniform
   transverse initial magnetization.
2. In independent longitudinal local-polarization/occupation
   runs, measure C_z (local autocorrelations, not conserved total
   longitudinal magnetization). The expression D/L=(1-C_z)/4
   is an exact endpoint benchmark in the high-temperature,
   excitation-conserving ideal model. Standard bulk NMR may
   not permit all site-resolved local preparations/readouts
   directly; use an appropriate local polarization echo,
   site-selective platform or a validated simulation of the
   material. Do not substitute the conserved global
   longitudinal signal. Check the early-time 144 ratio
   under the explicit normalization, then compare full
   curves at fixed Hamiltonian and material.
3. Use separate phase-only refocusing controls where feasible
   to separate correlation growth driven by conditional
   phases from transport. When changing relative interactions,
   document the engineered Hamiltonian; do not compare
   those controls as if both were the unmodified same crystal.
   Treat a reversible inverse as a control on current vs
   ever-reached interpretation, not as evidence that D is either.
4. **Still required for CO:** derive an eligible count of
   distinct reached quanta, including broad opening, ancestry,
   branch interference and returns; specify the count-sensitive
   instrument, contrast expected in the echo and its domain.
   Test whether that physical count can be bounded from a set
   of observables in the same material. D can calibrate transport,
   not manufacture the missing history. Do not retune N per
   platform or fit a correlation-width factor from a purported
   ceiling. Only if a credible conversion is fixed independently
   can the existing cross-platform universal N test be
   interpreted quantitatively.

No test of that completed criterion has been executed here.
The small-cluster results have neither verified nor falsified
the hypothesis that an eligible physical engagement first occurs
at a universal N. They have ruled out one overly simple
measurement conversion and supplied a limited positive relation.
They are not a reanalysis of raw experimental traces.

## 6. Cascade assessment and handoff

| Target | Outcome |
|---|---|
| Correlation-width calibration | Exact variance convention and Fourier identity; not a physical event count |
| Independent transport observable | Exact endpoint relation to local C_z; no lineage or irreversible selection built in |
| Single shared Hamiltonian | Parameter-free short-time relation across geometries, not a universal finite-time conversion |
| N-specific falsifiable threshold | Still conditional on an operational distinct count and eligible instrument |
| Source and relational time | Neither derived; no changes to rules, grades or prior residuals |

This is a useful conditional mathematical cascade of inherited
ordinary physics. The common fixed secular interaction supplies
a leading calibration plus a concrete independent transport
control, and the same calculation identifies where extrapolation
fails. These are not independent confirmations of C8 or additional
evidence for primitive necessity. Nothing here earns the introduction
of a history counter, altered collapse law or adjustable gamma.

**Recommendation:** the numerical-proxy phase of the count audit
has reached its limit. Do not merely simulate more small
geometries. Next try to derive a physically identifiable
ancestry rule *from possibility conservation, C1/C3/C6 and
C8 itself*, including coherent unmarked alternative histories,
and ask whether the actual observable needed by the echo is
one outcome of that rule. If the inherited variables do not
specify a history, identify that as an extra assumption
rather than inventing labels or fit parameters. Until this
is resolved, keep the N estimate conditional and seek independent
physical tests in parallel; do not claim the echo selects the
ontology without a calibrated count. Return the separated-region
source and causal-order obligations to the same mechanism if
one is earned, rather than solving each with a separate patch.

[Code](calibrate.py), [results](results.txt), [curves](curves.csv).
Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python calibrate.py.
All assertions passed. The output is an exact finite-dimensional
desk calculation (up to floating point), not an external experiment,
publication-quality adamantane simulation, or inference of a
universal threshold.
