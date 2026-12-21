# What can a commitment settle?

20 December 2026 · Research following [count and echo](../count_echo/COUNT_ECHO.md), [the internal commitment note](../internal_commitment/internal_commitment.md), [C8 worked forward](../c8_forward/C8_FORWARD.md) and [the stopping-number proposal](../../TESTS_FOR_EXPERIMENTERS/stopping_number_echo.md). No change to the official rules, grades, bounds or falsifiers.

**Plain answer.** When two different absorbers can each keep their own excitation, the interaction can single out which absorber took it. The very same rates can also describe a common absorber with no record of the path. A count alone cannot decide between them. Even with two separate absorbers, a sudden loss of interference can come from an ordinary physical record that has been left out of the reversal. The calculations below give a way to test a specified version of C8, plus examples of what that test cannot distinguish.

![Simulated corrected contrast at two separations](contrast.svg)

## 1. What the interaction fixes

### Existing commitments of the theory

[The matter paper](../../PHYSICS/MATTER.md) and [C8](../../TECHNICAL_APPENDIX.md) import the coupling, pointer basis and Lüders rule. Ruling 5 in the [matter record](../../RECORD_OF_METHOD/MATTER_record.md) distinguishes the location of an event from the precision with which its channel localizes a particle. The [N note](../../RECORD_OF_METHOD/MATTER_notes/N_signature_note.md) asks what the broad final state distinguishes. An internal event can leave the body's centre unresolved. The independent draw of its place remains posited.

Accordingly, an external pair of absorbers and a single body with two possible centre positions must be specified separately **before** looking at the echo. The following is a sufficient test for an exactly preserved binary label in the interaction. It does not derive a unique outcome, the time of selection or a universal pointer rule from the two primitives.

### A conditional derivation

Let $P_L,P_R$ label the two complete paths, including the corresponding source, collector and subsequent levels. Take equal opening rates and, in common coordinates for the detector, an interaction

$$
H=P_L\otimes B_L+P_R\otimes B_R .
$$

Assume a candidate sharp path label $A$ must be repeatable through this transfer, meaning its two sectors do not mix for any state of the underlying detector. Then

$$
[A\otimes I,H]=[A,P_L]\otimes(B_L-B_R).
$$

If $B_L\ne B_R$, a preserved nontrivial two-path projector must be $P_L$ or $P_R$. This is a statement about the interaction with the path variable retained. Calibration with one localized input at a time is also necessary. The two outputs must actually differ, e.g. the corresponding local excitation is deposited with certainty. A branch-dependent scalar phase can preserve a label without making a readable record. Equal total capture rates $V^\dagger V\propto I$ alone fix no axis.

The more general test is to commute with every independently coupled path operator, after writing the interaction in linearly independent detector operators. For a two-dimensional path space, one distinguished non-scalar axis leaves one traceless conserved direction. Two nonparallel axes leave none. Operators proportional to the identity leave all three. [Direct matrix tests](basis.py) check these cases, including the following controls.

* **Two separate traps.** Demand that the unread event preserve the populations of already definite local deposits. A Lüders measurement tilted by $\theta$ from the site axis moves an initially definite site to the other with probability $\sin^2\theta/2$. A 45-degree tilt would move 25%. Exact preservation forces the site axis up to exchange. A bound $\delta$ on that transfer implies $\sin^2\theta\le 2\delta$ for this sharp measurement model.
* **One shared internal transition.** When the interaction acts identically on the paths, a projector $I\otimes\pi_j$ on internal states leaves the reduced path state unchanged after summing the outcomes. This holds even with initial entanglement. A particular outcome can condition the path. Radiation or subsequent path-dependent dynamics can still reveal it.
* **Symmetric and antisymmetric channels.** A device physically coupling to those two combinations singles out X instead of the site axis Z. An X eigenstate can survive an X selection. This is why a single high-visibility input is insufficient. Prepare both X and Y superpositions, and check L and R separately. A change of mathematical representation of the same deposits cannot rotate the physical sites.
* **Simultaneous mixing and site marking.** X and Z together admit no nontrivial exactly preserved path projector. A small mixing term requires a finite-time error bound. Do not assign a path outcome using a count alone in that case.

