# Timing after an exchange

[Plain-language results](RHYTHM.md) · [Reproduction script](verify.sh) · [Build steps](generate.sh) · [Instrumentation](build.py)

Run `sh verify.sh` here in a full checkout with Python 3 and g++ supporting C++17. The script builds temporary headers, runs seven programs with assertions enabled, checks the text outputs byte for byte and regenerates the [figure](recovery.svg) using [figure.py](figure.py). Small floating point differences across platforms may affect byte comparisons. The base is the [opening study](../opening_window/METHODS.md).

## 1. The clock and the timing of two crossing units

[Star engine](../opening_window/crowd.cpp) · [Site and random generator](../equal_feeds/units.hpp) · [Crossings](crossing.cpp) · [Log](crossing.txt) · [Controlled reversal](reversal.cpp) · [Log](reversal.txt)

One visiting place per site. Start with 776 parts of fractional supply, spend 32 at renewal, and use 1,024 parts per visiting whole. Progress caps at one, payment needs a whole, and the site releases the visitor at payment. Arrivals to an occupied place immediately reverse. Mean flight duration d has uniform variation of ±20%. Initial progress is uniform and each site's speed multiplier s is uniform from 0.97 to 1.03. Each initial unit independently starts in a random direction with a uniform remaining fraction of a sampled trip. No timing policy is used in the star. The prior engine now also records releases and handles longer sequences of bounces. Travelling and temporarily intercepted units are included in balance checks.

Write $r_i(f)=(7/3)s_i f/(1+f)$ for free supply f in wholes. At site i let $F_i$ be the reserve just after renewal and departure, $u_i=r_i(F_i)$, $v_i=r_i(F_i+1)$ and $A_i=1-u_i/v_i=1/(1+F_i)^2$. Let B renew at b and C at c. The duration from C to B is $d_{CB}$ and vice versa. Assume one whole released by each, each still in flight when both have renewed, no competing arrival that changes either next service and no saturation before receipt. Then B runs empty for $w_B=c+d_{CB}-b$ and occupied until its next renewal, giving

$$
b'=b+w_B+\frac{1-u_B w_B}{v_B}=b+\frac{1}{v_B}+A_B w_B .
$$

The symmetric calculation at C gives, for $g=c-b$,

$$
g'=(1-A_B-A_C)g+\frac1{v_C}-\frac1{v_B}+A_C d_{BC}-A_B d_{CB}.
$$

For positive finite reserves the absolute coefficient of g is below one. This is a local statement comparing two initial leads with the same speeds, reserves, travel draws and event order. Fresh asymmetries can enlarge the observed gap. There is no claim of indefinite locking, and the model spends finite reserves. Equal speeds, reserves and flight times remove the additive terms. Equal reserves alone give a zero coefficient at $F=\sqrt{2}-1$. For another rate law the symmetric coefficient is $2r(F)/r(F+1)-1$ when the same piecewise-constant calculation applies.

The crossing test follows sets of 5,000 histories from each listed seed at three distances. For each B renewal in [2,6) or [9,13) with a recorded successor, pair with C releases whose outbound flights overlap in the stated sense. Check both ceiling conditions and conservatively require that neither predicted next departure could reach the other before its incoming unit. Calculate both successor times and their difference. Across 241,585 eligible comparisons the largest absolute residual was below $3\times10^{-15}$. In 121,366 the observed absolute gap shrank. Multiple comparisons share histories. At d = 0.40 in the late interval, the mean absolute coefficient was about 0.096 in both batches.

The reversal test initializes a pair at C's renewal, B having renewed 0.05 earlier or simultaneously. Both speed factors equal one. Match travel draws between these histories, varying each direction independently from 0.32 to 0.48. Use 4,000 pairs for each of 20 reserve levels and also test equal trips of 0.40. The paired difference isolates the coefficient times 0.05. After 11 payments, $F=424/1024$, giving a coefficient of −0.000213669. The small residual is due to the discrete reserve. The roundoff agreement checks the implementation of the assumed law.

## 2. Does the rhythm arise and recover?

[Renewal histories](rhythm.cpp) · [Results](rhythm.txt) · [Disturbance](pulse.cpp) · [Results](pulse.txt)

