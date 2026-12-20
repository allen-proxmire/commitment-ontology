# Which alternatives couple, and which leave a readable record?

20 December 2026 · Research following [the possibility detector](../possibility_detector/POSSIBILITY_DETECTOR.md), [C8 worked forward](../c8_forward/C8_FORWARD.md) and [light and matter](../wall_light/WALL_LIGHT.md). All numbers are in cutoff units. Existing rules, grades, tunings and falsifiers stand.

**Plain answer.** The ordinary interaction reaches below the energy where the proposed memory band begins. A detector can select a narrow range by resonance. Its settings then explain the selection. In a worked detector, the same number of photons can carry very different evidence of which collector fired. On the particle side, adding a finite independent set of charged fermion levels cannot repair the previous thermal cancellation. A different, positive Hamiltonian protects a mass term but gives two light copies and unequal speeds. No single construction here passes all four tests.

## 1. Remove the filter first

Use the [previous notation](../possibility_detector/POSSIBILITY_DETECTOR.md) for the C6 and Q44 carriers C and Q. Keep $p=.4$, $t(k)=1-\cos k$, $B_C(t)=t/2$, $B_Q(t)=2t^2/9$. A photon along $y$ has energy $u$, the charge has momentum $(p,-u,0)$ and their total energy is

$$
H(u)=u+\sqrt{\sin^2p+\sin^2u+[B(t(p))+B(t(u))]^2}.
$$

The target edge $\Omega=\sqrt{\sin^2p+[B(t(p))-.5]^2}$ is inherited from an optional **free** spacetime overlap kernel. It is not itself a prediction of C5 or C8. Let $u_0$ solve $H(u_0)=\Omega$.

### Soft alternatives are present before the apparatus

With $P_u$ the positive-energy recoil projector, the transverse spin average is

$$
W(u)=\tfrac12\mathrm{tr}(P_u j_x P_0 j_x),\qquad
j_x=\alpha_x\cos p+\beta_{\rm D} B'(t(p))\sin p .
$$

The current is the derivative of the link Hamiltonian. Differentiating its degenerate positive-energy eigenvalue gives $P_0j_xP_0=vP_0$ where $v=\partial_p H(0)$. Thus $W(0)=v^2$. In three dimensions the polarization sum gives $v^2(1-\hat k_x^2)$ in the soft limit. Integrating $d^3k/[2u(2\pi)^3]$ over angles gives a positive bare weight per $du$, $uv^2/(6\pi^2)+O(u^2)$ per squared charge. The coefficient is .014795 for C and .014327 for Q. Nearby directions also participate.

This is a current matrix-element and phase-space test, without propagator denominators. No claim of spontaneous on-shell radiation by an isolated free charge follows. A dressing or an inclusive interacting observable could change the comparison. Even the need to match the isolated free band separately in such an observable deserves scrutiny.

### What a C8 line selects

For a narrow angular aperture along $y$, integrate $uW(u)\kappa(H(u)-E_d)$ over $0<u<1$ with the chosen [matter line](../../PHYSICS/MATTER.md) $\kappa(x)=1/[1+4x^2/\Gamma^2]$. Compare the share below $u_0$ with the whole aperture. There is no fitted taper. The upper bound fixes the comparison window. Extending a near-resonance Lorentzian into the tails is a modeling choice.

| Input | $u_0$ | Flat line | Center at edge, width .01 | Center at edge, width .0001 | Center at $H(\pi/6)$, width .0001 |
| --- | ---: | ---: | ---: | ---: | ---: |
| C | .174250 | .03703 | .47628 | .49956 | .00000234 |
| Q | .196876 | .04819 | .47956 | .49962 | .00000326 |

At a smooth interior point with nonzero current, changing variables to total energy makes a narrow symmetric line centered on the edge sample half its weight from each side in the limit. Moving the center inside the band suppresses the low-energy response but also singles out a particular frequency. Neither procedure generates the proposed one-sided continuum. A broad, weak contact can be maintained in this comparison by taking its coupling small relative to each width.

