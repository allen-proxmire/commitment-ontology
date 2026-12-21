# Which relationships hold, and what can they remember?

21 December 2026 · [Test plan](DESIGN.md) · [Previous investigation](../pair_exchange/PAIR_EXCHANGE.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**The surrounding web changes the answer.** On a narrow network the previous pair can have a preferred separation. Opening up the surrounding routes moves that separation farther away. In an unrestricted cubic web at the reference strength, the upper energy keeps falling as the ends move apart. The electric cost alone still rises. It rises too slowly to win against the other contribution in this model.

**Counting gives a candidate explanation for the shape of P1.** Set aside one unit for the crossing and count possible orders of the remaining contributions. The ratio of the two counts is exactly the ratio of the two supplies. Their difference in binary information capacity gives the logarithm. A physical rule linking that capacity to the number of moves per unit time is still needed.

These are four separate theoretical tests. No experimental data or changes to CO's rules, grades or falsifiers. The additional assumptions about networks, time, carriers and readout are part of the tests.

## 1. Let the surrounding network choose the routes

![Energy minima in channels of increasing width and in an unrestricted cubic network](width.svg)

### From electric flux to work

Use the same quadratic electric cost as the [neutral pair](../pair_exchange/pair.py). Give every undirected edge unit cost coefficient. Inject one unit of signed flux at one site and remove it at another, with zero net injection elsewhere. Minimize the sum of squared edge fluxes. A multiplier at each vertex gives the minimizing flux as a potential difference across its edge. The graph Laplacian times this potential is the injection vector. Multiplying by the potential and summing shows that the minimized cost equals the terminal potential difference. Call this dimensionless cost $C(n)$ at axis separation $n$ hops. This is the effective resistance calculation. No global field width was specified.

For the electric part the sites are static sources. For the **combined** comparison retain the previous six-state kinetic matrix $K$, charge-square projector $R$ and pair sector. Use

$$
H_n=K/n+g C(n)R,\qquad g_0=2\pi/137.
$$

Subtract the lowest eigenvalue of the full six-state matrix from each of the two pair energies at every separation. The upper state means the higher of these two energies. A positive energy change on moving apart favors contraction on that branch. This procedure eliminates the previous global area exponent but retains the trial inverse-distance kinetic scale. We have not derived the two-state matter step between widely separated sites by eliminating the intervening matter modes. The field calculation and the two-state estimate have different levels of support. The normalization of $g_0$ is the [previous illustrative choice](../pair_exchange/PAIR_EXCHANGE.md).

| Available routes | Upper-state minimum in the 1–512 hop scan |
|---|---:|
| Single line | 6 |
| Unrestricted square plane | 82 |
| Channel with 4 by 4 cross section | 24 |
| 8 by 8 | 47 |
| 16 by 16 | 89 |
| 32 by 32 | 169 |
| Unrestricted cubic network | Decreases throughout, with an all-distance bound below |

Channel sides wrap periodically. Each channel is infinite along its axis. Increasing the transverse size changes no local cost coefficient. The upward turn can be created by a finite transverse boundary. It does not establish binding on an open web. These are static energy comparisons. The pair could also leave the upper state.

### Calculation and all-distance check

For each transverse wave vector $k$ define

$$
\alpha=2\operatorname{asinh}\sqrt{\sum_i \sin^2(k_i/2)}.
$$

The transformed longitudinal Laplacian has diagonal $2\cosh\alpha$ and nearest off-diagonals $-1$. Its decaying response to a point source is $e^{-\alpha |x|}/(2\sinh\alpha)$, verified by substitution at and away from the source. Opposite injections then give

$$
C(n)=\left\langle\frac{1-e^{-n\alpha}}{\sinh\alpha}\right\rangle,\qquad
C(n+1)-C(n)=\left\langle\frac{2e^{-n\alpha}}{1+e^\alpha}\right\rangle.
$$

The zero mode contributes $n$ and 1 respectively. Average uniformly over transverse frequencies, continuously on the open lattice and discretely in a channel. With width $w$ the zero mode alone contributes $n/w^2$, so **every finite channel eventually pays a linear cost**. On the open plane the small-frequency integral grows logarithmically. In the open cubic case, an extra radial factor makes the small-frequency integral finite even as $n$ diverges.

Here is a direct bound on the combined answer. With two transverse directions and $|k_i|\le\pi$, the sine chord bound and concavity of asinh give $\alpha\ge c |k|$, with $c=\sqrt{2}\operatorname{asinh}(\sqrt{2})/\pi$. Bounding the second integrand by $e^{-nc|k|}$ and extending the integration domain to the plane gives

$$
0<\Delta C\le \frac{1}{2\pi c^2 n^2},\qquad n(n+1)\Delta C\le 1.195604.
$$

Interpolate linearly between consecutive coefficients of $K$ and $R$. The previous [zero-field trial state](../pair_exchange/geometry.py) has mean $K=-1$ and $R=0$. Thus the instantaneous vacuum has mean $K\le-1$, whereas every pair state has mean $K\ge-1/2$. The difference in mean $R$ is at most 1. For either ordered pair energy relative to the vacuum, the change in one step is bounded above by

$$
\frac{-1/2+1.195604g}{n(n+1)}.
$$

This follows by integrating the eigenvalue derivatives along the interpolation, using the same bounds at any degeneracy. At $g_0$ the positive contribution to the numerator is at most 0.05484. **Both excess energies fall at every positive integer separation.** This sufficient bound holds for $g<0.4181$. It makes no general exclusion at strong coupling. At $g=2$ the upper energy still decreased in the scan, while at $g=8$ it rose over the final step.

### Stretching one link is a different experiment

Keep the two sites adjacent and change just their direct edge coefficient from 1 to $L$, with the alternate routes unchanged. Initially $C(1)=1/d$ in $d$ dimensions. This follows by summing the identical axis contributions $(1-\cos k_i)/\sum_j(1-\cos k_j)$ in Fourier space. The conductance of the alternative routes is therefore $d-1$. Putting the direct path in parallel gives

$$
C_{\rm edge}(L)=\frac{L}{1+(d-1)L},\qquad C_{\rm edge}'(L)=\frac{1}{[1+(d-1)L]^2}.
$$

On the cubic web at $L=1$ one third of the flux uses the direct bond. Increasing only that bond's cost has one ninth of the marginal effect found on an isolated link. With the same $K/L$ trial, the derivative of the excess energy is at most $-1/(2L^2)+g/(1+2L)^2$, strictly negative for every finite $L>0$ if $g\le2$. Neighboring routes can defeat the isolated-link pull even without changing the number of hops between the ends.

The code compares transverse quadratures at orders 96 and 180 at five distances, with largest discrepancy below $3.1\times10^{-11}$. Separate finite periodic graph solves check conservation, the flux energy, spectral calculation and single-edge formula including the finite-size correction. The open network excludes transverse dynamics, screening matter, rearrangement of the web and a cost for maintaining the alternate routes.

[Network calculation](network.py) · [Output](network.txt)

## 2. Why do binomial coefficients appear in P1?

### Count the possibilities at the same crossing

At a split $A,B$ with both positive integers, take one unit out for transit and let $m=A+B-1$. Imagine $m$ ordered slots giving the left or right origin of each remaining contribution. These could be ordered histories. They need no individual names for units. They do need distinguishable positions in the order.

| Direction under consideration | Left and right counts left behind | Number of orders |
|---|---|---:|
| Left sends | $A-1,B$ | $W_L=\binom{m}{A-1}$ |
| Right sends | $A,B-1$ | $W_R=\binom{m}{A}$ |

A transfer and its reverse at the neighboring split leave the **same** remaining counts during the crossing. Thus the count belongs to the boundary between splits. To compare the two directions at today's split, change one right symbol to left. There are $B$ choices in each left-send word and $A$ inverse choices in each right-send word. Counting these pairs in both directions gives

$$
B W_L=A W_R,\qquad \frac{W_L}{W_R}=\frac{A}{B}.
$$

At 4–2, the two choices leave 3–2 or 4–1. There are ten orders versus five. At 2–1 there are two versus one. At 8–4 there are 330 versus 165. Counting the *difference* gives 5, 1 and 165 respectively. Counting the *ratio* gives 2 in all three cases.

### Where the logarithm comes from

Suppose the capacity of an ordered set is how many independent yes-or-no choices can fit in it. For $b$ independent copies with $W$ alternatives per copy, use the largest integer $k$ for which $2^k\le W^b$. This is an exact integer test with no P1 flow in it. Divide by $b$ and take the limit. The capacity per copy is $\log_2 W$. Equivalently a monotone capacity that adds for independent products and assigns one bit to two alternatives must lie between $k/b$ and $(k+1)/b$ for every $b$.

Therefore the **difference in capacity** is $\log_2(A/B)$. Converting the base rescales one common conductance. This recovers the [previous boundary weights](../pair_exchange/PAIR_EXCHANGE.md) by a different argument. To get an actual flow, add the assumption that the opportunity to transfer is proportional to this capacity with the same conversion per step on both sides. That assumption still needs a mechanism. Capacity measures available distinctions. It does not say that any record was actually made, or that the system uses its alternatives at that rate.

| Independent copies | Capacity difference at 2–1, 4–2 and 8–4 | At 5–1 | Worst absolute error in bits, totals through 64 |
|---:|---:|---:|---:|
| 1 | 1 | 2 | 0.97728 |
| 4 | 1 | 2.25 | 0.24793 |
| 16 | 1 | 2.3125 | 0.06043 |
| 256 | 1 | 2.32031 | 0.00381 |
| 1,024 | 1 | 2.32129 | 0.000902 |
| Limit | 1 | 2.32193 | 0 |

The two rounding errors enter with opposite signs, so the difference is within $1/b$ bit. The doubling tests are exact even for a single block. A 5–1 test can distinguish those finite versions. The program checks all ordered binary strings up to length 12, all positive splits through total 64, and the actual reversible direction-mixing matrices through total 17. In the latter, the transmission probability of a facing port is $k/(16b)$. With equally mixed directions the net drift is the capacity difference divided by 32. The scale is a test choice. The [earlier waiting-history effect](../pair_exchange/flow.py) remains relevant.

### Three ways this explanation could fail

1. **No order is available.** Completely indistinguishable counts with no order have one arrangement per direction. Both capacities vanish. Conversely, if all the arrangements count as lasting internal states of each stock split, the splits need no longer be equally weighted. For example, labeling the $M-2$ mobile allocations gives 37.5% at 3–3 instead of 20% under uniform splits. Keeping the same symmetric boundary fluxes but dividing by those stationary weights changes the 5–1 to 4–2 drift ratio by a factor of four. Crossing alternatives and equilibrium occupations are distinct assumptions.
2. **Processing takes time.** Serial access to all $m$ symbols at one symbol per passage gives 0.5, 0.2 and 0.0909 excess bits per passage for 2–1, 4–2 and 8–4. Fixed capacity per decision is then consistent with unequal physical rates. The two halves of a subdivided 8–4–2 comparison would pass $1/11$ and $1/5$ in these units. The middle amount could not stay at 4. A common clock cost, parallel processing, or a compensating conductance needs justification.
3. **Regrouping changes the available histories.** Two windows of four symbols, each constrained to two from each end, give $6^2=36$ arrangements. Pooling them and retaining only the combined counts gives 70. The extra 0.959 bits come from newly allowed intermediate imbalances. Additivity applies when the two constraints survive. It cannot silently replace physical subdivision by unconstrained pooling.

**Decision.** There is an independent counting reason for the exact ratio and a conditional reason for the logarithm. Turning that result into P1 requires identifying real ordered alternatives and their common physical time cost. The unequal-ratio and subdivision tests should be retained.

[Integer enumeration and reversible gates](orders.py) · [Output](orders.txt)

## 3. Can one moving unit pay for its own continuation?

Take a crossing to last one slot. If a traveler becomes unavailable for another $h$ whole slots on arrival, one traveler can cover at most one of any $1+h$ successive slots. Continuous occupancy therefore requires at least $1+h$ reusable units before paying any costs. Staggering $1+h$ travelers in rotation suffices for coverage alone when their initial positions can be chosen. Each reverses direction on its next trip. A single traveler fails with any positive turnaround gap unless a hold itself qualifies as feeding the link. C7 and P7a motivate testing the stricter in-motion reading.

### The payment test

Reuse the [earlier masses and per-flight endpoint demands](../link_cycle/packets.py) in a discrete scheduling comparison. The left and right endpoint activities cost $0.01\sqrt{17}$ and $0.01\sqrt{257}$ per slot. We remove the previous bundled light allowance. Each actual crossing costs its sender 0.02 for travel and its receiver 0.01 for a distinct acceptance and redirection operation. This last charge is a trial extra task, including at the final accepted arrival. It must be removed if it is already part of the endpoint draw. An additional packet pays the same rates and remains available at its destination after the hold. The demand schedule is prescribed. Changing the traffic would change the mechanical recoil in a coupled model.

All units come from the starting stock. A sender must have the entire departing unit plus its charges. Each end must also have enough free stock to prepay its own activity and incoming fees. Old holds are released after that slot's spending. At least one packet crosses every slot, with at most two allowed in the cargo comparison. The search tries every valid sequence with or without a second packet. No credits are borrowed from a later arrival. Failed partial slots have no charge in this completed-slot comparison.

| Starting amounts | Immediate reuse | One slot held | Two slots held | Three slots held |
|---|---:|---:|---:|---:|
| 2 and 2 | 11 | 5 | 2 | 2 |
| 1.5 and 2.5 | 8 | 8 | 2 | 2 |
| 2.5 and 1.5 | 8 | 8 | 2 | 2 |
| 3 and 3 | 17 | 17 | 11 | 5 |
| 4 and 4 | 28 | 22 | 17 | 17 |

The entries are maximum completed slots of uninterrupted coverage. Allowing the extra packet improved none of the 507 grid cases with starts from 1 through 4 at quarter-unit spacing and holds of zero to two. This is a result for these costs, capacities and routing options. It is not a general theorem about cargo. In the [previous test](../pair_exchange/reserve.py) the traveler was separately reserved and extra transfers had no explicit travel fee.

**Where the four units went.** With a one-slot hold an optimal sequence sends from left, right, right, left, left. Two successive departures from one end require different available units.

| Completed slot | Usable left | Usable right | Held | Cumulative record |
|---:|---:|---:|---:|---:|
| 1 | 0.939 | 1.830 | 1 | 0.232 |
| 2 | 0.888 | 1.649 | 1 | 0.463 |
| 3 | 1.836 | 0.469 | 1 | 0.695 |
| 4 | 1.775 | 0.299 | 1 | 0.926 |
| 5 | 0.714 | 1.128 | 1 | 1.158 |

After five slots 2.842 units remain, of which one is still unavailable. The left lacks a whole packet. The right could send a whole packet but needs about 1.180 to cover that departure and its own activity. Waiting would release a unit and break continuous coverage. Even removing the receipt fee leaves five completed slots under this hold rule. This identifies a specific failure of timing and payment without claiming that all remaining possibility has disappeared.

[Exhaustive scheduling and ledger](handoff.py) · [Output](handoff.txt)

## 4. Write and read a distinction with equal local totals

![A three-hop flag returns only in the network with triangles](readout.svg)

Use the [two previous arrangements](../pair_exchange/topology.py) with six places and three neighbors each. The write uses a preinstalled four-port switch on two disjoint relationships. It either keeps both pairings or reconnects the ports in a different valid pairing. For example, exchange links 0–1 and 2–4 for 0–4 and 1–2. The numbers identify wires in the check. The read rule uses no names for the other places.

Both directions of every selected connection carry a packet during every slot. A switching instruction is applied at a slot boundary with the next departures ready. New links are fed immediately. The replaced links cease. The model assumes a local switching device where those ports meet and synchronized boundaries. It gives no mechanism for distant ends to rewire instantaneously, no cost for manufacturing the switch, and no derivation of which ports meet. The choice of control bit is supplied externally.

### Three active hops

Select one starting place temporarily. Give it a flag. Every place sends its current flag to all three neighbors on the next active hop. It sets its next flag if **any** incoming flag was set. It also clears its own flag if none were set. This last step keeps an earlier return from being mistaken for a later one.

Use slots 1, 3 and 5 for the three active hops, with ordinary unmarked feed in 2, 4 and 6. The hold lasts one slot. At each active stage there are flags exactly at the ends of walks of that length. A three-step closed walk in a simple loopless graph must be a triangle. A return at the starting place therefore gives the bit for these two graph classes. No flag distinguishes one remote sender from another.

The implementation checked all 70 labeled graphs and every starting place, giving 60 reads without a return and 360 with one. It also checked all 180 valid two-edge changes from the ten triangle-free graphs and verified the inverse switch. All 1,080 switch-and-origin combinations changed the read from 0 to 1. This deterministic read uses a branching signal. The earlier 39-probe statistical comparison used one random walker at a time.

### Who pays?

Start each place with three ready travelers, three held from the preceding slot and 0.60 spendable units. These are possible prepared stocks in this accounting exercise, without an independent P2 capacity check. Use the same travel and receipt charges as above. There is no additional massive endpoint demand in this separate logic test. Every place executes the same number of operations, including for blank inputs.

| Operation per place | Charge |
|---|---:|
| 18 outgoing packets over six slots | 0.36 |
| 18 incoming packets | 0.18 |
| One keep or switch instruction | 0.01 |
| Three local flag updates | 0.03 |
| One sample and clear operation | 0.01 |
| **Total** | **0.59** |

The six places start with 39.60 units together. After 108 directed crossings, 36 travelers remain in circulation or held, 0.06 is spendable and 3.54 has become record. Each place has the very same remaining amount and the same new record amount for either bit. The graph survives that read. A second fully paid read would need replenishment. Even the next ordinary slot is unaffordable from the remaining 0.01 per place under this prepayment rule.

This is a logical implementation with explicit accounting for the listed operations. It requires distinguishable temporary signal states, an origin reference, a switch, timing, control and local logic. The fees are illustrative. The graph encodes one persistent distinction as long as the relationships remain. There is no separately funded durable copy of the answer outside the graph. Equal totals alone do not establish equal microscopic records or zero read cost.

[Local simulation, switch enumeration and payment checks](graph_bit.py) · [Output](graph_bit.txt)

## Next tests

1. Make alternate electric routes pay for their own feed. Check whether finite supply can dynamically narrow the routes instead of imposing channel walls. Compare with route removal unrelated to demand.
2. Build the ordered alternatives from actual passage histories and count the time and records required. Keep 5–1, equal ratios at different totals and the 8–4–2 subdivision as independent checks.
3. Permit continuous departure times and overlapping release and payment. Find which coverage limits survive the slot convention and which are artifacts of prepayment.
4. Remove the installed switch or the temporary root, one at a time. Account for preparation and replenishment and test the cheapest reliable second read.

## Reproduce

From this directory in Bash with [pair.py](../pair_exchange/pair.py) and [motion.py](../link_cycle/motion.py) in their original sibling folders. Python 3.12.16 with NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Numerical library differences can alter final digits.

```sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in network orders handoff graph_bit; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
```

[Figure calculations](figure.py) · [Channel widths](width.svg) · [Readout](readout.svg). The figure code also writes two local PNG previews.
