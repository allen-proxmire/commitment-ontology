# Local decisions with interchangeable units

[Plain report](EQUAL_FEEDS.md) · [CO rules](../../TECHNICAL_APPENDIX.md) · [Earlier pair with assigned roles](../living_exchange/METHODS.md)

Run `sh verify.sh` with Python 3 and g++ supporting C++17. It compiles nine programs in a temporary directory, regenerates their logs and [the diagram](units.svg), and compares the saved copies. All reported times are model coordinates. These are exploratory experiments. The pair, third-place, ring and repeated-visit studies share accounting assumptions but implement different contact protocols.

## 1. Does continuous movement require a permanent carrier?

[Engine](units.hpp) · [Role comparisons](roles.cpp) · [Counts](roles.txt) · [Worked example](example.cpp) · [Trace](example.txt) · [Figure code](figure.py)

Use integer stock parts with 1,024 parts per whole unit. Each place begins with one engaged unit, free stock F = 776/1024 and progress x uniform in [0,1). Between events its progress increases at r = (7/3)s F/(1+F), capped at one. Its intrinsic speed s is uniform in [0.97,1.03]. A ready place needs one free unit. It engages one, releases 1−δ from its previous holding and keeps δ as record. The usual δ is 32/1024. This is a finite stock, C2-inspired continuous progress calculation with a whole-unit threshold. No fractional external supply is provided.

Initially two or three units are moving. Each has a fair destination and a uniform remaining fraction of an independent trip of duration d(1+jV), V uniform in [−1,1]. Main d = 0.30, j = 0.20. Every departure uses the next random draw for that end, with no permanent unit identifier. Each place has room to keep one visiting unit in its free stock. While it stays, the clock runs on the larger F. If another arrives, return the excess. On renewal send the held or incoming whole back immediately. If a renewal coincides with a group of arrivals, pay once and send all available visiting wholes back. No hold duration is imposed.

All flights have the same physics in each run. At every event the code checks that free balances, moving wholes and record sum to the starting amount outside the two continuing engagements. It checks that visiting wholes in motion or temporarily local still total the assigned number and that the funded return is possible. In the simulated horizons the residual stock never prevents return. This is a condition of the experiment, not a promise beyond it. The first thousand label checks per setting reverse the order of the initial flight array in duplicate runs and compare both final progress values and stocks.

### The decision when an arrival finds space and the receiving clock is unfinished

| Code | Local decision or control |
| --- | --- |
| 0 | Return immediately. |
| 1 | Keep one whenever there is room. |
| 2 | Keep only if the last local departure was less than the minimum crossing time ago. This control explicitly retains a departure time. |
| 3 | Consult the simulator to check if another unit is moving. This is a comparison with access to nonlocal state. |
| 4 | Use progress, the current rate before admitting the arrival, and whether the place has already renewed on this contact. |

For rule 4 put L = d(1−j). Require a completed renewal on the current contact and x less than rL, with numerical tolerance subtracted. Since that renewal, x has increased at least at the empty-slot rate r until capped. Any additional temporary stock can only raise the rate. At the unfilled, unfinished decision point, the elapsed interval since the renewal is therefore at most x/r. That renewal sent a whole unit. If x/r is smaller than L the dispatched unit must still be in flight. It cannot be the present arrival. A decision that holds the last moving unit would contradict that bound. This proof assumes a positive travel lower bound, fixed rate factor s between renewals, no unsignaled change of baseline stock and immediate funded dispatch at renewal. It does not require a global clock reading. A flag or equivalent local count is needed to tell whether a renewal has occurred on this contact. The simulator checks the proof against departure times, which are not inputs to rule 4.

With L = 0 the rule never keeps an arrival. With three units and one slot at each end, at most two can be stationary, so rule 1 suffices by counting. With two units, rule 1 stops as soon as movement drops to zero even if the places could later pay locally. It never reinstates a lost relationship. The comparison is conditional on the assumed relation criterion in C7 and P7a. Identical units here means invariance under relabelling classical quantities. No result on quantum exchange statistics is intended.

### Tests of influence

For each initial pair, replay with A's progress advanced by half a turn modulo one. Match initial movements, speed factors, B's state and the sequences of trip draws at each end. Compare B's ordered payment times to tolerance 1e−8, and separately its count. In 30,000 main trials with rule 4 and two units, 28,495 payment histories and 14,117 counts changed. On seed 949112 these became 28,421 and 13,975. Both places kept an arrival at least once in 29,864 main runs. Immediate return gave no changes in B. For rule 1 with two units, histories end at the first break, so counts there are affected by the early stop. Results do not establish a physical clock's ability to sense these differences.

## 2. Can C identify an earlier state of A?

[Exploratory readers](third.cpp) · [Log](third.txt) · [Threshold search](gate.cpp) · [Log](gate.txt) · [Confirmation](check.cpp) · [Log](check.txt) · [C-initiated contact](initiate.cpp) · [Log](initiate.txt) · [Local count variant](local.cpp) · [Log](local.txt)

Give A a uniformly chosen starting progress in the first half of its cycle. In the paired case add half a cycle. Reuse all other starts and noise. Run A and B together, withdraw every visiting whole at separation, including a resident one, and retain B's residual local stock, speed, number of renewals and progress. End the old link. Start B and C with fresh motion independent of the earlier routes and the same number of moving units. The flag for renewal on the new contact starts clear. No message conveys A's state. The two-unit protocol uses rule 4, and the three-unit protocol uses rule 1. B and C interact until C completes three renewals.