### Incomplete information and a decisive ambiguity

For record effects $E_\pm=(I\pm kZ)/2$, the positive square-root update has unread transverse contrast multiplier $\sqrt{1-k^2}$. At $k=.5$ it leaves .8660. Adding an unobserved perfect site tag gives the very same two readout probabilities and zero contrast. These instruments are separate physical models. The second has a hidden record.

In fact, a controlled flip of a fresh ordinary bit, $U=P_L\otimes I+P_R\otimes X$, followed by loss of access to that bit implements **exactly** the same accessible channel as an unread site projection. This equality holds even with an entangled spectator. Moving that flip to emission $N$ can reproduce a threshold curve at any separation. Applying the inverse while the bit is accessible recovers X contrast one for a coherent plus input. Inserting a genuine site projection before the inverse leaves zero. The code checks both. This is the reason to test reversible control of a known marker and to inventory other unobserved records.

**Verdict on the first question.** The preserved label can be inferred under stated coupling and repeatability assumptions. Requiring a nontrivial sharp selection is extra. When those assumptions fail, the current rules still need the physical specification of the channel. This does not change the grading of C8 or the internal-place clause.

## 2. Stress test of the remaining energy as a counter

Retain the [60-level descent](../count_echo/COUNT_ECHO.md) with 60 radiative steps available, budget .95737754, rates proportional to the cube of each adjacent gap, $|V|/\Gamma_1=.072846$ and time $T$ in first lifetimes. Use $j$ for levels descended, $m$ for distinct emitted photons and $b$ for the reported level. In an ideal descent $j=m=b$. Count only autonomous photons emitted after the opening. Take $N=50$ solely as an example. These are hypothetical error parameters, not observed efficiencies.

| Effect | Main illustrative setting | Treatment |
| --- | ---: | --- |
| One photon skips a level | .005 per eligible departure | Advance two levels, add one photon with the sum of both gaps |
| Dark non-electromagnetic hand-on | .003 per departure after the first | Advance one level with no counted photon, transfer its energy to an unobserved mode with path overlap .5 |
| Missed emitted photon | .05 per photon | It counts physically, but its directional phase is unavailable |
| Recoil | rms relative displacement 2 in lattice units | Independent Gaussian support overlaps per emission, giving $\exp(-2\epsilon^2)$ for energy $\epsilon$ |
| Level readout | Gaussian standard deviation .30 mean gaps | Round noisy released energy to the nearest true level, using actual unequal gaps |

The first emission is ordinary. A skip is excluded at the last step. For later steps hold the total departure rate fixed, redistributing its partial widths. This isolates errors in inferring count from level. It does not model the frequency dependence of an independently specified skip matrix element. The dark step is assumed to preserve the causal chain without incrementing it. If such a step terminates the chain, the count model must be changed. The recoil test is a path overlap model, without correlated recoil of a common mount or a full energy-resolved recoil Hamiltonian.

[The propagation](counter.py) keeps a triangular array for $(j,m)$ and the resonant opening amplitudes through their populations and imaginary coherence. It also propagates a weighted copy for transverse interference. At each photon emission of energy $\epsilon$ multiply the transported coherence by

$$
[\eta+(1-\eta)s(\epsilon,d)]\exp[-\sigma_x^2\epsilon^2/2],\qquad
s(\epsilon,d)=\int_{-1}^1\frac{3(1+\mu^2)}8\cos(\epsilon d\mu)\,d\mu .
$$

Here $\eta$ is detection efficiency. As before, measured directions are phase corrected and the missed ones are averaged. The dark mode contributes only its overlap. All factors are nonnegative on this grid. Convolve both arrays with the calibrated level readout. Write the resulting probability as $P_{bm}$ and coherence weight as $H_{bm}$. Ordinary corrected contrast is $\sum_m H_{bm}/\sum_m P_{bm}$. Unread site selection at $N$ restricts the numerator to $m<N$, assuming site selection leaves subsequent transition rates unchanged. The ideal distribution reproduces the previous result within $2\times10^{-15}$. A separate final-level branching recursion agrees within $7\times10^{-11}$ at long times.

