# Can one departure get two places working together?

[Plan](DESIGN.md) · [Previous experiment](../three_shadows/THREE_SHADOWS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**One independent start suffices if the sender can act again while the first unit is moving.** A sends twice. B learns of the activity only on arrival. The second traveler keeps the relation fed while B handles the first. B can then answer in time.

One traveler alone fails under the same local rules. The extra departure has a cause and a cost. We still supply two places, a possible route, two slots that can carry units in the same direction, the first action and local rules. We have removed the need to arrange a separate opening at B. How a first pair is selected remains open.

![The first two journeys from A overlap. On the five-unit budget a narrow range of initial splits gives 18 continuous trips.](results.svg)

## 1. What the five units can do

Use the strict reading of C7 and the candidate feed in P7a. At least one unit must be moving at every instant. Exact handoffs count. A unit being processed or held cannot cover a gap. This is a test of continuous feed. What becomes of a place after the last relation fails is a further question.

A trip takes 1. A landing requires 0.40 of processing, followed by 0.02 to react. If only receipts trigger replies, the first trip ends at 1 and B can send at 1.42. Nothing covers the intervening 0.42.

Now let the opening action trigger one local follow-up at A after a delay $g$. Each landing still generates one opportunity to reply. There is no further automatic follow-up. To bridge the opening, the second trip must start by 1 and reach at least 1.42. Thus $0.42\le g\le1$. Even reusing the processing and reaction interval of 0.42 works. At that boundary the handoff has no slack. The opening rule itself remains an assumption.

Take $g=0.72$. Both ends start with empty holdings. Sending costs 1 unit plus 0.02. Landing costs 0.01. The first unit processed at a place becomes its holding. Each replacement releases 0.99 and leaves 0.01 as record. Each end also spends 0.01 per unit of elapsed time through settlement. The readiness threshold is 1.054 free at the sender. The timer has no separate charge. These are experimental prices.

| Free at A | Free at B | Trips before the first break |
|---:|---:|---:|
| 2.50 | 2.50 | 4 |
| 3.13 | 1.87 | 4 |
| 3.14 | 1.86 | 5 |
| 3.30 | 1.70 | 12 |
| 3.52 | 1.48 | 18 |
| 3.60 | 1.40 | 14 |

Why does one hundredth matter? At 2.84 A is due to send the fifth trip. Its first receipt has become a holding. Nothing has yet been released. A needs an initial $2(1.02)+0.01+0.0284+1.054=3.1324$. Too much at A eventually starves B.

Across all 501 hundredth splits, 74 paid for at least five continuous trips. A began with 3.14 through 3.87. Only 3.51 through 3.54 reached 18. Six splits left unpaid bills and are excluded from successes. Other thresholds and spacings change the range. Eighteen is the best for this sweep. We have no general optimum.

### Did the relationship run out of possibility?

At the 3.52 split, see what B can actually use.

| Time | Event | Free at A | Free at B |
|---:|---|---:|---:|
| 12.78 | B's next opportunity | 0.0422 | 1.0222 |
| 13.08 | Last moving unit lands | 0.0392 | 1.0092 |
| 13.48 | Replacement releases 0.99 | 0.0352 | 1.9952 |

B misses the threshold. Even sending for the bare 1.02 would leave just 0.0022, too little to pay for the next 0.30 of activity before landing. At settlement **2.0304 free + 2 held + 0.9696 record = 5**. The release arrives 0.40 after motion ends. Later funds might pay for a restart. They cannot repair an earlier interval of empty passage.

[Local rule and independent replay](opening_one.py) · [Splits and balances](opening_one.txt) · [Figure](figure.py)

## 2. Can the meeting do both jobs?

An encounter between opposing travelers already needs a traveler from B. Here B responds at 1.42. The first opposing encounter happens later. It cannot cause that response. The first arrival itself has already given B the cue.

Keep the same split and delay. Slow only A's second trip so it would take 1.50. It meets B's first reply at 1.74. Let both continue in their original directions.

| Rule at the meeting | Second arrival at B | Next B departure | First reply lands at A | Funded continuous trips |
|---|---:|---:|---:|---:|
| Keep speeds | 2.22 | 2.64 | 2.42 | 3 |
| Exchange speeds | 2.06 | 2.48 | 2.76 | 18 |

Keeping speeds leaves a gap of 0.22. Exchanging them leaves an overlap of 0.28. Neither endpoint has to detect the meeting. The arrival times change what it can do.

With unchanged speeds, duration $D$ needs $g+D+0.42\le2.42$ for this handoff. Exchange makes the two arrival times differ by $1.42-g$, so the overlap is $1-g$. At 0.72, 29 of 61 durations from 1.00 to 1.60 reached 18 trips unchanged, and all 61 did after exchange. Equal speeds give identical paths. Here we audit affordable prefixes with exact meeting times, without the readiness threshold. The encounter law is supplied.

[Encounter calculation](encounter.py) · [Duration sweep](encounter.txt)

## 3. Which local choice gives the logarithm?

We already knew the [target and other ways to obtain it](../flow_summaries/FLOW_SUMMARIES.md). Try a local count. Start with a **hypothetical** amount equal to the free stock $x$. Keep a uniformly chosen fraction of that amount. If the result exceeds 2, count one and repeat on what remains. Otherwise stop. Actual travelers stay whole.

At 4, a first cut has a half chance of leaving more than 2. Some trials then succeed again. The mean total is about 0.693. Doubling from 4 to 8 adds the same average count as doubling from 8 to 16.

For $x>2$, conditioning on the first remainder gives

$$
xM(x)=\int_2^x [1+M(y)]\,dy.
$$

Differentiation gives $xM'(x)=1$. With $M(2)=0$ this yields $M(x)=\ln(x/2)$. The counting rule never evaluates a logarithm.

**We can also run the reasoning backwards.** Assume independent, identically distributed fractions $U$ in $(0,1)$ and one point per successful cut. Put $t=\ln(x/2)$ and $G(t)=\Pr(-\ln U<t)$. If the mean score is exactly $t$, conditioning on the first cut requires

$$
t=G(t)+\int_0^t G(s)\,ds.
$$

The first term counts success. The integral is the expected remaining score. This equation forces $G(0)=0$ and $G'=1-G$, hence $G(t)=1-e^{-t}$. That is exactly uniform retention if required for all stocks. If required only on the continuous interval 2 through 32, fractions at or below 1/16 are indistinguishable failures. A few sampled stocks alone cannot establish uniqueness.

This narrows the physical question. What gives each possible remainder equal weight? Merely keeping half on average fails. At 4, averaging two independent uniform fractions gives a mean score of 0.573 in 60,000 trials, versus 0.699 for one uniform fraction. Picking uniformly among smaller whole amounts gives exactly 0.25 in expectation.

With $q$ equally spaced candidate levels per unit, a starting rank $n=qx$ picks uniformly from 0 through $n-1$. The mean is zero through rank $2q+1$, then accumulates $1/j$ for ranks $j=2q+2$ to $n$ by subtracting successive first-cut equations. Finer resolution approaches the logarithm. CO has yet to supply that resolution or the uniform choice.

[Local sampling and control results](cuts.txt) · [Finite resolution calculation](resolution.py) · [Results](resolution.txt)

### Turning the count into actual departures

For the remaining tests, two external supplies restore free balances at departures and final settlement. Each end already has a holding. Sending costs an extra 0.01 for timing. We keep the previous calibration. Sampling, memory and clock adjustment have no independently measured price.

Every six scores give 90 base intervals plus one interval per point, up to 17 extra. Unused points wait for the next batch. Mix short and long gaps of 0.72 and 1 to spend 77.40 time per batch, carrying less than 0.28 rounding error forward. The first gap is always short. For mean scores below $17/6$ the incoming points on average fit, and the mean gap tends to $d(x)=0.86/(1+M(x)/15)$. At 32 the waiting count peaked at 161 over 10,000 batches. Limiting storage to 32 dropped 1,194 points. At 64 the unconstrained queue ended with 38,908 waiting. The rule saturates.

Use [the previous handover](../three_shadows/THREE_SHADOWS.md) after the single opening. Each trip sets the interval leading to the departure two turns later. Each sender adds its chosen gaps and hands that sequence to the other end each time the sum crosses 1.72, retaining the excess. The two handover counts differ by at most two, since each sequence changes direction on each handover. Hence the accumulated gaps at A and B differ by a bounded amount. Each accounts for half the elapsed time in the long run. The signed trip rate is therefore

$$
J=\tfrac12(1/d(x)-1/d(y))=(M(x)-M(y))/25.8.
$$

| A and B | Actual 20,000 departures, one seed | Mean from 32 pairs of long local streams | Whole ranks, ideal limit |
|---|---:|---:|---:|
| 4 and 2 | 0.02713 | 0.02687 | 0.00969 |
| 8 and 4 | 0.02870 | 0.02676 | 0.02459 |
| 16 and 8 | 0.03486 | 0.02666 | 0.02569 |
| 32 and 16 | 0.03264 | 0.02675 | 0.02627 |

The uniform prediction is 0.02687 throughout. Short histories visibly scatter. The longer estimates use 2,500 batches per end and the half-time formula, separately from the event simulation. This is a conditional way of obtaining the earlier shape. The price scale, batching and mechanism were chosen with that shape already known.

[Gap generator](cuts.py) · [Stream estimates](resolution.txt) · [Actual runs](single.txt)

## 4. Can the two clocks stay together?

Only A has an initial event. A uses the first short gap to schedule its own follow-up and begin the second sequence. B wakes on the first landing and subtracts the expected short flight from its local reading to estimate when A started. The clock origins can differ. Both ends already know the rule, travel conventions and initial assignment. A first arrival establishes a timing reference under those assumptions. It cannot teach B the convention itself.

A short or long flight conveys the sender's choice. The receiver compares arrival against its own predicted start plus the midpoint of the two durations. Erasing the contrast broke decoding. We then varied **actual** flight durations independently by up to 0.005 and ran A's clock 100 parts per million fast and B's equally slow. We used free balances 8 and 4.

| Timing rule | Reached 200 departures out of 80 runs |
|---|---:|
| Flights 1.00 and 1.02 | 0 |
| Flights 1.01 and 1.03 | 0 |
| Also correct half the arrival error on each receipt | 77 |
| Retain correction and use 1.01 and 1.05 | 80 |

Lengthening the short flight buys overlap. Correction adjusts the local estimate for future scheduling, leaving already queued actions alone. Widening the spacing makes the two choices easier to recognize. We changed these settings after seeing failures.

**The longer test found the limit.** With the last rule, 17 of 20 runs reached 2,000 departures. Reversing the clock errors gave 18 of 20. All five failures were gaps. With ten times the clock error, only one of the combined 40 finished. Even a correctly read message can be too late to sustain motion.

The audit stops at the first wrong decoding, unexpected order, gap, missed timing requirement or stall. A decoding failure need not imply a physical gap. The run horizon counts departures. Remaining landings and clearances are settled financially. For each accepted prefix the net supply equals $0.05$ per trip plus $0.02$ per elapsed time through clearance. The difference of net supplies equals 2.01 times the signed trip count.

[Local clocks and ledger](single.py) · [All outcomes](single.txt)

## What this means for three shadows

The second moving unit carries possibility and keeps the relation fed while the first is processed. Its arrival can also determine a future action. These roles can share a physical event. They come apart when an arrival is readable but late, or when a meeting changes continuity without anyone recognizing it. The closed pair and supplied steady flow still use different rules. We have no demonstration that all three roles must be identical, or that nature uses this model. CO's rules, evidence grades and falsifiers remain unchanged.

## Next tests

1. Remove the opening exception. Can the same readiness rule that governs every later send cause the second departure at A, and stop a third from crowding the route?
2. Test whether the closed pair can correct its timing from actual arrivals with the same rule used under replenishment. Charge for each correction and track missed deadlines.
3. Compare a physical ordering of whole units with uniform fractional cuts at small stocks, where their predictions separate most.
4. Hold the total free amount fixed and move the time of release. Find when continuation becomes impossible even for the best allowed local response.

## Reproduce

Use Python 3.12 with NumPy, Matplotlib and the sibling workspace folders intact. Run here. Seeds are fixed. SVG serialization may vary by installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in opening_one encounter cuts resolution single; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~
