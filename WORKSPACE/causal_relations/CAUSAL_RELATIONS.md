# Which distance does a signal obey?

20 December 2026 · Follow-up to [P4 with matter](../p4_matter/P4_MATTER.md) at `d8a19aa4fe36755a6f88e6fac9f4fe54ab65096c`. Post-hoc tests of proposed equations. No change to core papers, rules, grades, bounds or falsifiers.

**In plain language.** The same network gives three answers for a diagonal trip. The recorded gravitational update supplies a changed field sample at tick 9. The way free possibility spreads gives a distance of 13.86 in units where an axial step has length one. Moving only through adjacent places takes 24 hops. A rule for which places are connected and a rule for how a wave moves through them must agree about which distance clocks and signals measure.

A detector can respond to the early change in a restricted model. But one candidate for light on the same web has an early tail too. A difference in a calculated probability is a weaker result than a physical message arriving before light. Meanwhile the direction of possibility flow can reverse even when field and stock share one spatial operator.

![Three diagonal comparisons and the sign of flow after a release](timing.svg)

## 1. Emission, detection and a light reference

[Emission](emitter.py) · [Results](emitter.txt) · [Detector](detector.py) · [Results](detector.txt)

### A choice at the source

At time zero a resting store converts one energy unit into two opposite light packets along either x or y. The two alternatives have the same energy, center and total momentum. Up to release their states are identical. This is a local, conservative discrete model of an emission. The preparation and switch are supplied. No C6 emitter transition or interacting electromagnetic apparatus has been derived.

In one dimension along the chosen axis, write $e_n$ for a unit impulse at site $n$. Relative to keeping the energy at the origin, take

$$
\delta\rho_t=(e_t+e_{-t})/2-e_0,\quad
j_{t+1/2}=(e_t-e_{-t-1})/2,\quad
S_t=(e_t+e_{-t})/2\quad(t>0),\qquad S_0=e_0/2 .
$$

Momentum index $i$ lives on the link starting at $i$. The half stress at release follows from zero incoming momentum. With $D^+$ forward and $D^-$ backward, both $\rho_{t+1}-\rho_t+D^-j_{t+1/2}=0$ and $j_{t+1/2}-j_{t-1/2}+D^+S_t=0$ hold exactly. Adding the common initial store restores nonnegative energy. The outgoing packet stress equals its energy, giving the doubled active source of P6. These are prescribed null paths in a weak field. All computations use $c=\ell=\tau=\hbar=1$.

Apply the [recorded linear recurrence](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_record.md) as implemented in the previous audit. Write $B_\rho,B_j,B_S$ for responses to those three unit drives. Then $h_{00}=h_{xx}=(B_\rho+B_S)/2$, $h_{yy}=h_{zz}=(B_\rho-B_S)/2$ and $h_{0x}=-B_j$ for the x burst. At the diagonal the lapse is the same for both choices. A single lapse reading there cannot distinguish them. The tidal component

$$
R_{0i0i}=D_t^-D_i^-h_{0i}-(D_{ii}h_{00}+D_{tt}h_{ii})/2
$$

can. At $(8,8,8)$, $r=1/4$, the x-versus-y difference in $R_{0x0x}$ centered at tick 8 is $-8.88178\times10^{-8}$ per unit drive. **Its last required field sample is at tick 9.** Indeed only the initial half stress reaches that corner in eight steps after injection. The half from the curvature difference makes the contrast $-\tfrac14[(1-3r/2)/4]^8$. Higher distances attenuate this contribution very rapidly.

### Can matter read it?

Transform to a frame initially at rest with zero lapse perturbation and shift (synchronous gauge). Compute the spatial metric twice, by direct coordinate transformation and by starting with zero perturbation and velocity and summing $D_{tt}h^{\rm sync}_{ii}=-2R_{0i0i}$. The two agree to within $10^{-12}$ on the detector bond. This check uses the staggered linear conventions of the previous audit. It does not prove the full nonlinear symmetry.

Place an isolated two-site probe at the diagonal and its next x neighbor. Use one spin block of the open, one-dimensional Wilson kinetic operator $K$, mass 0.3 and Wilson coefficient 1/2. Project [P7f](../../TECHNICAL_APPENDIX.md) onto that arm, reading its reciprocal stretch as $I-\epsilon\,\mathrm{diag}(h^{\rm sync}_{xx})/2$. Evolve the same near-site upper component for two unit intervals using samples 9 and 10. Compute the derivative of far-site occupation at tick 11 by differentiating the matrix exponential, checked by centered differences in the drive $\epsilon$. This is a test of a restricted probe. Confinement, timing, the directional extension of P7f, preparation and the readout are idealizations. The open bond eliminates direct matter transfer from the emitter by construction.

