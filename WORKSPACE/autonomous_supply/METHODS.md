# Autonomous supply, retained progress and clock rates

[Plain-language findings](AUTONOMOUS_SUPPLY.md) · [Earlier model](../drain_and_pump/METHODS.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md)

## Scope

All calculations below are workspace tests. P1 gives a logarithmic net rate and proposes a quantum per hop. P3 gives the free share. C1 and C3 motivate withdrawal, release and a positive record debit. C2 supplies a rate once the free share is specified. C7 and P7a motivate asking whether passing requires a stock in motion. P6 charges travel and field energy. We have no derivation of a fixed extra record fee on every P1 transfer. The fee, count accumulation, link score, update order, transfer precision and boundary choices are explicit model assumptions.

One unit is one candidate quantum. All sources of spendable stock are present at initialization. No births, recycling of record, outside payments, prescribed arrival dates or replenished boundary sites are used. Previously held units replaced at renewal cancel from differences. No cost of an external meter is included. A fixed feed per link, if needed, is separate and unavailable for spending. Results at equal spendable stock need not compare equal total cost of building two networks.

## 1. Whole units in a finite network

[web.js](web.js) · [exact run log](web.txt)

Use a line, square or cubic box with nearest-neighbour edges and no exterior edges. Give every site 3.5 free and every edge zero initial score unless specified. Each nominal beat has four substeps in the main experiment. One substep per beat is a control. At each substep perform the following operations.

1. Deliver all shipments from the preceding substep.
2. On the first substep of a beat add $g(F)=F/(1+F)$ to the central clock's progress if it was below one. At one or more, require $F\ge1$, subtract one from progress, debit $\delta=0.5$ net and retain excess progress. A blocked clock waits at its current progress and retries next beat.
3. At every edge add $(k/s)\ln(F_i/F_j)$ to a signed score, where $s$ is the substep count and $k=0.25$ by default. A magnitude of at least one requests one unit in that direction. Requests use the same snapshot. Resolve competing requests by descending absolute score, then fixed edge order. A sender must remain positive. Only a successful dispatch subtracts a signed unit from the score. At most one shipment per edge per substep. There is no clipping. This is a local balance comparison with a digital counter on each edge, not a derivation of that counter's physical implementation.
4. For the fee test, the sender pays $1+c$ and only one travels. The extra $c$ becomes record. Check free plus airborne plus both types of record after every substep. Check the central ledger separately.

The saturating clock is the [previous response proxy](../drain_and_pump/METHODS.md). A burst can exceed the starting free stock. We therefore avoid identifying this run with the static fixed-denominator field comparison.

**First 600 beats.** The main cube sends 214 units inward and 14 outward at the centre. All are delivered by the sampled endpoint. Its central balance is $3.5+214-14-404/2=1.5$. There are 4,987 launches across the network. Zero conductance gives six renewals. At one substep per beat the line, sheet and cube give 134, 378 and 403 renewals. At four they give 134, 369 and 404. Twelve staggered initial score sets in $[-0.5,0.5)$ at four substeps give 406 to 408 cube renewals at the baseline conductance. The first synchronous burst is sensitive to preparation. The high renewal count survives staggering. These grid tests are deterministic, not population estimates.

**Finite bound.** In a closed network with total initial spendable stock $B$ and positive record debit, at most $B/\delta$ renewals are possible. Here every noncentral site retains a positive half-integer without a hop fee. The centre stays at or above 0.5 as well. Hence for $n$ places the tighter bound is $6n$. All 750 allowed renewals occur for the five-by-five-by-five cube, at beat 2,129 for one substep or 2,518 for four. The 62.5 still free at the end is distributed as 0.5 per place. The floor is specific to the chosen inputs and indivisible transfers.

