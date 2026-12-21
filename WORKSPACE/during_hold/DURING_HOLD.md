# Can the relationship continue while the traveler stays?

21 December 2026 · [Design](DESIGN.md) · [Previous tests](../engagement/ENGAGEMENT.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**One unit can stay at B while a unit B held earlier carries a reply to A.** This is a possibility suggested by C1, which describes taking in something new and releasing what was held. It raises a concrete question. After record is deducted, where does the missing part of the next whole trip come from?

In a five-unit example the pair funded 33 crossings. With the same five units and no way to fill that shortfall, the first trip reached B and the return failed. In a separate test the pair could make a late choice without synchronizing clocks. That second result depends on giving the hold credit for continued contact. The first result shows how much stronger it is to require something physically moving at every moment.

![Single-excitation location probabilities and the last choice guaranteed with local clocks](results.svg)

The panels use different models. Times, costs and amplitudes are test inputs. The results leave the existing rules, grades and falsifiers unchanged.

## 1. What actually goes back?

### Keep one whole unit in motion

Take the candidate whole hop in P1, the release in C1 and the retained record in C3. For this test read C7 and P7a strictly. While this relation exists, at least one whole unit must be in motion on it. Start immediately as A launches. Each place already holds one unit, each has one free unit, and one travels. That accounts for all five. The two prior holdings are a real initial condition. This cannot explain the first relationship between two places with no history.

On a renewal at B, the arriving unit takes the place of the one B held. Its predecessor releases 0.99 into free stock and leaves 0.01 in record. B contributes the missing 0.01 from its free balance and sends one unit to A. A does the same when it receives that trip. Identity here means tracking the source of the funds. A claim that individual units have permanent labels would be additional physics.

| Funding rule, same five units | Continuous crossings completed | Record at stop | Free at stop |
|---|---:|---:|---:|
| Released amount must fund the whole next trip by itself | 1 | 0.05 | 1.95 |
| Local free balance can fill the gap | 33 | 1.97 | 0.03 |
| Control with no repeat deduction | 40 | 2.00 | 0 |

Each flight costs 0.02 travel, 0.01 receipt and 0.01 activity per end. Each successful handoff additionally converts 0.01 into record. The first trip starts with the traveler already assembled. Stop at the final arrival before another handoff. The two holdings plus the final arrival account for the other three units. In the first row the failed exchange is never charged. The conclusion in that row concerns funding from the release alone, even though other resources are present.

**Why exactly 33?** In hundredths, $n$ flights require $5n+(n-1)=6n-1$ from the 200 free at the start. Thus 34 would require 203. Event replay achieves 33 without either end going negative. At that point the two places have 0.01 and 0.02 free. There are still **3.03 units outside record**. This is a limit for this allocation, price list and fixed holdings. It says nothing about what could happen after dismantling a holding.

The experiment also changes a choice at B as the first arrival comes in. If B can mark the departing predecessor with that choice, A sees the difference at time 2. With that coupling off, identical payments and trips convey no difference. We supplied a readable mark and assigned it no separate price. C1 supplies a reason to examine the predecessor. The timely release, immediate reuse, top-up, mark and return direction are additional assumptions. In particular, a positive interval with all units stationary ends strict coverage at the first arrival. An independent delay between every receive and send cannot be hidden by a generous free balance.

### Can the incoming unit itself do both jobs?

Now remove the earlier holdings and study a single excitation. Time zero here is arrival at B. Two local modes at B exchange amplitude, and the second can release it. With $g=|V|/\hbar$, width $\Gamma$ and real amplitudes $a,b$ after a phase convention, use

$$\dot a=-gb,\qquad \dot b=ga-\Gamma b/2,\qquad (a,b)(0)=(1,0).$$

This choice reproduces the two local rates in C8. It also gives a direct accounting identity. The probability still local is $H=a^2+b^2$, so $\dot H=-\Gamma b^2$. The script checks the outgoing integral independently against $1-H$. Choose a fraction $\eta$ of the output to return to A with flight time one. The rest is diverted. This return path is supplied in the test. C8's width alone does not pick a destination.

At time 0.25 change a local marker that affects only later outgoing symbols. For $g=0.5$, $\Gamma=4$, $\eta=1$ the location probabilities and the best chance of reading an equally likely binary choice are as follows.

| Time since arrival at B | Still at B | Flying back | Arrived at A | Best guess at A |
|---:|---:|---:|---:|---:|
| 1.25 | 86.34% | 13.29% | 0.36% | 50.00% |
| 2 | 72.19% | 18.68% | 9.14% | 54.39% |
| 3 | 55.60% | 16.59% | 27.81% | 63.72% |
| 5 | 32.58% | 10.00% | 57.42% | 78.53% |

At 1.25 the little that has already arrived left too early to carry the change. Let $F(t)=1-H(t)$ for positive times and zero otherwise. The difference between A's two outcome distributions, measured by total variation, is

$$D(t)=\eta\,[F(t-1)-F(\min(0.25,t-1))]\le 1-H(t).$$

A can guess correctly with probability $(1+D)/2$. The possible readings are no arrival, unmarked arrival and marked arrival. The bound is for this single-excitation experiment with no independent reference at A, no other field carrying the choice and no second source. A run in which the unit is fully at B has no excitation at A. The percentages describe repeated trials. Counting 72% held and 9% returned as simultaneous uses of a whole unit would count the wrong thing.

Closing the output or directing all of it elsewhere removes the effect at A. The latter leaves B's decay unchanged. Testing couplings 0.5, 1 and 1.5 at width 4 crosses the C8 broad-channel boundary. Even the broad case still needs the chain to reach $N$ for C8 engagement. There is no such chain in the amplitude calculation. This tests a contact and a possible handoff mechanism. It does **not** derive the persistence of a completed engagement.

[Carrier and renewal code](carrier.py) · [Accounting and controls](carrier.txt)

## 2. Can they coordinate using their own clocks?

Use the [previous timing account](../engagement/timing.py), separate from the strict motion test. Each end starts with 2.50 free. Charging 0.03 to the sender and 0.01 to the receiver locks a whole traveler. Each end also spends 0.01 per unit of elapsed time. The receiver pays an extra 0.01 to read the final choice, including on silence. A flight lasts $1\pm A$ and a unit becomes reusable at age $2\pm E$. Coverage lasts until release. Each local timer can run anywhere from $1-d$ to $1+d$ times the reference rate. The reference is for auditing only.

### The rule both ends can follow

Agree on opening roles and an even number of ordinary launches. One side opens with a single trip. The other sends twice, then the first sends twice, and so on, ending the ordinary sequence after the first trip of a pair. Each side advances its own count on sending or receiving. If it goes next after a receipt it starts a short timer. If it goes again after its own departure it starts a longer timer. Each ordinary arrival precedes the next launch. No endpoint reads the time on the opposite clock.

The sender of the last ordinary trip repeats it to maintain coverage. Its partner waits until its local receipt clears, waits a small positive margin and chooses whether to reply. The sender can tell silence by its own timeout. The optional reply may overlap the flight going the other way. All ordinary trips are paid. An additional fee control charges 0.01 for an acknowledgment mark on every ordinary trip after the opening.

| With $A=E=d=0.01$ | Ordinary trips | Time of final choice across allowed histories | Both answers known by |
|---|---:|---:|---:|
| Strictly alternate, base fee | 12 | 23.398–23.850 | 24.9264 |
| Paired sends, extra fee | 32 | 62.311–63.550 | 64.6264 |
| Paired sends, base fee | 36 | 70.094–71.490 | 72.5664 |

Strict alternation repeatedly asks a place to send while it is waiting for the previous receipt to clear. After balanced trip counts, the side that just sent has already collected older receipts. It can send again while the other side waits. This explains why changing the order matters. The counts above compare these fixed timer choices and even sequence lengths. They are not global optima. The pairs still need agreed roles, known uncertainty bounds, reliable arrivals and a way to detect release.

### Check the worst case

For margin $m=0.005$ set the two local waits to $(1-E-A-m)(1-d)$ after receipt and $(2-E-m)(1-d)$ after sending. The latest resulting gap in either case is $2-E-m$, leaving positive overlap. An unprotected one-unit wait after receipt permits a gap of 2.0201 when release can occur at 1.99. For the final choice wait $h=m(1+d)$ locally after release. From the last ordinary launch the sender sets its silence timer to $(2+E+h/(1-d)+1+A+m)(1+d)$. Even a fast clock waits long enough.

The script bounds both extremes of each gap, checks coverage through the slowest timeout and computes the least available balances before releases and at the deadline. In the 36-trip case the minimum guaranteed slack is about 0.00434. A separate event replay uses local counters, both messages, simultaneous early and late extremes and 64 mixed histories per message for each of 24 settings. The next longer paired sequence fails on the late path. All costs through silence are included.

[Local timers and checks](local_time.py) · [Timing bounds](local_time.txt)

## 3. Does record by itself recover the flow?

The [previous coordination rule](../engagement/coordination.py) lets both places compute a common count. It is half the total paid in hundredths after balanced opening fees. One ordinary crossing adds three, simultaneous opposite trips add five. Both sites feed that count to the same deterministic function and use complementary sending thresholds. Here the P1 target for the mean signed number of trips is $J=\ln(x/y)/30$ for ready balances $x,y$. A left-only trip scores +1, right-only −1 and a double trip zero.

We now require **exactly** the same two balances and the same direction or directions of the last locked receipt. Retain only opportunities where all three actions are affordable. For each state count each distinct paid count once, even if many starting histories reach it. This weighting asks about sensitivity to history. It gives no empirical frequencies for nature.

- With opening balances 1.15 to 7.90 in steps of 0.25 and the three previous openings, 10,282 states recur with at least two counts. In 6,406 the next action varies.
- For example, left has 1.41, right has 2.41 and the last trip came from the right. Counts 24, 374 and 549 produce left trips. Counts 49, 149 and 174 give right trips. Their equally weighted net is zero against a small target of −0.01787.
- With spacing 0.05, 55,488 starting histories give 18,461 states with at least eight distinct counts. Of those, 18,446 give more than one action. The signed flow error is 0.23860, averaging absolute differences of state means with each observation equally weighted. Among 190 states with at least 16 counts the error is 0.18221. This changes the selected states, so it cannot establish convergence.

Different single moves at the same balance are compatible with a mean law. To isolate averaging, hold those same 18,461 states fixed and give each the same number of independent preparations. These are numerical controls. In the closed ledger the total outside record decreases on every trip, so an identical state cannot recur along a single trajectory.

| How the next action is selected | Mean absolute signed flow error after 8 | After 32 | After 128 | After 512 |
|---|---:|---:|---:|---:|
| Cycle the first eight observed counts | 0.26098 | 0.26098 | 0.26098 | 0.26098 |
| Use consecutive integers starting at the first count | 0.16508 | 0.20270 | 0.13308 | 0.02437 |
| Carry the past rounding error for this state | 0.02453 | 0.01673 | 0.00396 | 0.00094 |
| Erase that error before each choice | 0.98804 | 0.98804 | 0.98804 | 0.98804 |

The consecutive integers are an artificial input. Actual payment increments skip integers. The last two rows use the old target shares for three actions, add them to three running balances, take the largest and subtract one from that balance. Ties take the first action. The shares already encode P1. Each state is given its own memory across preparations.

There is a useful bound for that memory. The three balances sum to zero after each choice. Just before selecting the largest they sum to one, so the largest is at least 1/3. Subtracting one keeps it at least −2/3. The others only increased. Starting at zero, none can therefore exceed 4/3 after a choice. The difference of the two single-trip balances stays within ±2. After $k$ visits the absolute error in mean signed flow is at most $2/k$. This is a way to *implement* a supplied flow with bounded cumulative error. It leaves the origin of the logarithm and the physical cost of memory open.

[Exact matches and controls](matched.py) · [Results](matched.txt)

## 4. When is it worth paying for an update?

Use the [previous guarded reserve policy](../engagement/shocks.py). Four units fund both places, including a common reserve of 0 through 0.06 in steps of 0.0001. Every comparison uses the same 601 starting reserves and opening direction. Upkeep is 1%. Immediately after choosing the second launch, its sender learns of a private expense. A report rides that trip, is paid by the sender and affects future decisions only. With silence the pair follows its original plan until a proposed action is refused or the plan ends normally.

The sender can check whether the known next proposal still fits its private balance. Longer forecasts rely on the deterministic future policy and the absence of further surprises. In the script the depth of the first refusal along the silent plan implements these checks. A comparison of both full continuations is included as an ideal benchmark. Forecasting itself is unpriced.

For a 0.20 expense, report price 0.01 and left opening, the following are totals across 601 separate runs. A refusal means an old plan tried an unaffordable move. A current plan may voluntarily stop at the very same time.

| Report when… | Reports | Total report cost | Refused moves | Runs extended vs silence | Mean duration |
|---|---:|---:|---:|---:|---:|
| Never | 0 | 0 | 394 | 0 | 6.52063 |
| Always | 601 | 6.01 | 0 | 102 | 6.86007 |
| The next move would fail | 204 | 2.04 | 190 | 102 | 6.86007 |
| Any future move would fail | 394 | 3.94 | 0 | 102 | 6.86007 |
| The full forecast gives more time | 102 | 1.02 | 292 | 102 | 6.86007 |

Checking the next two proposals gave the same result as checking one here. At reserve 0.0102, reporting extended service from 2.9 to 4.9. Opening on the right removed the benefit in this grid. For an expense of 0.05 and a report costing 0.01, no duration changed in either direction.

**Price can reverse the result.** With a 0.10 expense and a 0.05 report, always reporting shortened 190 left-first runs. At reserve 0.0411, service fell from 10.9 to 8.9. With a 0.05 expense and an expensive 0.15 report, the immediate warning rule missed 102 small improvements while avoiding 292 losses. The changed balance can change which schedule the policy chooses. That is an effect of this decision rule. It gives no general advantage to destroying resources.

[One-shot warning policies](notice.py) · [All prices and starting directions](notice.txt)

## Next tests

1. **Give renewal a positive duration.** Can the same five units maintain a full quantum in motion throughout a handoff, with the cost of any overlapping exchange charged explicitly?
2. **Start without earlier holdings.** Can two places establish the proposed exchange from an initial allocation and local commitments? Track the first release, the funding of its shortfall and what communicates the return direction.
3. Try the local timers under strict in-motion coverage. Measure how much of the late choice depended on crediting storage as contact.
4. Replace memory for each exact balance with one affordable running memory. Test the flow on realized paths and let private expenses disturb that memory, with a price for resynchronizing.

## Reproduce

Run from this directory in the original workspace. Keep [engagement](../engagement/) and the sibling directories used by [activity](../activity/). Tested with Python 3.12, NumPy, SciPy and Matplotlib. The dense matching pass takes most of the time. Floating-point last digits and SVG serialization may vary between environments.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in carrier local_time matched notice; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Figure code](figure.py) · [Chart](results.svg)