| Diagonal coordinate | Update parameter | Derivative of x minus y far-site probability |
| ---: | ---: | ---: |
| 8 | 0.10 | $-1.010\times10^{-7}$ |
| 8 | 0.25 | $-4.484\times10^{-8}$ |
| 8 | 0.45 | $-3.180\times10^{-9}$ |
| 9 | 0.25 | $-9.350\times10^{-9}$ |
| 10 | 0.25 | $-1.903\times10^{-9}$ |

The undisturbed probability is 0.36696. Multiply derivatives by the small drive to obtain leading probability shifts. These numbers are neither measured sensitivities nor single-shot discrimination. From the point source to the near site the Euclidean benchmark is $8\sqrt3=13.856$ ticks. Even subtracting a unit for an aperture leaves 12.856.

**A record by tick 12?** Route only the far outcome into a resonant receiving chain for one further interval. Take $\Gamma=1$, $|V|=0.05<\Gamma/4$ and the C8 weak rate 0.01. As in [C8 forward](../c8_forward/C8_FORWARD.md), choose successive independent exponential hand-ons to distinct recipients. The probability of at least $n$ successes in one unit is the Poisson upper count tail. With one remaining contact the predicted record derivative is $-4.46\times10^{-10}$. Including the initial buildup of a single damped two-level opening reduces it to $-2.61\times10^{-11}$. With 50 fresh sequential contacts the exponential model gives only $-1.46\times10^{-172}$. That last number illustrates the latency assumption. The short-time exponential approximation is especially fragile for so many stages. Any positive minimum latency per stage totaling more than the window gives zero.

One remaining contact assumes the probe can join a chain already at threshold minus one, with the right ancestry. C8 does not establish that connection here. The one-interval test includes no transport time to a separate amplifier. Routing and pointer formation remain unproved. A lower bound of 50 used illustratively is conditional in CO. A change of probability in the ideal gate does not demonstrate an actual early readable record.

### What counts as light?

[Light controls](light.py) · [Results](light.txt)

Compare two independent tests on the same cubic relations. For a candidate continuous-time vacuum Maxwell discretization, initialize a transverse electric circulation $E_x=D_y^-e_0$, $E_y=-D_x^-e_0$ with zero magnetic field. The divergence vanishes. Propagate each component by $\cos(t\sqrt L)$ with $L$ the positive nearest-neighbor graph Laplacian. At the diagonal the x electric amplitude is already $-2.43\times10^{-9}$ at tick 8 and $-1.54\times10^{-7}$ at tick 9. In a separate massless C6 control the spin-averaged arrival weight from a localized basis excitation is $1.83\times10^{-13}$ at tick 8. Fourier sums agree on boxes of side 56 and 80. C6 here is a fermionic reference. The Maxwell comparator is an additional choice. Neither calculation simulates a photon counter. The three experiments use different preparations and units, so their amplitudes cannot rank communication speed.

The [existing cone audit](../causal_cone/CAUSAL_CONE.md) already identifies fading tails of C6. A unit long-wave velocity and a sharp front are different requirements. Under a strict Euclidean front the gravitational response fails. Under an operational competition between actual records the winner is undetermined.

**Enforcing the timing clause.** The [gravity paper](../../PHYSICS/SPACE_AND_GRAVITY.md) requires causal access to engagement information. Treating the burst as a local source for the recurrence tests whether the update implements that requirement on its own. The result cannot override a separately enforced causal prescription. Masking each output difference to zero before its site or half-link can receive light removes the early response but leaves residuals 0.00109 and 0.00211 in the two trace-reversed divergence constraints near the detector. Unmasked residuals are below $10^{-11}$. This rejects that particular output mask. A prescription acting on complete conserved source histories is a different proposal.

## 2. Recover a distance from possibility relations

[Graph calculation](geometry.py) · [Results](geometry.txt) · [Earlier geometry review](../relational_geometry/RELATIONAL_GEOMETRY.md) · [Other distance constructions](../transfer_algebra/TRANSFER_ALGEBRA.md)

P1 supplies $Lf(i)=\sum_j g_{ij}(f_i-f_j)$ on a supplied weighted web. Use equal site measure and the kernel $H_s=\exp(-sL)$, with $s$ a mathematical smoothing scale. It need never be interpreted as physical time. Compare two nodes by

$$
d_s^2(i,j)=-4s\ln\frac{H_s(i,j)}{\sqrt{H_s(i,i)H_s(j,j)}} .
$$

