# Predicting timing differences along a chain

[Plain-language report](CHAIN.md) · [Previous pair study](../exchange_rhythm/METHODS.md) · [Check all outputs](verify.sh)

Run `sh verify.sh` here in a full checkout with Python 3 and g++ supporting C++17. It builds the earlier temporary network headers, compiles six programs with assertions on, checks each output byte for byte and regenerates [shift.svg](shift.svg) with [plot.py](plot.py). Floating-point output may differ across platforms. Starting seeds and batch sizes are in the logs. Seeds are reused across configurations, and several measurements come from the same histories. Treat these comparisons as exploratory.

## 1. A local calculation and a bound on spreading

[Prediction code](prediction.cpp) · [Log](prediction.txt) · [Independent event simulation](model.hpp)

Let a site renew at time t, release all visiting units and reset its progress to zero. It receives and retains two visitors at times $a\le b$. Assume a separate place for each neighbour, no other change of stock, and both arrivals before renewal or a readiness ceiling. Let u, v and w be its speeds with zero, one and two visitors. Then

$$
1=u(a-t)+v(b-a)+w(t'-b),
$$

so

$$
t'=\frac1w+\frac uw t+\frac{v-u}{w}a+\frac{w-v}{w}b.
$$

At an end site set w equal to v and omit the last arrival. In the ordinary model $r(f)=(7/3)s f/(1+f)$ and the three rates are $r(F),r(F+1),r(F+2)$ for the same post-payment reserve F. The second speed increment divided by the first is $(1+F)/(3+F)$. Simply adding two isolated first-arrival increments would count too much. The common speed law and coexistence of both visits are assumptions needed to compute the third speed.

### Consequence for matched histories

Compare two runs with matched payment indices, reserves, speed multipliers and per-direction flight durations. Each arrival in a round equals its source's release plus the same travel duration in both copies. Subtraction cancels the constant and the duration whenever order is unchanged. If the speed is nondecreasing and positive, the update of the vector of timing differences is a weighted average with nonnegative coefficients summing to one in every row. When arrival order swaps, interpolate the two arrival vectors linearly. The sorted formula is continuous and piecewise linear. Splitting at the order change gives the same difference rule with a convex combination of the two sets of weights. This argument uses the algebraic formula between endpoints, without needing intermediate physical trajectories.

A common shift is therefore preserved. The difference between the largest and smallest shift, D, cannot increase. The arithmetic mean need not be preserved because the column sums can differ from one. These statements concern **differences between matched runs**. They do not require all clocks in either run to renew simultaneously.

For five sites with strictly increasing speeds, let $m_k$ be the smallest of the self and incident neighbour weights in round k, including both possible orders at interior sites. Every site can be reached from the middle in exactly two rounds by travelling at most two links and using self weights for remaining steps. Hence every row of the two-round update assigns the middle entry at least $m_k m_{k+1}$. Removing that common share leaves each row with nonnegative weights of total $1-m_k m_{k+1}$. Consequently

$$
D_{k+2}\le (1-m_k m_{k+1})D_k .
$$

The bound need not contract strictly under a capped speed. The calculation ends when a required visit fails to stay, a release is incomplete, the payment indices cease to match or an arrival misses its cycle. The reserves are finite. No infinite-time convergence claim follows. This is a local use of familiar averaging mathematics. Related work includes [Mirollo and Strogatz on pulse coupling](https://www.clear.rice.edu/comp551/papers/MirolloStrogatz-TemporalSynchronization-SIAM1990.pdf) and [Prakash and colleagues on consensus with delays](https://salapakalab.ece.umn.edu/data/97703eb26b5f66876268.pdf). Their models differ from this one. No priority claim is made.

### Controlled test

Use five sites in a line with a unit in each direction on every link. Begin just after each has paid once. In one history all five released at zero. In the other, the middle released at −0.10 and progressed at empty speed until zero. All first trips are longer than 0.10. The two batches from 209100000 and 210100000 contain 4,000 paired histories each per setting. The calculation predicts each next layer from the previous one including the sampled delays. Before accepting a layer, require every expected incoming flight after its recipient's previous renewal and before its newly predicted renewal. Require the following flights to arrive after these renewals too. The formula itself detects whether the second arrival would be too late. Any failure ends that comparison. The event simulator independently advances just past each forecast payment, checks the count and reconstructs the exact time from the residual progress.

Across all settings, 548,231 paired layers passed. The largest payment-time discrepancy was below $8\times10^{-15}$ model time units. All 238,747 applicable two-step inequalities passed. At d = 0.40 with both visits contributing, all 8,000 histories passed twelve rounds. At 0.25 and 0.65 the counts were 4,914 and 6,754. Later means outside 0.40 are conditional on continuing to qualify. Plot points average the middle, its two neighbours and the two ends separately. The log also gives the average of the within-trial ranges.

## 2. Arbitrary starts, cuts and matched controls

[Star and chain](chain.cpp) · [Log](chain.txt) · [Same initial state](matched.cpp) · [Log](matched.txt)

The [world](model.hpp) uses the [previous site](../equal_feeds/units.hpp) and the previous star draw order. A whole is 1,024 parts. Initial reserve is 776 parts and each renewal spends 32. Site multipliers are uniform from 0.97 to 1.03. Initial progress is uniform on the unit interval. Each of the u units per route starts in a random direction with a uniform remaining fraction of a sampled trip. Each subsequent flight on the link uses the next independent draw by direction, uniform from 0.8d to 1.2d. Paired runs use the same lists, which can assign different physical events to the same draw after histories diverge. Visitors occupy their slot until released. Excess immediately reverses. Renewal requires a whole present and readiness. Progress caps at one. Total stock plus debits and the per-route whole count are checked after each event. No explicit costs for maintaining places, reading the clock, or travelling are included.

| Mode | Interior places | Speed from second visitor | Release at payment |
| ---: | --- | --- | --- |
| 0 | One shared | Inapplicable | Single occupant |
| 1 | One per route | None | All |
| 2 | One per route | Ordinary | All |
| 3 | One per route | Ordinary | Oldest |
| 4 | Two pooled | Ordinary | All |
| 5 | Two pooled | Ordinary | Oldest |
| 6 | One per route | None | Oldest |

Pooled places can hold two units from the same side. End sites always have one place. The switch into modes 3–6 occurs from mode 0, so no slot conversion is needed. For one-at-a-time release the remaining visitor stays in stock and may contribute to the next renewal. Each whole stays on its own link.

At time 6, create two copies, leaving the supply unchanged. In one copy perturb progress at the middle of a chain or at the first leaf of a star. Subtract 0.5 if possible, otherwise add 0.5. This is an imposed test perturbation and changes no payment count. Run to time 14. The star reports only the subtractable cases for comparison with the previous experiment. The star endpoint test is the same wrapped difference of relative progress with tolerance 0.125. It reproduces the three earlier mode 0 counts exactly. The capped and ordinary separate-place denominators differ as they ran under different rules before selection. Unused star-only log fields are zero.

Let $e_i$ be perturbed minus undisturbed cumulative payments plus fractional progress at site i. A chain passes the strict relative test if every adjacent pair satisfies $|e_i-e_j|\le1/8$. A common missed cycle is invisible to this relative test. The all-sites test separately requires every $|e_i|\le1/8$. The wrapped variant uses distance to the nearest integer. Inner and outer means and two-link counts in chain.txt use wrapped differences. Center, one and two are means of wrapped individual errors by distance from the middle. Payments are the mean total across the chain to the check time in the untouched copy. Changes subtract that total from the perturbed total. No trial stopped for lack of funding.

The chain study uses two batches of 5,000 starts for each setting. The group both includes every perturbation and down is a subset. Time is elapsed since the perturbation. An end is reached when its absolute unwrapped error reaches 1/16 at a quarter-unit sample. Earliest physical effects were checked against minimum flight times. The reached_stable count requires at least one end reached by the endpoint and all four strict relative tests passing at all nine samples from 12 through 14. Tests are sampled, not continuous. At d = 0.40 and two units per link, down alone gave 33/4,707, 4,692/5,013 and 3,056/3,101 strict final recoveries in modes 0, 1 and 2. These subsets differ.

The matched experiment starts every arm from mode 0 at time 6 with the same disturbance direction. Both copies adopt the new rule. Each setting uses two fresh batches of 3,000. In this log up and down are disjoint. Reached requires at least one end by time 12 and bothEnds requires both by then. Stable again requires all nine checks, and bothStable also requires both ends reached by time 12. Payments here count only the interval from 6 to 14. Rescued and lost refer to the final relative test compared with mode 2. At d = 0.40 with two units per link, the ordinary separate-place rule averaged 46.055 payments versus 48.358 for the oldest-only counterpart. Among the same 2,804 downward disturbances, final recovery was 19 in mode 0, 695 in mode 4, 211 in mode 3 and 1,363 in mode 2. This comparison isolates rule changes after the disturbance. It does not grant time to establish the new arrangement beforehand.

## 3. How much can we predict before the next exchange?

[Arbitrary-start forecast](natural.cpp) · [Log](natural.txt)

Use two units per route. At the split, first require that each direction has exactly one unit already held or on the way. Start the calculation at time 6 with remaining progress in place of the numerator's constant 1, and count a held visitor as present from time 6. For the first_safe flag, test the next layer in both copies using the minimum possible flight time 0.8d for all subsequent launches. This check uses only the snapshot including the scheduled trips in flight, the proposed perturbation and the travel bound. A positive flag guarantees the orderly first layer subject to the model assumptions. Future recovery is a separate empirical outcome. The check is made by an external observer with access to the whole chain.

The six-layer diagnostic instead uses actual subsequent flight draws. Predicted release times feed the next forecast. Payment counts and reconstructed times are checked using the event simulation. The log gives balanced snapshots, valid paired forecasts through the stated layer, mean within-trial spread, recovery at 14 inside and outside that subset, the same first-layer flag counts on each row and the first flagged miss if any. Avoid summing repeated flag columns over layers.

The first two batches use seeds 214100000 and 215100000. With ordinary separate places at d = 0.40, 3,341 of 8,000 qualified for six layers and all 3,341 recovered. Another 3,042 recovered outside that subset. The one-round flag alone marked 1,823, of whom 1,822 recovered. Additional batches 216100000 and 217100000 checked the unchanged flag on fresh starts. The flagged recoveries were 553/554 at 0.35, 1,790/1,792 at 0.40 and 3,341/3,348 at 0.45. The two misses at 0.40 began at seeds 216103825 and 217103964. At 0.25 the earlier flags selected no cases. A rule that predicts one round cannot be treated as a general recovery theorem.

## 4. Other clock laws and temporary supply changes

[Calculation](laws.cpp) · [Results](laws.txt)

For equal clocks and the [crossing conditions](../exchange_rhythm/METHODS.md), the coefficient carrying the old lead into the next one is $2r(F)/r(F+1)-1$. For $r(f)$ proportional to $f/(K+f)$, setting the coefficient to zero gives $F^2+(1+K)F-K=0$. The positive roots for K = 1, 0.25 and 3 are about 0.4142, 0.1754 and 0.6458. The square-root law gives 1/3. The final law, proportional to $0.5+0.5 f/(1+f)$, never reverses the inherited lead for positive F. The laws are illustrative and all have speed 1.4 at f = 1.5.

B renews g before C. Compare g = 0.05 to g = 0 with identical trip times, independent uniform 0.288 to 0.432. At time 0.17 after C's release temporarily move h from B to C, restoring it at 0.44. Here h is a uniform integer from −96 through 96 divided by 1,024. This imposed transfer is a sensitivity test and has no travel mechanism. Both arrivals occur during the transfer and both renewals after it. Integrate the rates in pieces. B starts with extra progress $g r(F)$, while C gains $g[r(F+h+1)-r(F+h)]$ from the earlier arrival. The coefficient therefore becomes

$$
\frac{r(F)-r(F+h+1)+r(F+h)}{r(F+1)}.
$$

The code checks it on 4,000 paired draws for each of 20 payment levels and five laws. A negative coefficient means reversal of the inherited contribution. A fresh flight imbalance can independently determine which clock actually leads. The saturation threshold is specific to the chosen local speed law.

## 5. Traffic-dependent redistribution

[Network modification](traffic.py) · [Test](traffic.cpp) · [Results](traffic.txt) · [Previous setup](../exchange_rhythm/METHODS.md)

Repeat the previous replacement network at maximum response lag 0.08 on two new sets of 8,000 starts. The eligible cohorts contain 1,149 and 1,113 chains. Codes 0, 1 and 5 retain no redirection, redirection to an empty slot, and a one-renewal memory respectively. For codes 8–11, record arrivals since replacement in the local coordinate of cumulative payments plus progress. When an excess unit finds the opposite slot empty, compare silence since the most recent incoming visit from or redirection to the opposite side against a measured gap.

Rule 8 uses the most recent gap on the arriving side. Rule 9 uses the average there. Rule 10 uses the opposite side's average when available and otherwise the arriving side's average. These three allow one initial redirection to a previously unseen and unserved route. Rule 11 uses the same comparison as 10 but omits that opportunity. Further action requires an observed reference gap and silence strictly exceeding it. No fixed waiting time is supplied. The memory, initial action and comparison remain assumptions. Movement can still continue indefinitely within the observation period.

In the random 19-unit setting, rule 9 rescued 89 chains and lost 85 relative to rule 1. Total redirects fell about 22%, but late ones only fell from 1,438 to 1,393. The earlier one-renewal rule retained 865 here versus 881 under rule 1, reversing its small advantage in the earlier sample. These trials support reduced movement more clearly than improved coordination or a reliable stop.
