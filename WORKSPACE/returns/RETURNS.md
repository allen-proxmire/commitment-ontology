# Can the return itself do the scheduling?

[Design](DESIGN.md) · [Previous experiment](../same_rule/SAME_RULE.md) · [Singlet and mirror calculation](MIRRORS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Watching any one traveler for as long as you like can miss the difference between two systems.** In one, every neighboring pair independently decides whether to trade places. In the other, all pairs in a round follow one shared cue. A single traveler has exactly the same probabilities for its entire path in both. The group orders differ. In a separate model that uses those orders to assign future trips, we can reverse a current by swapping which end uses the shared cue.

A second finding concerns the start of a relation. Fourteen of the 18 trips in our five-unit example used a return from an old holding that made an otherwise unaffordable departure possible. The beginning needs something else.

![With identical single-traveler probabilities, independent and shared encounters approach different scores. Exchanging the encounter rules reverses the signed current in the supplied routing model.](results.svg)

## 1. Which returns actually pay for motion?

Keep the earlier strict condition of at least one traveler moving at all times. Exactly touching handoffs count. There are two slots. Start with 3.52 free at A and 1.48 at B, no holdings and a single departure from A. Travel takes 1, processing 0.40 and reacting 0.02. Sending costs 1.02 including the traveler. Landing costs 0.01. Each end uses 0.01 per elapsed time. The first arrival processed becomes a holding. Replacing it returns 0.99 and leaves 0.01 as record. A send requires at least 1.054 free.

**Old holdings alone cannot start this exchange.** The first trip ends at 1. With no holding, the first arrival releases nothing. With a holding, clearance is at 1.40. Both miss the deadline. This limit follows from the order of events.

We removed the previous look-back at recent sends and the separate 0.72 schedule. Instead, after any send leaving at least twice the readiness threshold free, lock 1.02 into local work for 0.40. Each arrival also puts 0.01 into processing, separate from its landing cost. Returning funds at completion gives one local opportunity after 0.02. Simultaneous returns from the same job give one opportunity. No end reads the other balance or the trip number.

| Cause of an accepted send | Trips | Returns taking the balance from below to above readiness |
|---|---:|---:|
| Supplied departure | 1 | 0 |
| Outgoing work | 1 | 0 |
| First processing at each end | 2 | 0 |
| Replacement of an old holding | 14 | 14 |

The first departures occur at 0, 0.42, 1.42, 1.84, 2.84 and 3.26. After 18, the ledger closes with 2.0364 free, 2 held and 0.9636 recorded. At equal initial shares the rule yields just one passage. Lowering the outgoing gate to a single readiness threshold tries to put a third traveler into two slots.

### Remove the money and keep the completion cue

Removing both temporary deposits while still reporting work completion reproduced the same 18 departures. The old holding returns stayed in place. Requiring a genuine upward crossing of the readiness threshold with the original deposits stopped the pair after **one** trip. The first local return mainly told A when to act.

There is a conditional construction where every later send needs funds coming back. During outgoing preparation or first processing at an empty place, tie up everything above one free unit. Once there is an old holding to release, dispense with the incoming deposit. Fire only when a return crosses readiness. This gives 18 trips with 17 crossings. Keeping 1.06 accessible instead prevents the very first crossing. We chose the lock to test sufficiency. CO has yet to explain why that much must become unavailable.

This exchange removes recent-send memory. It still uses the state and duration of unfinished work. Giving both kinds of work exactly 0.40 leaves no slack at the first handoff. With a fee of 0.001 per request and independent travel variations up to 5%, only 41 of 200 base runs paid for 18 trips. Giving outgoing work the old 0.70 duration raised that to 190. The timing problem remains.

[Return rules and accounting](funds.py) · [Balances, controls and timing sweeps](funds.txt)

## 2. The strongest order test

Put an even number of distinct ranked units in ascending order around a ring with a uniformly random starting position. In each round pair adjacent positions, shifting the pairing by one site on alternate rounds. Each meeting either exchanges the two units or leaves them in place. Compare three rules.

- Every pair exchanges on every encounter.
- Each pair has an independent fair coin.
- All pairs use one fair coin drawn afresh for that round.

For the two stochastic rules, conditional on any one traveler's past, its next pair either trades or stays with probability one half each. The next partner position is fixed by its current position and the round. Multiplying these conditional probabilities gives the same law for **any length of individual position history**. But choose two different pairs in a round. Both exchange with probability one quarter under independent coins and one half under the shared coin. The probability of exactly one exchanging goes from one half to zero.

Use the previous local score. Scan the positions. Count each new lowest rank before encountering either reserve rank 1 or 2. We propagated probability through every permutation for four, six and eight units. Eight units have 40,320 orders. This calculation uses the full finite distribution with floating-point weights.

| Eight units | Start | After 2 rounds | After 16 rounds |
|---|---:|---:|---:|
| Always exchange | 0.75000 | 1.12500 | 0.75000 |
| Independent coins | 0.75000 | 1.00000 | 1.21784 |
| One shared coin | 0.75000 | 1.03125 | 1.03125 |
| Fully shuffled reference | 1.21786 | 1.21786 | 1.21786 |

With independent choices, an isolated adjacent swap or a whole round of no swaps has positive probability. Two rounds offer every edge. The two-round process connects all permutations, allows staying put and preserves the uniform distribution. It therefore converges to a full shuffle. Under that shuffle rank $j$ scores exactly when it appears first among ranks 1 through $j$, with probability $1/j$. Doubling the population then adds an amount approaching $\ln 2$.

Always exchanging returns the whole order to its initial state after eight rounds. With the shared coin, all units on one parity of sites move together on an exchange, and the opposite parity moves oppositely. The possible orders are restricted. Both fair-coin models retain equal individual position probabilities throughout.

This shows how local meetings **can** generate the earlier harmonic score without drawing a complete random permutation. The ranked ring, encounter schedule and independent choices are inputs. The model does not derive randomness, or the physical price of coordinating the shared cue.

[All orders and marginal checks](meetings.py) · [Results](meetings.txt)

## 3. Does that order change where possibility goes?

First a constraint. If a boundary replaces only the record costs, the free plus held stock at A after settlement equals its starting stock minus the excess of A departures over B departures. The ledger checks this separately at both ends. Finite stocks bound that excess. Sustained nonzero net current requires a source and a sink. The base rule reached 20,000 trips with costs replaced, exactly 10,000 each way. Restoring both free-plus-locked amounts to their starting values after each send instead caused overcrowding after two trips.

### A directional extension with a disclosed cost

We therefore tested a separate rule. Each trip assigns the next send on the same sequence either to its origin or its destination. A paid label tells the receiver which. The chosen side locks 0.01 into work, then releases it. To match the reply time we **impose** 1.40 of work at the origin for a local repeat, or use the actual 1.00 crossing plus 0.40 processing for a reply. Add 0.02 reaction. An initial funded 1.02 reservation creates the second sequence 0.42 after the first if there is at least 2.108 free after that first launch. The two sequences then advance every 1.42. Labeling costs an additional 0.01 per trip. Erasing the label led to overcrowding in all 100 controls.

On each send, use up to eight whole units of current free stock as ranks. Run 16 rounds from a fresh rotation. Odd populations rotate the idle site. Keep the next send locally with probability score divided by eight. This conversion is an explicit hypothesis. We do not charge separately for simulating the rank process. The ordering experiment and this routing experiment are distinct.

For maintained stocks restore free balances immediately before each send. Measure excess departures from A per unit time. Each row averages 12 runs of 4,000 trips with alternating opener. Positive means net transport toward B.

| Free A, B | A encounters | B encounters | Mean signed rate | Predicted long-run rate |
|---|---|---|---:|---:|
| 8, 4 | Independent | Independent | +0.06567 | +0.06294 |
| 4, 8 | Independent | Independent | −0.06497 | −0.06294 |
| 8, 4 | Shared | Shared | +0.03662 | +0.03989 |
| 8, 8 | Independent | Independent | +0.00159 | 0 |
| 8, 8 | Independent | Shared | +0.01995 | +0.01911 |
| 8, 8 | Shared | Independent | −0.01943 | −0.01911 |

If $p_A,p_B$ are the mean probabilities of keeping a send, handovers from A to B and B to A balance in the long run. Thus $N_A(1-p_A)\simeq N_B(1-p_B)$. The mean interval is 0.71, giving

$$
J=\frac{p_A-p_B}{0.71(2-p_A-p_B)}.
$$

So the sign reversal is expected from the independently computed scores. The unequal encounter rules supply an asymmetry even when both stocks are eight. The reservoirs maintain that situation by adding and removing possibility. This is neither spontaneous symmetry breaking nor a derivation of CO's proposed logarithmic flow law. Indeed a law determined **only** by the ratio of stocks would predict zero at equal stocks. Recovering that law here requires an additional restriction on encounter statistics.

### Close the supplies

Run the same directional extension without top-ups. Over 500 trials each, alternating who opens, mean excess A departures through 12 trips or earlier stop were +0.548 at 8 versus 4, −0.554 at 4 versus 8 and +0.008 at equal eights with independent choices. Giving opposite encounter rules to equal eights produced only +0.064 and −0.064, with run-to-run standard deviations near 1.5. By settlement the corresponding means were about ±0.016 among paid histories. The equal-stock closed test gives no convincing lasting bias. One to three of 500 longer runs per large-stock setting left unpaid bills and were excluded from those means.

At the original five units, 3.52 versus 1.48 with A opening, the paid extension averaged 13.622 trips through stopping. Its extra cost and coordination machinery lose ground against the simpler 18-trip relay. These tests restore a directional response at a price. Combining that response with the simpler release-only trigger remains open.

[Routing model and ledger](traffic.py) · [All rates, standard deviations and stops](traffic.txt) · [Figure](figure.py)

## 4. The mirror question

[Changing the singlets and testing neighboring orientations](MIRRORS.md) gives a parallel caution in a **different** model. The proposed charge assignment works for our altered coupling. With uniform pairing the simplified spectrum has only the desired light block. Alternating the sign of the pairing with fixed links adds zero modes even though the strength at each site is unchanged. Transforming the links consistently restores the uniform spectrum. This comparison concerns a reduced model inspired by Craig. We have no proof of an interacting gap for CO.

## Next tests

1. Replace the common coin by a cue that travels from neighbor to neighbor. Track how far coordination must spread to alter the current, and charge for carrying it.
2. Make the temporary lock follow from a specific necessary job. Remove any idle reservation that merely creates a threshold crossing.
3. Try to remove the paid routing label and match the two response times using actual local operations.
4. Test the mirror gap against smooth variations of the pairing relative to the links, and determine which variations an energy budget actually permits.

CO's rules, evidence grades and falsifiers are unchanged.

## Reproduce

Use Python 3.12, NumPy and Matplotlib with the sibling folders intact. Run here with assertions enabled. The spectrum test imports the earlier pairing matrix. Seeds are fixed. SVG serialization can vary by installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in funds meetings singlets traffic; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~