In the initial reader scan C begins at random progress and the new traffic has random directions and remaining times. Inputs include the source of each renewal (resident or newly arriving unit), incoming count through each renewal and differences in counts. Each value votes for the class with higher frequency in the training sample. Ties receive half credit. Fresh equal-sized paired tests use the same distributions. Standard errors in third.txt are based on paired success scores and do not include training uncertainty. At contact time 8 in the three-unit case, C's third payment time changed in 47,834 of 50,000 pairs but its arrival count through the second renewal gave only 50.82% accuracy. The specific external observer who could compare two replays is not available to C.

### A fixed local rule and its calibration cost

The exploratory threshold search compared contact durations 2, 4, 8 and 16, two or three units, and random versus coordinated launch. The selected protocol uses three units, the switch at time 4, C beginning at progress zero and all three incoming flights launched from C to B together. Count arrivals at C up to and including the event that completes its second renewal. Five or more votes for A's first half, fewer for its second. A saturating counter to five and a way to distinguish the second renewal suffice. This is a specified decision rule whose implementation and physical price remain open. We have not shown that a particle learns the rule.

In the paired logs, low_only means the count reaches five only when A began in the first half, and high_only only in the second. Accuracy equals 1/2 + (low_only − high_only)/(2N). Confirmation at seeds 1131780 and 497126 gives 65.314% and 65.359%. With 20,000 additional paired cases, erasing B's prior expenditure by setting its stock and count back to the initial values gives 67.88%, while replacing B's progress by a common random value gives 49.9975%. These are interventions. Removing the controlled launch gives 47.455% using the same vote direction. Keeping the launch but varying the contact time by a uniform ±2 gives 50.255%. Timing is central.

### Let C initiate without reading a global clock

C starts independently at the beginning of the run. Its speed and progress are sampled locally. It begins with three extra whole units plus k record debits, so after k renewals it can send all three units and retain 776/1024. Its rate during preparation uses its full free stock. Its first arrival at B ends the old interaction and removes the visiting stock from the old link. C advances from launch to that arrival. The new decision counts the second renewal after launch. Ending one relationship when another begins, initiating three simultaneous trips and removing the old units are additional choices. The display of launch times is diagnostic and the vote never reads those times.

The initial scan of k = 5 through 10 showed a reversed signal at 7 and 10 for random initial progress. In fresh samples with k = 8 the fixed five-arrival rule gave 55.6833% and 55.3033%. With k = 7 it gave 44.1933% and 44.3600%. With k uniformly mixed the scores were 50.3967% and 50.3717%. In a separate adaptation test reverse the vote only at k = 7 or 10. With mixed k and aligned starts that gives 53.06% and 53.20%. If C's start differs from the A–B start by a uniform ±2, these become 49.98% and 50.23%. The constant-stock control starts C with eight debits for every k and gives similar results. The vote needs no outside clock reading. The surviving small advantage nevertheless depends on the preparation and a supplied calibration. There is no inference before a physical contact reaches C.

## 3. Redistribution among working sites

[Simulation](ring.cpp) · [Log](ring.txt)

This separate experiment has eight identical working sites on a ring. No separate supplier exists. Each edge starts with one moving unit, with travel and immediate return as in the previous one-unit experiment. The sites also have free stock. It starts at 1.8125 everywhere or at 0.8125 and 2.8125 on four sites each, alternating or grouped. All layouts have 14.5 free and eight moving units outside the eight engagements. Each renewal costs 1/8 permanently. The initial 22.5 units allow at most 180 renewals even if every moving unit could be consumed.

Extra whole hops between surviving neighbours occur at rate k times the absolute log of their free-stock ratio when the fuller site can send a whole. Draw the next event at the sum of rates, then choose an edge proportionally. These instantaneous movements implement only the feasible portion of the P1 current. The mandatory reciprocal feed is separate. No transfer is made when the fuller end lacks a unit. A ready funded site renews. If an arrival is used and a return cannot be assembled, remove that link and disable further transfers there. Account for all free stock, moving units and records at every event. The denominator in the reported joint score is 2,000 networks per setting.

A site is active if it renewed in the preceding four model time units. The joint measure requires all sites active and all original links still moving. At time 16 on the alternating layout, k = 0, 0.1, 0.5 and 2 give 0%, 11.75%, 54.55% and 84.25%. At time 24 none passes. Activity of individual sites can temporarily rise when a lost link leaves stock behind. This finite network study does not address an infinite supply environment.

## 4. Repeated visits and durability

[Protocol](repetition.cpp) · [Log](repetition.txt)

Use the same A distinction as before, with the same speed and expenditure carried across encounters. The main repeated visits divide eight units of contact time into two, four or eight equal pieces. Split two units of intervening time evenly among the gaps. At each separation withdraw any visiting wholes, reassign one whole to a private return path for each place, and leave any excess idle. In isolation the residual first return time is uniform in [0,0.6]. Subsequent returns take two independently varied legs. At reunion reinitialize flight positions only. The route resets are imposed. There is no replenishment of working stock. A separate reset control writes the initial A phase again each visit, adding an external intervention.

Measure B's progress in twelve bins plus the ready state. Train and test the same paired voting method on 12,000 starts each, using a separate reader per delay. Reuse the post-contact travel draws for read times 0, 1, 4 and 8. Only the outside observer has this sampling schedule. The three-unit two-visit and eight-visit effects at delay four replicate at 55.67% and 50.97% with the second seed. Every B in these tests renewed at least once in the four-unit interval. The single contact and eight contiguous restarted contacts are additional controls without the two units of intervening time. These protocols do not test every possible repetition schedule.

All findings are preliminary and remain in WORKSPACE.
