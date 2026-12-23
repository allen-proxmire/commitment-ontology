# An exact first-opening calculation for one place

[Plain-language report](OPENING.md) · [Previous first-offer study](../first_offer/METHODS.md) · [Reproduction script](verify.sh)

Run `sh verify.sh` here in a full checkout with Python 3 and g++ supporting C++17. Keep assertions enabled. The script builds the earlier temporary engines, compiles eight tests, regenerates the diagram and compares the outputs by bytes. Floating point differences can affect the final digits across platforms.

## 1. Derivation

[Interval formula and event replay](opening.hpp) · [Random checks](verify_window.cpp) · [Results](verify_window.txt) · [Example](example.cpp) · [Trace](example.txt) · [Figure source](figure.py)

Use a local time origin of zero when a first whole reaches a free place at B. Let x be B's progress, F its free supply in wholes before arrival, and s its speed factor. Assume 0 ≤ x < 1, 32/1024 ≤ F < 1 and no other fractional changes before the first renewal. With a whole held, excess arrivals pass immediately and have zero duration in stock. B holds at most one unit, renews as soon as funded and ready, resets progress to zero, pays 32 parts and releases the visiting whole. With no whole it advances to a ceiling of one. Events are strictly ordered. Exclude coincident arrivals and renewals from the mathematical claim.

Compare holding the first arrival with immediately returning it. Every subsequent rival arrival has an identical scheduled time in both histories. A follow-up tests the place at time h, before any transfer at h. All arrivals other than the first and this follow-up count as rivals, regardless of origin.

### Rates and the time gained

Write the empty and occupied rates as

$$
u=\frac{7s}{3}\frac{F}{1+F},\qquad
v=\frac{7s}{3}\frac{F+1}{F+2}.
$$

With the first unit held, B renews at $\tau=(1-x)/v$. Let a denote the first rival time and c the first rival time strictly after $\tau$. A missing arrival has time infinity.

Suppose $0<a<\tau$. If B turned the first unit away, its progress at a is $x+ua<1$. The rival takes the place. The next renewal in this history occurs at

$$
T=a+\frac{1-x-ua}{v}=\tau+\alpha a,\qquad
\alpha=1-\frac uv=1-\frac{F(F+2)}{(1+F)^2}=\frac{1}{(1+F)^2}.
$$

The constant speed factor cancels from the fraction of the head start converted to an advantage. It still affects the absolute renewal time. More generally, for any two constant rates $0<u<v$, the same argument gives $1-u/v$. The specific inverse square here comes entirely from the assumed saturation law. This is a statement about reserve size, with no spatial variable.

### Necessary and sufficient condition for an advantage

Take $0<h<H=\tau+1/v$. This conservative horizon keeps the holding history from renewing twice. After release, even with a new whole, its rate cannot exceed v because the debit reduced the reserve. If it receives a rival at c within that horizon, it is occupied from c to H.

Within this interval, the follow-up succeeds only in the holding history precisely when

$$
a<\tau,\qquad \tau<h<\min(\tau+\alpha a,c).
$$

The advantage therefore has width

$$
W=\begin{cases}
\min(\alpha a,c-\tau),&a<\tau,\\
0,&a>\tau.
\end{cases}
$$

**Proof.** Before $\tau$ the holding history has no room. If no rival arrives by $\tau$, both histories are empty after $\tau$ until the first rival, which then occupies the holding history for the rest of this horizon. There is no advantage. Otherwise the first rival is turned away in the holding history while it occupies the other history until T. The holder has room from $\tau$ to c. Their overlap gives the interval above. If a further arrival occurs after T but before h it also reaches the holding history after $\tau$, so it cannot create a second advantage here. No claim about later cycles follows. If x is already one, an available whole produces immediate renewal, and this particular positive interval is empty.

### A bound on the disadvantage of untimed offers

The holding history loses every opportunity in $(0,L)$ where $L=\min(a,\tau)$. For a uniform follow-up on $(0,H)$ and fixed rival schedule,

$$
P(\text{holding alone wins})=W/H\leq\alpha L/H,\qquad
P(\text{returning alone wins})\geq L/H.
$$

