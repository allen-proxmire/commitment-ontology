# Can a commitment spend possibility and still interfere?

22 December 2026 · [Plan](DESIGN.md) · [Derivation and reproduction](METHODS.md) · [Previous live pair](../live_pair/LIVE_PAIR.md)

**Yes, in a tuned two-place model with a particular meaning of record.** Both routes spend a full unit in two renewals. Both finish with the same permanent totals. All the modeled differences outside the route itself can disappear through ordinary transfers and clock evolution. We put the routes through a quantum recombination calculation and recovered full interference. Keeping a single reliable copy of the order destroyed that interference for the particle alone.

The main obstacle now is the single count. A common count works when the routes earn and fund each renewal together. When they disagree, forcing one to wait for the other can change which chain gets the last usable unit.

## 1. Recombine after paying the cost

Imagine two places with 1.75 free units each. A is the renewing particle. B is a second clock on the left. A link carries whole units between them. These are the ingredients of the [previous test](../live_pair/LIVE_PAIR.md).

This time we prescribe two alternative routes for A. One takes its first renewal on the left and its second on the right. The other takes them in reverse order. Both are kept as alternatives all the way to recombination. No run is discarded. The two scheduled routes replace independent site draws for this test.

At each renewal A acquires one unit, returns half of its previous holding to free stock and leaves half as record. Two whole transfers occur between renewals. Here is what remains at the end of a matched run.

| What survives outside the route | Left then right | Right then left |
|---|---:|---:|
| Free at left, right | 1.25, 1.25 | 1.25, 1.25 |
| Permanent amounts at left, right | 0.50, 0.50 | 0.50, 0.50 |
| A's completed renewals | 2 | 2 |
| A's second renewal time | 2.083828 | 2.083828 |
| B's progress toward its first renewal | 82.35294% | 82.35294% |
| Shipments still in flight | 0 | 0 |
| Link progress toward another shipment | 0 | 0 |

The free total fell from 3.5 to 2.5 in each alternative. No record was subtracted, neither route used the other’s balance and nobody reset the link. One unit became record. Each route paid the same cost by visiting both places.

![The link has opposite progress in the two alternatives and finishes at zero. Interference returns when no order copy survives.](routes.svg)

We combined the two alternatives while varying their relative phase over a full turn. The output is the probability of leaving through one particular exit. A swing from 100% down to 0% means full interference. A steady 50% means no interference at that exit.

| State at recombination | 0° | 90° | 180° |
|---|---:|---:|---:|
| Paid totals only, all other modeled differences gone | 100% | 50% | 0% |
| A reliable copy of which place came first survives | 50% | 50% | 50% |
| The only order copy is coherently undone | 100% | 50% | 0% |
| The first copy is undone but a second survives | 50% | 50% | 50% |

**What is new in this exercise?** The interference rule comes from standard quantum mechanics. The work here was finding a paid history under the proposed CO supply rules that can actually reach matching states, including the clocks and the link. We still assume coherent routing, a reversible representation of the changing balances and an ideal recombiner. The cost of steering and a microscopic model of the apparatus remain open.

### Why the second clock mattered

At the earlier travel delay of 0.15 we could tune the link to finish at zero. But B was 82.43585% through a renewal on one route and 82.35294% through on the other. That is enough to shift its next payment by 0.002306 model time units. Even a clock that has yet to tick can retain a difference.

We solved two equations together, one for the link and one for B. With 1.75 initially free per place, the match needs delay 0.003183516 and conductance 3.614395924. B then pays at 2.574737 in both continuations. The two route schedules agree throughout for A.

A second check found matches at **151 starting balances from 1.60 to 1.75**, retuning both parameters each time. At 1.60 the required delay is about 0.17634. At 1.76 the same event order would require a negative delay, so that construction fails there. Even a 0.1% change in conductance at the 1.75 solution leaves a residual difference. Whether a tiny difference matters depends on what physical state carries it.

[Event solver](routes.py) · [Matching equations](echo.py) · [Checks and traces](echo.txt) · [Quantum calculation](interference.py) · [Full sweep checks](interference.txt)

## 2. Can the alternatives share a single commitment count?

For the mirrored routes above, yes. Both alternatives reach each A renewal together, with enough free stock at the required place. One count works without forcing either route to wait. We checked 101 choices of the left weight. The common and independent schedules agreed for both matched-link examples.