Only the graph and two node identifiers enter the finite computation. Relabeling 4,913 nodes and moving the identifiers accordingly leaves the result unchanged. This normalized overlap is a chosen diagnostic. No metric axiom at arbitrary finite scale is assumed.

On the infinite homogeneous cubic web, use coordinate labels **for the proof**. Paired opposite edges in each direction carry conductance $g_a$. The Fourier integral separates. Each factor of $H_s(0,n)$ is $e^{-2sg_a}I_{|n_a|}(2sg_a)$, with $I$ the modified Bessel function. To see the limit, near zero the exponential weight in each Fourier integral is $\exp[-sg_a k^2+O(sk^4)]$. The normalized average of $\cos(n_a k)$ is $1-n_a^2/(4sg_a)+O(s^{-2})$ for fixed displacement. Consequently

$$
d^2=\lim_{s\to\infty}d_s^2=\sum_a n_a^2/g_a .
$$

Unit strengths give ordinary straight-line distance, including diagonals. The same operator produces the static Green function $G=\int_0^\infty H_s\,ds$ in three dimensions. Thus two different features of the same spreading calculation give a candidate ruler and a static response. Its leading large-distance normalization follows by integrating $(4\pi s)^{-3/2}\exp(-d^2/4s)$ at unit strengths.

| Displacement | Minimum hops | Limit distance | $4\pi d G$ |
| --- | ---: | ---: | ---: |
| (8,0,0) | 8 | 8.0000 | 1.004108 |
| (8,8,0) | 16 | 11.3137 | 0.999533 |
| (8,8,8) | 24 | 13.8564 | 0.999130 |
| (12,4,4) | 20 | 13.2665 | 1.000296 |

With strengths $(1,1/2,2)$ the same diagonal gives 14.9666. This offers an explicit way in which changes of relations could affect the ruler. It still presupposes the web, strengths, measure and normalization. P7a's feed is a stock and supplies no general conversion to elapsed time.

**Important failure.** On a finite connected web $H_s$ approaches a constant matrix exponentially, so $d_s$ eventually collapses to zero. On the side-17 torus, for displacement $(2,2,2)$ the reading falls from 3.575 at $s=4$ to 0.266 at 64 and approximately zero at 256. The infinite-volume limit must precede the large-scale limit. On a real finite or growing web one needs an independently justified range of scales, and on irregular webs even that range may fail. This does not derive dimension, the web itself, a boost symmetry or removal of a preferred frame.

## 3. Test P4 after a threshold event

[History and stock balance](history.py) · [Results](history.txt)

Take two co-located channels with identical broad rates as above, no externally driven hand-ons, distinct light-linked recipients and threshold 50. Sample each waiting time, pick the first completion and set the origin of elapsed time there. The sampled chain completion times are 5226.02 and 5566.14. The first selects the x burst. The alternate y history is also tested. Treat the trigger as local to a store with the same total energy and zero net impulse before release. After release the photons carry the lost energy in opposite directions, with the local conservation identities in §1. Only information propagating from that event enters the following field update.

This is an explicit stochastic realization **under** a chosen hand-on law. The two channels choose the time and direction of release. The sampled waiting times do not cause the reversal. We condition on an already fed, stationary state at release. We do not model the prior apparatus stress, every uncompleted contact, its recoil and entropy, or derive a Lüders event from reversible dynamics. The detector chain of §1 is distinct from this source trigger. There is no claim of a single closed microscopic CO history.

Use the local graph wave law of §4, a pinned cube of side 49, initial $P=P_0=8$, static $LU=d$, and the same drive $d=10^{-4}(\rho+S)$ for the field and the P6 ledger. The store initially holds six energy units and releases one. P1 and P3 give $Y=U-\ln(P/P_0)$ and $J_{ij}=Y_j-Y_i$ for unit conductance. Update $P$ by $LY-d$ and add $d$ to record. Monitor boundary supply explicitly. We use the instantaneous rest lapse convention $h=1-e^{-U}$, a dynamic extension of the static reading. We have not established that an operationally inferred moving clock must read it.

At the link from $(-1,0,0)$ to the origin the following values are divided by the drive scale.

| Tick | Engagement term $\Delta U$ | Total flow $J$ |
| ---: | ---: | ---: |
| 0 | 1.00000 | 1.00000 |
| 1 | 1.16667 | 1.22917 |
| 2 | 0.27778 | **−0.11024** |
| 3 | 0.94444 | 1.51280 |