The two experiments use separate seeds. Each has two batches of 4,000 starts per configuration. The hub has 1, 2 or 5 neighbours with 1, 2 or 3 units on each link at mean durations 0.25, 0.40 or 0.65. B is the hub and C is always the first leaf. Seeds repeat across settings for comparison. All reported times use model units.

For the undisturbed test interpolate the renewal count between successive recorded payments. Sample B minus C at 17 equally spaced points from 2 to 6 or 9 to 13. Exclude histories missing a bracket. Call an offset tight if its unwrapped range is at most one quarter cycle. Classify tight offsets by whether their circular mean is nearer zero or half a cycle. The log also gives mean cosine, mean sine and the mean magnitude of the within-run circular average over bracketed histories. Match B to C from another independent start with all site speed factors copied from the original start. This preserves intrinsic speed matching while removing the shared exchange history. The boost-off comparison always uses fractional reserve alone for speed.

At d = 0.40 with two units between an isolated pair, 7,829 of 8,000 real pairs were tight and nearer zero late, versus 4,411 mixed pairs. With one unit all 8,000 were tight and nearer half a cycle, versus 4,036 mixed. Similar rates alone can give tight offsets. The preferred relative position and the independent disturbance test are more informative.

At time 6 select C progress of at least 0.5 so that subtracting 0.5 needs no reversal of a payment. Keep all stocks and flights unchanged. Compare disturbed with undisturbed copies on the same per-direction sequences. From time 6 onward both members of each comparison use the same law. Law 1 uses actual supply, 0 always uses fractional supply for speed, and 2 always adds a whole for speed. The latter two still require real units to renew. Selection precedes the law change in every case.

At a sample time compute C progress minus B progress in each copy. Take the absolute difference between these offsets modulo one, using the shortest distance. This measure ignores whole-cycle slips and common time shifts. A distance at most 0.125 at the endpoint counts as recovery. It need not persist. The final two log columns separately count direct closeness of C and B in each copy. Of 8,000 ordinary pair starts at d = 0.40 with two units, 2,786 qualified. At time 14, 2,530 disturbed and 2,710 untouched pairs had direct closeness within 0.125. The recovery criterion was met in 2,460. With two and five neighbours the corresponding recovery counts were 1,119/3,445 and 890/3,400. The graph uses sample-size weighted means. The case highlighted here is exploratory.

## 3. Arrival timing and availability

[Comparison code](arrivals.cpp) · [Results](arrivals.txt) · [Opening formula](../opening_window/opening.hpp)

Start from two batches of 10,000 histories per configuration with all mean trips at 0.40. Pause immediately before C's first arrival at B from time 4 onward. For a free B, keep that arrival or return it immediately. Change mean durations only for new departures on the B–C link, leaving all already scheduled trips alone. Out is B to C and back is C to B. For two leaves use all nine combinations of 0.25, 0.40 and 0.65. For five or nine leaves use 0.40 in both directions. Each link has the indicated count of units.

Let H label holding and R immediate return. In HH, RH, HR and RR the first letter gives the history scoring B's availability, the second supplies the observation time of C's next arrival. The diagonal is observed directly. For an earlier observation stop just before that time. For a later observation intercept all subsequent C arrivals outside B until the check. This is a hypothetical availability test with those follow-ups withheld, not a claim of independent causal effects. Other links still run. The diagonal contrast is gains minus losses. Shifted counts changed follow-up times. Sum_shift adds the H time minus R time over open starts.

For example at out = 0.65 and back = 0.25, two leaves and one unit per route, the two batches separately showed +610 and +496 diagonal gains. At the H time, HH minus RH was −1,158 combined. At the R time, HR minus RR was −2,624. The schedule change more than offset worse availability at either fixed observation. Reversing the two durations gave +405 diagonal gains combined and different matched contrasts. Effects depend on direction as well as total duration.

For the separate window score use the holding history's rival schedule through the [first horizon](../opening_window/METHODS.md), with later C contacts intercepted as above. Keep initially free B with progress below one. Score the first natural follow-up from C, including gaps beyond the horizon as misses. Early denotes the initial lost interval ending at the earlier of first rival and renewal. It excludes any further losses. Late denotes the exact gain interval under that fixed rival schedule. The code checks follow-ups inside the horizon by independent event replay. Neither score assumes rivals really take identical paths after the intervention.

