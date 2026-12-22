# One rule for the first and later passages

[Design](DESIGN.md) · [Earlier experiment](../one_start/ONE_START.md) · [Two papers and the mirror calculation](PAPERS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**We removed the special instruction to send twice at the beginning.** After one supplied departure, the same response at either end gets the next unit moving and keeps the exchange going. It reproduces the earlier 18 trips on five units. With external supplies it ran to the 20,000-trip test limit.

The strongest improvement came from a small change when funds ran short. If a replacement was already being processed locally, the sender could pay to try again as soon as that work finished. With travel times varying by up to 5%, the number of closed runs reaching 18 trips rose from 13 to 295 out of 300.

![The paid retry recovers many interrupted runs. In a separate fixed history, waiting for a return moves the last useful release from 12.08 to 12.34.](results.svg)

## 1. What starts the second trip?

Give A and B the following identical local behavior.

1. An arrival starts processing. If no send is scheduled, schedule one for 0.02 after processing finishes. If one is already pending, keep that one. Every arrival still pays its bill and completes processing.
2. After **every** departure, look back one crossing on the local clock. If there was no other departure here during that interval, schedule another in 0.72. Otherwise wait for an incoming cue.
3. When the time comes, check the free balance. The base rule stops the test at a failed request. The retry variant below gives unfinished local work a chance to pay.

Only the first send at A is supplied. Neither end sees a global trip number, the other clock, the other balance or a route occupancy display. The observer stops on a gap or an attempted third simultaneous flight.

| Time | What happens |
|---:|---|
| 0 | A sends. Its recent history is empty, so it schedules a follow-up. |
| 0.72 | A sends again. It remembers the preceding send and stops scheduling. |
| 1.00 | B receives the first unit and begins processing. |
| 1.42 | B sends. Its own recent history is empty, so it too schedules a follow-up. |
| 1.72 | B receives the second unit. A send is already pending. |
| 2.14 | B sends again. Its recent history now keeps it quiet. |
| 2.42 | A receives a unit and the same pattern continues. |

Without the first send nothing happens. Without follow-ups only one trip is continuous. Removing recent memory crowds the two available slots after three successful sends. Accepting duplicate requests crowds them after four. The memory and pending request do real work. The feedback still supplies a preference for two successive trips. Choosing 0.42 for the follow-up also works at nominal speed, with no timing slack at the first response.

We assume two ends, a usable route, room for two simultaneous units even in the same direction, a supplied first action, clocks and memory. This addresses how an existing possibility of passage can stay active. The origin of the first places and selection of their partner remain open.

## 2. Two supplies, one response

Use the earlier strict reading of continuous feed. At least one unit must be in motion throughout. Exact handoffs count. Nominal travel takes 1, processing 0.40. Each end spends 0.01 per elapsed time. A send costs 1.02, a landing 0.01. The first arrival processed at an end becomes a holding. Replacing it later returns 0.99 and leaves 0.01 as record. The readiness threshold is 1.054. Start with 3.52 and 1.48 free, with empty holdings.

The closed pair has no external source. In the comparison, restore each free balance to its starting amount before each launch and after settlement. Charge both imports and withdrawals to that boundary. The two versions use the same local instructions. A timing cue is charged when an arrival arms the timer. The retry rule also pays for each additional attempt it schedules. The prices are choices. No independent cost for storing the previous departure is known.

| Fee per cue | Closed trips | Best across 501 hundredth splits | Replenished trips |
|---:|---:|---:|---:|
| 0 | 18 | 18 | 20,000 |
| 0.001 | 18 | 18 | 20,000 |
| 0.005 | 17 | 17 | 20,000 |
| 0.010 | 15 | 17 | 20,000 |

With no cue fee, the ending closed balance again gives 2.0304 free, 2 held and 0.9696 record. With the 0.001 fee the replenished run took 1,095.993 net external units, including two holdings. All ledger events conserve initial plus net input against free, moving or processing, held and recorded amounts. Unpaid trials are excluded from the best split. This relay alternates pairs of sends and has zero long-run directional bias at nominal speed. It does not yet reproduce the stock-dependent net flow of the previous timing controller.

[Controller, ledger and removal tests](relay.py) · [Results](relay.txt)

### Joint timing errors

On every flight independently sample a duration from the millionth grid around 1. The two clocks run 0.1% fast and slow, exchanging signs on alternate seeds. Physical processing remains 0.40. Apply clock errors to the local delays and memory. Use the same 300 seeds for each closed comparison. Each cue or retry costs 0.001.

If a scheduled send lacks funds **and work is currently processing here**, the retry variant arms the next attempt 0.02 after local clearance. It cannot borrow against the coming return. This change was prompted by failures of the original rule.

| Maximum travel change | Base runs reaching 18 | With retry | Mean trips with retry |
|---:|---:|---:|---:|
| 0.5% | 300 | 300 | 18.00 |
| 5% | 13 | 295 | 17.96 |
| 7% | 12 | 268 | 17.62 |
| 10% | 2 | 214 | 16.54 |
| 15% | 3 | 129 | 13.34 |

The 5% retry failures were three gaps and two attempts at overcrowding. A threshold failure in the base rule means that the chosen action was unaffordable on schedule. It does not prove that the relationship had to end. The retry results show why that distinction matters.

### A boundary the random tests missed

With enough external supply, take the first duration as $1+h$, the second as $1-h$, the sender's follow-up interval as $g$ and the receiver's processing plus reaction as $d$. The last moving unit must stay in flight until the reply. This requires

$$
g+(1-h)\ge 1+h+d,\qquad 2h\le g-d.
$$

For perfect clocks, $g=0.72$ and $d=0.42$ just allow $h=0.15$. Clock error alone also passes at constant travel time. Together the fast sender and slow receiver give $g=0.719281$ and $d=0.420020$ on our grid. The second traveler lands at 1.569281 and the answer leaves at 1.570020. The gap is **0.000739**. All 60 random supplied trials at 15% ran to 2,000 trips, yet this allowed history fails after two.

At 14.9% the worst overlap is 0.001261. The other margins in the script verify that the first trip covers the follow-up, successive arrivals leave room to process, the second arrival reaches a pending timer before it fires, and the old send has aged out before that end acts again. Together these preserve the same two-trip pattern by repetition for adequate funds. The bound concerns the supplied relay without delays from waiting for money.

[Joint and extreme cases](stress.py) · [Results](stress.txt) · [Chart](figure.py)

## 3. Does equal treatment give the logarithm?

Assign whole units fixed ranks 1 through $n$. Read them in order. Count each new lowest rank until one of the two reserve ranks appears. The reserve itself earns no point. This imposes a physical ordering as a hypothesis. No actual possibility is cut.

Compare a full shuffle against starting at a random rank and then stepping up or down around a circle. In all three arrangements **every unit is equally likely at every individual position**. What differs is the order of neighbors.

| Mean extra points gained on doubling | Full shuffle | Step up | Step down |
|---|---:|---:|---:|
| 2 to 4 | 0.5833 | 0.5000 | 0.7500 |
| 4 to 8 | 0.6345 | 0.2500 | 1.8750 |
| 16 to 32 | 0.6778 | 0.0625 | 7.9688 |

In a full shuffle, rank $j$ counts exactly when it comes before all lower ranks. Its chance is $1/j$. The sum from 3 through $n$ approaches a logarithmic dependence, with doubling increments approaching $\ln 2$. Stepping up can score only on the first unit. Stepping down counts every rank until the reserve. Exact enumeration through nine units checks the means and all position probabilities.

This differs by one boundary convention from the earlier whole-rank calculation. The initial rank itself can now score. The ordering result rules out one shortcut. Equal individual chances alone cannot select logarithmic behavior. The dependence between consecutive encounters matters.

[Enumeration](ranks.py) · [Results](ranks.txt)

## 4. When is even the best next send too late?

Freeze the first 17 trips of the no-fee history. Trip 17 starts at 11.36 and lands at 12.36. A finishes processing a previous arrival at 12.06. Vary only when its 0.99 return can be spent. Money waiting to be unlocked stays on the ledger. This hypothetical delay keeps the total fixed at each common time before a new action. It changes the accessible share.

| Choice for trip 18 | Latest usable unlock |
|---|---:|
| Original fixed attempt at 12.08 | 12.08 |
| React 0.02 after the unlock | 12.34 |
| Allow immediate use, including an exact handoff | 12.36 |

At 12.36, without the return A has 0.0764 and B has 0.0364. Unlocking gives A 1.0664, enough to act. At 12.37 the old flight has already ended. Neither place can cover the preceding gap, even if we drop the safety margin and require only 1.02. We checked both senders and all hundredth start times, including settlement, at 101 possible release times. The impossibility also holds between grid points because neither balance can rise before the unlock from the frozen state.

The conclusion applies to the next send with this history and these allowed activities. An earlier redistribution, another route or a different meaning of feed changes the question.

[Deadline replay](release.py) · [Results](release.txt)

## Where to go next

1. Make the return of spendable possibility itself the cue. Test whether that removes the independent 0.72 delay and the need to remember a recent send.
2. Restore a directional imbalance using the same rule under closed and supplied conditions. Check whether a change in stock alone can choose a direction.
3. Compare local orderings generated by actual encounters against full shuffling at small stocks.
4. Separately, test whether the [mirror pairing](PAPERS.md) can keep the desired count with a different singlet sector.

The experiments make no change to CO's rules, evidence grades or falsifiers.

## Reproduce

Use Python 3.12, NumPy and Matplotlib. Run from this directory with assertions enabled. SVG output can vary by installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in relay stress ranks release pairing; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~