**Why the bound is attained for one substep.** Consider the exact rule on a connected finite graph, positive uniform conductance, zero hop fee and no rounding. Once the last renewal has occurred, the clock eventually becomes ready and sees 0.5 forever, since any larger allowed balance could pay. It can neither send nor receive after that point. Suppose a neighbour of a permanently frozen 0.5 site has at least 1.5 infinitely often. The outward score toward the frozen site increases by at least $k\ln 3$ on each such occasion and never decreases. It must eventually request service. Another outward edge from that neighbour can grow no faster, because its destination has at least 0.5. Whenever a competing edge wins, it loses one unit of score relative to the frozen-site request. A reverse dispatch on a competing edge leaves its outward score at most zero. Only finitely many competing wins can therefore keep the frozen-site request from being served. Service would contradict the frozen balance. Every neighbour must eventually freeze too. Induction by distance exhausts the graph. This argument uses the arrival immediately before the sole clock check each step. The four-substep exhaustion result is numerical.

## 2. A permanent fee bounds delivery even on an infinite cubic network

This bound works for any schedule and does not require the logarithmic rate. Assume a fixed central clock, initial stock at most $S$ per site, no births or other releases and local loss $c>0$ paid by the sender per unit delivered one edge onward. Let $r$ be graph distance to the centre. Assign weight $w_r=(1+c)^{-r}$ to a free unit there. Count a unit in flight at its destination weight on dispatch.

For a shipment from $u$ to $v$, $w_v\le(1+c)w_u$. The change in total weighted spendable stock is therefore nonpositive. A central renewal reduces this stock by $\delta$. Consequently, on the infinite nearest-neighbour cubic lattice,

$$
N\delta\le S\sum_{x\in\mathbb Z^3}(1+c)^{-\|x\|_1}
=S\left(1+\frac{2}{c}\right)^3.
$$

The sum is the product of three convergent two-sided geometric series. For simultaneous updates sum the nonnegative incoming and outgoing amounts with these summable weights, assuming finite local activity and bounded stocks at each finite time. Each finite set of steps obeys the same bound. This also covers fractional loss proportional to delivered volume. It does not apply to a reusable moving stock, a cost paid just once when a link forms, or a fee that can approach zero without a positive lower bound.

For $S=3.5,\ \delta=0.5,\ c=1/8$ the upper bound is 34,391 renewals, not a forecast of the lifetime. The finite box run at this fee has 2,162 transfers, 270.25 in transfer record and 55.5 in renewal record after 600 beats. The program verifies the nonincrease of weighted stock plus central renewal record at each step. In fee runs the log's ceiling is the finite weighted bound alone. The unweighted stock bound can be tighter.

## 3. An infinite lossless example with smooth transfers and whole renewals

[green.js](green.js) · [integral checks](green.txt) · [smooth.js](smooth.js) · [finite comparisons](smooth.txt)

This is a **different transport rule**. Keep time discrete and the renewal whole, but let the P1 current move fractions on every beat, with no fee or additional flight delay. Use one synchronous update on the infinite cubic lattice starting uniformly at $S=3.5$. With $\Delta u_i=\sum_{j\sim i}(u_j-u_i)$, put

$$
F_i(t+1)=F_i(t)+k\Delta\ln F_i(t)-\delta b_t\,\mathbf 1_{i=0},
\qquad k=1/4,\quad \delta=1/2.
$$

Here $b_t$ is 0 or 1. The active clock adds $F_0(t)/S$ to progress and completes on reaching one subject to a whole unit available. The estimate below handles even $b_t=1$ on every beat. Each step uses old stocks. Changes can propagate at most one edge per step. At any finite time only finitely many sites have changed, and the sum of their deficits equals the record to date.

**Lower comparison.** Define $G(x)$ as the integral on $[-1,1]^3$ with normalized volume measure of

$$
\frac{\cos(\pi x\cdot y)}{4\sum_{i=1}^3\sin^2(\pi y_i/2)}.
$$