## 2. A detector with an energy budget

### Derive the two columns from a current and propagation

This comparison replaces the previous prescribed mixer by two anchored collectors. Assume an ideal optical dispersion $|\mathbf k|$, a local capture orbital with upper spinor $\chi=(1,0,0,0)^T$, identical overlap factors at the two collectors, and a projection of the $x$ link current onto that orbital. These are extra apparatus inputs. CO supplies no binding potential here. The orbital stands for a short capture region with the link form factor retained.

Take $q=\pi/6$, $E_*=H(q)$, $\Delta=E_*-H(0)$. Prepare two alternatives with one charge and one photon each.

* A has the original charge and a reference photon of momentum $(0,q,\sqrt{\Delta^2-q^2})$.
* B has the recoiling charge and a signal photon of momentum $(0,q,0)$.

Both photons have $x$ polarization. The energies agree exactly. The total momenta differ. The fixed apparatus must accept that difference without resolving it. A freely recoiling support or other evidence of the input path can reduce coherence. This is a prepared joint state. It differs from the independent ladder reference in the earlier calculation, so their success rates do not measure an improvement on the same task.

Let $u_j=P_j\chi/\|P_j\chi\|$. Include the photon normalization in $a=\chi^\dagger j_xu_0/\sqrt{\Delta}$ and $b=\chi^\dagger j_xu_q/\sqrt q$ with a common factor absorbed into $g$. Here the subscripts on the spinors denote transverse recoil. At $y=0,d$ the capture amplitudes are

$$
V=g\begin{pmatrix}a&b\\ e^{iqd}a&b\end{pmatrix},\qquad g=2\times10^{-8}.
$$

The signal photon's phase cancels the charge recoil phase. The reference photon leaves a relative phase across the collectors. At $d=6$ this gives opposite signs. If the total momenta of the two alternatives coincide, this position-only distinction disappears. With identical columns up to scale one combination is dark. The zero relative phase control leaves half the equal-prior ensemble uncollected.

Compare $(A\pm e^{i\varphi} B)/\sqrt2$. C5 permits the relative phase. We choose $\varphi=\arg(a/b)$ for phase matching and check zero phase and dephasing separately. The local vertex phases matter even at exact energy matching.

### Follow the energy and the count

Each collector's excited level has energy $E_*$ and its final charged ground state has energy .2. Supply $N$ downward transitions with distinct gaps $\epsilon_j$ equally spaced from $1.2(E_*-.2)/N$ to $.8(E_*-.2)/N$. Assume independent outgoing radiation modes, no reabsorption and fixed equal dipole strengths. Use $\Gamma_j=.05\epsilon_j^3$ as an illustrative dipole law ([transition probabilities](https://physics.nist.gov/Pubs/AtSpec/AtSpec.PDF)). Each emitted photon is a distinct autonomous electromagnetic hand-on in this counting convention. Exclude the prepared photon and all driving from the count. The nominal line energies sum exactly to $E_*-.2$. The widths model an open system, without an energy-resolved bath or finite recoil calculation.

Use a resonant rotating-wave model. Before emission the input and collector amplitudes evolve with generator

$$
A=-i\begin{pmatrix}0&V^\dagger\\V&0\end{pmatrix}
-\tfrac12\operatorname{diag}(0,0,\Gamma_1,\Gamma_1).
$$

The flux $\Gamma_1\rho_{jj}$ from each collector feeds its own first emitted-photon bin. Subsequent bins advance at the remaining radiative rates. Keep all unfinished weight. The code evolves the density matrix and bins together, checks trace and positivity, and independently integrates the two amplitudes by a Sylvester equation at the matched spacing. These are ensemble bookkeeping bins. The model does not apply a physical collapse at every emission.

For $N=50$, the largest singular coupling divided by $\Gamma_1$ is .04364 in C and .04218 in Q. Each independent resonant pair passes the C8 broadness test $<1/4$. For Q the photon budget is .95738 and $\Gamma_1=6.0653\times10^{-7}$. At $T\Gamma_1=500$ the correct, wrong and pending fractions are .90121, .00329 and .09551.

