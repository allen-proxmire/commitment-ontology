# How much history does a relationship need?

21 December 2026 · [Test plan](DESIGN.md) · [Previous investigation](../arrival_order/ARRIVAL_ORDER.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Two places can remember the same amount and have different histories.** We can now show exactly where this matters. Two sequences of transfers leave the same three stocks, repeat counts and local expenses. The previous selection rule makes different decisions after them. A new rule that reads just one running total at each place nevertheless comes close to the same long-run behavior.

**A commitment can supply a duration. The field still needs a rule for what gets combined during that duration.** In the current model, a bounded number of whole transfers per averaging period forces the field cost to grow with separation. We prove below that the minimum stays bounded if the number grows at least in proportion to distance on a sufficiently wide cubic web.

![The two single-count rules meet the chosen flow tolerance with different numbers of bits. The field cost changes when the period grows with distance.](results.svg)

These are theoretical comparisons. The choices of reader, field expense, buffering and traffic protocol are test assumptions. No experimental data or changes to CO's rules, grades or falsifiers.

## 1. What information do the existing records carry?

### Two ways of getting back to 3–4–7

Start with three places in a line. The left has three available units, the middle four and the right seven. Each step moves one unit using the [previous traffic protocol](../live_passage/stream.py).

| Step | Finish one exchange before starting the other | Interleave the exchanges |
|---|---|---|
| Start | 3–4–7 | 3–4–7 |
| 1 | 2–5–7 | 2–5–7 |
| 2 | 3–4–7 | 2–6–6 |
| 3 | 3–5–6 | 3–5–6 |
| 4 | 3–4–7 | 3–4–7 |

Every directed move occurs once in each history. Each takes four decisions, with 0.33, 0.66 and 0.33 recorded as local traffic expenses. If each chain repeats once per decision, its repeat count has advanced by four either way. Yet the first history brings us to the **third** appearance of 3–4–7, the second to the **second**.

The previous rule reads the right end's visit number in bases 11 and 13. At visit two, $x=1+60/11<7$ and $x(2/13)<1$. It sends. At visit three, $x=1+90/11>7$. It holds. The code verifies both histories by forcing legal transfers. It does not claim that a single deterministic initialization produces both histories.

This proves the aggregate totals are insufficient to reconstruct the earlier visit counter on all legal histories. It leaves open whether a different way of using the totals could give the desired averages.

### Which totals are available in CO?

- **C1 and C10.** A renewing chain carries its count. The chain can change place. A place need not have a chain permanently assigned to it.
- **C3.** Each repeat leaves $\delta\hbar$ of record. If one stationary chain alone contributed, and its initial record and increment were known, the added total divided by $\delta\hbar$ would give the repeat count. Multiple contributors can give the same total. C3 does not specify a mechanism that reads a record back into the transfer decision.
- **P6 and C10.** Motion can contribute to the draw. The candidate description of unresolved renewals also limits what can be marked about a path. These calculations concern resolved stocks. Attaching readable route labels to unresolved renewals would require a separate justification.

Thus a count moving with a chain, a record left at a place and a list of past stock arrangements have distinct information content.

### Can a different reader use one number?

Keep the [previous product comparison](../arrival_order/ARRIVAL_ORDER.md). A mark $u$ picks one of two ports according to which half of the unit interval it occupies. An end has one blank port. Put $x=1+15\{2u\}$, where braces denote the fractional part. For stock $a$, offer a unit on the selected real port if $x<a$ and $xv\le1$. Uniform coverage of the square of marks gives $\ln(a)/30$ offers per decision per port. The net target is $\ln(a/b)/30$.

Compare three sources of history.

1. **Visits.** Keep the old counter for each local arrangement. Reverse the digits of its count in two bases to obtain the two marks.
2. **Chain.** Read a single repeat count. For this comparison we supply one stationary chain per place making one repeat per decision.
3. **Paid.** Read a single accumulating total of local dispatch and receipt charges, expressed in hundredths. An ordinary send costs 0.02 and a receipt 0.01. A skipped return saves those charges at the respective places. This is a traffic-based proxy. No identification of these fees with the actual C3 increment or P6 law is assumed.

For the last two, take the low $b$ bits of the total with a starting offset and add one to get $j$. Form marks from the fractional parts of $\alpha j^d$ and $\beta j^d$. Use the square roots of (2,3), (5,7) and (11,13) at the three places, with their fractional parts rounded down on a 48-bit grid before multiplication. Only the low bits used for selection wrap. The underlying totals never decrease. This nonlinear arithmetic is a deliberate addition. It is separate from the phase law in C5.

Each decision retains the previous three flights for a like-for-like comparison. In the single-count cases the first flight need only keep the link fed. The second carries an offer and the third settles it by withholding a return on an unopposed promise. The starting stocks are 8–4–2, with four additional circulating units. Payment comes from a separate supply. These long runs would be impossible from the fourteen available units alone.

### Results and sensitivity

The [design](DESIGN.md) specified four illustrative checks before the runs. Visit all 78 positive arrangements of fourteen units. Keep the mean absolute flow error below 0.001 per decision, the error in the distribution of visits below 0.02, and the error in the chance of another offer after an offer below 0.005 at fixed left stock eight. Flow errors are weighted by measured visits and averaged over the two links. The distribution error is total variation, half the sum of absolute differences from the stationary distribution of the [random reference](../live_passage/stream.py).

At three million decisions we tried digit reversal and powers 1, 2, 3, 5 and 7. Linear phase advance on the chain missed the flow target by 0.02304 on average. Cubing the count reduced the error to 0.0009999 at zero offset. Seventh powers did worse at 0.00458. We extended the cubic comparison to twelve million decisions after seeing the first runs. The limits stayed fixed. The three starts used offsets zero, 137 at all sites, or 7,919, 15,838 and 23,757 respectively. These are sensitivity checks on deterministic simulations.

| Reader | Bits at each place | Worst flow error across starts | Worst visit distribution error | Passes all checks at all starts |
|---|---:|---:|---:|---|
| Chain | 21 | 0.001312 | 0.00963 | No |
| Chain | 22 | 0.000948 | 0.00675 | Yes |
| Chain | 24 | 0.000565 | 0.00456 | Yes |
| Paid | 22 | 0.001564 | 0.01239 | No |
| Paid | 23 | 0.000929 | 0.00951 | Yes |
| Paid | 24 | 0.000788 | 0.00541 | Yes |

These are the smallest passing **tested widths** in the longer comparison, 22 and 23 bits. At three million decisions no width in the three-start sweep passed for every start. There is no universal minimum here. The comparison counts changing history only. Two fixed 48-bit coefficients per site, arithmetic, stock storage, control, the full physical totals and the ability to read them are outside the bit count. The old direct table could use 78 counters per place at 22 bits each for three million visits. Its mean error at that width was smaller, 0.000204, but it failed the repeat check.

**Can one offer follow another?** The earlier digit rule at the left alternates ports. A second immediate offer on that port has probability zero even at fixed stock eight. For independent marks the target is $\ln(8)/30$, about 6.93%. At zero offset the 22-bit chain gave 6.96% and the 23-bit paid control gave 6.91%. This fixed-input check advances the clock by one or the ordinary left fee by nine hundredths per decision. The output also compares actual live repetitions against the predicted offer chance at the new stock. Passing one lag test leaves other correlations open.

The gain is that a mechanism can approximate these averages with much less changing history, at the price of a more elaborate reader. The tested reader has fixed precision and eventually cycles. The earlier infinite-count convergence proof does not apply. Nor does CO presently tell us to cube a count, use these coefficients or let the record control movement.

[Simulation](counts.cpp) · [Checks and histories](memory.py) · [All widths, powers, starts and current windows](memory.txt)

## 2. Does a commitment set the field's averaging period?

### A repeat gives a time interval

For a stationary chain at constant $h$, C2 and C4 give a repeat interval $T=\hbar/[mc^2(1-h)]$. This is the duration of one renewal. A chain can last many renewals. C9's survival condition on a bound whole is also a different question. No rule in the appendix makes a field forget its traffic at each renewal.

Suppose as a test that it does. If launches occur every $\tau$ in the same time coordinate, let $z=T/\tau$. With initial fractional offset $\phi$, the number in successive intervals is

$$
K_j=\lfloor(j+1)z+\phi\rfloor-\lfloor jz+\phi\rfloor.
$$

This gives either of the integers immediately around $z$. The cumulative discrepancy from the mean is less than one launch. At $z=2.5$ we saw two then three, while $z=0.5$ yielded zero then one. A window with zero launches cannot be divided by its launch count.

For a rest rate of 0.2 per reference hop, changing $h$ from zero to one half changes the repeat interval from five to ten reference times. With a fixed launch spacing that doubles the count. If the spacing stretches by the same factor $1/(1-h)$, the count stays at five. This second choice is motivated by the static P7a stretch when $P=P_\infty$. Turning a length factor into a launch interval in this coordinate is an additional assumption.

### What actually moves during the interval?

Take the first 65,536 decisions in the zero-offset 26-bit cubic chain run. Measure net traffic from left to middle. The mean squared net current over single decisions was 0.091797. Over 64-decision windows it was 0.000891, and over 1,024 it was 0.00000742. This loss of current is unavoidable in the closed test. Summing every signed move on that link gives exactly the change of the left stock with the sign reversed. That change can never exceed eleven in magnitude. The squared mean current over $B$ decisions is bounded by $121/B^2$.

Traffic keeps running even when this mean is tiny. With the same offers on the first link, an extra crossing for each offer would increase expense by 0.002886 per decision on average. Withholding returns for unmatched offers saved 0.002754 relative to ordinary feed. Both use 0.03 per crossing. Those are changes in gross travel expense at the same decision count. They are distinct from the squared signed field cost. A closed chain cannot sustain the imposed unit source and sink in the field calculation indefinitely.

For a second check keep a source active twelve hops from its sink. Cycle through five routes, one direct and four one step to the side. Launch one traveler per time unit and let it advance one edge per unit. All 68 route edges see one passage in every five steps, with different timing offsets. Average the squared link rates over the five possible window starts.

| Window duration | Measured field cost on the same five routes | Starts with unmatched internal counts out of five |
|---:|---:|---:|
| 1 | 13.60 | 5 |
| 4 | 3.40 | 5 |
| 5 | 2.72 | 0 |
| 6 | 3.02 | 5 |
| 10 | 2.72 | 0 |
| 40 | 2.72 | 0 |

An unmatched intermediate count means a traveler crossed one edge in the interval and its next edge outside the interval. In-flight storage accounts for the difference. The static minimum assumes exactly matched internal counts. Even at duration 40, using the same five routes costs 2.72. The [previous unrestricted forty-transfer minimum](../arrival_order/field.txt) was 0.7475. A longer clock by itself does not rearrange any routes.

### When varying the period changes the conclusion

For the next calculation allow the routes to be optimized again. Keep the previous cubic geometry, background links, unit average source and sink and integer excess counts $m_e$. The cost after subtracting equal background feed is proportional to $C_K=\min\sum_e(m_e/K)^2$. The [previous bound](../arrival_order/ARRIVAL_ORDER.md) gives $C_K\ge n/K$ at axis separation $n$. For $K=5$ and $n\ge2$ we have the exact answer $n/5+0.32$.

| Hops | Five launches per period | One launch per hop of separation, $K=n$ | Round-trip period, $K=2n$ |
|---:|---:|---:|---:|
| 2 | 0.72 | 1.500 | 0.875 |
| 4 | 1.12 | 1.375 | 0.938 |
| 6 | 1.52 | 1.333 | 0.931 |
| 8 | 1.92 | 1.438 | 0.938 |
| 10 | 2.32 | 1.440 | 0.940 |
| 12 | 2.72 | 1.431 | 0.931 |

The side length is $2n+4$, with periodic boundaries. Each entry uses the earlier certified integer minimum. These are static possibilities with an ongoing stream. No signal is required to travel from end to end in less than its flight time.

**A bound for arbitrarily large separation.** On this family of cubes,

$$
\frac{n}{K}\le C_K\le 13+\frac{3n}{K}.
$$

Here is a construction for the upper bound. Let one path fan away from the axis toward the midpoint, then reflect it to arrive at the other end. At axial layer $r$ choose transverse coordinates $\lfloor(r+1)U\rfloor,\lfloor(r+1)V\rfloor$ with the same two independent uniform numbers throughout this path. From layer $r$ update the first coordinate, then the second, then advance along the axis. Each coordinate changes at most one step. Reflect that route from the other end, inserting a central axial hop for odd $n$. Each path is simple, has length at most $3n$ and fits the cube.

At layer $r$ each individual edge is used with probability at most $1/(r+1)^2$. This follows from the independent coordinates, each uniform on either $r+1$ or $r+2$ positions at its step. The sum of use probabilities at the layer is at most three. Thus the sum of squared mean edge uses over both halves is at most $6\sum_{j\ge1}1/j^2\le12$, using an integral bound. The central hop adds at most one. Average $K$ independent such paths. The cross terms contribute at most 13, while the same-path terms contribute at most $3n/K$. At least one integer configuration attains a cost no greater than this expectation. The random choices prove existence and are not a proposed physical routing law.

Thus periods with $K/n$ tending to zero force diverging cost. Periods with $K$ at least a fixed positive multiple of $n$ permit bounded minimum cost. For example, at 256 hops the exact five-transfer cost is 51.52. An explicit 256-path construction costs 4.344, an upper bound on that minimum.

**What this resolves.** If the field integrates over a fixed local repeat with a fixed launch cadence and a whole number of excess transfers, the earlier linear result survives. If routes can rearrange across an end-to-end travel period, a linear rise is no longer forced. C2 supplies neither the decision between these clocks nor the field's physical payment law. A field cost and a measured binding force remain separate questions.

[Clock, delayed traffic and field calculations](window.py) · [Window results](window.txt) · [Live traffic at end of output](memory.txt)

## 3. What if an interruption spends a finite reserve?

Keep the two places with two units each, travel time one, hold one and 90% hold credit. A trip covers 1.9 time units and its traveler returns to availability after two. The [previous grace rule](../arrival_order/grace.py) allowed a fresh gap of 0.1 after every trip. Now retain the cap of 0.1 per gap but charge 0.1 unit of possibility per unit of uncovered time. All gaps draw from the same local relationship reserve. No refill.

One comparison adds this reserve from outside. The other sets it aside equally from the two starting balances and leaves any unused part locked through the finish. Endpoints keep paying activity at $0.01\sqrt{17}$ and $0.01\sqrt{257}$ per time unit and trip fees of 0.02 at dispatch and 0.01 for the receiver, both reserved at launch.

| Total gap time available | Possibility set aside | Maximum time with added reserve | Maximum time from the original four units |
|---:|---:|---:|---:|
| 0 | 0 | 6.701 | 6.701 |
| 0.099 | 0.0099 | 6.800 | 6.799 |
| 0.100 | 0.0100 | 8.701 | 8.700 |
| 0.200 | 0.0200 | 10.701 | 10.700 |
| 0.300 | 0.0300 | 11.852 | 11.758 |
| 0.600 | 0.0600 | 11.852 | 11.665 |

Small jumps in reserve let another handoff wait long enough for a full unit to become reusable. Three full gaps suffice to reach the earlier 11.852 with outside payment. A previous maximizing schedule used five. The earlier search optimized lifetime alone. With internal payment, setting aside too much can shorten life. A design that could always release unused reserve would have a different tradeoff.

The mixed integer optimization chooses real departure times, directions and which launches coincide with the previous release. At most two travelers can be away. Each launch must be at least two time units after the launch two places earlier. A trip count $k$ is excluded once $1+2\lfloor(k-1)/2\rfloor>(3-0.03k)/(r_L+r_R)$, even before internal reserve costs. The program checks balances before each release, including the next dispatch when it precedes that release, and at the last arrival. It replays the solutions against a separate ledger including remaining reserve, spent amounts and held units. The computed optima are subject to solver tolerances. The grace mechanism is an added hypothesis about how a link survives an interruption.

[Reserve search](reserve.py) · [Schedules and spending](reserve.txt)

## 4. Can a write supply its own next instruction?

Use the [previous eleven-link memory](../arrival_order/trigger.py). A place raises a flag when all of its links point inward in the first exchange. Two local voting rounds determine whether anyone raised a flag. The answer selects nine active links and two spares. Active links send both ways every slot, spares alternate.

Previously the next campaign reversed every starting direction by instruction. Now use the actual last slot of the write. A one-way arrival sets that link's next direction. On simultaneous two-way exchange retain the original mark. This tie rule is essential. Each site has at most one spare, so the final unambiguous arrivals alone can never establish an all-inward site.

| Eventual visible answer | Starts per set of 2,048 directions |
|---|---:|
| Stays at zero | 1,168 |
| Stays at one | 640 |
| Alternates between zero and one | 240 |

All 180 ordered graph pairs and either previous bit gave these counts. That covers 737,280 combinations. The prior bit affects the voting path but the sites reach the same vote. The internal direction marks keep moving even for a constant answer. Two marks flip each time because the two spare ports finish pointing opposite their initial direction. The two possible spare sets are disjoint. Only four direction configurations can therefore be reached from one starting configuration by repeated flips. Exhaustive checks found internal periods two or four after at most two initial steps.

This is autonomous continuation given the initial directions, timing, port roles and tie rule. It costs the previous 7.20 per campaign, assuming the local update fits the earlier logic allowance. The cycles describe what happens with continued funding. Dependence on a retained direction during a tie is a concrete example of information the final traffic totals alone omit.

[Feedback and cycle checks](echo.py) · [Counts and sample sequences](echo.txt)

## Recommended next tests

1. **Try to break the single-count explanation.** Vary repeat rates and precision, put more than one chain at a place, move a chain and compare what stays with the place to what travels with the chain. Check longer runs of consecutive offers.
2. **Let actual traffic choose the period.** Track in-flight inventory and locally paid rerouting at increasing separations. Compare charging at each repeat with charging when a transfer is received or returned. Check whether any linear cost remains after the same background is subtracted.
3. Allow unused gap reserve to return gradually and charge for maintaining it. Test how that changes the lifetime maximum.
4. Require the graph to recover its heading after a tie without a separate stored mark. Try a paid interruption or asymmetry on one existing port.

## Reproduce

Run from this directory with [arrival_order](../arrival_order/), [live_passage](../live_passage/), [paid_routes](../paid_routes/) and [network_feed](../network_feed/) in their sibling locations. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and g++ 14.2.0 with C++17 and 128-bit integer support. The memory script builds its simulator in a temporary directory. The width sweep takes longer than the other tests. Numerical and solver differences may affect final digits, equivalent schedules or the fixed-point coefficients.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in memory window reserve echo; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Plot code](figure.py) · [Results chart](results.svg). Plotting also writes a local PNG preview.