The singularity is integrable, bounded near zero by a constant times $1/|y|^2$. Applying $-\Delta$ cancels the denominator. The integral of the remaining cosine is one at the origin and zero elsewhere. Thus $-\Delta G=\mathbf 1_0$. Also $|G(x)|\le G(0)$. To see nonnegativity, insert the factor $\rho$ in the average cosine $p=\sum_i\cos(\pi y_i)/3$ in the denominator $6(1-\rho p)$. For $0<\rho<1$ expand geometrically. Every Fourier coefficient of every power of $p$ is nonnegative by multiplication of sums of exponentials with positive coefficients. As $\rho$ increases to one the integrands are dominated by twice the integrable zero-mass kernel for $\rho\ge 1/2$. This gives $G(x)\ge0$.

Set $L_i=S\exp[-(\delta/k)G(i)]$. This is fixed by the update with a debit on every beat. The certified bound $G(0)<0.31$ below gives $1.88<L_i\le S$. Throughout $[1.88,S]$ the update is increasing in each input. Its own derivative is $1-6k/F_i>0$ and each neighbour derivative is $k/F_j>0$. Even total outward flux is affordable, since each outward logarithm is bounded by $(F_i-1.88)/1.88$. Comparing to $L$ below and the constant no-debit solution $S$ above proves by induction

$$
1.88<L_i\le F_i(t)\le S.
$$

Hence every requested renewal is affordable, progress grows by more than half a unit each beat, and there is at least one renewal every two beats. The comparison profile is a proof device. The actual initial condition is uniform. No boundary site is maintained. The argument needs an infinite initial stock in total, nearest-neighbour fractional redistribution, and the stated coefficients. It does not prove unlimited service with indivisible shipments, or require fluctuations as the only possible supply mechanism.

**Integral certificate.** By evenness $G(0)$ is the integral on the unit cube. Subdivide each axis into $n$ intervals. In the first cell the denominator is at least $4|y|^2$ using $\sin(\pi u/2)\ge u$. Enclose the cell in the positive octant of the ball of radius $\sqrt3/n$. Its contribution is at most $\pi\sqrt3/(8n)<1/n$. On every other cell bound the integrand above at its lower corner. Bound each sine there below by $\sin(1.5u)\ge1.5u-9u^3/16$. The last inequality follows by integrating the elementary cosine bound. The script uses integer arithmetic to round each rational upper contribution up to a billionth. For $n=64$ the total is at most 0.309183780. The separate midpoint calculation at 128 gives about 0.25219 and is not used for the proof.

**Finite check.** Reflecting boxes with side lengths 25 and 49 both deliver 569 renewals in 800 beats. The code groups equivalent sites under coordinate reflections and permutations, counts all six individual neighbour directions and checks the mass with the correct multiplicity on every step. This tests the calculation over a finite window. It gives no infinite-time conclusion for finite boxes.

## 4. A neighbour retains a difference before its next renewal

[pair.js](pair.js) · [beat traces and scans](pair.txt)

Take two active clocks on adjacent places. Use the whole-unit rule with one substep, $k=0.5$, sender fee 0.125 and debit 0.5. Both clocks calculate progress before the link updates. The left clock starts at 0.05 or 0.88. The initial free pair is (4.5, 1.5). The right clock advances at one quarter of the left nominal rate. All amounts are charged locally. The unfinished clock progress and signed transfer score are state variables already present in this model. Their physical implementation and the cost of keeping the relation in existence remain open.

For the fixed-denominator comparison use $F/5$ and initial right progress 0.125. This extends the algebra of the static comparison to a varying supply as a test. It does not identify a dynamic field with the static solution. The left clock renewing later enables an earlier dispatch. The shipment arrives at beat 3 or 4. The right clock therefore sees 2.5 instead of 1.5 on exactly one of the first seven beats. Its advantage is $(2.5-1.5)/(4\cdot5)=0.05$.

At the end of beat 7 both histories have free balances (1.375, 2.5), four left renewals, zero right renewals, 2 units in renewal record, 0.125 in transfer record and no cargo in transit. Total 6. Right progress is 0.90 or 0.85. The next update is solely a function of right progress and its local free stock. It adds 0.125 before any further link decision. The receiver renews on beat 8 or 9. Replacing the two right progress values by the same value would force the same beat-8 decision. For example, setting both to 0.85 makes both wait. The link score and left progress still differ, so this is a local sufficiency argument, not equality of the entire physical state.