| Q input at $d=6$ | Long-time correct collector |
| --- | ---: |
| Matched phase | .99160 |
| Zero phase setting | .80659 |
| Half initial coherence, matched | .74580 |
| Dephased | .50000 |

The budget constrains C8 twice. At fixed released energy and fixed dipole strength the first width scales as $N^{-3}$ and the mean remaining cascade time as $N^4$ for this family. At $N=100$ the Q coupling ratio rises to .33745 and fails the broadness test. This varies the apparatus and hypothetical threshold for sensitivity. It gives no estimate of nature's $N$.

### Can the emitted light identify the collector?

Keep the two charged endpoints orthogonal and trace them out. Examine only the emitted photons' angular states, with frequency labels resolved and timing discarded. Assume ideal narrow lines, identical $x$ dipoles at the two sites, no other label and full angular collection. With $\mu$ the directional cosine along the separation, azimuthal averaging of the dipole pattern gives $3(1+\mu^2)/8$. The two pure directional product states have overlap

$$
S=\prod_j\int_{-1}^{1}\frac38(1+\mu^2)e^{i\epsilon_jd\mu}\,d\mu .
$$

Diagonalizing the difference of their two projectors gives optimal equal-prior arm success $(1+\sqrt{1-|S|^2})/2$. For the original sign input the two arm probabilities are swapped, giving angular success $1/2+(P_{\rm arm}-.5)\sqrt{1-|S|^2}$, where $P_{\rm arm}$ is the correct-collector probability. This calculation excludes information in the charged endpoint and timing.

| Q, 50 photons | Correct collector for the input | Identify collector from light | Identify input from light |
| ---: | ---: | ---: | ---: |
| Separation 6 | .99160 | .74236 | .73829 |
| Separation 18 | .99160 | .97732 | .96931 |
| Separation 30 | .99160 | .99972 | .99133 |

All three spacings give the same capture phase modulo a full turn. Only the distinguishability of the radiation changes in this comparison. For small $\epsilon_jd$, $S\simeq\exp[-d^2\sum_j\epsilon_j^2/5]$. Dividing fixed energy among more comparable photons can make the directional record **less** distinct. The count does not determine directional information. C8 posits an event criterion and already distinguishes internal commitments from location records. The calculation neither falsifies that criterion nor derives it from distinguishability.

## 3. Can ordinary charged levels repair the cancellation?

### A repair that fails one sector later

Use the [previous external charge twist](../possibility_detector/POSSIBILITY_DETECTOR.md) on the $3^3$ box with boundary phases $(\pi,0,0)$, inverse temperature 12 and offset $M=.5$. At each momentum write $s=|\sin\mathbf k|$, $w=\sum B(t(k_j))-M$, $\Omega=\sqrt{s^2+w^2}$. Put $z=e^{i\theta}$ and

$$
L_E(z)=\frac{(1+ze^{-\beta E})(1+z^{-1}e^{-\beta E})}{(1+e^{-\beta E})^2}.
$$

This is the normalized thermal trace of an independent particle and hole. Multiply the old ratio by $\prod_{\mathbf k} L_\Omega(z)^r$. One copy cancels its explicit inverse factor at every momentum. The Q results illustrate what remains.

| Added copies $r$ | Charge 1 | Charge 2 | Charge 3 | Charge 4 |
| ---: | ---: | ---: | ---: | ---: |
| 0 | −.006267 | +.00005314 | −.000000472 | $+4.28\times10^{-9}$ |
| 1 | +.003214 | $-5.61\times10^{-6}$ | $+2.70\times10^{-8}$ | $-1.58\times10^{-10}$ |
| 2 | +.012345 | +.00002442 | $-2.48\times10^{-8}$ | $+9.30\times10^{-11}$ |
| 3 | +.021138 | +.00013836 | $+2.04\times10^{-7}$ | $-1.33\times10^{-10}$ |

