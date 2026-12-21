# Can local clocks outlast the paths between them?

Follow-up to [relationship maintenance](../maintenance/MAINTENANCE.md) at `950fced`. Research comparisons only. The [CO rules](../../TECHNICAL_APPENDIX.md), their grades and falsifiers are unchanged.

**Yes in these examples.** Two regions can lose every path between their clocks while both clocks continue to count. Each surviving clock still has a local partner. Whether a place can do anything after losing its final relation is a different question. C1 requires adjacent feed for an ordinary repeat.

## First, the missing two units

Six links, each requiring one unit shared equally by its ends, tie up three of the five units at a place. Initially the other two are available to spend without displacing a link. The three are already included in the five.

![Allocation of the five units through link loss and delayed return](ledger.svg)

The earlier paid example used 0.01 per whole link per round, or 0.005 at each end. These are illustrative choices. After 66 rounds the six links have used up 1.98. Of the 3.02 that remain, three are circulating and only 0.02 is spare. Another six-link round costs 0.03, so **2.99 was the result of an unaffordable proposal**.

In the uniform release test, drop one link at each place before round 67. The required backing falls by 0.5 per place. No stock is added. The five surviving links cost 0.025, leaving 2.995, of which 2.5 is circulating and 0.495 is spare. This distinction matters wherever a calculation treats dropping a relation as a source.

## 1. How two ends can exchange

[Schedules](meetings.py) · [Output](meetings.txt)

Give each endpoint a funded half-share. When both ends are ready the shares trade places. This is reversible, with zero net transport. The halves represent accounting shares of a link quantum. We have not derived literal half-quantum hops under P1. A counter at each place advances by a rational fraction of a cycle per beat, carries the remainder and offers an exchange when a cycle completes. This borrows the C1 timing convention for a trial link mechanism. It does not classify a passing link as a commitment.

Compare expiring offers with offers that can wait. For equal rates the difference of cumulative counts at the ends is at most one. With waiting, the number of completed exchanges equals the smaller cumulative count. Without waiting it is the number of simultaneous completions.

Enumerate all independent starting offsets by exact count propagation along 16 links, sharing each intermediate site's phase across both incident links. The same schedule repeats on every period. A marker can move at most one link per beat. These are fixed phases, not fresh random draws every beat.

| Ready fraction per end | Can wait | Mean exchanges per beat per link | Fraction of paths traversable | Mean beats on successful trips |
|---|---|---:|---:|---:|
| 4/5 | No | 0.64 | 100% | 23.04 |
| 4/5 | Yes | 0.80 | 100% | 19.33 |
| 1/2 | No | 0.25 | 1 in 65,536 | 31.5 |
| 1/2 | Yes | 0.50 | 100% | 28 |

The half-rate result has a simple check. Adjacent sites must be on the same beat. Once the starting phase is fixed all sixteen others must match. This gives a probability of one in 2 to the sixteenth power.

The earlier product law survives as a phase-averaged exchange rate when offers expire. It fails to determine trip times or even connectivity. The 4/5 case would give 25 beats under independent fresh trials. Waiting changes the result again. Whether readiness can persist, and whether holding a pending offer ties up anything else, are physical questions left open. The previous weak-field speed argument depends on these choices.

## 2. Losing a path while keeping local activity

[Two regions](bridge.py) · [Output](bridge.txt)

Connect two periodic four-by-four-by-four grids. Each has two extra places attached as a chain at one grid site. The pair borrow a unit from one another, holding one unit per place and replacing it on completion. All places start at five. Each clock advances by its local unheld fraction per reference round. Charge the provider 0.01 per completed repeat. Charge the same shared maintenance fee as above. Clocks have priority over link renewal. Neither link loss nor the clocks create stock.

Before payment, each place nominates the links it can still cover in a fixed preference order. A link needs both nominations. Retired shares become available locally. During transport, use ten substeps of 0.1 times the P1 log current for the full-rate comparison. Limit outgoing transfers to the surplus above existing feed and holds. This guard modifies P1 near the floor. The calculation checks total stock plus record and ability to cover active links after every round.

Check actual connected components after every update. In the single-bridge case with the bridge ranked last and full transport, separation occurred on round 50. Each clock had completed 40 repeats. Each completed 31 more in the next 40 rounds. With zero transport the split came on round 43. Giving the bridge first priority can shift the break inside a region.

For the remaining runs randomize bridge locations and priorities, using the same twelve seed indices at each bridge count. These are deliberately small networks with local pairs attached by a single route. They test whether a separation can occur. They do not estimate how common it would be in a physical universe.

| Initial links between grids | First separation, min / median / max round | Runs with 40 subsequent rounds of local activity | Minimum additional repeats per clock |
|---:|---:|---:|---:|
| 1 | 50 / 50 / 156 | 12 of 12 | 22 |
| 4 | 49 / 67 / 118 | 12 of 12 | 26 |
| 16 | 32 / 49 / 156 | 12 of 12 | 22 |
| 64 | 29 / 44 / 151 | 12 of 12 | 23 |

In **41 of 48** runs at least one cross-grid link still existed at separation. A short local break can isolate a clock from a much larger surviving web. Connection between the clocks, survival of a particular bridge, and persistence of any local relationship are three different tests. Adding cross-links also raises costs.

In the opposite direction, on the uniform six-link web a passive probe that needs a whole extra unit from one neighbor without touching its links already fails after round 34. The spare amount is 0.98. Every link remains funded through round 66. This is a stricter borrowing rule than the active pair test. The ordering depends on what can borrow from what.

