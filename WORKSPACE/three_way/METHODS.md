# Opportunity, admission and the timing of a third arrival

[Plain-language report](THREE.md) · [Previous calculation](../chain_recovery/METHODS.md) · [Reproduction script](verify.sh)

Run `sh verify.sh` here with Python 3 and a C++17 g++ compiler in a full checkout. [extend.py](extend.py) generates temporary headers from the prior [engine](../chain_recovery/model.hpp) and [arrival calculation](../chain_recovery/natural.cpp). The script runs eight programs with assertions enabled and compares all text tables and the SVG byte for byte. Floating-point differences may affect the final digits on other platforms. Seeds, sample sizes and settings are in the tables. Each seed is the beginning of a contiguous block. The same seeds often recur across alternatives. These are exploratory model tests.

## What the premises constrain

See [the technical appendix](../../TECHNICAL_APPENDIX.md), especially P3, C1, C3 and C4. A renewing chain replaces a whole engagement. In the reduced model one unit is U = 1,024 parts and a renewal makes D = 32 parts of record. If m visiting wholes and a fractional reserve f in parts are present, the free amount immediately after the exchange and before dispatch is

$$
mU+f-U+(U-D)=mU+f-D.
$$

Here $D\le f<U$ and $m\ge1$. Therefore exactly m wholes are available to be sent, at most, without another source. Those m wholes need not be identifiable original visitors. The equality says nothing about how many must leave now or about their destinations. Releasing the previously engaged amount into the free stock and forwarding free stock to another site are separate operations. Counting m visiting units as m commitments would charge the wrong debit.

For a two-place receiver, admission with one protected visit per side requires a distinction between a left-only and right-only occupancy. Identical scalar stock, clock progress and payment count can occur in both. Under the same next arrival, the required decisions differ. At least two distinguishable physical states are needed at that occupancy, whether implemented by geometry or memory. More generally, if exactly k of d possible approaches hold one unit and any next approach can be probed, any two different occupied subsets differ on some probe. Exact duplicate rejection requires at least $\binom{d}{k}$ distinct states at fixed k. This is a lower bound for the specified response, not a requirement to implement it. In the two-side case, separate slots and a pooled store can both preserve each link's whole count if returned units go back along their incoming links. They can still disagree on admission.

If two outlets are indistinguishable under swapping and a decision must respect that symmetry, a deterministic dispatch using only scalar stock must give equal integer counts to the outlets. Two available units can be split equally. One cannot be sent out alone under that exact symmetry without a direction cue, asymmetry or random choice. This distinguishes recognizing a route from recognizing a particle.

These counterexamples address the listed accounting and renewal constraints, not the full set of CO dynamics. No implementation of the P1 ratio flow, P5 momentum law, P6 travel charge or the full C2 clock equation is asserted. The time coordinate, route storage, release policies, extra waiting times and speed function are assumptions. An occupied inlet is a possible physical implementation, not a derivation.

## 1. One center, two neighbours

[Calculation and independent replay](opportunity.cpp) · [Results](opportunity.txt) · [Figure](opportunity.svg) · [Figure source](figure.py)

Take a just-renewed site with F free whole-unit equivalents remaining. The speeds with zero, one and two visitors are u, v and w under $r(f)=(7/3)s f/(1+f)$. Two left arrivals occur at a and b. The first right arrival occurs at c with $0<a<b<c$. The first reaches the site before it is ready. If the second left unit is declined and there is no right arrival, renewal occurs at

$$
T_1=a+(1-ua)/v.
$$

Condition on $b<T_1$. If both units stay, the renewal time is $T_2=b+(T_1-b)v/w$. Replacing one of the left visitors by a right visitor at c leaves the speed unchanged if done instantaneously. Thus borrowing the second place until it is needed admits the right visitor exactly when $c<T_2$. Reserving a place admits it for $c<T_1$. The extra interval is

$$
T_1-T_2=(1-v/w)(T_1-b).
$$

The actual delay of renewal caused by reserving the place, given the arrival at c, is $(1-v/w)(\min(c,T_1)-b)$. The two formulas differ when the right unit arrives early enough to speed the center. A contribution here means positive time as a visitor before the first payment, with a positive increment in speed. It does not mean that the visit was essential for eventual payment. The calculation excludes further contacts in this cycle, including any bounce returning from the left before payment.

