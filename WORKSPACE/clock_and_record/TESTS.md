# A regular return, a lasting record and a physical clock

[Status and stopping decision](STATUS.md) · [Plan](DESIGN.md) · [Prior working-stock result](../return_capacity/RETURN_CAPACITY.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

The calculations below distinguish four things that can look alike in a simulation. A traveler returns. A clock advances. A repeat leaves a record. A later reader learns what happened. Connecting any two of these requires a rule.

## 1. Can a relationship keep time on its own?

### Start on arrival

Let a traveler reverse as soon as it reaches either end. No observer schedules a departure. Each leg takes one or two units of an external observer's time.

- With independent fair leg times, eight round trips finish between 16 and 32. Mean time is 24 and variance is 4.
- Instead let a two-valued route tag choose the outward length and the complementary return length. A short outward leg gets a long return and vice versa. Every one of the 256 eight-trip tag histories takes 24. No controller reads elapsed time. It reads the tag.

The second construction supplies the complementary delays. It shows how coordination can remove variation without charging a permanent fee. Keeping the tag intact lets the two alternatives remain distinguishable. If all $2^n$ input histories must be recoverable after the visible clock returns to the same state, at least $2^n$ distinctions must remain elsewhere, equivalent to $n$ binary choices. They might already reside in the source of the tags. This counting argument neither requires new permanent storage at the clock nor sets a cost in units of action.

### A finite clock driven by returns

At each return add $k$ to an internal phase $x$ from 0 through $q-1$. Emit a pulse if the sum reaches $q$, and keep the remainder. For a given input this update is reversible. Subtract $k$ modulo $q$ to recover the previous phase. The local mechanism need not keep a total count.

$$
q n+x_{\rm end}=x_{\rm start}+\sum_i k_i .
$$

An observer counting pulses sees a discrepancy of less than one pulse from the summed fractional progress. The identity was checked on 309,590 combinations of inputs and initial phases. Under constant $k$ the internal state returns after $q/\gcd(k,q)$ encounters. That is also the **minimum** number of internal states for an autonomous deterministic finite machine with constant input and the exact long-run frequency $k/q$ per encounter. It eventually cycles, and the number of pulses in a cycle must be an integer. The reduced denominator therefore divides the cycle length. This bound includes every state used for timing and excludes an external schedule or random inputs.

For $k/q=3/8$ the clock emits on arrivals 3, 6 and 8, then repeats. A selector that opens on the first three of every eight has the same average and much less even spacing. The arithmetic realizes the carry rule in C1. It assumes that the available fraction is what gets added. If we erase partial progress at each zero offer, two sequences with four half offers and four zero offers give zero or two pulses according to their order. Keeping the remainder gives two either way.

**What would force linearity?** Suppose fractional progress $g(f)$ per nominal beat is nonnegative, normalized by $g(1)=1$, and adding the contributions of any two disjoint portions of the same offer gives exactly the same progress as processing them together. Then $g(x+y)=g(x)+g(y)$ on the unit interval. Splitting into equal parts fixes all rational values and nonnegativity gives monotonicity, hence $g(f)=f$. The requirement of independent addition is a substantive assumption. A rule needing two free samples gives $g(f)=f^2$ and fails it. Merely renaming portions of an offer need not make their contributions independent.

### What is one beat?

Give an arrival clock the same alternating sequence of low (1/4) and high (3/4) free shares for eight cycles. Fix total duration at 32. Calibrate one arrival to two nominal time units in the equal-duration run. Compare counting at arrivals with accumulating the share throughout each interval.

| Low and high durations | Arrival count after calibration | Count from integrated exposure |
|---|---:|---:|
| 1 and 3 | 16 | 20 |
| 2 and 2 | 16 | 16 |
| 3 and 1 | 16 | 12 |

The phases respond to different measures of opportunity. A regular pulse per encounter does not supply its rate per reference time. This varying-share test is a diagnostic of the candidate extensions. The static C2 comparison is separate.

[Clock and record code](cycle.py) · [Exact results](cycle.txt)

### Direct comparison to CO's static clock

In a uniform, static, isotropic patch with no shift use the weak-field identifications in [appendix §2](../../TECHNICAL_APPENDIX.md) and the [gravity chapter](../../PHYSICS/SPACE_AND_GRAVITY.md). At the place used for the comparison take $P=P_\infty$. The clock factor $N=f=1-h$, and the spatial stretch $W=1/f$. The long-wavelength light speed in reference length per reference time is $cN/W$. Compare each rate to the same device's flat rate.

| Proposed device | Normalized rate | At $f=0.99$ |
|---|---:|---:|
| C2 resting target | $f$ | 0.9900 |
| One tick per light return on a fixed reference route | $N/W=f^2$ | 0.9801 |
| Same route, also credit only fraction $f$ per return | $f^3$ | 0.970299 |
| Light return over a fixed proper length | $N=f$ | 0.9900 |

For a fixed reference separation $L$, the trip lasts $2LW/(cN)$. Holding proper separation $L$ fixed instead changes the reference separation to $L/W$, giving $2L/(cN)$. The difference between the first two rates already appears to first order. If $f=1-\epsilon$, the fixed network route's slowdown is $2\epsilon+O(\epsilon^2)$. The full power expressions evaluate the stated identifications. They are not independent higher-order gravity predictions.

A model with one tick per flat return and at most one per later return cannot get C2 from that fixed route when $f<1$. It would need $1/f$ times as many ticks per return. This excludes a proposed identification within those assumptions. It does not refute C2. A physical rod could adjust its reference span, or an internal process could set the rate. The route calculation already imports the lapse and stretch. It cannot derive the lapse from scratch. It uses an extended light path and makes no assumption about a literal single lattice hop at very short wavelength.

[Rate checks](route.py) · [Ratios](route.txt)

## 2. When must temporary occupation become permanent record?

### Three tests of the claim

**A closed cycle.** Let $R$ be a single-valued record on the complete state. If it never decreases, every transition on a returning cycle has zero increase. Summing the increments around the cycle gives zero. Every trajectory of a fixed reversible map on a finite state space lies on a cycle, so no such trajectory increases $R$. The code also enumerates binary record assignments for all permutations through five states. There are no exceptions. A finite irreversible map can increase $R$ on the way into a cycle. A reversible system with an unbounded coordinate can also escape recurrence. A cycle visible to one reader need not be a cycle of the complete state.

**A fixed increment.** Suppose edges of a proposed state graph are labeled 0 for passage or 1 for repeat. For a fixed positive amount $d$, a repeat-only record exists on these states exactly when levels $a(v)$ can be assigned with

$$
a(v)-a(u)=\text{label}(u,v), \qquad R(v)=R_0+d\,a(v).
$$

The test propagates differences in both directions as constraints. Traversing a constraint backward is bookkeeping, not an allowed physical reversal. In each connected component the levels are unique up to an additive constant when consistent. Equivalently every closed walk of the underlying undirected graph must have signed label sum zero. On finite graphs one may shift each component to make levels nonnegative. Finite available stock must be checked separately.

Two routes from A to D with two repeats each pass. Add a direct route with only one repeat and the same final state, and no positive constant amount works. Distinguish the endpoints by their repeat count and it works again. Thus a proposed description can omit a necessary distinction even when no directed cycle occurs. The code cross-checks the test with all binary edge assignments on complete ordered graphs through six vertices. For CO, isolate the repeat contribution or include other draws explicitly. The full record in the appendix also includes travel and field draws.

**The amount lost on release.** In a closed account with no births, no other changes and every location included, write $P$ for all remaining possibility, including held and traveling amounts. The appendix's conservation condition gives $\Delta R=-\Delta P$. An isolated unit returned in full therefore adds zero under those premises. If only $1-d$ returns and the missing part is unavailable everywhere, the same accounting assigns $d$ to record. Failure to return to the original place is insufficient. It could be held or traveling elsewhere. The accounting cannot tell us why a shortfall occurs or why its size should be fixed.

### Same clock, different sources

Hold the same 3/8 offer stream fixed for 32 arrivals, with two initial units and one unit engaged and settled per completed pulse. This is a controlled accounting comparison. It does not solve a self-consistent field.

| Retained per pulse | Pulses | Final phase | Remaining stock | Record | Mean draw per arrival |
|---|---:|---:|---:|---:|---:|
| 0 | 12 | 0 | 2 | 0 | 0 |
| 1/64 | 12 | 0 | 29/16 | 3/16 | 3/512 |
| 1/32 | 12 | 0 | 13/8 | 3/8 | 3/256 |

Zero retention is a control outside C3. The two positive settings alone show the problem. Identical pulse times and phase can coexist with a factor of two difference in the source. Under C2 and C3, the repeat part of the draw of a resting chain per reference time is $\delta\hbar\,\omega_0 f$, or $\delta mc^2 f$ with the C4 normalization. The appendix uses the leading weak-field form in its static source calculation. Measuring or reproducing the clock rate alone leaves the coefficient open.

CO already gives a chain a count in C1 and C10. A count distinguishes histories without fixing an amount in action units. Requiring a specified minimum separation between readable record amounts would insert a scale. Neither reliable timing nor the graph criterion has produced that scale here.

## 3. Same timing errors and competing demand

Use the [previous two histories](../memory_and_survival/MEMORY_AND_SURVIVAL.md), equally likely. Compare the full pair of marked positions on the ring with one moving unit initially at either of two ends. In both cases one unit is available to do work. The register starts prepared. A common external sequence of 16 launch windows is deliberately restored for this scheduling comparison. It is not the autonomous clock experiment.

Every launch at a given slot takes the same one or two slots for either device, with independent probability $p$ of taking two. A launch on the ring coordinates that round with a common fair choice. Other rounds have independent choices. A shuttle launch swaps endpoints by completion. A common service job arrives once, uniformly over the 16 slots, and takes priority if the unit is free. If busy, the job fails. A service trip returns to the same side in the main case. A separate stress test clears the shuttle's position on service. The ring's stored marks remain in their slots during an outside job, an architectural advantage supplied to it.

The final read must start in slot 17. If the unit is busy the reader guesses. Otherwise the reader sees the final pair or the shuttle position. Only the start deadline is tested. A completed write and enough time to finish a started read are assumed. Neither reader sees the service time, past launches or delays. The exact probability recursion shares the same release state for both devices and averages the hidden histories before decoding. In a tie the reader guesses. The table uses the same decoder for overall accuracy and joint success.

| Two-slot chance | Tours attempted | Service accepted | Ring correct and served | Shuttle correct and served |
|---:|---|---:|---:|---:|
| 5% | Whenever free | 95.52% | 54.97% | 57.20% |
| 5% | Odd slots only | 97.50% | 61.46% | 52.23% |
| 50% | Whenever free | 68.06% | 34.51% | 34.14% |
| 50% | Odd slots only | 75.00% | 42.33% | 61.72% |

Without the competing job, attempting only odd slots makes eight shuttle crossings certain by read time, so the shuttle scores 100% and the ring 75%. A competing job can change the parity of the number of crossings. For 50% delays on odd slots, clearing the shuttle with each accepted job lowers its joint score from 61.72% to 37.50%. There is no consistent winner. A hidden history of how often the unit was diverted matters as much as the total budget. The two designs still have different storage hardware and local operations.

[Paired calculation](shared.py) · [All settings](shared.txt)

## 4. Local repair of a mirror boundary

The [earlier exchange](../return_capacity/BALANCE.md) could move populations through equality without keeping the initial state localized. Keep its two sectors and feedback. Change the bond energy between neighbors with angular difference $z$ to

$$
V(z)=1-\cos z+b(1-\cos 2z).
$$

At a straight bond the curvature is $1+4b$. At reversal it is $-1+4b$. So $b>1/4$ gives a local restoring curvature at both. At equality the quadratic term at reversal vanishes. The added term deliberately favors preservation of reversed bonds. This threshold concerns the bond potential alone. The full coupled dynamics have additional forces. We also test drag $-\gamma v$ with dissipated energy tracked separately as $\int\gamma\sum_j v_j^2\,dt$. No controller is told which sites are boundaries.

Start with equal sector shares, no exchange and the former half-ring reversal reduced by 0.1 radian. Keep the previous initial state. Sample through time 40 every 0.25. Error means the largest wrapped bond difference from the initial ideal pattern, over all bonds. Late means times 30 through 40. The weight refers to the four original boundary sites.

| Added coefficient | Drag | Largest late error in radians | Minimum late site weight |
|---:|---:|---:|---:|
| 0 | 0 | 3.133 | 26.72% |
| 0 | 0.4 | 3.142 | 29.26% |
| 0.20 | 0.4 | 3.142 | 25.65% |
| 0.25 | 0.4 | 0.136 | 86.46% |
| 0.30 | 0.4 | 0.000226 | 87.29% |
| 0.50 | 0 | 0.0873 | 86.90% |
| 0.50 | 0.4 | 0.000135 | 87.37% |

With $b=0.5$ and drag 0.4 a single-site disturbance also relaxed. At a 75/25 population split, the error instead reached a late maximum of 0.0540 without exchange, even though at least 86.92% of the state remained on the four sites. This is finite-time correction in a supplied model. The force adds a local preference for the desired angles, and drag uses an energy outlet. It does not derive either from CO, select a unique shape, or identify dissipation with C3 record.

The code uses the prior mixed-state representation, checks norm and combined energy including dissipation, and repeats two runs with tighter tolerances. Energy drift stays below $10^{-8}$ here. Tightening the tolerance changes sampled outputs in the two checks by less than $10^{-9}$.

[Local dynamics](repair.py) · [Outputs](repair.txt)

## Reproduce

Run from this directory using Python 3.12, NumPy and SciPy with the sibling directories intact. Assertions must be enabled. The last digits of the dynamics can vary by library.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in cycle route shared repair; do
    python -W error "$s.py" | cmp - "$s.txt"
done
~~~