Subtracting these probabilities gives the change in acceptance, at most $-(1-\alpha)L/H$. This is strictly negative for positive L and F. For a nonincreasing conditional density over the same interval, an interval of width W entirely after L has at most $W/L$ times the probability mass in the first L. The same ratio bound follows. A positive average effect requires different timing weights or a change to the comparison assumptions. In particular, a shift in the follow-up time between replays is outside this proof.

### Random competitors

For m independent rival times uniform on $(0,H)$ and a fixed follow-up $h=\tau+d$, take $0<d<\alpha\tau$. No rival may arrive in $(0,d/\alpha)$ or $(\tau,\tau+d)$, and at least one must arrive in $(d/\alpha,\tau)$. The first restriction matters because an early competitor starts accelerating B too soon in the return history. The resulting probability of an advantage is

$$
\left(1-\frac{d+d/\alpha}{H}\right)^m-
\left(1-\frac{\tau+d}{H}\right)^m.
$$

It is zero outside that positive range within the first horizon. A separate Monte Carlo check used F = 0.5, s = 1, x = 0.25, 40,000 starts per cell, seed 146210000, and offsets 0.1, 0.5 and 0.9 times $\alpha\tau$. With four rivals the respective predictions were 68.13%, 17.59% and 1.29%, against simulated 68.19%, 17.83% and 1.27%. The random replay table uses a different design, drawing x uniformly, F uniformly in integer parts 64 to 1,023 and s uniformly from 0.97 to 1.03, with independent uniform h and competitor times over each resulting horizon. Two streams beginning at 142860000 and 144200000 use 50,000 starts per competitor count. Across 700,000 trials an event implementation agreed with the sign test for a holding-only success in every case. Additional checks sample just inside and outside the calculated boundaries. This verifies implementation under the assumptions.

### Earlier three-site route

[Instrumentation](extend.py) · [Comparison](oldroute.cpp) · [Log](oldroute.txt) · [Model details](../first_offer/METHODS.md)

The prior exchange uses four circulating wholes between A and B, two additional wholes at C, and initial reserves of 776 parts. A and B keep one whole each and return excess. B departures pass C toward A. At a third arrival C sends one unit on and offers one toward B at renewal. A paid refill takes C from one to two. This diagnostic sends the next offer immediately at refill. Renewals, refills and dispatches each cost 32 parts. Stop after five units from activation or at the first unaffordable charge. Both balance and six whole units are checked after funded events. The assumed clock and simplified transport do not implement the full P1 current or P6 travel expenditure.

The illustrated history, seed 115820001, was selected in the previous study. At first contact F = 520/1024 and x = 0.224244648. Measured from the first dispatch, holding releases at 1.015049593 and the alternate one-rival release is due at 1.090306811. The plotted rows are potential availability in a one-rival replay before a follow-up. The original observed follow-up arrived at 1.046403378. Later points in the diagram extrapolate the specified one-rival comparison without first delivering that follow-up.

The previous two batches use starting seeds 115820000 and 117710000 and the fresh batches 155730000 and 157530000. Each uses 15,000 starts per layout, with activation uniform on [4,5). Layout 0 fixes the midpoint. Layout 2 changes the route fraction among 0.125, 0.5 and 0.875. Require both second landings, a free first contact, a second landing after the first and h below H. The matched subset further requires identical second landing times and identical intervening rival schedules to 1e−9. The formula is applied to the holding history's arrivals, then compared with the paired outcome.

| Fresh layout | Inside horizon | Matched schedules | Holding alone wins | Returning alone wins | Sign errors among matched | Errors before requiring a match |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Midpoint | 15,625 | 14,524 | 1,941 | 3,935 | 0 | 156 |
| Changing | 11,643 | 8,230 | 293 | 4,437 | 0 | 160 |

Matching uses both outcomes' event histories. This is a retrospective check. The additional network test below makes a forecast before running either continuation.

## 2. Competition in a closed network

[Network](crowd.cpp) · [Actual next arrivals](crowd.txt) · [Scheduled observations](probe.cpp) · [Observation log](probe.txt)

One hub B has a single place shared by all its neighbours. Each neighbour has one place and exchanges only with B. Every link has a fixed number of mobile wholes, initially flying in independent random directions with random residual times. Each site uses the same initial reserve, speed distribution, renewal charge and retention rule as A and B. The contact measured here is an ordinary travelling whole. There is no special C refill or dispatch fee in this extension. An excess arrival goes directly back along its own link. Once a site renews, its held whole does the same. Each trip takes 0.4 times a uniform multiplier from 0.8 to 1.2. Direction-specific draw sequences are shared in departure order across replays. Integer balance and active stock are checked throughout each physical history.