C shows the same pattern at this temperature. The parity bound passes after one copy. Checking parity alone would miss the failure. At inverse temperature 6 the first visible failure can move to another sector. Doubling the angle count and increasing quadrature order changes the reported numerical test arrays by less than $2\times10^{-14}$. The finite angle grid groups charges modulo its size. Any negative grouped probability suffices.

### Why finite independent additions cannot suffice here

This proof concerns this box and offset for either lift. It uses the continuous-time expression in the preceding report, analytically continued from the unit circle. The unique lowest $\Omega$ is at $(\pi,0,0)$ with $s=0$ and $w_X=\Omega_X>0$. At this momentum the normalized factor is

$$
L_{w_X}^{-1}\exp\left[\frac2\pi\int_0^{\pi/2}\log L_{w_X\sec v}\,dv\right].
$$

The nearest outer endpoint is $z=-R$ with $R=e^{\beta w_X}$. Approach it with $\delta=1+z/R$ positive and small. The vanishing factor inside the logarithm behaves as $\delta+(\beta w_X/2)v^2$ near zero. Differentiating the integral in $\delta$ gives a leading positive constant times $1/\sqrt\delta$. Consequently the exponential has a finite nonzero limit with a nonzero $\sqrt\delta$ correction. The explicit inverse gives an integer pole. All other momenta are regular there, since the negative-$w$ low modes have $s\ge\sqrt3/2>w_X$ and all other edges are higher.

A finite independent fermion system of integer charges contributes a Laurent polynomial in $z$. Even if it has a zero at $-R$, it changes the integer order without removing the half-integer term. There is a singularity at $-R$ and regularity at $+R$. This excludes a finite fermionic thermal trace immediately. It also rules out **all nonnegative charge weights** for this product. The negative powers of its Laurent series are analytic outside the inner circle. The nonnegative powers therefore have radius $R$ and extend analytically around $+R$. If their coefficients were nonnegative, all derivatives at $R$ would be sums of nonnegative terms by monotone convergence from below. A short positive Taylor step from $R$, interchanging those sums, would make the original series converge beyond $R$, a contradiction.

This excludes multiplying the unchanged response by a finite independent charge trace. It does not cover a coupled reconstruction changing the continuum, an infinite reservoir with its own singularities, gauge projection, or a different temporal prescription. The earlier free retarded calculation stands.

### A positive alternative with a cost

