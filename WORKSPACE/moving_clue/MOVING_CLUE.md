# How far can a one-beat difference travel?

**In a chain of eight particles, the last particle renewed one beat earlier even after all seven earlier particles had lost the timing difference from their own progress.** At seven points along the way, the only difference anywhere in the model was the position of one circulating unit on one link.

The result depends on what a link can carry. We gave each link 32 distinguishable positions and a rule for moving between them. Those are assumptions to investigate in Commitment Ontology (CO). The calculations show what such a mechanism could do.

## 1. Following the clue

In [the previous experiment](../passing_memory/PASSING_MEMORY.md), two histories left one receiver 55 or 53 steps through a 60-step tick. We used those two amounts to prepare the first particle of a new chain. Everything else began the same. Both versions gained six steps. One renewed immediately. The other fell one step short and renewed on the next beat.

Each particle takes one whole unit when it renews. Of the unit it previously held, it leaves half in record and releases the other half beside the next link. That release makes a whole shipment possible. Each link needs 32 steps to send. When the next particle receives the shipment, it can renew and release its own half. Nobody tells the next particle which history occurred.

![In eight successive particles, teal marks different progress and orange marks different positions of the unit on a link. Seven dots mark times when the link position is the only difference anywhere in the model.](handoff.svg)

| Beat | What still differed between the two runs? |
|---:|---|
| 31 | Only the first link. Its unit was at position 31 or 30. |
| 127 | Only the fourth link. Every particle had matching progress and renewal counts. |
| 223 | Only the seventh link. All local supplies matched and no shipment was in flight. |
| 225 | The eighth particle had renewed in one run. The other shipment was still travelling. |
| 226 | Only the eighth particle’s unfinished progress differed. |
| 246 | All the variables we tracked agreed. |

**Was the link really carrying the clue?** We exchanged just the two link positions on beat 127. The final result reversed. The same test worked on every link. Cutting any one of them stopped every particle farther along from renewing.

The amount in record tells us how many renewals occurred at each place. We assumed it carries no separate timestamp. If an actual process leaves a timestamp or another physical mark, that mark could retain a second copy. Our calculation tracks limited clock and link states. It cannot establish that all microscopic differences disappear.

### How reliable was the transmission?

We checked chains of 2, 8, 32 and 128 particles. With repeatable travel times, the last particle in the longest chain renewed on beat 4,065 or 4,066. The difference survived all 127 transfers. The construction also works for arbitrary finite lengths under the stated conditions. Each additional stage brings its own prepared supply. Each link fires once.

Then we let each link independently take either 32 or 33 steps, with equal chances. Suppose someone knows the starting time and the two possible histories but sees only the date of the final renewal.

| Particles | Best chance of identifying the starting history |
|---:|---:|
| 2 | 75.0% |
| 8 | 63.7% |
| 32 | 57.0% |
| 128 | 53.5% |

The same delays applied to both histories preserve the one-beat separation. Unknown delays in a single run make its date harder to interpret. A particle can respond to timing without knowing what caused it.

## 2. How much memory does a relationship need?

The [previous deterministic supply rule](../passing_memory/METHODS.md) used a growing map of where shortages would matter. We found two simpler ways to determine which whole shipments go through. These use the earlier repeating supply model, separate from the one-use chain above.

**One running balance per link.** Each link keeps track of how much has been called for in each direction, subtracting what actually moved. When two proposed transfers compete, the larger outstanding claim goes first. We proved the same long-run rate as before, about 24 renewals per 100 beats for a single clock in the cubic model. The proof allows the balance to grow, and settling competing claims can still require several comparisons.

**Four small counters per link.** In another rule a place with supply first offers a unit to a neighbour. The receiving place chooses among its offers. We checked every reachable arrangement of counters at a six-way junction, including every possible choice of active neighbours. No counter needed to go beyond 10. Four such values per link fit in 14 bits with compact encoding. This rule makes fewer shipments and gives about 7.3 renewals per 100 beats under the same round length.

Could one moving unit hold the necessary information? A single unit could do it **if** its distinguishable states can encode those values and the endpoints can compare and update them. The 32 positions used for a single handoff do not provide the full four-counter encoding. CO has yet to supply the physical states, comparisons and their operating cost.

## 3. What happens when many particles compete?

For a fixed finite group in an unlimited three-dimensional network, the arrangement matters. These rates use the faster rule, initially uniform supply and no permanent travel expense.

| Arrangement | Long-run renewals per 100 beats for each clock |
|---|---:|
| One clock | 23.98 |
| Two, four links apart | 22.20 each |
| Two, two links apart | 20.50 each |
| Two, side by side | 17.89 each |
| Centre of a 3 × 3 × 3 group | 0 after its initial supply |
| Corner of the same group | 6.72 |

The central clock is a revealing exception. Its six immediate neighbours all use their available units before the next transport step. None can pass a whole unit inward. That outcome depends on the order of renewal and movement.

For a different test using the earlier random transfer rule, fill an entire infinite straight line in three-dimensional space with renewing clocks. Movement along the line cannot bring a unit from outside the line. That leaves just two directions of space across which the supply must arrive. The long-run rate per clock falls to zero. A line in four-dimensional space has three transverse dimensions and can sustain a positive rate in this model.

This narrows the earlier conclusion about three dimensions. The number of directions from which **fresh** supply can arrive depends on the arrangement of the consuming particles as well as the surrounding space.

## 4. Could the clue come back before engagement?

In a separate reversible calculation, we passed two possible states along eight particle positions and seven intervening link positions. Reversing the steps brought the original state back. If another system kept a perfectly distinguishable copy, reversing the route alone left no interference between the alternatives at the starting point. Undoing the copying interaction too restored the interference.

This exposes a limit of the first experiment. Its two histories eventually merge completely in the variables we kept. A closed reversible process cannot turn two distinct states into the very same complete state. Some difference would have to remain elsewhere, or the evolution would have to include another rule.

CO proposes a particular electromagnetic condition for engagement. The handoffs we counted here have no demonstrated connection to the qualifying electromagnetic transfers. Our calculations do not establish when a real outcome becomes permanent.

## What to test next

First, let each link do the job a second time without resetting it from outside. Account for what keeps the two runs distinguishable when the visible clock readings agree. Then test whether a receiver can recover the timing clue without an outside stopwatch, using the same limited supply and a local reference.

[Methods, proofs and replay instructions](METHODS.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md) · [Research workspace](../README.md)

All results remain in the research workspace. No foundational rule, grade or falsifier has changed.