The [diagram](opportunity.svg) uses s = 1, F = 520/1024 and a, b, c = 0.10, 0.30, 0.72. Its two bars represent the two physical places. The log uses two batches of 100,000 constructed schedules, with s uniform on [0.97,1.03), reserve 776 less 1 to 20 debits selected by a random integer modulo 20, a uniform on [0.02,0.30), and independent gaps uniform on [0,0.50) and [0,0.60). The 199,933 eligible trials split into 111,261 before $T_2$, 21,180 between $T_2$ and $T_1$, and 67,492 later. The direct event replay and formula agreed to under $10^{-14}$ time units. The gap frequencies are not estimates from the spontaneous chain runs.

## 2. Comparing local rules

[Code](choices.cpp) · [Results](choices.txt) · [Shared scoring](score.hpp)

Use the prior initial reserve of 776 parts, speeds uniform within 3% of the nominal multiplier, uniform random progress and two visitors per link. For each initial trip sample its direction and a remaining fraction of a uniform duration between 0.8d and 1.2d. Each new flight uses the next draw per direction. At time 6 copy the state. Shift middle progress by −0.5 if at least 0.5 and by +0.5 otherwise. The disturbance is artificial and makes no payment. Both the changed and untouched copies adopt the indicated policy. Differences can change which flight uses each draw. All runs in this test use d = 0.40.

Write the error of site i as the perturbed minus untouched value of cumulative payments plus fractional progress. Recovery at 14 requires that the largest absolute difference of errors across any link be at most 1/8, without wrapping. A common whole shift is allowed. Stable requires that test at each quarter-unit check from 12 through 14 inclusive. This is a finite sampled test. The separate temporary headers are checked at every event for balances and funded payment. A unit can be in a place, in transit or unavailable during a departure delay. For policies preserving link totals the code checks two units per link too.

| Mode | Admission | Departures on payment |
| ---: | --- | --- |
| 0 | One place | Return the visitor |
| 2 | One per approach | Return all on their incoming routes |
| 3 | One per approach | Return the oldest, keeping any other |
| 4 | Two pooled | Return all on their incoming routes |
| 5 | Two pooled | Return the oldest |
| 7 | Two pooled | Split a pair equally, return a single on its incoming route |
| 8 | Two pooled | Split a pair equally, send a single by a fair coin |
| 9 | One per approach | Split a pair equally, send a single by a fair coin |
| 10 | Two pooled with displacement | If full of duplicates, return one to admit the missing side. At payment return all by incoming route |
| 11 | One per approach | On a pair send one and keep the other in usable stock until the delay expires |

End sites have one place. Busy arrivals bounce on their original link unless mode 10 can displace a duplicate. Mode 8 uses no stored source in either its admission or renewal decision. The simulator retains route labels for inspection. Reversing a current overflow still requires the physical incoming direction. Modes 7–9 may redistribute units and only conserve the global supply. Coin draws use the same per-site bits indexed by payment count in both copies. For mode 11 the side retained is chosen by the same method. The maximum delay is shorter than a new cycle. The paired-release option of mode 2 with nonzero lag removes both units from usable stock immediately, adding the lag to one flight chosen by coin, or half the lag to both when common is set. This distinguishes continued local use from delayed delivery.

Each starting rule, size and policy has two batches of 3,000. Start 0 uses the shared place until the intervention. Start 2 has per-approach places from the beginning. The comparisons of gain and loss refer to simultaneous mode 2 at zero lag under the same start. Renewed and change are mean untouched payments after the cut and mean change under the perturbation. Remaining traffic tallies use the untouched run. Pairs count interior renewals with two visitors present, including when only one departs. Split_same counts same-side splits in modes 7 and 8 or displacements in mode 10. Intact requires nonzero final traffic on every link and balanced requires equal link totals. We did not charge for routing or storage.

## 3. Returning to an orderly sequence

[Later starts](return.cpp) · [Results](return.txt) · [Fine search](exceptions.cpp) · [Exceptional runs](exceptions.txt) · [Prospective test](signal.cpp) · [Results](signal.txt)

Use mode 2 throughout, a five-site line and the [previous local formula](../chain_recovery/METHODS.md). The retrospective calculation uses actual flight draws. Start at time 6 and every 0.25 through 10.5. Require one unit per approach either held or already on the way in both histories. For each forecast layer require every incoming unit after the recipient's prior release or already present at the cut, arrivals before the next payment and no new flight entering the wrong layer. Compare all predicted times with the separately recorded payments to tolerance $10^{-8}$. Group 0 has the previous six valid initial layers. Group 1 is initially balanced but fails that condition. Group 2 initially lacks balance. The first successful three-layer forecast is retained. Counts and sequence indices refer to the start of that forecast.