As a separate comparison use [Susskind's staggered construction](https://doi.org/10.1103/PhysRevD.16.3031) in continuous time. See also [Hamiltonian shift symmetries](https://arxiv.org/abs/2501.10862). On even spatial sides, set $\eta_j(x)=(-1)^{\sum_{l<j}x_l}$ and $\epsilon(x)=(-1)^{\sum_j x_j}$. With gauge-covariant shifts $T_j$ use

$$
h=\sum_j\eta_j(T_j-T_j^\dagger)/(2i)+m\epsilon .
$$

This is an alternative to C6's Wilson term. The many-body Hamiltonian is Hermitian and conserves total charge. Probabilities in the ordinary trace are positive and continuous-time evolution is unitary. There is no quotient. Even boxes of 6, 10 and 14 sites per side admit the two-site cell structure. With an antiperiodic $x$ boundary, $m=.02$ and $\beta=12$, direct occupation probabilities agree with the Fourier projection onto charge and two-site translation to within $4\times10^{-15}$. These are compatible boxes for the new model, distinct from the odd-site counterexample above.

At zero mass, translation by one site in direction $j$ together with the phase $(-1)^{\sum_{l>j}x_l}$, translating the links as well, preserves the kinetic term and reverses the sign of the staggered mass. This forbids an explicit additive staggered mass in symmetry-preserving perturbation theory. It does not rule out spontaneous breaking or other mechanisms for a gap. In the equivalent naive calculation the scalar numerator at zero mass vanishes and there is no Wilson contact.

For an independent count, start from the four-spin naive spatial sine Hamiltonian. The site rotation $\alpha_1^{x_1}\alpha_2^{x_2}\alpha_3^{x_3}$ converts it to four one-component blocks, two with each sign of the staggered mass. The massless hopping anticommutes with $\epsilon$, pairing the sublattices. A direct $4^3$ test with random static links agrees with four copies of the staggered spectrum to $8\times10^{-15}$. The free staggered cell has eight zero components at the massless origin, equivalent to **two** four-component light Dirac species. Both carry charge. This fails the one-light-species requirement even before the speed test.

## 4. Speed comparison for that same positive model

Use the [previous on-shell method](../wall_light/WALL_LIGHT.md) with no relative speed adjustment. On the open charged line set the lift and its derivatives to zero. Integrate all eight corners with separate radial resolution. There is no flavor multiplier for that external line. The closed naive spin trace is divided by four because the spin rotation gives four blocks, with equal parity-even transverse response. This division evaluates the actual one-component Hamiltonian. No fractional determinant is assumed.

For reproducibility let $p_\pm=p\pm h\hat x/2$, $E_\pm^2=m^2+|\sin p_\pm|^2$, $\Delta=E_++E_-$, $c=\langle\cos^2p_j\rangle_{y,z}$ and $d=\langle(\sin p_j\cos p_j)^2\rangle_{y,z}$. The naive static bubble integrand is

$$
B_h=\frac2\Delta\left[c+
\frac{c(m^2+\sin p_+\cdot\sin p_-)-2d}{E_+E_-}\right].
$$

Integrate $B_0/(4E^2)$ and $(B_0-B_h)/h^2$ with the block factor $1/4$ to get $Z_E,Z_B$. The light slope is $(Z_B-Z_E)/2$. The charged calculation reuses the previous full frequency reduction and contact at fixed rest mass. The neutral comparison has free speed one. All entries below are derivatives of speed ratios with respect to $e^2$ at zero coupling.

| Rest mass | Light / neutral | Charged / neutral, improved Maxwell | Charged / neutral, nearest Maxwell |
| ---: | ---: | ---: | ---: |
| .04 | −.008470 | −.080165 | −.101677 |
| .02 | −.008494 | −.080154 | −.101676 |
| .005 | −.008503 | −.080150 | −.101675 |
| .0025 | −.008503 | −.080150 | −.101675 |

The last refinement changes the slopes by under $3\times10^{-6}$. The zero-momentum contact check is within $10^{-10}$ on each final grid. The final electric log slope in single-Dirac units is 2.00015, independently revealing the second charged species. The improved charged/light slope at .0025 is −.07165. These are perturbative model comparisons, without any inferred physical percentage. Restoring probability and protecting the mass term did not enforce a shared speed.

## Decision and next tests

1. **Prioritize the record question.** Compare C8's fixed count against ordinary reversible evolution in a closed emission and reabsorption calculation. At equal energy and equal count, vary separation and recoil. Predict what an echo can actually recover when the collector and radiation are jointly controlled. A readable partial record alone cannot distinguish a commitment from reversible correlation.
2. **Reassess the target.** Specify which gauge-invariant interacting observable would require the free memory edge. Compute its soft contribution before imposing a new selection rule. Keep a detector's line separate from a property of the vacuum.
3. **Retire independent multiplicative repairs for the tested response.** Require a positive single-light-species Hamiltonian or a justified alternative sector before another speed sweep. The staggered calculation is a control. No new CO rule earns adoption.

## Reproduction

Use Python 3, NumPy and SciPy from this directory. Keep the sibling directories possibility_detector, wall_light and wall_comparison. The speed calculation changes functions only inside its own process and restores them on exit.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in selection collector record thermal stagger speeds; do
    python "$t.py" > "$t.txt" || exit 1
done
```

[selection.py](selection.py) · [selection.txt](selection.txt) · [collector.py](collector.py) · [collector.txt](collector.txt) · [record.py](record.py) · [record.txt](record.txt) · [thermal.py](thermal.py) · [thermal.txt](thermal.txt) · [stagger.py](stagger.py) · [stagger.txt](stagger.txt) · [speeds.py](speeds.py) · [speeds.txt](speeds.txt)
