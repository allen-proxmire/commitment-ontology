# Can a commitment keep time using local contacts?

22 December 2026 · [Design](DESIGN.md) · [Previous cycle](../commitment_cycle/CYCLE.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**A resting chain can get the right average pace from competing local contacts.** This works when the pool size stays fixed or when the free fraction stays fixed after settling. When both change, the larger pool can have more influence even if it is present for exactly the same time. We can prove where this problem comes from.

**CO's assumed matter wave also contains enough information to recover a proposed unslowed rate.** Its motion reveals a scale. A separate physical rule must still turn that scale into recurring commitments. A pattern can have the same mass term without a chain of its own under P9.

These are tests inside the model. No laboratory data were used. We leave CO's rules, grades and falsifiers unchanged.

## 1. How to carry progress without counting the entire pool

Imagine a gate that opens a little with each free contact and closes a little with each held contact. It can only open through the space left to open, and only close through the space already open. Write $u$ for how far open it is, from zero to one. Progress accumulates at speed $u$ in units of the unslowed rate. A separate running balance keeps the unused part after a completion.

Let $F$ and $H$ be amounts free and held by others. Contact rates are proportional to those amounts. The chain's own previous holding stays separate. The proposed gate obeys

$$
\dot u=aF(1-u)-bHu.
$$

Each contact contributes its own term. The gate has no input for total size $Q=F+H$ or the desired fraction $f=F/Q$. We assume $Q>0$, an already fed chain, equal strengths $a=b=1/8$ unless varied, continuous storage and no extra charge for maintaining it. The exact numerical solver uses division. Integrating the two contact terms directly agreed within $1.1\times10^{-13}$. Neither calculation explains how a physical chain stores a continuous value.

### Where it succeeds

At equilibrium the opening is $aF/(aF+bH)$. Equal strength gives exactly $f$. Halving or doubling the strength of a held contact shifts a two-thirds result to 80% or 50%. Equal influence per unit matters.

Return to the previous 24 opportunities, twelve with two free out of three and twelve with four free out of six. The earlier raw balance gave 12, 18 or 16 ticks as the order changed. **The settled gate earns 16 ticks' worth of progress in every order** at unit nominal rate. This statement assumes the gate is already at two thirds. Starting it closed costs some initial progress.

With equal strengths, $\dot u=aQ(f-u)$. Over any interval of fixed total, even if the free share varies,

$$
\int (u-f)\,dt=-\frac{u_{\rm end}-u_{\rm start}}{aQ}.
$$

The accumulated error in exposure stays within $1/(aQ)$ model time units. It vanishes whenever the gate returns to its starting opening. Tick times can still be late or early. This is a result about accumulated exposure, weaker than exact C1 carry at every opportunity.

### Where it fails

Alternate one interval at 25% free with one at 75% free. Repeat until the gate follows a settled cycle. All three histories have the same 50% target if only the time spent at each fraction matters.

| Free and held at 25% | Free and held at 75% | Mean gate opening |
|---|---|---:|
| 1 and 3 | 3 and 1 | 50.00% |
| 1 and 3 | 6 and 2 | 58.00% |
| 2 and 6 | 3 and 1 | 42.00% |

![Three periodic gate responses to the same alternating free shares](response.svg)

More contacts move the gate faster. Even keeping **all four offers identical across trials** and just permuting their order produced averages from 47.46% to 52.54% over the 24 permutations of (1,3), (3,1), (2,6), (6,2). The differences recur each cycle.

For piecewise constant pools the error is $-\sum_j \Delta u_j/(aQ_j)$. In the second row, very rapid switching approaches the fraction of all contacts that are free, $7/12$. Giving each offer 64 time units instead of one reduces the mean from 58.00% to 50.39%. A nearly fixed total deserves a quantitative check too. On a closed cycle subtract any constant from $1/Q_j$ in the sum without changing the answer. Choosing the midpoint gives

$$
\left|\int (u-f)\,dt\right|\le
\frac{1/Q_{\min}-1/Q_{\max}}{2a}\sum_j|\Delta u_j|.
$$

A small range in total limits the error per excursion. Many excursions in the same order can still accumulate a systematic error.

### Why changing the response curve alone cannot fix this

Suppose one scalar gate is itself the rate multiplier. Each free contact adds $A(u)$ and each held contact subtracts $B(u)$, with finite, locally Lipschitz, positive responses in the interior. Require every fixed share to be an equilibrium at that share. Substituting $f=u$ forces $uA(u)=(1-u)B(u)$. Thus for some positive $c(u)$,

$$
A(u)=(1-u)c(u),\quad B(u)=u c(u),\quad
\dot u=Q c(u)(f-u).
$$

On a settled two-offer cycle with distinct interior shares, the lower share takes the gate from $u_{\rm hi}$ to $u_{\rm lo}$ and the higher takes it back. Integrate $ (u-f)dt=-du/[Q c(u)]$ on each leg. The net bias in exposure is

$$
\int_{\rm cycle}(u-f)\,dt=
\left(\frac1{Q_L}-\frac1{Q_H}\right)
\int_{u_{\rm lo}}^{u_{\rm hi}}\frac{du}{c(u)}.
$$

Here $L,H$ label the **lower and higher free shares**. The integral on the right is positive for a moving gate. Unequal totals therefore force a bias in this class, regardless of the shape of the response. This argument leaves open shared limits on contact throughput, extra internal state and a different readout. It also leaves CO's static resting case intact.

### Can a single random contact do the job?

For a binary gate opening at rate $aF$ and closing at $aH$, the stationary mean is right. At integer observation times the covariance at separation $k$ is $f(1-f)\exp(-aQk)$, from exponential relaxation of the conditional mean. At four free and four held, 4,096 reads have a sum with standard deviation 47.07. Averaging 16, 256 or 4,096 independent gates reduces this to 11.77, 2.94 or 0.74. These are sampled sums before rounding. The code checks the variance formula against the full 50-read distribution. A correct mean supplies no guarantee of a regular count.

[Gate code](gate.py) · [Gate checks](gate.txt) · [Plot](figure.py)

## 2. What sets the unslowed beat?

We hid the wave at rest. We also removed the absolute energy reading by keeping only differences between moving states. Could those differences alone recover a resting scale?

**Yes, within the specified C6 wave law and its units.** The data are synthetic. We put a mass into the generator and asked whether it could be inferred without inspecting that input or the zero-momentum state. This checks what information the wave carries. It cannot explain why a particle has that mass.

In one dimension with $c=\hbar=\ell=1$, use the flat generator $\sin k\,X+[m+r(1-\cos k)]Z$, with $X,Z$ the two Pauli matrices and $r=0.5$ the Wilson coefficient. With $d=1-\cos k$, its unshifted upper energy satisfies

$$
E^2=m^2+2(1+rm)d+(r^2-1)d^2.
$$

Diagonalize at $k=0.07,0.21,0.53$. Subtract the first reading from the other two to obtain gaps $h_i$. A common offset cancels. Subtract the corresponding squared-energy equations to get two linear equations in the unshifted $E_1$ and $m$,

$$
2h_i E_1-2r m(d_i-d_1)
=2(d_i-d_1)+(r^2-1)(d_i^2-d_1^2)-h_i^2.
$$

With a fourth moving point at 0.76 we can instead solve for $E_1,rm,r^2$ and take the positive $r$ branch. These inversions require independent equations and a calibrated kinetic term.

- With known $r$, seven masses from 0.005 to 0.3 and shifts of 0, +0.65 and −0.17 recovered the rest half-gap within $10^{-11}$. The worst prediction error on five unused moving gaps was below $7\times10^{-15}$.
- With unknown $r$, nine combinations of three masses and three coefficients gave unused gap errors below $2\times10^{-14}$. The inversion was less well conditioned.
- Perturbing each calibration gap by either sign of $10^{-5}$ gave a largest relative mass error among those four corners of 6.45% at mass 0.005 and 0.364% at 0.2. These are sensitivity checks, without an experimental noise model.
- Using $r=0.4$ on data generated at $r=0.5,m=0.2$ gave an apparent mass of 0.28714. It failed its own first-energy check by 0.08024 and missed an unused gap by 0.07497. That makes the test capable of rejecting a wrong calibration.

### Why this still needs a physical clock

C4 identifies the scale with $\omega_0=mc^2/\hbar$. C5 uses [one radian per nominal interval](../engagement_residual/ENGAGEMENT_RESIDUAL.md) on a resolved one-rate trajectory. A full wave cycle spans $2\pi$ radians. A single resting energy eigenstate only changes by a common phase. Its projector stays exactly the same. Nothing reading just that projector can tell how long it has been waiting.

As a mathematical check, preparing and comparing an equal coherent superposition from the two opposite rest branches gives return probability $\cos^2(mt)$, with frequency difference $2m$. This requires a preparation and a comparison. It establishes no physical access to the filled branch in CO. Even the gate's own opening events fail as a universal beat. In the all-free case the settled gate stays fully open, so new openings cease exactly where completions should be fastest.

The remaining question is what physical change distinguishes one renewal from the next. C6 supplies a scale in chosen time units. C4, C5, the gate's storage and the threshold used below remain assumptions.

[Wave inversion](beat.py) · [Checks and controls](beat.txt)

## 3. Does a persistent object keep its size?

We compared stationary bound states in separate uniform patches. We imposed the appendix's static identification of lapse $N$ with free share and stretch $W=1/N$, with zero shift. We used the same flat mass inference as above. The comparison tests one possible binding mechanism in a prescribed geometry. It does not simulate a material rod adjusting in time or derive the geometry from a pool.

Take a ring with one attractive site acting on the upper component. In the P7f operator divided by $N$, the free coefficients of $Z$ and $X$ are $a=m+r(1-\cos k)/W$ and $b=\sin k/W$. Add an attraction of strength $g/W^p$ in this divided operator, $g=0.5$. At $p=1$ the integrated strength over a site of proper width $W$ stays fixed. At $p=0$ the strength per site stays fixed. Both choices are additional inputs and coincide at $N=1$.

For $e=E/N$ inside the gap, the one-site eigenvalue equation is
$1=(g/W^p)\,\mathrm{mean}_k[(a+e)/(a^2+b^2-e^2)]$.
Solve it and inverse transform the two components with numerators $a+e,b$ over that denominator. The width is the root mean square shortest distance to the attractive site. Proper width multiplies the site count by $W$. The binding gap $N(m-e)$ measures separation from the undisturbed positive band edge. It is not a transition between two bound levels.

At inferred $m=0.01$, the flat width is 118.24 sites. The table compares a patch at $N=0.90$ with the flat state at $N=1$.

| What stays fixed in the binding rule | Width in sites relative to flat | Proper width relative to flat | Binding gap relative to flat |
|---|---:|---:|---:|
| Integrated strength | 0.900332 | 1.000369 | 0.899510 |
| Strength per site | 0.805807 | 0.895341 | 1.158770 |

In the first case the state occupies fewer sites almost exactly as each site gets wider. Its gap falls by about 10%. In the second case it shrinks even in proper units, and the gap rises. Agreement in flat space cannot choose the binding rule. Keeping the integrated strength fixed already builds in a response to stretch.

The first case improves for broader states. At the same lapse, the proper width ratio is 1.00833 at mass 0.2 and 1.00018 at mass 0.005. We tested $N=1,0.99,0.90,0.75$. Doubling the ring from 8,192 to 16,384 sites changed the reported state quantities by less than $5\times10^{-8}$ in relative terms. An independent position-space eigenvector check required residual norm below $10^{-9}$.

[Bound-state code](size.py) · [All masses and stretches](size.txt)

## 4. Can one local event advance the count and leave a record?

Use one already engaged chain with an adjacent supply. In each interval, advance a running balance by $m\int u\,dt$ using the **flat** scale recovered in section 2. The gate supplies the slowing once. Multiplying by the static lapse a second time would count the slowing twice. This balance is a proposed local progress variable. It never reads a wave's absolute phase.

On crossing a threshold $\lambda$, subtract it, keep the remainder, advance the count and take a whole free unit before releasing the previous holding. Return $1-d$ of the old unit and leave $d$ as permanent record. One unit represents $\hbar$. The crossing does both jobs by construction. Only $\lambda=1$ uses the C4/C5 nominal convention. Other thresholds are rivals. Zero retention is a control outside C3.

The [previous P1 supply](../commitment_cycle/supply.py) adds $\Delta t\log(B/F)$ to signed transport credit. Whole packets travel for one interval. This rule reads neither count nor retention. Offers stay fixed within each interval, with at most one renewal settled at its end. The code checks funding and accounts for stock, engagements, travel and record at every step.

For $B=6$, $H=2$, $m=0.2$, $\Delta t=1$, after 4,096 units of warmup we observed 65,536 model time units.

| Threshold | Record per renewal | Renewals | Record added | Net supply |
|---:|---:|---:|---:|---:|
| 0.5 | 1/32 | 19,612 | 612.875 | 613 |
| 1 | 1/16 | 9,806 | 612.875 | 613 |
| 2 | 1/8 | 4,903 | 612.875 | 613 |

**We deliberately kept the charge per unit of progress the same.** For accumulated progress $A$ and remaining balance $\phi$, the record change is
$\Delta R=(d/\lambda)(A+\phi_{\rm start}-\phi_{\rm end})$.
At fixed exposure, equal $d/\lambda$ gives the same leading draw, with an endpoint correction smaller than $d$ in each run. Feedback can change exposure. The exact agreement here belongs to this window. If $d$ were known independently, the record would directly reveal the count.

All three had 1,839 inward and 1,226 outward packets, with stock including travel up by 0.125. Timing differed. For example, the numbers of gaps lasting 23 units between inward dispatches were 309, 316 and 364. Halving and quartering the interval preserved the packet totals while changing the timing and the assumed travel duration. This gives a possible internal discriminator, with no claim that these packets are observable in nature.

Keeping $\lambda=1$ and varying only $d$ from zero to 1/8 moved the count from 9,830 to 9,783. For the middle row above, the largest count discrepancy against continuous ideal fractional accrual was 2.01 ticks. Reducing gate strength tenfold increased that to 7.48. A funded crossing and an accurate clock are separate checks.

[Crossing and supply code](record.py) · [Counts, balances and timing](record.txt)

## Decision for the next investigation

Prioritize a **readable clock**. Use two localized modes of one bound system and compare their relative phase through a specified local readout. Calibrate once in the flat case. Change the static availability and predict the period and proper width together, using the same binding rule. Compare with the rival calibrated to the same flat object. An independently adjustable threshold that can change the renewal count without affecting that readout must remain an explicit postulate.

For the gate, first determine which pool CO requires to be nearly fixed and bound its variation over a reading. If it varies enough to matter, test a physical limit on the total number of contacts processed per unit time. Require a mechanism for the limit, a regular count, and survival of the unequal-pool test above. Simply dividing each rate by $Q$ would reinstall the target share.

## Reproduction

Run from this directory with the adjacent commitment_cycle directory present. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Last digits can vary across builds.

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
set -eo pipefail
for s in gate beat size record; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~

