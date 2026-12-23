# Current progress, shared traffic and local release

[Plain report](LOCAL_TIMING.md) · [Earlier exchange](../learning_returns/METHODS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

Run `sh verify.sh` here with g++ supporting C++17 and Python 3. It builds in a temporary directory, reruns eight programs and [the figure generator](figure.py), and compares the logs and [SVG](comparisons.svg) byte for byte. Numeric library differences may affect exact comparisons. The two dependencies are [the site definitions](../equal_feeds/units.hpp) and [the earlier ring](../learning_returns/neighbours.cpp).

## Common assumptions

A site begins with one continuing engagement outside the working accounts, 776 free parts per whole U = 1,024, random uniform progress x in [0,1) and speed factor s uniform on [0.97,1.03]. While the free stock is F in wholes, progress advances at (7/3)s F/(1+F), capped at one. A ready site needs a whole available to renew. Renewal releases the old holding less the permanent debit and engages a new whole. We use debit 32 unless specified. Each successful event checks that free stock, units in motion, withdrawn stock and records balance. The simulation uses dimensionless time and continuous event scheduling. Ordinary transits have mean d with uniform ±20% spread. Initial trips have a fair direction and a uniform residual fraction of an independent trip.

C1–C3 motivate the accounting. Reciprocal motion, local rate identification, routing, charges and storage limits are model choices. Movement is checked for the route as a whole in the three-site study. No claim is made that each subsegment is always occupied. Each six-site link has three visiting units and at most one parked at each end. P1's full net current and travel costs under P6 are outside these tests.

## 1. Acting with current supply and progress

[Engine](route.hpp) · [Action scan](scan.cpp) and [data](scan.txt) · [Policy scan](results.cpp) and [data](results.txt) · [New draws and controls](check.cpp) and [data](check.txt)

A and B each keep at most one visiting whole until renewal, with immediate use if ready and immediate return of excess. Four units circulate initially. A sends to B in one trip. Every B departure reaches C after a fraction p of an independent full trip and has fraction 1−p remaining to A. Initial partial trips end before C is active. C's own offers take p times a fresh full trip toward B. B handles all arrivals alike. There is no special B-to-C path for a response. A and C may both have units on the way to B.

C starts with two extra wholes. Its clock runs and pays from time zero. It starts participating at a random time uniform from 4 to 10, as before. Until then units pass straight through. The stock before receiving a whole determines what C does.

- One whole left. Keep this arrival to restore the spare and pay one debit for collection.
- Two wholes. The arrival raises the count to three. Either dispatch immediately or hold until the next renewal. Dispatch sends one whole onward to A and one toward B, leaving one at C. Charge one debit for dispatch.
- Three wholes. Forward any excess to A. On renewal, dispatch as above. The stored remaining transit duration belongs to the route. C's decision does not use it.

This replaces the learned action that previously waited an extra cycle after a mandatory stop. It also replaces the dedicated return with ordinary replenishment. The main timing rule needs only the current number of wholes and x below one quarter versus at least one quarter. The third whole is itself a physical state that persists until dispatch. No list of past choices is an input to that rule. No observer hands C the phase of another clock or a success bit.

The simulation ends five units after participation starts, or at the first charge that would invade the whole units needed by the protocol. There are at most 24 debits per site at the primary cost. A failed debit stops the trial. All histories count in the denominator. An offer scores only when it reaches B with a free slot before stopping. An outstanding offer may have cost C without scoring. Hit totals count accepted offers. They do not measure the number of extra renewals by B. The check log reports acceptance among arrivals, total hits per start, hits per C debit, and the fraction of runs stopped by the budget. Test durations and costs are separate columns.

**Selection and replication.** The scan at seed 11041 forces either action at a given offer after the same earlier random actions. Seeds 61540 and 113201 compare rules across seven positions. Each mask gives the wait decision in eighths of x, least significant bit first. Mask 252 waits except in the first two eighths. Mask 0 sends immediately, 255 always waits, 256 uses a fair coin, 257 waits with probability 0.75. For 258 an independent run supplies its decision sequence at the same position, falling back to probability 0.75 for any missing decisions. Across the two primary samples the local and copied policies waited on about 63% of dispatched offers each.

After the scan we selected p = 0.50, d = 0.80 and mask 252. On fresh seeds 324980 and 761320, the local rule yielded 0.122 and 0.149 additional accepted offers per start over always waiting. Paired standard errors were 0.010 in each case, estimated from within-start differences divided by the square root of the sample count. There were 12,000 starts per seed. Each policy had matched initial states and random trip draws by sender and departure index. Scoring is at the run level. The local rule averaged 23.99 C debits, and 97.7% of runs reached the reserve limit. At p = 0.125 on seed 973820 the same rule lost to immediate sending by 0.69 offers per start. At p = 0.875 it lost to waiting by 0.12. The design demonstrates a local response for particular settings, without universal optimality or autonomous discovery of a threshold.

## 2. What information is in the phase?

[Reader](read.cpp) and [data](read.txt) · [Response intervention](cause.cpp) and [data](cause.txt) · [Erased identifiers](audit.cpp) and [data](audit.txt)

Only the simulator tracks offer numbers for scoring and the deliberate first-offer intervention. A number follows the departure associated with the incoming offer to the next C crossing. This is causal accounting in a routing model with interchangeable units. In 18,000 paired checks, suppressing all numbers left clock progress, stocks, renewal counts, decisions, terminal time, charges and outstanding physical trips identical. With mask 252 at the primary setting, roughly 6% of replenishments coincided with the departure associated with the corresponding offer.

The observer divides C's progress into eighths. On 10,000 training histories, it compares the frequency of each bin within each outcome class. It assigns that bin to the class with larger conditional frequency. Ties score half. Balanced accuracy is the average of sensitivity and specificity on separate 10,000-start tests. Equal weighting makes an uninformative rule score 50%. This observer is external. It has trained tables that the actual dispatcher lacks. The six questions in read.txt are as follows.

| ID | Progress measured at | Target |
| --- | --- | --- |
| 0 | First replenishment | B had room for the first offer |
| 1 | First replenishment | Same, restricted to an unmatched replenishment |
| 2 | Second decision before dispatch | B has room at that instant |
| 3 | Second decision before dispatch | B has room on the second offer's arrival |
| 4 | Second decision before dispatch | B had room on the first offer's arrival |
| 5 | Second decision before dispatch | Same, restricted to an unmatched first replenishment |

Rows require that the event and target were measured. For question 2 all 10,000 starts in each primary sample reached the second decision. Sensitivity and specificity in the first sample were 73.8% and 48.6%. For question 3, 9,979 and 9,982 offers reached B. The first offer may itself still be travelling at the second decision. Question 4 always targets the state at the first landing, independent of its order relative to the second decision.

**Causal comparison.** In a paired rerun B always reflects the first offer even when empty. The target is still whether the slot was empty immediately before that first arrival. Matching future draws by departure index means the response can change subsequent traffic. For policy 252, the second progress bin changed in 1,808 of 4,960 open cases and 1,859 of 5,009 in the repeat. There were no changes when the slot was occupied. At the midpoint the minimum B-to-C time is 0.5 × 0.80 × 0.80 = 0.32. Before the first landing plus that transit bound, the response could not affect the second decision. The simulation checked this on each paired history. A clue before this bound can arise from shared history and selection by time. It cannot be attributed to the altered response.

The second table in cause.txt trains separate observers for normal and forced reflection. Question 0 covers every measured second decision and first landing. Questions 1 and 2 restrict to before and at or after that bound. Overall balanced accuracies of 65.60% and 65.56% became 64.48% and 63.98% with forced reflection. The difference does not partition information into causal shares.

## 3. Separating loss of contact from change of pace

[Group engine](ring.hpp) · [Interventions](cut.cpp) and [data](cut.txt)

Use six sites with three circulating units per edge, one waiting space per neighbour, d = 0.30 and joint dispatch of all held wholes on renewal. The [earlier test](../learning_returns/METHODS.md) defines close timing. Each measured renewal on a directed pair must lie in the first or last quarter of its partner's bracketing interval. Require at least three, with relative cycle count spread at most half a cycle. The four directed comparisons along sites 1 through 5 must all pass during [1,6) to qualify. Intervene at 7.5. Rescore over [9,14) using brackets through time 15. Early brackets end before intervention. For the first 100 histories per seed and unadjusted condition the program asserts identical renewal histories to the preceding implementation.

Seeds 732810 and 882914 repeat the earlier histories. The two samples contribute 431 and 452 qualifying chains out of 3,000 starts each. This is a matched intervention on the existing cohort. These experiments use the following changes.

| Change | Intervention | Qualifying chains close again out of 883 |
| --- | --- | ---: |
| 0 | Keep ring | 739 |
| 1 | Withdraw the two links and put their six units aside | 3 |
| 2 | Keep the links. At sites 1 and 5, at most one visit contributes to speed | 11 |
| 3 | Cut and multiply s at sites 1 and 5 by 1.10, 1.15 or 1.20 | 221, 531, 747 |
| 4 | Cut and move the same six units into separate passive loops, three at each end | 664 |

Loops start with independent random residual fractions of two-leg trips. Each end sends its returned unit through two new independent legs back to itself. The isolated site sends no timing information. The intervention resets phases of the withdrawn traffic. The speed multipliers are artificial sensitivity checks. The 20% example was selected from the sweep. Neither that setting nor the loops demonstrate exact equivalence with the original neighbour.

## 4. Independent departures

[Release tests](release.cpp) and [data](release.txt)

Each arrival that is kept independently estimates its own waiting duration (1−x)/r with r the rate just after inclusion. It leaves at that time even if another unit changes the rate later. Renewal pays the normal cost but leaves scheduled departures intact. At a tie renewal is processed before departure. A timer is an extra model ingredient. At d = 0.30 the following results pool two samples of 2,000 rings. The late window is [9,14). The six adjacent comparisons are directed clockwise. The all-pairs test requires all 30 ordered pairs.

| Release rule | All six edges | All ordered pairs |
| --- | ---: | ---: |
| Joint at renewal | 2,317 | 641 |
| Separate local estimates | 715 | 116 |
| Random waits from a different run on the corresponding directed edge | 0 | 0 |
| Uniform independent ±5% changes in estimates | 707 | 114 |
| Uniform independent ±20% changes | 7 | 1 |
| Every estimate 10% early | 59 | 12 |
| Every estimate 10% late | 1,126 | 137 |

The donor control samples with replacement from the recorded waiting durations of completed stays in a separate local-estimate run. It disrupts both timing and serial dependence. For each interior late renewal, take the nearest held release on either side of the site within the window bounded by midpoints to its preceding and following renewals. Count a pair when both sides contribute, near below 0.05 time units and simultaneous below 1e−8. The independent estimate gave zero simultaneous pairs in 156,253 paired measurements. Its six-edge success dropped to 7 of 4,000 at d = 0.40. These tests concern finite timing patterns in a prescribed network, with no derivation of physical binding, real particle learning or a new CO postulate.
