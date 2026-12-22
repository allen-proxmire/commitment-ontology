# Can one count survive when the particle chooses its own route?

22 December 2026 · [Plan](DESIGN.md) · [Derivations and checks](METHODS.md) · [Previous paired visits](../common_count/COMMON_COUNT.md)

**The free motion in CO does not generally alternate the two places. Yet in the previous six-beat example every possible order of visits gives the same three renewals.** The special paired order helped bring the unfinished progress back together. We had credited it with more of the result than it explained.

There is a limit. In a test where the relationship reserves a whole unit from whichever eligible end has less free, the first disagreement in the count arrives at beat eight. We found a precise relation between the supplies sampled on each beat and how much the possible amounts of progress can spread apart.

## 1. Let the motion rule decide

The [matter step](../../PHYSICS/MATTER.md) evolves amplitudes. A list of definite visits would require an additional rule about how a visit affects the clock. We first asked a question about motion alone. Starting at one place, after a nominal beat does the particle always reach the other side?

| Free motion test | Chance of finding it on the opposite side after one interval |
|---|---:|
| Two places connected periodically | 9.79% |
| Single open connection | 0.52% to 14.48%, depending on internal state |
| Extended line, odd positions | 14.40% |
| Cubic lattice, opposite checkerboard color | 20.54% |

These tests use the earlier interval of 7/11 in lattice time units and a mass parameter of 11/7. That conversion is a modeling choice. A different interval can give a perfect switch on the periodic two-place system. At that setting the cubic checkerboard probability is only 51.92%. The [mathematical check](METHODS.md) shows why free motion cannot force an exact checkerboard switch for a localized particle on the infinite lattice. Interactions or a different meaning of a visit remain open.

### What actually kept the count together?

Use A for the particle and B for a second clock at the left. The relationship reserves one whole unit for A. Both clocks earn a fraction of a renewal on each beat according to the supply they encounter. A completed renewal spends half a unit as permanent record. The link moves whole units with a travel delay. Neither route consults the other before it can pay.

I checked **every** left or right choice at each beat, including remaining on the same side the entire time. The table shows total progress before subtracting the completed whole units.

| Beat | Least A could have earned | Most A could have earned | A renewals |
|---:|---:|---:|---:|
| 1 | 0.574 | 0.623 | 0 |
| 2 | 1.149 | 1.245 | 1 |
| 3 | 1.684 | 1.820 | 1 |
| 4 | 2.219 | 2.394 | 2 |
| 5 | 2.613 | 2.854 | 2 |
| 6 | 3.007 | 3.313 | 3 |
| 7 | 3.137 | 3.773 | 3 |
| 8 | 3.267 | 4.232 | 3 or 4 |

![Every permitted amount of progress stays within the same whole-unit band until beat eight.](progress.svg)

All 64 six-beat sequences pay on beats 2, 4 and 6. At that point there are **27 different amounts of unfinished progress**. A common count gives no guarantee that the routes can recombine without leaving information behind.

The earlier robustness result also needs context. In the earlier 2,187 nearby settings, one paired route and its mirror always matched. Here 1,296 of those settings passed the stronger check that every visit sequence crosses the same thresholds with immediate funding through beat six. The earlier check remains valid for its original question.

### Does the split survive when we use amplitudes?

Yes, in a specific quantum implementation. I let the matter step move the amplitudes, then added the share at the occupied place to a reversible register of unfinished progress. Paths ending in identical states were combined as amplitudes. No intermediate position measurements were made. I used the two places directly on the ring. For the cubic calculation I assigned the two budget values to the two colors of the grid, a simplified way to test the coupling.

| Motion with this progress register | Weight at the earlier paired total on beat six | Probability of a fourth renewal on beat eight |
|---|---:|---:|
| Two-place ring | 0.094% | 33.07% |
| Cubic lattice, alternating planes | 0.068% | 30.09% |
| Cubic lattice, checkerboard | 2.03% | 33.78% |

Every calculation populated all 27 different amounts at beat six. The timing conflict at beat eight has weight on both sides. No conclusion relies on counting the 256 eight-beat strings as equally likely.

This register distinguishes different amounts perfectly. It can affect later motion, so it is a proposed coupling with a real physical cost to coherence. C10 does not supply it. A model that keeps progress only as phase would need a different calculation. We have not shown that the physical particle follows any of the simulated strings or that a C8 engagement has occurred.