Among the 4,659 earlier unclassified cases at d = 0.40, 4,356 reached a three-layer sequence at a sampled cut. Of these, 1,789 had matching payment counts and matching next travel indices and all recovered. Another 1,353 had matching counts but different travel indices, of which 1,249 recovered. None of the 1,214 with a count mismatch recovered. Matching means equality between the two copies at each site, not equality of different sites within a chain. Only 30 of the 3,038 qualifying recoveries had passed at any earlier sampled check or at entry. When the inputs match, the previous bound on spread applies after the first forecast layer. With different upcoming travel draws or reserves, additional differences enter and that bound is not assumed.

The two fresh batches from 220100000 and 221100000 gave 3,084 three-layer cases among 3,086 missed recoveries. For all six exceptions across old and new batches the search was extended in steps of 0.001 until time 14, requiring that all forecast releases occur before 14. The four original cases qualified at times 10.678, 11.325, 10.618 and 10.275. One new case qualified at 10.966. Seed 220103158 reached only two layers in this search. The search is conditional on endpoint success. Its purpose is to characterize histories, not predict success.

The prospective diagnostic checks one layer only using the lower bound 0.8d for future flights. Stop at the first qualifying cut through 10.5. Group 0 never qualifies, 1 qualifies at the initial cut, 2 qualifies later with matching cumulative payments, and 3 qualifies later with a mismatch. For group 0 the interim columns use time 10.5. No subsequent flight draws enter the decision. The report uses fresh seeds 226100000 and 227100000. At d = 0.25 the later matching group recovered in 1,978/2,735 cases versus 24/382 mismatches. At 0.65 those figures were 640/897 and 6/1,884. Count mismatch is also part of the definition of unwrapped error. These are associations, not an independent causal demonstration of what the count itself does. Both copies are required.

## 4. Extent and the meaning of a record

[Longer lines and loops](extent.cpp) · [Log](extent.txt) · [Time and supply controls](control.cpp) · [Log](control.txt) · [Record comparisons](record.cpp) · [Log](record.txt)

Use odd sizes, d = 0.40, two units per link and the same middle perturbation. A loop adds a link between the two endpoints. Each batch uses 1,000 starts. The farthest sites are the original endpoints in both geometries. Reach means either exceeds or meets 1/16 absolute error at a quarter-unit check by time 12. The two closest links are also scored individually. The full score includes the closing link of a loop. The minimum transit time per link is 0.32 and the program checks for premature effects.

Two fresh batches of 500 add a third geometry. Finance the new closing link by removing one of the initial two units from each original end link. This equates total supply with the line while changing its distribution. At size five there were 789, 823 and 714 recoveries in the line, extra-supply loop and equal-supply loop respectively. At size seventeen all three gave 781. In the seventeen-site line and extra-supply loop every run exceeded $10^{-8}$ at a far site by time 14, none reached 1/16 by then. Shifting the simulation time and every outstanding arrival together by 0.10 and comparing at correspondingly shifted times reproduced stocks and counts. Maximum progress difference was below $7\times10^{-15}$. This is a test of the absence of an absolute time origin.

The controlled record experiment reuses the earlier 8,000 histories. Every site has paid once and sent a unit each way along its incident links. The middle releases at −0.10 in one copy and all other initial releases occur at zero. For each round k ask whether the latest payment numbered k+1 over all sites and both copies precedes the earliest payment numbered k+2. If so, at any common time in that open interval the counts are identical. This is an existence test, with the interval chosen separately for each trial. The interval exists in all 8,000 at k = 12. The average lead over sites and trials was 0.03034 and the average range was 0.000453. The simulator's payment timestamps are diagnostic logs. The site's record variable holds only 32 parts per payment in this fixed-site experiment.

In the random-start test with seeds 224100000 and 225100000, at the fixed time 14 the count vectors were equal in 4,686 of 8,000 pairs. Relative timing recovered in 6,361, with both properties in 4,600. Because the count is monotone separately in each copy but their difference need not be monotone, a temporary count difference need not encode a durable distinction. We do not model an independent detector, a history stored in geometry or physical erasure of a record.