For the earlier saturating response $g(F)$ use initial right progress 0.175. The match is now after beat 4, with free balances (1.875, 2.5), counts (3, 0) and no flight. Progress is 0.832143 or 0.803571. Both next receive $g(2.5)/4=5/28$. Renewals occur on beat 5 or 6. Setting conductance to zero removes both examples' first-renewal differences. A zero in the log for a first renewal means none by beat 10.

For 1,000 equally spaced midpoint preparations of the right progress, the first renewal times as observed through beat 10 differ in 381 fixed-denominator pairs and 100 saturating pairs. These counts include cases outside the matched examples. They are setting-dependent and do not estimate the probability of identifying a neighbour. Rounding the right progress to a multiple of 1/32 erases the saturating example's one-beat advantage. The fixed-denominator example survives all five tested resolutions. Larger fees can destroy the balance match. All comparisons concern distinct initial conditions. There is no modeled quantum readout or C8 channel, and no inference that an unresolved C10 alternative already has a definite outcome.

## 5. Synchrony and taking turns

Use the two-site model with the saturating response, 4.5 units each, zero transfer fee, debit 1/16 and 48 beats. Use all 240 ordered pairs of distinct midpoints of 16 equal phase intervals. Gap means the shorter circular distance in progress. The initial mean is 0.266667. Compare matched renewal indicators on every one of the final 16 beats and strict alternation among nonempty beats, excluding simultaneous renewals from alternation. All the main final windows have at least one free unit per side on every check.

| Conductance | Pairs with a transfer | Final mean gap | Matched final window | Alternating |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0.258846 | 6 | 0 |
| 0.25 | 0 | 0.258846 | 6 | 0 |
| 2 | 46 | 0.230308 | 6 | 0 |
| 4 | 128 | 0.251183 | 6 | 0 |
| 8 | 190 | 0.274674 | 6 | 0 |

The table uses equal nominal rates. A 1% detuning is in the log. For a separate near-half-rate control, start with 1.0625 each and debit 1/1024. Both zero and 2 conductance produce 60 alternating windows with no launch. Matching renewal indicators does not establish equal internal phases. Large conductances stress the one-launch-per-edge limit and may accumulate backlog. These short experiments neither establish nor exclude long-run locking.

## 6. What the clock comparison tests

In the static identification in §2, step 3 of the appendix, the nominal rate multiplier is $F/P_\infty=e^{-U}$. Extending that linear free-share reading to a time series at fixed reference, its mean is exactly $\langle F\rangle/P_\infty$. At equal arithmetic mean stock there is no extra rate penalty from the fluctuations alone, assuming no funding stalls and the same sampling weights. For finite runs, progress carried over can still change the integer count by a beat.

P1 instead compares logs. At fixed mean log stock, the mean linear rate is at least the geometric-mean rate, with strict inequality for nonconstant stock. In the larger smooth box the central mean over beats 401 to 800 is 0.70800584 of the reference. The geometric-mean rate is 0.70598313. Treating the time-averaged logarithm as the full clock reading would miss this difference. The size of the observed slowdown comes mainly from a lower average stock in this example.

In the saturating model, $g$ is strictly concave. In the 600-beat cube, mean sampled gain is 0.674882 and gain at the same steady mean is 0.702676. This is a comparison of passive gains, separate from actual successful renewals. The two response laws answer different questions. Neither run independently derives a metric, a redshift law for physical clocks, or the conversion from local supply into $h$ in a changing field.

## Reproduction

Use a modern JavaScript runtime with BigInt. Each program is standalone, writes its log to standard output and needs no packages. With Node.js and a POSIX shell run `sh verify.sh` in this directory. The [wrapper](verify.sh) compares all four logs. The calculations and repeat comparisons were run directly in V8. The shell wrapper itself was not executed. Floating-point last digits can depend on runtime. The integral certificate uses integer operations.

[Return to the findings](AUTONOMOUS_SUPPLY.md)