## 3. Generate clock rates without entering two lapse values

[Clock tests](clocks.py) · [Output](clocks.txt)

**Driven chain.** Hold the ends of a 65-place line at reference stock five. Use the static identification of total stock with five. Place one recurring draw at the center, with nominal frequency one. Solve the discrete P1 stationary balance simultaneously with the C1 free-share count. If the center has free fraction exp(−a), the logarithmic profile between center and either end is linear and the balance is

$$
2a/32 = \delta\exp(-a).
$$

At a trial cost of 0.02 per completed repeat the center counts 77,928 times in 100,000 reference beats. Halfway out the count is 88,277 and the boundary counts 100,000. At cost 0.005 the center counts 92,841. The boundary supplies the draw. This derives a profile under the static closure and does not supply a self-contained closed history.

**Closed ring.** Start the earlier 64 places with five units each. Give half one occupied unit apiece to represent a continually renewing load. Other places have no such load. Compute the readiness of a test clock from the fraction currently unheld, (P − H)/P. Add this fraction to the clock each beat and carry any overshoot. Evolve total stock by the P1 log ratio of free amounts and subtract any cost on completed active repeats. Passive test counters have no draw. This introduces an occupancy rule. The occupied units replace the imposed clock rates as the physical input. P3 does not establish that a neighboring test clock sees this particular occupied share.

After 12,000 rounds, freeze the resulting profile for two 16-link marker measurements. Use fresh per-beat meeting probabilities for this comparison with the previous run. The periodic schedules in section 1 remain a competing model.

| Occupancy and cost | Clock counts in final 1,000 beats | Two free shares, reference times | Clock and receiving share, reference times | Latter in local starting-clock units |
|---|---:|---:|---:|---:|
| No hold, zero cost | 1000 / 1000 | 16 / 16 | 16 / 16 | 16 / 16 |
| One hold in loaded half, zero cost | 818 / 1000 | 19.753 / 19.753 | 21.728 / 17.778 | 17.778 / 17.778 |
| Same holds, cost 0.00001 | 816 / 1000 | 20.210 / 20.171 | 22.024 / 17.965 | 17.982 / 17.965 |
| Cost only, no holds | 1000 / 1000 | 16.410 / 16.372 | 16.204 / 16.185 | 16.204 / 16.185 |

With zero draw the free stock settles at 4.5 everywhere. The loaded places then have 5.5 total, the rest 4.5. The local fractions are 9/11 and 1. With the clock-and-share rule, the speed within each half is the clock rate times the same receiving fraction, 4.5/5. Measuring elapsed time in that clock's units cancels the clock factor algebraically. The equality checks the model's consistency. It cannot independently establish relativistic invariance. At positive cost, gradient and depletion remain. The 0.1% mismatch is a snapshot comparison. No self-consistent field evolution, physical detector or elimination of the reference beat has been demonstrated.

## 4. How a closed web ends

[Closed budgets](dissolution.py) · [Output](dissolution.txt) · [Delayed returns](returns.py) · [Output](returns.txt)

Start with a periodic cubic web of 512 places and 1,536 links. Use exact units of 1/200 and local reciprocal passage with zero net redistribution. Each place can renew only links it can cover after the round's fee. A coordinated preference orders six sets of disjoint links so every place sheds the same number. Random priorities are a control. These budget runs isolate the effect of the retirement rule. In irregular runs unequal stocks would generally also drive P1 transport. The guarded two-region calculation tests transport separately.

| Rule | Outcome in the coordinated case |
|---|---|
| Reversible passage, no permanent fee | All links survive. The allocation repeats indefinitely. |
| Paid maintenance, release a retiring share for reuse | First links lost in round 67. Last links lost in round 297. Half a unit per place remains. |
| Paid maintenance, convert the retiring share itself to record | First loss in round 67. All five units are record by round 68. This adds a terminal charge absent from CO. |
| Full refund before the next round | All links survive with 0.03 per place continuously awaiting return after payment. |

With random priorities on the 512-place web, 20 trials of release gave a median first disconnection in round 87. The largest component first fell below half the web at median round 151. The last relation disappeared at median round 439, leaving median 0.825 units per place. With conversion the last relation disappeared at median round 70, leaving a small rounding remainder. The output also covers sides six and ten. Round numbers depend on costs, preference and the prohibition on new links.

**Equal repayment can arrive too late.** Refund a charge paid in round t just before round t + L. Keeping all six links requires 0.03 times L to fit in the spare two. A delay of 66 rounds works. A delay of 67 sacrifices one link per place. At delay 300 the last links are gone in round 297, before the first refund. All five units ultimately return to each place, yet no path is restored under the no-birth rule.

The delayed case uses a temporary account. Calling it permanent C3 record would contradict retention. The simulation also schedules refunds using an external round number even after every link disappears. If time is counted by commitments, a fully inactive state has no identified local process to trigger that repayment. Returning amounts to labeled places leaves the places distinguishable. A return to undifferentiated possibility would additionally have to explain the fate of those places and their histories. These experiments supply no cosmic reset.

## Next discriminating question

Can a last exchange carry a pending return or initiate a new relation using only current local contacts? Try that while some contacts remain, then remove the final contact. Require any claimed recovery to identify its trigger, payer and possible partner without consulting a stored drawing of the old web or a global timer. The answer would distinguish a temporary loss of communication from a terminal state under the proposed rules.

## Reproduce

Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Run in this directory.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in meetings clocks dissolution bridge returns; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure code](figure.py) · [Five-unit ledger](ledger.svg)