Swap entire next-offer gaps between adjacent eligible histories within each seed batch and configuration, leaving an unmatched last one in place. This reassigns complete observed offers including their travel durations, preserving the count and distribution. Only the landing gap enters the score. This is a timing comparison, with no requirement that reassigned trips be dynamically feasible. The log gives one swap, its paired count-scale standard errors over disjoint pairs, and the exact expected counts over uniform permutations by counting gaps inside each interval. The report uses the expectation rounded after pooling the nine symmetric 0.40 settings by stock. The three-unit late counts in the two batches were 217 and 227 against expectations of 126.6 and 125.6. With two units they were 34 and 31 against 103.2 and 99.1.

## 4. Funding a duration

[Reserve test](reserve.cpp) · [Log](reserve.txt) · [Prior policy and layouts](../opening_window/local.cpp)

Use the previous three-site model. The longest permitted short leg is $0.875\times0.96$. A funded B can reverse the offer at once or hold it at most one full cycle at speed at least $(7/3)(0.97)/2$. Hence dispatch to return is bounded by

$$
T=2(0.875)(0.96)+\frac{2}{(7/3)(0.97)}\approx 2.564 .
$$

At C an accepted refill or dispatch costs one debit. A deferred dispatch must first fund a renewal. Let w be one in that case and zero otherwise. Let z be zero for a deferred dispatch and current progress otherwise. With current fractional reserve F and at most three resident wholes, speed is bounded by $r_C(3+F)$ since the fractional reserve never grows. Require at least

$$
1+w+\lfloor z+kT r_C(3+F)\rfloor
$$

debits for k = 1 or 2. For a refill this protects the same duration from refill. This upper budget covers renewals after the action assuming no further optional spending. It is a sufficient allowance for that limited purpose. The horizon uses known route and speed bounds and k is supplied. No optimal cutoff follows.

Repeat the previous timing policy against waiting, both using the indicated guard. Retain its fixed phase bands even below ten payments where newly allowed. Guards 288, 320 and 352 are fixed parts. Each layout uses 15,000 starts from the same seed sequence, observed for five time units after activation. Under k = 1, waiting stopped 37 times and the timing policy 86 across the six layouts. Summaries of differences use only pairs completing both versions. Under k = 2 neither stopped. The timing policy reduced C's mean renewals in every layout at both k values. The fixed 320 guard yielded positive point estimates in all six. These within-guard contrasts do not establish that 320 maximizes total renewals.

## 5. Local memory for redistribution

[Network test](enough.cpp) · [Log](enough.txt) · [Previous network protocol](../opening_window/METHODS.md)

Reuse the replacement experiment with adaptive recognition, two temporary withdrawals per active site, and maximum delays 0.04, 0.08 and 0.12. Of two fresh batches of 10,000 starts, 1,494 and 1,465 passed the original four comparisons on sites 1–5. Score that same chain again in the later interval. Every arm finished funded. The report shows 19 units at delay 0.08. The log also includes 21 units.

Rule 0 keeps routes unchanged. Rule 1 redirects an excess arrival toward the other empty place at either replacement site. Rules 5, 6 and 7 additionally require at least one, two or three local renewals since the latest incoming visit from or redirection toward that other neighbour. Start with no remembered event at replacement. The memory ignores ordinary returns to the sender and has no cost. First and last count redirections in [7.5,10) and [12.5,15] respectively. Quiet means none in the last interval. Bridge and all_links count runs with positive final stock on the middle or all three replacement links, including in-flight units. Rescued and lost are paired against rule 1.

At 19 units and delay 0.08 with random allocation, rule 5 rescued 182 chains and lost 140 relative to rule 1. The 42 net gain is modest. Late redirections fell only from 1,903 to 1,812, despite the larger overall reduction. Rule 6 reduced late movements to 159 but retained fewer chains. The tests do not identify an autonomous stopping condition. Conditions and histories overlap across comparisons. All results describe this finite simulation.