Now return to the original experiment. A remains either on the left or on the right, while B always uses the left. In each alternative both clocks and the link keep running. A's first two renewals occur together. Eventually the demands differ.

| Rule | A renewals on left route | A renewals on right route | B renewals on left route | B renewals on right route |
|---|---:|---:|---:|---:|
| Each route follows its own clock and funds | 3 | 4 | 1 | 1 |
| One averaged clock, both routes must be funded | 3 | 3 | 1 | 2 |
| Separate clock rates, still require both to be funded | 3 | 3 | 1 | 2 |
| End the common rule at the earliest B payment | 3 | 4 | 1 | 1 |

**A shortage on one route can prevent A from spending a unit on the other. B then gets that opportunity.** The waiting requirement alone suffices. Each row ends with both places below one free unit in each alternative, no packet traveling and no possible full shipment. Waiting longer cannot repair the difference in this closed model.

That gives an observable to ask about. Can B complete a second renewal? For a half mixture of localized A inputs the answer is always no. For a half mixture of plus and minus superpositions, the proposed shared rule gives a 50% chance, if B's count is readable and the rule continues while A remains unresolved. Those two preparations describe the same input density matrix. An ordinary quantum experiment with no extra preparation information must give the same answer.

We varied five inputs by up to 1% each. In 203 of 243 nearby settings the same 0% versus 50% difference remained in terminal states. The new solver also reproduced 360 localized histories from the previous solver.

This cuts against one implementation of a common count. It leaves room for a hidden count with no such effect, a common source of funding or an earlier engagement. Ending joint waiting at the earliest B payment restores the separate schedules here. That is a diagnostic intervention. It requires justification before it could be a CO rule.

[Single-count tests](count.py) · [Results](count.txt)

## 3. What has to be permanent?

A permanent amount can increase twice in different orders and end at the same value. A permanent history of which entry came first still distinguishes the routes. Both readings agree about the amount of possibility consumed.

If “something happened here” keeps only a cumulative amount, our model permits the match. If it also keeps a permanent time, identity or order that identifies a route, that extra information has to be included. Any reliable surviving copy is sufficient to suppress A's interference. The simulation's printed history is for auditing. Treating a physical system as retaining that entire history changes the answer.

A reversible order marker can be undone by coupling it back to the route. Simply ignoring it, or overwriting it while leaving a copy elsewhere, does not restore interference. Sorting the runs by a different measurement of the marker produces two opposite patterns. Combining both groups gives a flat 50%. This is a separate effect from restoring the unsorted pattern.

## 4. When is B a measuring device?

Three distinct questions matter.

1. **Can B tell the routes apart?** In the original fixed-side example, one route pays B at 2.625089 and the other at 3.135914. During that interval an ideal paid or unpaid flag distinguishes them perfectly.
2. **Does the distinction last?** By 3.2 both have paid. A flag copied at 2.95 still distinguishes the routes. Other traces such as progress, earlier transfer times and stock can also survive. Matching the current bit alone gives no guarantee of restored interference.
3. **Has a CO engagement occurred?** [C8](../../TECHNICAL_APPENDIX.md) requires a particular physical contact and a qualifying chain of electromagnetic transfers reaching its threshold. The funding simulation contains neither that coupling nor that chain. It cannot assign an engagement time. An ideal path marker can suppress local interference even while the joint system remains reversible.

The timing of any release from the common count matters. In this example the last right-to-left dispatch leaves at 7.037983. Ending joint waiting just before it lets A use the unit. Ending it just after leaves B able to renew a second time. The physical mechanism would need to act before the relevant spending decision to prevent that effect. Even an earlier release can leave a timing difference.

[Reader and timing tests](reader.py) · [Results](reader.txt)

## Decision

The equal-cost example answers an existence question under explicit assumptions. The asymmetric example rules out unrestricted cross-route waiting when it changes an accessible result. The next target is a **single count that never makes one alternative wait for the other**. Test whether an advance paid identically in both alternatives can support that count, allow different local phases, and settle the remaining expense on engagement without changing an earlier readable result. A successful rule must work with unequal supplies as well as on the matched routes.

Existing rules, grades and falsifiers remain unchanged.
