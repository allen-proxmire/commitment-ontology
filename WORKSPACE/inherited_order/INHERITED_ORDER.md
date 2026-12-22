# What survives when the next turn inherits the last one?

[Plan](DESIGN.md) · [Previous traveling cue](../traveling_cues/TRAVELING_CUES.md) · [Mirror boundaries](BOUNDARIES.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**The earlier sustained current depended on restarting the arrangement.** Keep the two schedules, stop restoring the order, and the difference in the long-run mean score disappears. The past still matters at first. A second experiment found that local encounters can maintain a strong collective pattern without favoring either direction of flow.

Those are different questions. What pattern persists at a place? Does it make A send more often than B? How long does the effect of a particular beginning last?

![Convergence of the old schedules and the different lifetimes of a remembered starting order](history.svg)

## 1. Remove the reset first

Each end has eight ranked entries on a ring. A visiting carrier passes four disjoint neighboring pairs in sequence, then the matching shifts by one position in the next round. A local turn consists of 16 rounds at the end that is about to send. To score the result, scan the positions and count new lowest ranks before either reserve rank 1 or 2 is seen. A score of $s$ keeps the next send of that sequence at the same end with probability $s/8$.

In the earlier experiment each turn began with the ranks sorted around the circle, starting at a random position. The first and last rounds used independent fair choices at one end. The two middle rounds used them at the other. In the remaining 14 rounds every pair followed the first pair's fair choice. The two schedules produced different mean scores.

Now start with a random rotation **once**. Each end keeps its final order until its next turn. We propagated probabilities over all 40,320 orders with floating-point arithmetic.

| Local turn | Independent choices first and last | Independent choices in the middle |
|---:|---:|---:|
| 1 | 1.000000 | 1.160889 |
| 2 | 1.159485 | 1.203564 |
| 4 | 1.214023 | 1.216955 |
| 8 | 1.217843 | 1.217854 |
| 16 | 1.217857 | 1.217857 |

Why does the difference fade? Each prescribed set of trades permutes the entries. Under a fixed schedule the probabilities of the trades are independent of the incoming order. Consequently a uniform distribution stays uniform. Each schedule has an independent round on each of the two matchings. One chosen neighbor swap, with everything else staying put, has positive probability. So does doing nothing. Every order can reach every other through neighbor swaps and there is no forced cycle. Both schedules converge to the same uniform distribution.

Rank $j$ then scores if it comes first among ranks 1 through $j$, a chance of $1/j$. The limiting score is $\sum_{j=3}^{8}1/j=341/280$. The earlier result remains valid when something repeatedly prepares the ordered starting state. Without that preparation the old schedules have equal long-run means.

[Distribution calculation](history.py) · [Scores, convergence and controls](history.txt)

## 2. Let one encounter affect the next

Remove the programmed independent rounds. At each station the carrier sees whether the two ranks rise or fall from left to right, before any exchange. It carries that orientation and the choice to trade or stay to the next station. The first pair in each round still chooses fairly.

- **Match.** If the current and previous pair have the same orientation, copy the previous choice with probability 0.9. Otherwise draw a fresh fair choice. Failed copies also draw afresh.
- **Differ.** Apply the same preference when the orientations differ.
- **One pair only.** Base copying on whether the current pair rises, ignoring the previous orientation.
- **Fresh.** Choose independently at every pair.

An individual pair trades with probability one half even conditional on the incoming order. The first choice is fair, and copying a fair choice or replacing it by a fresh fair choice preserves that probability. The matchings are disjoint within a round. The joint choices, however, can now depend on the ranks that arrived.

To measure organization, compare the orientation of each adjacent pair with the next disjoint pair two positions further around the ring, averaging over all eight starting positions after the turn. Half match on average in a uniform shuffle.

| Local rule | Long-run fraction aligned | Mean score |
|---|---:|---:|
| Fresh | 50.0% | 1.21786 |
| One pair only | 50.0% | 1.21786 |
| Match | 79.8% | 1.17100 |
| Differ | 19.6% | 1.17955 |

Each rule allows every neighboring swap with positive probability. The probability evolution converges to a unique distribution for each. The single-position probabilities remain uniform when started from the random rotations. The joint order distinguishes the rules. Both strong alignment and strong opposition lowered this particular score. An increase in organization alone does not determine the direction of the effect.

We supplied the preference, the comparison and the 0.9 probability. The resulting arrangements were not prescribed. A carrier must now remember an extra orientation. We retained the same hop price for this comparison and have no independent price for that extra bit.

### Do identical ends choose a direction?

We gave both ends the same starting rotation, separate random choices and, in the symmetric tests, identical rules. There were 48 runs of 8,192 trips per setting. Half opened at A. Swapping the streams and opening end reversed every signed trip exactly. Positive rates mean more departures from A toward B.

| Rules at A and B | Preparation | Mean rate | Run-to-run standard deviation |
|---|---|---:|---:|
| Outside and middle | Reset every turn | −0.01732 | 0.00667 |
| Outside and middle | Inherit | +0.00104 | 0.00647 |
| Match and match | Inherit | +0.00012 | 0.00630 |
| Fresh and fresh | Inherit | −0.00017 | 0.00650 |
| Match and fresh | Inherit | −0.00486 | 0.00668 |

For match at both ends, the spread in the rate fell from 0.05084 at 128 trips to 0.00630 at 8,192 trips. Divide each run into 128-trip blocks, ignore tied blocks, and compare successive directions. The direction changed on 50.5% of comparisons. Shuffling each end's keep-or-transfer decisions gave 50.0%. The reversals look consistent with ordinary fluctuations. There is no evidence here of lasting directional selection between identical ends.

The unequal match and fresh rules give a useful control. Over many local turns, handovers in each direction must balance up to the two sequences still in play. If $s_A,s_B$ are the stationary mean scores per local turn, this gives

$$
J=\frac{s_A-s_B}{0.71(16-s_A-s_B)}.
$$

This uses long-run frequencies on each local stream. Successive scores need not be independent. The predicted rate is −0.00485 for match against fresh and exactly zero for the two old schedules under inheritance. A sustained current is still possible in the supplied model if the two places maintain different local statistics.

The relay retains the [previous timing and prices](../traveling_cues/carrier.py). Two interleaved sequences advance every 1.42 with a first spacing of 0.42. The carrier still uses 72 hops per decision, keeping the initial inspection lap even when no ranks are rewritten. Balances are externally restored to eight free units per end before each send. The simulation samples the joint distribution of four sequential choices and checks it against the full transition probabilities. The first path per setting is also replayed on the paid ledger, including locks, receipt costs, trailing settlement, slot limits and continuous passage. Each replay records 584.9048 units. This is a maintained system.

[Flow tests and ledger](flow.py) · [Rates and reversal counts](flow.txt)

## 3. A permanent memory and a long-lived imitation

What if all four pairs always copy a single fair choice in every round? There are only two possible whole-matching exchanges. Each undoes itself and their product has order four. They generate eight permutations of positions. Because ranks are distinct, each initial order can reach exactly eight orders. The 40,320 possibilities split into **5,040 separate groups**. The motion stays within its starting group.

Different groups have different long-run scores, from 1 to 1.75. Starting two ends in the extreme groups would give a predicted rate of 0.07972 toward the lower-scoring end. Starting them identically puts them in the same group. This is an inherited difference. It cannot arise from identical initial orders under perfect copying.

Allow each station after the first to draw a fresh fair choice occasionally. Any positive chance of doing that everywhere restores the possibility of isolated swaps. Eventually the two populations mix. Here is the difference in expected scores between the two extreme starting groups, initially uniform within each group.

| Probability of choosing to copy | Initially | 16 local turns | 128 local turns |
|---|---:|---:|---:|
| 100% | 0.7500 | 0.7500 | 0.7500 |
| 99.9% | 0.7500 | 0.6120 | 0.1566 |
| 99% | 0.7500 | 0.1093 | 0.0000031 |

A fresh choice may coincidentally repeat the sign. The distinction is between preserving a restriction forever and crossing it rarely. The earlier reset experiment and this experiment also show two ways a persistent-looking difference can arise, through repeated preparation or through internal restrictions on what can happen next.

[Group enumeration and leakage](memory.py) · [Full decay series](memory.txt)

## 4. Two live relationships, one free unit

Take a snapshot with three places. A holds one unit. Two more are already coming to A, one each from B and C. A has 1.15 free. B and C each have 0.425 free. The total is five. Both links must have a moving unit at all times, and neither outer place can yet afford another departure.

A can send once at 0.02. A send costs 1.02 with a readiness threshold of 1.054. A landing costs 0.01. A single processor at A takes 0.40 to replace the old holding, returning 0.99. Reacting takes another 0.02. Each site also pays 0.01 per unit of time through settlement. There is no loan with an assigned return date.

Suppose B's incoming unit will land at 0.60. Give C priority because its unit lands earlier.

| C lands | A sends toward C | A can next send toward B | Both handoffs covered? |
|---:|---:|---:|---|
| 0.17 | 0.02 | 0.59 | Yes |
| 0.18 | 0.02 | 0.60 | Yes, exactly |
| 0.19 | 0.02 | 0.61 at the earliest | No |

A's expenditure on C is followed by the return from processing C's incoming unit. The return can fund B. Delay C's arrival by one hundredth past the boundary and B's relation lapses while A processes the unit. Serving B first instead loses C before any replacement can finish.

For this snapshot the earlier deadline must be served first, and the two arrival times must differ by **at least 0.42**. Across all 9,801 ordered pairs of remaining times from 0.02 through 1.00 in hundredths, 3,306 supported both handoffs with earliest-deadline priority. Always favoring either named side succeeded in 1,653. Removing the old holding and distributing its unit equally to B and C left zero successes. Dropping the readiness margin, or charging 0.01 extra per send and doubling A's running cost, left the 3,306 count unchanged.

The priority test gives A knowledge of which deadline is earlier. We still need a local way to acquire that information. This is a test of the next two handoffs from an active snapshot. It does not establish that both relations can continue indefinitely or that the initial snapshot forms itself.

[Three-place simulation](hub.py) · [Full sweep and boundary ledger](hub.txt)

## 5. Mirror field

[Concentrating the same total turn cost](BOUNDARIES.md) generated a mirror-dominated state near zero energy at two sharp boundaries. A special half-ring sign reversal gives a symmetry argument for extra zeros. The energy price and field dynamics remain open. This is a separate toy calculation.

## Next tests

1. Let existing motion tell A which of two relations needs help first. Price the cue, delay it, and see how much of the 3,306-case advantage survives.
2. Continue the three-place exchange beyond its first handoffs. Find whether one relation tends to monopolize the shared return.
3. Let copying reliability depend on paid local activity. Check whether the lifetime of an inherited ordering can then be predicted from available stock.
4. Disturb the two mirror boundaries in time. Measure how long a localized state persists when the exact symmetry is lost.

CO's rules, grades and falsifiers are unchanged.

## Reproduce

Use Python 3.12, NumPy and Matplotlib, with the sibling workspace folders intact. Run here with assertions enabled. Seeds are fixed. Last numerical digits and SVG output can vary by installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in history flow memory hub defects; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figures.py
~~~

[Figure source](figures.py)