### What a reported 50 means

At $d=6,T=150$ the following cases vary one error at a time before combining them.

| Error case | Actual $m\ge50$ given $b=50$ | Ordinary contrast | Site-selection contrast |
| --- | ---: | ---: | ---: |
| Ideal | 1 | 1 | 0 |
| Skips only | .7930 | 1 | .2070 |
| Dark only | .8631 | .9291 | .0660 |
| Misses only | 1 | .9951 | 0 |
| Recoil only | 1 | .9729 | 0 |
| Level uncertainty only | .9320 | 1 | .0680 |
| All main errors | .6588 | .8995 | .2658 |
| Stronger stress | .2857 | .6446 | .4250 |

The stronger case uses .02 skips, .01 dark, .80 efficiency, rms displacement 5 and resolution .65 mean gaps. Missed photons and recoil primarily reduce the interference signal here. A skipped transition or dark decay also changes the relation between count and residual energy. Calibration of the final energy alone cannot fix that ambiguity.

## 3. A discriminating test and its limits

### Proposed protocol, not a registered experiment

1. **Fix the outcome independently.** Use two externally distinguishable traps. With localized injections verify separate deposits, no exchange over the full capture window and equal rates. Check X and Y inputs and swap traps. Use an identical internal absorber carried on two paths as a separate control only if its coupling is demonstrated to be path independent. Fix the primary-contact count convention, treatment of dark branches and eligible ancestry in advance. If a nontrivial local measurement is not predicted in the first device, this site-selection test is inapplicable.
2. **Calibrate in separate trials.** Prepare known levels and measure the readout confusion matrix. Prepare one transition at a time to resolve adjacent lines, skip lines and the competing dark energy budget using a second detection channel. Use an independent direction and efficiency calibration. Vary support confinement and test the recoil model with short cascades. Check for a stable arm signal with the pump off and verify the opening population drains without oscillatory return. A continuously pumped cascade fails the assumed count rule.
3. **Test the path readout.** Preserve every relevant mode until readout. Introduce and then reverse a known tag on either arm, with zero, partial and complete marking. A record left in the apparatus at the end can erase the signal under ordinary dynamics. The tag control must not itself create extra eligible emissions. Verify that stopping, recombination and level readout do not select a path prematurely. Freeze the calibration before opening held-out runs.
4. **Collect joint data.** Randomize the path measurement between X and Y. For sign $y=\pm1$ and measured directional phase $\Phi$, set $w=\cos\Phi$ or $\sin\Phi$ respectively, after accounting for the prepared phase. The usual score is $2yw$. To get an explicit binomial likelihood, save a randomized sign that agrees with $y$ with probability $(1+w)/2$. Its probability of being positive is $1/2+C_b/4$ after averaging the two bases. This conservative compression discards some information. Keep the original records too. Read $b$ jointly with or after the interference result.
5. **Vary distance and stopping time separately.** In the simulation train on $(d,T)=(6,150),(18,150)$, then predict $(12,105),(24,210)$ with no refit. Include reported levels 43 through 57 in the conditional sign comparison. Keep the complete level histogram as an independent model check. Retained fractions are .251, .251, .464 and .069. Compare across physically different systems before interpreting any common threshold as universal.

### Three hypotheses

* **Reversible baseline.** Only the calibrated loss factors above. This includes ordinary unresolved environmental effects in the model.
* **Site selection.** True emitted count $m$ eliminates path coherence at $N$, scanned over integers 44 through 56. Every setting shares the same $N$.
* **Gradual extra loss.** Each photon contributes $e^{-\alpha}s(\epsilon,d)^\lambda$ in addition to ordinary losses. The exponent $\alpha$ tests cumulative count dependence. The exponent $\lambda$ tests cumulative directional evidence, since the product of overlaps is the overlap of the emitted product states. This is a phenomenological comparator. The fixed grid in [compare.py](compare.py) includes each pure case and mixtures. The all-zero point belongs to the baseline.