### Actual next contact

Select the first arrival from leaf 1 after time 4 regardless of phase or vacancy. In the reference run the hub treats it normally. In the intervention it reflects this arrival immediately. Observe whether the next actual arrival from leaf 1 finds room in each run. All sampled first and second contacts occurred by times 10 and 14 respectively. Busy first contacts have identical continuations. No cases are selected for a favourable phase.

Two streams from 150210000 and 152630000 each use 4,000 starts per cell. The number of rivals is 1, 2, 4, 8 or 15 and each route carries 1, 2 or 3 wholes. Pooling all 15 designs with equal weight gives the 120,000-run table. The same seeds are reused across designs, so this pooled comparison is descriptive. The follow-up times changed in 19,088 starts. Of the 3,572 gains and 7,223 losses, only 289 gains and 3,315 losses had the same landing time to 1e−9. Equal landing times alone do not guarantee identical competing arrivals.

Two additional batches from 173850000 and 175820000 each allocate 12 mobile units across 2, 3, 4, 6 or 12 equal routes. With 11 rivals and one unit per route there were 396 gains and 78 losses in 8,000 starts. All of those outcome changes had changed landing times. In the other four designs with 12 units, holding reduced acceptance on average. These comparisons vary the number of particles and their own reserves as well as the allocation of mobile units.

### Advance calculation and common-time observations

Each leg takes at least 0.32. A departure from B cannot alter an arrival back at B in under 0.64 through these routes. At first contact a separate scheduling calculation advances only the leaves and existing flights, using the pre-drawn flight sequences and omitting future hub departures. This external observer has access to information not assigned to C. In the main network design 8,004 starts had a free first place and a next arrival within this limit and H. The interval test predicted 142 holding-only wins with zero classification errors. The code also checks the forecast arrival schedules against both actual timelines. Among the 6,399 cases with a follow-up less than 0.32 away there were no holding-only wins. Coverage limits matter.

In a fresh experiment choose the observation times at first contact using B's own progress and rate. Use $h=\tau+f\alpha\tau$ for f = −0.1, 0.1, 0.5 and 1.1. Observe vacancy in both live histories with no extra delivery. All intervening arrivals, including further visits from leaf 1, are ordinary traffic. The two batches from 177680000 and 179320000 use 5,000 starts per cell, the same rival counts and either 1 or 3 units per route. Of 100,000 starts, 25,690 had an empty place and progress below readiness at first contact. The observations are correlated across offsets.

| Offset f | Open holding | Open reflecting | Only holding | Only reflecting | Forecastable observations | Forecast holding-only wins |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| −0.1 | 0 | 5,336 | 0 | 5,336 | 17,194 | 0 |
| 0.1 | 21,544 | 9,364 | 12,705 | 525 | 9,609 | 6,159 |
| 0.5 | 11,031 | 9,888 | 3,298 | 2,155 | 6,023 | 1,351 |
| 1.1 | 7,244 | 10,992 | 875 | 4,623 | 4,377 | 0 |

All 37,203 observations inside both the horizon and feedback limit agreed on whether holding was decisive. The 875 gains beyond the maximum offset were outside this joint guarantee. This does not give a particle a means to forecast another site's state.

## 3. Reserve and phase policy

[Search](local.cpp) · [Search log](local.txt) · [Stress test](stress.cpp) · [Results](stress.txt) · [Travel layouts](../supply_information/travel.hpp)

Use the three-site experiment with activation uniform on [4,6), 32-part charges and a 320-part local reserve threshold. Below it new arrivals continue toward A. The baseline keeps refills and waits for renewal to dispatch on a third whole. Candidate actions allow passing a third arrival onward, dispatching immediately on the third arrival, or sending a paid direct offer at refill. The only rule inputs are progress eighth and fractional reserve in charges, divided at 12 and 14 charges. Every rule is evaluated for five units of time after activation or to reserve failure.

