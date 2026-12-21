# What can a commitment tell the field?

21 December 2026 · [Previous investigation](../flow_summaries/FLOW_SUMMARIES.md) · [Design note](DESIGN.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

Four mathematical tests of proposed mechanisms. No experimental data. Existing CO rules, grades and falsifiers remain unchanged.

**The strongest distinction is between how much activity occurs and what has established its location.** The amount retained per renewal times the renewal rate gives a positive draw in a resting example. An unresolved renewal does not automatically supply a readable address. Even an observer unable to distinguish left from right could sometimes detect how that address was assigned.

A second distinction concerns finite supply. A process can use only fair choices among a finite number of participants at each step and still require an unbounded number of steps in principle. This matters if CO's logarithm is meant to be exact.

![The effect of clock feedback on the midpoint field and of finite competition on flow](checks.svg)

## 1. Can commitment supply the positive source?

[Static and local calculations](source.py) · [Results](source.txt) · [Alternating inputs](switching.py) · [Results](switching.txt)

### What CO already says

C3 retains a positive amount per renewal. C2 gives a rate. P6 connects draw to the field. The [classical source](../../PHYSICS/SPACE_AND_GRAVITY.md) uses the state conditioned on engagements whose news can have arrived. C10 and [the matter note](../../PHYSICS/MATTER.md) say that ordinary renewal dents do not resolve a path or act back on an unresolved particle. The source of a still-split state is left open. A renewal and a resolving engagement play different roles.

The previous signed wave model flipped its static field on reversing the overall sign of the wave. The first test here replaces that signed source with **the rate of new retention**, measured in quanta per model time. The total ever retained would keep growing even at constant mass. This calculation treats only the rest contribution, with no claim about travel, pressure, radiation or a complete conserved stress tensor.

### A positive scalar test

Use a cube with 31 interior sites per side, boundary free supply fixed to one in normalized units, two possible source sites six links apart, and a probe halfway between them. Set unit conductance, $F$ to the free fraction and $U=-\ln F$. The static P1 equation for deficit is

$$
L U = d,\qquad L U_i = \sum_{j\sim i}(U_i-U_j).
$$

The nominal draw $q_i$ includes the retained amount per renewal and the unslowed renewal rate. Compare prescribed $d_i=q_i$ with the trial clock feedback $d_i=q_i\exp(-U_i)$. The second calculation extends the static clock identification into the source region. The use of this formula for a split source below is a stress test. CO excludes feeding a particle its own unresolved dents.

The scalar equation and boundary conditions are supplied. A positive sink produces a positive deficit relative to this boundary. That recovers a needed sign in an existing equation. It does not derive the gravitational coupling or the field equation from the primitives.

- **Overall sign.** Reversing all amplitudes leaves every squared weight, draw and deficit unchanged.
- **Relative sign.** Two paths with equal weights have identical pre-meeting source inputs for either relative sign. A balanced recombination directs the wave entirely to one output or the other. A subsequent resolved source can follow that result. The wave was kept coherent by assumption up to the meeting.
- **Two resolved sources.** With nominal draw 0.2 at each site, the total actual draw with feedback is 99.834% of two isolated single-source draws at the same nominal strength. The other source slows each clock slightly. No parameter was refitted.

### The midpoint test

Compare one source of nominal strength $q$ on either side with two sources of strength $q/2$ each. At fixed actual total draw the midpoint responds identically. With feedback, concentrating the draw slows the active clock more. Dividing it leaves a larger actual combined draw. The percentages below concern $U$, a scalar potential proxy. Opposite forces could cancel at the midpoint even with a large potential.

| Total nominal draw | Actual, concentrated | Actual, divided | Extra midpoint deficit when divided |
|---:|---:|---:|---:|
| 0.001 | 0.00099975 | 0.00099987 | 0.012% |
| 0.05 | 0.049391 | 0.049681 | 0.589% |
| 0.2 | 0.190750 | 0.195042 | 2.250% |
| 0.5 | 0.447434 | 0.470616 | 5.181% |

There is a direct check. Write $a$ for the response of a site to its own unit draw and $b$ for the response at the other site. Here $a=0.248257$ and $b=0.009129$. The total actual draw $D$ solves $D=q\exp(-cD)$ with $c=a$ for concentration and $c=(a+b)/2$ for division. Since $a>b$, division increases $D$ for every positive $q$ in this model. The relative excess approaches $q(a-b)/2$ at weak strength. An independent scalar root solve agrees with the two-site solution. Three equidistant probes give the same relative effect with decreasing absolute size. The numerical values depend on the mesh and the source size.

### Which information can the field use?

There is nothing contradictory about two physically different resolved configurations producing different fields. Trouble arises if unresolved marks make **two ways to prepare the same local quantum state** distinguishable. Use the [previous preparation test](../last_unit/LAST_UNIT.md) and assume two location draws from the same unchanged pure component. Assign each draw half the nominal rate in a common time window, then solve for the field of that distribution.

| Preparation of the same local state | Both draws on one side | Draws divided |
|---|---:|---:|
| Equal mix of definite left and definite right | 100% | 0% |
| Equal mix of plus and minus superpositions | 50% | 50% |

At $q=0.2$ the predicted mean midpoint gap is half of 2.250%, or **1.125%**. With fixed rates the mean gap vanishes, yet an off-center probe sees a factor of two between the variances. Making the address unavailable as a direct label is insufficient if it can be read indirectly. If a distant basis choice on an entangled partner could select these ensembles and the local output were accessible before any message, this would conflict with [no-signalling](https://arxiv.org/abs/quant-ph/0102125). The test excludes that package of assumptions. It is not a prediction of signalling by CO.

The ordering matters. Solving each single-location draw separately and then averaging removes the midpoint gap. Computing a nonlinear field from their shared distribution gives the gap above. Neither prescription follows just from a positive record.

**Control using only available information.** Feed the common local density matrix to the calculation and update it only on an actual local measurement outcome. For an illustrative two-outcome measurement, the two diagonal operators have entries $\sqrt{(1\pm\eta)/2}$ and $\sqrt{(1\mp\eta)/2}$. Both preparations give identical probabilities and conditional fields for every tested strength. At zero strength the two outcomes give the same field. At full strength the address is resolved. For a coherent plus input the remaining contrast is $\sqrt{1-\eta^2}$, so bias 0.8 leaves 60% contrast. This is the ordinary [which-path tradeoff](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154). The calculation supplies the measurement. It does not explain C8's threshold or how a field could be read without additional disturbance. The balance between coherence and source information has to be checked for the full apparatus.

### Does the result survive a change of timing?

On a smaller cube, evolve the normalized stock by $\dot F=L U-d$. The discrete update exchanges equal and opposite amounts across each interior link. Fixed boundaries can replenish supply. Closing the box makes the summed transport zero, so the continued draw reduces total available stock. With no external supply the stock loss after 120 time units equaled the accumulated 22.80445 model units of draw. No positive stationary draw can persist indefinitely in this closed test.

In a follow-up, alternate a prescribed nominal rate of 0.2 between two resolved sites, keeping total nominal activity fixed. After settling into a periodic cycle, compare the average midpoint deficit against leaving the source at one site. On this 13-site-per-side grid the simultaneous equal split gives a 2.178% excess.

| Time per side in model units | Midpoint excess |
|---:|---:|
| 0.1 | 2.127% |
| 1 | 1.134% |
| 10 | 0.213% |
| 100 | 0.022% |

Halving the integration step from 0.025 to 0.0125 changed the entries by less than 0.005 percentage points. Fast switching resembles a shared draw. Slow switching lets each site approach its own steady state. This tests response time with prescribed inputs. It supplies neither the mechanism that transfers matter between sites nor relativistic signal propagation. The [local conservation problem](../physical_record/PHYSICAL_RECORD.md) remains open.

## 2. Does finite possibility force the competition rule?

[Calculation](competition.py) · [Results](competition.txt)

**No.** For an integer amount $n$, protect one unit and let each of the other $n-1$ propose a move at unit rate. Accept every proposal and the rate is $n-1$. Admit only one of the $n-1$ uniformly at each attempt and the total rate is one for $n>1$. Both conserve stock, treat movable units alike and preserve the last unit. They disagree even on the direction odds at 4–2, giving 75% versus 50% for the richer end to send first. Finiteness, a relationship and exchange symmetry do not select the logarithm.

### What is impossible for a finite rational rule?

The [previous sender model](../two_places/TWO_PLACES.md) requires $u(3)/u(2)=\ln(3)/\ln(2)$. This ratio cannot equal a fraction $r/s$ of positive integers, because it would give $3^s=2^r$.

A bounded tree of fair choices among finite sets has rational outcome probabilities. Even allowing arbitrarily many retries with a fixed finite set of internal states and rational transition probabilities, an absorbing trial with finite mean duration gives rational success probability and rational expected duration. Both solve finite linear systems with rational coefficients, using the transient matrix $I-Q$. Rates obtained from these quantities in a common clock unit have rational ratios. Thus this class cannot exactly match both target rates. One shared change of time units cannot repair the discrepancy.

The restriction concerns the candidate mechanism, not everything CO could do. Finite stock need not imply finite memory, rational rates or discrete durations. The four-unit equilibrium fraction $\ln 3/(\ln 3+2\ln 2)$ is also irrational. The 4–2 first-direction odds alone are rational and would miss this distinction.

### A discrete construction that reaches the logarithm

The previous example used a continuously varying competitor. Replace that with the following trial, designed knowing the target.

1. Each of the $n-1$ movable units proposes at unit rate. Give the proposer a fresh random rank $j$ from 1 through $n-1$. Compare it with the $j-1$ ahead of it and the protected unit.
2. Draw uniformly from these $j+1$ participants. Drawing the protected one means repeat. Any other draw ends this part. If a rival won, reject.
3. If the proposer won on draw $k$, choose one of the $k$ draw positions uniformly. Accept only if the last position was chosen. On acceptance transfer one whole unit.

Each position $j$ receives one attempt per unit time on average. Winning on draw $k$ has probability $(j+1)^{-k}$. The last step contributes $1/k$. Thus

$$
u(n)=\sum_{j=1}^{n-1}\sum_{k=1}^{\infty}\frac{1}{k(j+1)^k}
=\sum_{j=1}^{n-1}\ln\frac{j+1}{j}=\ln n.
$$

The mean number of draws to the first unprotected participant is $(j+1)/j$, at most two. There is no finite upper limit. Tracking $k$ for the final lottery goes beyond the finite-state class above. The simulation ran 400,000 proposals at each of four supplies using discrete draws and checked the resulting rates against the identity.

**Why this is still a choice.** Remove the last lottery and the rate becomes the harmonic sum $1+1/2+\cdots+1/(n-1)$. The same sum arises by repeatedly picking a uniformly smaller positive amount until reaching one and counting the steps. If, within this particular retry design, the final acceptance depends only on $k$, matching all ranks requires the coefficients $1/k$. Indeed the generating series must agree with $-\ln(1-z)$ at $z=1/(j+1)$ for every $j$. These points accumulate at zero, fixing the power series. That identifies exactly what an independent physical explanation would need to supply. A bounded range of $j$ alone does not fix the series.

### How far can a bounded rule go?

Reject an unfinished proposal after $B$ draws. At rank $j$ the missing rate is bounded above by $1/[(B+1)j(j+1)^B]$ by summing the geometric tail. Test the previous predictions without changing any parameters.

| Limit | Net flow at 4–2 divided by net flow at 2–1 | Richer end sends first at 4–2 | Time at 2–2 with four units |
|---|---:|---:|---:|
| 2 | 1.072223 | 67.450% | 44.785% |
| 4 | 1.013871 | 66.820% | 44.330% |
| 8 | 1.000561 | 66.673% | 44.216% |
| 16 | 1.00000123 | 66.667% | 44.211% |
| Unlimited | 1 | 66.667% | 44.211% |

**The clock is consequential.** Above, each complete trial is an internal decision at one proposal time. If each draw takes one time unit and a position must finish before starting again, its throughput for fixed supplies drops by the factor $j/(j+1)$. Even ignoring the final lottery's duration, the ratio in the second column becomes 1.402506 in the unlimited case. This comparison holds supplies fixed while timing the attempts. Dynamic invalidation of unfinished attempts requires another rule. A discrete construction can approximate P1 extremely well and still fail as a physical exchange law if the time accounting changes.

## 3. What survives irregular loops, asynchronous motion and a changing web?

[Calculation](routes.py) · [Results](routes.txt)

Keep the previous traveling units moving forward, with equal numbers in both directions and no waiting or reversal. Now give each physical relation an integer traversal time. A long link needs at least one traveler somewhere along it throughout each interval. The search enumerates integer starting positions around the full trip and tests every interval of a period. Times are identical in both directions. This is a coverage test. The held fractions and dynamic P1 currents at unequal sites are not solved here.

| Travel times around a circuit | Minimum moving units |
|---|---:|
| 1, 1, 1 | 6 |
| 1, 1, 2 | 4 |
| 1, 1, 1, 1 | 4 |
| 1, 1, 1, 2 | 8 |
| 1, 1, 1, 3 | 6 |

Three links can require fewer units than four. Even the same graph can change its requirement. Two triangles touching at one place need 12 units if arrivals continue on their own triangles. Route them through the junction as a single six-link circuit and six units suffice. Both routings were supplied.

**Timing.** In the lean square, give each traveler an independent initial delay uniform over an interval of width $h$ up to one traversal time. For two successive travelers the gap is the positive part of their delay difference. Its mean is $h/6$. A spread of 10% therefore leaves 1.67% of the total link time uncovered on average. A common shift leaves no holes. For a different trial, independent exponential crossing times give independent uniform link positions in equilibrium. Four travelers cover all four links simultaneously just $4!/4^4=9.375\%$ of the time. Continuous coverage is a stronger requirement.

**Change of membership.** Lengthen a four-link circuit by inserting a fifth link, keeping the original four travelers and their directions. In the next full period nine of 25 link intervals are empty. Four units cannot cover five links even with optimal timing. Restoring uninterrupted coverage and balanced directional traffic in this particular equal-duration five-link model requires ten units. A network allowed to reroute, hold, or reverse could behave differently.

The earlier even-loop advantage survives for a synchronized, equal-time circuit. The broader result is that routing and timing can determine whether a given stock sustains a network. Any proposed coordination mechanism must account for its own cost.

## 4. Where does a two-number summary fail?

[Calculation](extremes.py) · [Results and mixture weights](extremes.txt) · [Original comparison](../flow_summaries/FLOW_SUMMARIES.md)

Keep the three earlier 32-unit processes and their two slowest imbalance patterns. At the initial instant compare the RMS error under equilibrium weights with the same calculation giving all 31 possible splits equal weight. Each RMS is divided by the RMS of the exact initial imbalance under the corresponding weights.

| Rule | Equilibrium weights | Equal weights | Absolute error at 31–1 |
|---|---:|---:|---:|
| Sender only | 0.448% | 2.392% | 0.702 units |
| Equal weight per split | 0.459% | 0.459% | 0.097 units |
| Equal weight per mobile assignment | 0.096% | 3.867% | 1.053 units |

The last model assigns a probability below one in a billion to the particular split 1–31 at equilibrium. Its small average error says little about that split. The largest initial absolute error occurs at the endpoints for all three rules. Errors need not grow monotonically with imbalance.

**A harder comparison.** Remove the obvious initial error by matching the exact initial mean as well as both retained averages. Use linear programming to find starting mixtures that maximize the difference in initial rates of change. Reflection lets us choose one mixture and its mirror, so both begin at mean 16–16. With the sender rule, put approximately 20.895%, 24.825%, 19.826% and 34.455% of preparations at A amounts 1, 6, 20 and 30. Reverse A and B for the other mixture. The code uses unrounded weights.

The summary predicts identical means at all times. The full sender equations initially separate at 0.09443 units per model time. The mean gap reaches about **0.01612 units** near time 0.52 and falls to 0.00032 by time five. The other two models have gaps near 0.00588 and 0.01783 at their respective early peaks using their own optimized preparations. These differences are small. The useful observation is where to look for them. Prepare unusual mixtures and measure the early change before the faster patterns decay.

## Research decision

Prioritize two further checks. First, keep a single physically specified record of engagements and test local conservation while the information travels to a probe. The midpoint diagnostic is sensitive to when nonlinear feedback is applied. Second, make the proposals consume explicit local time and test whether the final lottery can follow from a permitted interaction. Keep the earlier 2–1, 4–2 and equilibrium targets fixed. No present result identifies a laboratory unit of free possibility or provides independent experimental confirmation.

## Reproduce

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Keep the sibling [exchange code](../two_places/exchange.py) in place. From this directory run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in source switching competition routes extremes; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure calculation](figure.py) · [Graph](checks.svg)