At the two training separations the predicted level-50 contrasts are

| Model | Separation 6 | Separation 18 |
| --- | ---: | ---: |
| Reversible baseline | .8995 | .8645 |
| Site selection at 50 | .2658 | .2554 |
| Gradual, $\alpha=0,\lambda=1$ | .8142 | .3513 |

The gradual example varies strongly with separation. The site-selection example changes mainly with count. The comparison depends on the calibrated environmental loss, which itself varies with distance.

### Simulated recovery of known inputs

Generate multinomial level counts and binomial sign data at each setting. Fit each family by training likelihood. Choose the family with the highest held-out likelihood. Each entry below is the percentage of 400 seeded simulated data sets in which the generating family won. This is a check of this design on the specified grid and exact calibration. It is neither a confidence level for CO nor a sample size guarantee.

| Generating case | 2,000 preparations per setting | 20,000 per setting |
| --- | ---: | ---: |
| Baseline | 67.5% | 88.5% |
| Site selection at 50 | 100% | 100% |
| Gradual directional loss, $\lambda=1$ | 99% | 100% |
| Gradual count loss, $\alpha=.01$ | 99.25% | 100% |
| Weak gradual count loss, $\alpha=.001$ | 52% | 81.5% |

The 2,000-shot threshold runs identified the **exact integer** in only 78.25% of training fits. At 20,000 it was 100% in this simulation. In baseline runs at 20,000 the remaining 11.5% preferred gradual loss. A winner on a finite grid is insufficient evidence for a new rule. For real data require predictive goodness of fit and a predeclared inconclusive region, propagate calibration errors and check classification against unseen parameter values.

### Try to break the comparison

[The challenge calculation](challenge.py) deliberately steps outside that three-family grid. Replace the sharp survival factor by

$$
f(m)=\frac{1}{1+\exp[(m-49.5)/w]}.
$$

For $w=.1$ and 20,000 preparations in each of the four settings, the joint relative entropy between sharp and smooth predictions for the retained level-and-sign data is .003727 nats. For $w=.2$ it is .47949. The level distributions are unchanged. Sum the Bernoulli relative entropies weighted by the probability of each retained level and total preparations. The best equal-prior classification success is bounded by $(1+\sqrt{D/2})/2$, capped at one. This follows by grouping outcomes according to which distribution is larger and using binary relative entropy at least twice the squared probability difference. Even knowing all parameters in these simple hypotheses, the upper bounds are **52.16% and 74.48%**. These bounds concern this compressed data product only. A sufficiently steep continuous law can approximate an integer threshold arbitrarily closely.

In a separate mismatch check with actual skip and dark fractions .04 and .02 but main-setting calibration in the fit, the best expected threshold moves from 50 to 51. The minimum relative entropy is large (113.7 nats), a reason to investigate a failed model. Do not interpret the shifted integer in isolation.

**Possible rejection.** If independent calibration establishes site eligibility, true count beyond a proposed $N$, both paths retained and faithful path readout, reproducible coherence in those reached histories rejects complete site selection at that $N$. A loss supports further testing. It cannot by itself distinguish fundamental selection from the inaccessible ordinary bit in §1. The test by itself cannot exclude internal commitments, an arbitrarily high $N$ or every continuous alternative.

## 4. Particle screen before any more speed fitting

Try a discrete-time comparison with two exactly separated chirality blocks $W,W^\dagger$. Time discreteness here is an extra physical assumption, distinct from using a sampling convention for C6's continuous flow. Related background includes [Higashikawa, Nakagawa and Ueda](https://arxiv.org/abs/1806.06868) on winding in periodic evolution and [Gupta and Short](https://arxiv.org/abs/2412.03466) on the occupancy boundary of a discrete-time vacuum. The numerical example below is a direct test of this particular symbol and probe.

$$
a=\sum_j\cos k_j-2,\quad s_j=\sin k_j,\quad
W(k)=\frac{aI-i\sigma\cdot s}{R},\qquad R^2=a^2+|s|^2 .
$$