[Motion](motion.txt) · [All histories](counts.txt) · [Coherent evolution](coherent.txt)

## 2. Can the relationship choose its own supplier?

Start with 1.65 free on the left and 2.35 on the right. Reserve a whole unit whenever possible. Of the places able to pay, choose the one with less free. This is a trial rule favoring the end toward which supply tends to flow. It uses only the current balances, with a tie convention that is never needed in these first four decisions.

| Before reserving | Left free | Right free | Supplier |
|---|---:|---:|---|
| First | 1.65 | 2.35 | Left |
| Second | 2.15 | 1.35 | Right |
| Third | 1.15 | 1.85 | Left |
| Fourth | 1.15 | 0.85 | Left |

The first three choices reproduce the earlier alternation. On the fourth, the rule finds a unit the designated supplier could not provide.

**Who benefits?** With forced alternation the closed example ended with three payments for A and two for B. With the new rule, the same four test patterns ended with four for A and one for B. Both ended with 1.50 free in total, split 0.65 and 0.85. Giving A priority changed who could use the last opportunity. It did not increase the number of payments in these comparisons.

Choosing the richer eligible end instead made the counts diverge by beat five. It sometimes supported an extra payment overall. Choosing a supplier for maximum spending and choosing one to preserve a common count are different objectives.

I also exhausted the immediate choices through the first four advances. For the fixed starting state, **no deterministic supplier rule that always reserves immediately from an eligible end using only the common history can keep all visit sequences on a common payment schedule through beat eight**. This excludes a specific family. Delayed reservations, different initial conditions and choices that depend on the route change the test.

[Supplier comparisons and exhaustive check](donors.txt)

## 3. Can replenishment sustain it indefinitely?

A closed pair has a finite budget. Positive spending on every renewal places a finite upper bound on the number it can buy. Two places cannot solve that by trading the same unit back and forth.

There is an exact externally supplied cycle. Give the two clocks equal beat intervals, reserve from the richer eligible end and send one new whole unit into each end at seven specified times in a 22-beat period. Each clock completes 14 renewals. Together they spend 14 units. The 14 incoming units replace them. The free balances, pending work, reserve and clock remainders return to the starting condition. Records increase by 14.

I verified the cycle with fractions and repeated it numerically for 2,200 beats. Its continuation follows from the repeated state. It is a deliberately balanced example with **no internal shipments**. The external feed does the maintenance work. The cycle gives no mechanism for producing its own supply.

When B's beat interval was lengthened by 0.1%, there were 23 to 31 internal arrivals over 220 A beats in four test histories. All four still gave A 140 renewals, but their schedules first disagreed at the 58th payment. A separate missed-delivery test reached zero free stock in two histories. The logarithmic flow law needs a boundary rule there, and those runs end at that boundary.

[Exact cycle, perturbations and limits](refill.txt)

## 4. How do progress, phase and relationship maintenance fit together?

In this model each beat offers a larger share at one place and a smaller share at the other. Add up the differences in size, regardless of direction. That sum gives the full width between the least and most progress that unrestricted routes can earn while the supply history is common and no requests stall.

This matters because a reversal can cancel **net transfer** while the spread in possible progress keeps growing. A particle allowed to sample the richer side at each opportunity gains an advantage over one sampling the poorer side. The link does not have to remember the order for the clocks to retain the difference.

At beat eight the spread reaches 0.965. That is enough to straddle the fourth threshold. At a width of one whole unit disagreement is unavoidable under these conditions. Repeated unequal opportunities with a persistent gap therefore cannot keep an unrestricted, immediately funded count common forever.

The phase question remains separate. Through six beats the two fixed-side histories both paid three times. Interpreting their sampled progress as phase gives a difference of about 0.114 radians. Integrating the local rates continuously gives about 0.301 radians. The actual free matter step has its own mode phases. One common integer count does not select which phase law to use.

[Phase, flow and spread](phase.txt)

## Decision

The priority has shifted from forcing paired visits to explaining **what carries fractional progress between beats**. The next discriminating test is to give the progress register finite resolution and require the same physical mechanism to make a definite whole-unit spending decision. Check whether it can preserve interference before a threshold, conserve the supply on crossing it and keep later B outcomes consistent. A second priority is an active, externally fed link with different clock rates, where any long-lived agreement must survive actual transfers.

No core rules, grades or falsifiers have changed.
