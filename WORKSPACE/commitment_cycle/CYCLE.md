# Can the same cycle keep time and set the local draw?

22 December 2026 · [Design](DESIGN.md) · [Previous stopping criteria](../clock_and_record/STATUS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**One cycle can reproduce the candidate clock and balance the supply it consumes. The successful version still uses the free-share rule and an assumed retained fraction.** A simpler way to sample free possibility can reproduce a mean while getting the individual ticks wrong. A rule that works exactly at fixed stock can also fail when the stock changes.

The new constraint is on what a chain must remember. If the same free proportion is to mean the same progress at different pool sizes, the chain needs to preserve its fraction of a completed tick across a change of scale. We can test that assumption without first knowing the physical size of the retained record.

![Three permutations of identical offers give different counts when the unfinished balance stays in raw units](carry.svg)

## 1. A minimal event

Start one existing chain at rest, holding one unit. Its adjacent pool has $F$ free and $H$ held by other users. Write $Q=F+H$ and $f=F/Q$. The chain's old engagement is a separate account. An external boundary maintains a free amount $B$ on the other side of one link.

Each nominal opportunity, the chain can complete at most one renewal. A completion must take a whole free unit before releasing the old unit. From the old holding, $1-d$ returns to the free pool and $d$ enters permanent record. The chain still holds one unit. A missed opportunity does neither. We consider runs with enough free stock for a renewal. The code stops on an unfunded request. The nominal opportunity rate, initial chain, eligibility of a whole unit and irreversible retention are inputs. No first commitment is generated.

The question is what decides a completion. All four versions give one tick per opportunity in the all-free calibration.

| Rule | Decision | What it assumes |
|---|---|---|
| One probe | Visit successive positions in a fixed scan. Tick when the position is free. | Free positions form the initial part of the scan range. The sequence of positions is independent of availability. |
| Two probes | Tick when both positions are free. Test every ordered pair once per full scan. | Two successful checks are necessary. This is a rival, not CO's stated rule. |
| Raw balance | Hold a number $x$. If $x\ge H$, tick and subtract $H$. Otherwise add $F$. | Progress is carried in the units of the offered pool. |
| Fractional progress | Add $f$ to a phase. On reaching one tick subtract one and retain the remainder. | The candidate carry rule in C1. Phase here means progress on the tick, separate from the wave phase in C5. |

The balance is a controller variable. Counting it as additional free or held possibility would double-count stock. In an actual mechanism its storage and update would need a physical implementation.

## 2. A fixed scan cannot replace the carry rule

For a static integer pool, scanning each position once gets the right mean. With three free positions out of six, an ordered scan gives 111000 while fractional carry gives 010101 from zero phase. A better ordering might work at that one share. Can one fixed sequence of probes work at every share?

**No, for the following precise class.** Each opportunity probes one position chosen independently of the free fraction and past outcomes. Increasing the free fraction can turn a miss into a hit, never the reverse. Require the exact window counts implied by carry, at any initial phase. No assumption of a periodic scan is needed.

- At a free share of one half, there must be exactly one miss every two consecutive opportunities.
- At two thirds, there must be exactly one miss every three consecutive opportunities.
- The two misses at two thirds in a six-opportunity block are three positions apart. They have opposite parity. All three misses at one half have the same parity. The former cannot be a subset of the latter.

The code checks all 720 permutations of six slots and all 729 nested binary response sequences on six opportunities. None work. This constraint can be brought arbitrarily close to full availability. Compare $1-1/p$ and $1-1/(p+1)$. Subtract consecutive window sums. The misses must recur in one residue class for each period. Over $p(p+1)$ positions the two classes coincide just once because the periods are coprime. The higher-share schedule has $p$ misses, of which $p-1$ contradict nesting for $p\ge2$.

This excludes a fixed, nested, one-position scan as an implementation of the exact carry sequence. It does not exclude a random rule for the mean C2 rate, an adaptive probe or a mechanism with a different regularity requirement. The appendix itself distinguishes the tick count from the clock phase accessible in a laboratory.

## 3. The smallest useful distinction between two successful static rules

At **fixed** $Q$, the raw update has a simple identity. If $c_t$ is one for a completion and zero otherwise,

$$
x_{t+1}=x_t+F_t-Qc_t,\qquad 0\le x_t<Q.
$$

Dividing by $Q$ shows exact equivalence to fractional carry even if the amount free changes while the total stays fixed. The code checks all 91,520 initial residue and constant-share choices through denominator 64. The algebra explains the result. A count per opportunity of $f$ then gives C2's resting rate $\omega_0 f$ once the nominal rate $\omega_0=mc^2/\hbar$ is supplied. Writing the comparison in whole stock units does not derive the free-share rule independently.

Now offer two free out of three, or four out of six. In each of three trials make twelve offers of each type. Start with zero progress. The free fraction is always two thirds. These prescribed offers isolate the clock, separate from the replenishment simulation below.

| Order over 24 opportunities | Raw balance | Fractional progress |
|---|---:|---:|
| Alternate starting with the small pool | 12 | 16 |
| Alternate starting with the large pool | 18 | 16 |
| Three small, three large, repeated | 16 | 16 |

All three raw balances return to zero, so the difference repeats over arbitrarily many blocks. For the first order the small offer adds two. The large one then spends those two on one completion. Reversing the order first adds four and the subsequent small offer spends just one. The raw rule makes a unit of old progress worth a different fraction of a tick.

**What would preserve the tick?** If an old pool of size $Q$ is redescribed at size $Q'$ with unchanged fraction, preserve $x/Q$ by setting $x'=xQ'/Q$. In this accumulator class that conversion is necessary if all future tick decisions must be unchanged. Any two different normalized residuals $a<b$ are distinguished by a next offer of fraction $1-b$. Only the larger reaches one. The code tests 43,680 rational pairs. Exact conversion may require fractional internal storage even with integer stocks. A real physical change in the available pool need not be a mere redescription. Requiring invariance under it is an added, testable choice.

[Exact checks](clock.py) · [Counts](clock.txt)

## 4. Let the clock and the supply affect each other

### An independently updated link

One end tries to restore the free pool through P1. At every nominal opportunity it updates a signed crossing credit by $\kappa\ln(B/F)$. It dispatches one unit if credit reaches one in either direction and subtracts that signed crossing from the credit. The packet arrives one beat later. The link receives no tick count, retained fraction or target current. The credit represents an unfilled transfer request and carries no stock. This whole-packet implementation of the mean current is a modeling choice. The logarithmic rule itself is supplied.

The clock and transport decide on the same pre-event pool after prior arrivals settle. A packet sent outward and a renewal must both be funded before any refund. Let $I$ be net supply into the simulated region during a window, counting crossing units in the region until they reach the outside. Let $\Delta S$ be the change of its free, held and in-flight stock. Conservation requires

$$
I=d\,n+\Delta S.
$$

This is an accounting check. A ledger that conserves stock must satisfy it even if the clock is wrong. The link does not impose $I=dn$ at each step.

### A quantitative prediction before simulating the events

For the fractional rule approximate a steady pool by a constant $F_*$. Without choosing a measured rate or using a simulated stock, solve

$$
\kappa\ln(B/F_*)=d\,\frac{F_*}{F_*+H},\qquad r_*=\frac{F_*}{F_*+H}.
$$

The left side falls strictly with $F_*$, the right side never decreases, and there is one positive solution up to $B$ for nonnegative $d$ and positive $\kappa,B$. This is a prediction **of the assumed coupled rules** under a smooth approximation. The packet calculation uses neither $F_*$ nor $r_*$. Both calculations use the same P1 law and retained amount. No observations of nature enter.

Use $d=1/32$, $\kappa=1$ and one-unit packets throughout the table. This relatively large retained amount is for resolution of the model effects. It is not an estimate of CO's δ. After 4,096 warm-up beats measure 65,536 opportunities. The starting free share before supply responds is 75% in each row.

| Boundary free $B$ | Held $H$ | Predicted ticks | Counted ticks | Record added | Net units supplied |
|---:|---:|---:|---:|---:|---:|
| 6 | 2 | 48,864.02 | 48,857 | 1,526.78125 | 1,527 |
| 24 | 8 | 48,864.02 | 48,863 | 1,526.96875 | 1,527 |
| 96 | 32 | 48,864.02 | 48,864 | 1,527 | 1,527 |

In the first row 0.21875 of a unit accumulated in working stock. The common prediction comes from fixing the ratio of boundary to held stock. The packet size stays fixed, so its effect relative to the pool changes. The final row's close agreement is a numerical check of a smooth limit, not an independent determination of the gravitational source.

### Why the two readings can appear to agree

In the first row the four rules give the following results. The last column compares cumulative ticks against accumulated free fractions from the start of the measurement window. Each rule sees its own evolving pool.

| Rule | Tick rate per opportunity | Mean free fraction | Largest count difference |
|---|---:|---:|---:|
| Fractional progress | 0.745499 | 0.745494 | 0.60 |
| Raw balance | 0.744888 | 0.745496 | 40.12 |
| One probe | 0.742294 | 0.745449 | 206.75 |
| Two probes | 0.554688 | 0.746538 | 12,573.14 |

The first two both received 1,527 net units over this window. Their count histories are distinguishable even when the rounded packet total agrees. A transport check alone would miss the distinction. The script includes alternative held shares, probe offsets, conductance and retention settings.

### A bound on the smooth approximation

Let $G$ be the geometric mean of sampled free stocks, $V$ the variance of their natural logarithms, $T$ the number of opportunities, and $r=n/T$. The [earlier averaging result](../last_unit/LAST_UNIT.md) gives the exact mean log current $J=\kappa\ln(B/G)$. Counting completed units instead can change the average by at most $3/T$ here, from the two fractional credit endpoints and the possible outgoing packet difference. Consequently $|J-dr|\le(|\Delta S|+3)/T$.

The fractional rule counts the sum of shares to within one tick. The curve $g(z)=e^z/(e^z+H)$ has slope between zero and $1/4$ and absolute second derivative at most $1/(6\sqrt 3)$. Taylor expansion about the mean log stock gives $|r-g(\ln G)|\le1/T+V/(12\sqrt 3)$. Subtract the steady equations using the secant slope $a$ of $g$ between $\ln G$ and $\ln F_*$. With $e=J-dr$ and $b=r-g(\ln G)$,

$$
(1+ad/\kappa)(r-r_*)=b-ae/\kappa .
$$

Thus

$$
|r-r_*|\le\frac1T+\frac{V}{12\sqrt 3}+\frac{|\Delta S|+3}{4\kappa T}.
$$

For the small pool the observed rate difference is 0.000107 and the bound is 0.000145. The bound uses measured stock variability and endpoint drift. It explains the errors after the run. It does not guarantee that every new physical setup will settle.

[Supply simulation and checks](supply.py) · [Full sweep](supply.txt)

## 5. Which parts of CO did this establish?

| Rule or claim | Status after this test |
|---|---|
| C1 and C4, new engagement before giving back the old one | Implemented for an already active, funded resting chain. The unit and nominal beat are inputs. The threshold counts eligibility. Partial progress is not booked as a second physical holding. |
| C2, resting rate | Recovered conditionally. Raw accounting works at fixed total. For varying totals fractional carry passes, and this is already a candidate assumption in the appendix. |
| C3, positive fixed record | Supplied. Setting it to zero removes the steady drain and still allows clock ticks in the comparison model. |
| P1 and P3, transport and free stock | Used as assumptions. The reservoir and packet scheduling are additional choices. The simulations do not derive the logarithm or the origin of the held share. |
| P6 and gravitational sourcing | The repeat contribution can be counted. Identifying it with a gravitational source, propagating a field, and including travel or pressure are separate. No gravitational measurement or new field equation follows. |

In action units a supplied amount $\delta\hbar$ per renewal and a rate $r\omega_0$ give $\delta mc^2 r$ per reference time. This is multiplication of the assumed relations. The useful result is a condition under which a variable pool can track that rate while supplying it with whole crossings. The pool here is an adjacent resource account, not an established identification of the static metric at a material source.

## Decision

Continue the same physical question at the next point of uncertainty. The appendix uses an approximately fixed total at a resting test place. Work out whether a real change of the adjacent pool should preserve a chain's normalized progress, and whether that requirement can be implemented without a controller that knows the total. Keep the fixed-total case as a control. If the relevant total is fixed throughout the intended regime, the two balances are equivalent there. In that case turn to the physical origin of the nominal beat or the size of the resting clock, rather than using more scheduling tests to choose between equivalent rules.

This builds on the [route comparison](../clock_and_record/TESTS.md) and the [stock and return results](../return_capacity/RETURN_CAPACITY.md). The previous mirror work has a separate unresolved interaction. It cannot decide this clock question. No change to core documents, evidence grades or falsifiers.

## Reproduction

Python 3.12 for the calculations and Matplotlib for the diagram. Run in this directory with assertions enabled. Final floating point digits can depend on the installation.

~~~sh
set -eo pipefail
for s in clock supply; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~

[Diagram source](figure.py)