Writing $t_j=1-\cos k_j$ gives $R^2=1+2\sum_{i<j}t_it_j\ge1$. This free symbol is analytic in a strip, so its one-step kernel decays exponentially. On a $64^3$ periodic lattice the one-step probability outside cube radius 8 is $1.94\times10^{-8}$ and beyond 12 it is $3.39\times10^{-11}$. Each block is unitary. Separate block conservation forbids a mixing mass when that symmetry is enforced. There is no proof of protection or uniform locality for a fully dynamical gauge field.

**Why a zero-phase count misses modes.** The only $+I$ point is the origin. The other seven corners have $W=-I$. At a corner with $n$ components at $\pi$, $a=1-2n$. For $n>0$, the eigenphases approach $\pm\pi$ at slope $1/|1-2n|$. Under an actual step, the two phases are arbitrarily close modulo $2\pi$. Counting only states close to phase zero misses arbitrarily slow relative oscillations.

There is a general constraint within smooth two-band $SU(2)$ blocks. Identify $W$ with a map from the momentum torus into the three-sphere with coordinates $(a,s)/R$. A single regular preimage of $+I$ gives degree of magnitude one, so the map cannot miss $-I$. Omitting any point would make it contractible. The numerical signed-volume integral is 1 to within $10^{-10}$ on the two grids. The degree argument alone does not determine how strongly the other boundary couples.

**Drive the candidate.** Fill negative principal phases in the convention $W=e^{-iH}$ and modulate a uniform link phase, $k_x\mapsto k_x+A\cos(\omega j)$, at step $j$. Move a small distance along $z$ from each corner to achieve $2\min(\theta,\pi-\theta)=\omega$, where $\theta=\operatorname{atan2}(|s|,a)$. At these points the magnitude of the transition element of $\partial_x W$ is $1/R$ since $\sin k_x=0$ and the spin eigenvectors lie along $z$. Summing the resonant exponential over an integer number of periods gives $4P/(A J)^2\to 1/R^2$ for $J$ steps in weak drive. Direct unitary multiplication for four periods with $A=10^{-6}$ agrees to better than $10^{-6}$.

| Number of $\pi$ components | Number of corners | Normalized transition response at period 256 |
| ---: | ---: | ---: |
| 0 | 1 | 1.00000 |
| 1 | 3 | .99970 |
| 2 | 3 | .11104 |
| 3 | 1 | .04002 |

The first set of extra corners responds almost as strongly as the intended central mode in this per-momentum test. These are normalized transition strengths under an applied drive. They are not integrated production rates, an observation of extra particles, or a proof of spontaneous decay. This candidate fails the requirement of an isolated low-frequency charged response with this filling and link prescription. **No speed sweep.** The result does not reject the existing C6 flow or every discrete-time implementation.

## Decision and next work

1. Make the local trap and the shared internal control explicit in one microscopic model. Calculate exchange and nonorthogonal records throughout the finite cascade. Check whether the putative path observable can actually be measured without reading the path early.
2. Run the known-tag reversal control with calibrated hidden branches and correlated recoil. Establish what ordinary loss can be bounded independently and which records cannot be audited. Keep an inconclusive outcome available.
3. Test a second detector with different level structure using the same count convention and threshold fixed by the first. Report a range of distinguishable transition widths. Keep any future particle candidate subject to the low-frequency probe before speed fitting.

## Reproduce

Use Python 3 with NumPy, SciPy and Matplotlib. Keep the sibling count_echo directory. The comparison seed and full parameter grids are in the scripts. All trials and apparatus parameters are simulated.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in basis counter compare challenge phase_step; do
    python "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[basis.py](basis.py) · [basis.txt](basis.txt) · [counter.py](counter.py) · [counter.txt](counter.txt) · [compare.py](compare.py) · [compare.txt](compare.txt) · [challenge.py](challenge.py) · [challenge.txt](challenge.txt) · [phase_step.py](phase_step.py) · [phase_step.txt](phase_step.txt) · [figure.py](figure.py) · [contrast.svg](contrast.svg)