At tick 2 the center is more engaged and still has more free stock to send. The two stationary operators match exactly. The initially balanced control with no release never reverses. Across 21 updates the release case retains 0.01465 and the global ledger residual stays below $2\times10^{-13}$. A reversal somewhere persists on changing the axis, doubling initial stock, reducing the source a hundredfold, enlarging the box or using 8 and 32 stock substeps per field step. The latter controls hold the field fixed per tick and change the stock timing, so they test sensitivity only. The particular link and time need not stay the same.

**A second failure surfaced.** Complete release left negative $U$ at tick 2, violating the assumed nonnegative held-share interpretation. Residual stores of one and two units first failed at ticks 8 and 15. The five-unit remainder was chosen after finding that failure to keep $U$ nonnegative over the test. It is no general positivity guarantee. With one residual unit a reversal already occurs at tick 4 before the failure. The total-stock and held-fraction checks are separate.

**P4 decision.** The conditional case against a universal net direction is stronger. Retain the formal rule for now. The candidate contribution wording from the previous audit still follows from P1 and P3. Invoking a threshold by itself supplies no inequality relating the two gradients.

## 4. Can a single transport law meet all the tests?

### Local graph update

[Static, energy and wave tests](transport.py) · [Results](transport.txt)

For positive degree $D_i=\sum_j g_{ij}$ choose $M_i=D_i/2$ and use the same $L$ as P1 in

$$
M(U^{t+1}-2U^t+U^{t-1})+LU^t=d^t .
$$

The update uses only neighbors and the preceding local value. Stationary fields obey $LU=d$. On an irregular weighted graph the first response arrives at the minimum hop count plus one injection tick. The unforced quadratic energy $\tfrac12\|U^t-U^{t-1}\|_M^2+\tfrac12(U^t)^TLU^{t-1}$ is conserved by multiplying the equation by the centered time difference. On the pinned test its spread is $3.1\times10^{-14}$ or less over 1,000 steps. This is a field invariant, separate from P1 stock. Marginal constant and alternating roots on unpinned bipartite graphs require care.

On a unit cube lattice $M=3$. Applying this law to the tensor components preserves the two initially transverse traceless polarizations tested over 400 steps. It also suppresses the early detector response. It supplies no explanation of why only those polarizations should be physical. Long waves have speed $1/\sqrt3$, about 0.577, against the unit long-wave light reference. Forcing $M=1$ to recover unit speed gives a checkerboard amplification root of magnitude $5+\sqrt{24}\simeq9.90$. This obstruction concerns the explicit one-tick update. The history test also exposes the positivity issue. Do not adopt it as a replacement.

### Response delayed by the inferred ruler

[Retarded tensor calculation](delayed.py) · [Results](delayed.txt)

Keep the previous static inverse $G$ and delay each component by $\max(1,\lceil d\rceil)$ using the proved infinite cubic limit of §2. Apply the same kernel on each staggered sublattice. Translation invariance lets it commute with all the conservation differences. Check both divergence constraints numerically. For the burst the first nonzero tidal contrast at diagonal coordinates 8, 9 and 10 requires last field samples at ticks **14, 16 and 18** respectively. In contrast to clipping, this changes the response at its source-to-receiver level and preserves those constraints.

The arrival rule is still an assumption. This construction needs distant history and a conversion between the ruler and clock. It has no independent source-free wave state. It cannot yet replace local gravitation. It does, however, remove the need to provide a separate coordinate distance to this particular comparison once the infinite weighted graph and scale convention are chosen.

## Decision

The strongest result for the cascade criterion is the common origin of the static inverse and a candidate large-scale distance. The biggest remaining obstacle is obtaining the same causal behavior for light and gravity from a local law. A common spatial operator alone did not accomplish it.

1. Test the ruler on finite, irregular and growing webs. Select the scale using local data before comparing with any known geometry. Require agreement with clock returns as an independent check.
2. Compare two physical signals with the same preparation budget and detector, including finite bandwidth, noise and C8 chain ancestry. Test whether the light and gravitational responses share a front or only a long-wave speed.
3. Seek local transport with internal directional states or physically timed relations. Require static flux, free tensor propagation, conserved sourcing and admissible held shares together. Recheck P4 with explicit apparatus and clock histories before any change to the core.

## Reproduce

Run from this directory in a checkout with the sibling [field update](../p4_matter/curvature.py) and [Green function](../p4_matter/bridge.py). These tests use Python 3, NumPy, SciPy and Matplotlib. The history seed is fixed.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in emitter detector light geometry history transport delayed; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Plot code](figure.py) · [Figure](timing.svg)