We search by changing one action choice at a time. For each of four layouts and four outcomes (renewals at each site and C offers accepted), let g be the gain per start over baseline. Minimize the sum of exp(−70g) terms with a penalty of 100 per early funding stop. This emphasizes outcomes with small or negative gains. Start at the baseline and the previous midpoint rule, test 72 single changes per round and allow up to nine rounds. Training uses 1,000 starts from 160610000 per layout and selection 4,000 from 162510000. The layouts for both stages are 0, 2, 3 and 4. The selected masks are printed in the log as pass, direct and immediate ordinary dispatch.

| Charges available | Rule when a third unit arrives |
| --- | --- |
| Below 10 | Continue toward A under the common guard |
| 10 or 11 | Dispatch immediately in eighths 0 and 1 |
| 12 or 13 | Wait to renew |
| 14 or more | Dispatch immediately in eighths 0, 1, 2 and 6 |

All unlisted phases wait. The selected rule keeps paid refills. Its search did not identify a need for the direct refill action. This is a supplied policy, with no autonomous learning or proof of optimality.

Test streams from 164910000 and 166110000 each have 15,000 starts per setting. Layout 1 has an unknown fixed fraction. Layout 3 changes faster, 4 redraws intermediate distances and 5 uses a repeating travel schedule. At the default threshold, total renewal gains per start averaged 0.15443, 0.12723, 0.10273, 0.09230, 0.11320 and 0.13497 in layout order. At layout 2 the gains for A, B, C and accepted offers were 0.05540, 0.02350, 0.02383 and 0.02497. The two paired standard errors for total renewal gain were about 0.0055. The mean hit differences at the midpoint and on the faster schedule were −0.0043 and +0.0034, with batch standard errors about 0.0061 and 0.0050. Mean gains need not hold for every start. More activity spends more reserve.

The stress check from 181620000 uses 12,000 fresh starts per setting. Rule 0 is the selected rule, 1 and 2 apply the two immediate-send masks across all reserve bands, and 3 always dispatches immediately at an eligible third arrival. It also varies the guard to 288 and 352 without moving the other bands. No paired start stopped for funding in that check. In layout 2, C's renewal gains at 320 were +0.02742, −0.05058, −0.07692 and −0.08858 respectively. The guard sensitivity and weak hit gains preclude claiming a general improvement.

## 4. Interaction between local responses

[Network modifications](combine.py) · [Combined test](combined.cpp) · [Results](combined.txt) · [Previous definitions](../first_offer/METHODS.md)

The prior six-site ring and separate pair start with three units per link. From 12,000 starts beginning at 169110000 and 171310000 (6,000 each), 1,721 five-site chains qualified at mean flight time 0.30. Four directed comparisons from site 1 through site 5 must pass in [1,6), with bracketing cycles ending before 7.5. Each requires at least three renewals, all in the first or last quarter of the next site's cycle and at most half a turn of relative drift. Check the same chains again in [9,14). At 7.5 remove site 0's routes, connect 6 and 7 to opposite ends and make their mutual link available. Twelve visiting units stay on the inner links. Distribute seven or nine more across the replacement links, retiring any balance explicitly. Use 3,3,1 or 3,3,3, or start one on each end and randomly assign the rest to the three routes with equal probabilities.

Only after the change, apply delayed recognition at all seven active sites. Each has two 32-part withdrawals into escrow for 0.05 starting uniformly in [8,10) and [11,13). A 32-part drop schedules a check with a uniform delay from zero to L on an independent per-site stream. At a positive check release all visits currently held. Compare a fixed progress window of 1/8, an adaptive window equal to current speed times L and a conservative fixed window of 1.77 L. The latter two assume a known maximum delay. Independently enable the following local routing rule at 6 and 7. When an arrival finds its local slot occupied, redirect it toward the other neighbour if that neighbour's local slot is empty. Otherwise send it back on the original link. Routes are supplied. No explicit sensing or rerouting cost is charged.

The log gives the counts for each window without and with routing. The paired interaction is the mean of both − adaptive alone − routing alone + baseline, calculated per start. In the 19-unit random case at L = 0.08 this gave +0.03719 with paired SE 0.01147. The same comparison for the prepared 3,3,1 allocation gave −0.01104 with SE 0.01155. At L = 0.04 the random case had zero measured interaction. All tested arms finished funded. These exploratory comparisons reuse histories across settings.

No part of the study identifies the underlying model with experimental particle physics. The derivation depends on a single place, a specified rate law, and the stated comparison of arrival schedules.
