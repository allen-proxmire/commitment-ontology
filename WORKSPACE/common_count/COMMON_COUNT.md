# Can two routes earn different amounts and keep one count?

22 December 2026 · [Test plan](DESIGN.md) · [Mathematics and reproduction](METHODS.md) · [Previous recombination test](../recombine/RECOMBINE.md)

**Yes, for a finite sequence of renewals.** Two routes can earn different amounts on each beat and still complete their renewals on the same beats. In one live example their unfinished progress also comes back together every second beat. Neither route consults the other. A second example shows why prepaying the renewal alone cannot guarantee that agreement.

The new candidate rule lets the relationship set aside one whole unit for A. Its two ends take turns supplying it. The end that supplied the unit receives the return and keeps the permanent cost. This changes where CO charges the cost. We have not derived sponsorship, its order or the physical access to that reserve from the core rules.

## 1. A single count without making either route wait for the other

The [Technical Appendix](../../TECHNICAL_APPENDIX.md) distinguishes an opportunity to make progress from a completed renewal. At each **beat**, add the free share found there. At one whole unit, **renew** if funded and carry the excess forward. The previous live experiment integrated progress continuously. Here we use separate beats as specified in the free-share rule. Supply keeps moving between beats.

A visits left, right, left, right, left, right. The other route visits the opposite place each time. B stays on the left. Start with 1.65 free on the left and 2.35 on the right, before any advance. The left end supplies the first advance. Three whole shipments arrive while the clocks are running.

| Beat | A's cumulative progress, left first | Right first | Completed renewals on either route |
|---:|---:|---:|---:|
| 1 | 0.623 | 0.574 | 0 |
| 2 | 1.197 | 1.197 | 1 |
| 3 | 1.732 | 1.772 | 1 |
| 4 | 2.306 | 2.306 | 2 |
| 5 | 2.700 | 2.766 | 2 |
| 6 | 3.160 | 3.160 | 3 |

Here is the mechanism. For the first two beats A receives 0.623 and 0.574 in one order or the other. Neither is enough alone. Together they cross one. The same thing happens twice more with different amounts and with the previous excess carried forward. The supplies can change between pairs. Within each pair the two routes sample the same two shares in opposite orders.

**The count can be common whenever both running totals cross the same whole numbers on the same beats**, provided both have funding. To check that claim, run each history independently. The model never delays a ready route to let the other catch up.

The more demanding result is that the fractional remainders match too. All eight ways of ordering the visits within the three pairs give the same final state in this example. A completes three times and B once. Each alternative spends two units in all.

There is a real limit. After beat six the left place has 1.15 free and the right has 0.85. The next designated sponsor is the right place. It cannot advance one unit. Continuing to beat twelve gives B a second renewal while A stalls at three. Choosing a different payer would need its own physical rule.

![The first example completes renewals on the even beats. In a second example reserving the sixth unit of funding changes whether B crosses its threshold.](beats.svg)

[Beat-by-beat solver](beat.py) · [Paired visits and interference](paired.py) · [Results](paired.txt)

## 2. What the advance fixes, and what it can reveal

A prepaid unit gives a relationship a way to fund a renewal even when the place A is visiting is short. At beat six in the first example the local balances are 0.65 and 0.85 before payment. The unit A needs is already reserved. Requiring the same sponsor to pay only when asked loses the common schedule. Charging the place visited also loses it. Starting with the opposite sponsor keeps the A schedule matched to its mirror but leaves different final states.

We then tried a second example. Both sides start with 3.75. The right side supplies the first advance. Compare the visits **L R R L L R** with their mirror. At beat six both routes have paid A four times and B once. Their balances, permanent costs, outstanding advance, link progress and fractional clock progress all agree. A has 0.349518 of the next renewal earned. Even the link's unfinished work can stay nonzero as long as it is the same on both routes.

### Let the routes continue separately for two more beats

On beat seven the first route visits R and the second L. A reaches **0.985881** on one and **1.041825** on the other. Only the second route renews now. The fifth renewal was already covered on both routes. Completing it early triggers a request for the **sixth** advance from the left, where B lives.

| How far the advance rule runs | B's progress on first route | On second route | B completes its second renewal |
|---|---:|---:|---|
| Prepay the first five, then pay on demand | 1.117949 | 1.117949 | Both |
| Also prepay the sixth | 1.117949 | 0.981197 | First only |

Just before B takes that beat, the new advance has reduced the left balance from 2.25 to 1.25 on one route. It has already affected B even though A has yet to use the sixth unit. Delaying the next reservation from 0.18 to 0.19 model time units also removes this particular difference. That comparison does not settle later behavior.

### Why averaging the rates is risky

Suppose A takes the weighted average of the two available shares on every beat, then applies one whole-unit threshold to that average. This is one possible way to combine the candidate C10 rate with the discrete carry rule. All 1,001 weights tested reproduce the successful six-beat history. The next beat exposes the problem.

| Input ensemble with preparation label unavailable | Probability that B has renewed twice by A's eighth beat |
|---|---:|
| Half following each definite route | 50% |
| Half plus and half minus superpositions, with the averaged rule | 0% |

The two ensembles have the same input density matrix. The weighted rule gives both superpositions the early fifth renewal. If B can keep or report the resulting count, ordinary quantum mechanics rules out this extension for the specified experiment. This assumes the same initial apparatus, no earlier engagement and no other route-specific inputs. It is a model inconsistency, with no laboratory anomaly implied.

The order of operations matters. Averaging the progress and then deciding whether to pay can give a different answer from calculating each route's physical response and combining the outcome probabilities.

### Can the reserve settle?

In a separate trial we imposed resolution just after beat six. We returned the unused unit to the original sponsor and let the next local renewal charge the specified outcome site. Both possible sites could pay. For either outcome the two prior histories gave identical subsequent states. No old entry decreased. This works because the sponsors keep their old charges. An explanation of how resolution happens is still needed.

[Exact threshold check](prefix.py) · [Count results](prefix.txt) · [Funding controls and settlement](sponsor.txt) · [Independent solver and delay checks](independent.txt)

## 3. Where can the order survive?

In the paired example even the list of **which sponsor paid when** is identical. Such a list could survive without identifying which place A visited first. A separate reliable copy of A's visit order would identify it.

In another comparison, after six beats the only remaining difference outside the route label was A's unfinished progress, 0.446487 versus 0.252548. We gave both the same next two left visits. B completed a second renewal on only one. The permanent amounts and transfer history alone were insufficient to predict what happened next.

For an ideal coherent recombination of the paired routes, the calculated interference contrast is 100% when no distinguishing trace survives and 0% with a perfect copy of the first visit. This is a conditional use of standard quantum mechanics. The model has to allow the intermediate progress to change reversibly. Equal accounting totals by themselves would not justify that assumption. The calculation does not identify every tiny numerical difference with a physically readable measurement.

## 4. Does the match need retuning?

The previous example solved for a particular conductance and travel delay. In the new paired example we chose a working setting by exploration, then varied the two initial amounts, conductance, travel delay, cost fraction and both beat intervals independently by −1%, 0 or +1%. **All 2,187 combinations** kept the schedule, full outside state and three shipments matched across routes. There was no per-run adjustment. We also found matches near three other conductances.

This robustness has a simple source. Changing the shares a little can leave them in the same two-beat pattern. The equations require inequalities with some room on either side of the threshold. The physical reason for visits to come in those pairs is still open.

The second example is more fragile. With the same link parameters, 27 of 49 equal starting balances gave the full six-beat match. Moving just the left starting amount from 3.750 to 3.751 left unequal remainders. At 3.75 only 4 of 32 mirrored pairs of six-visit routes gave both the same A schedule and the same final state. We found none at lengths 8, 10 and 12 for that setup. These counts characterize the tested grids only.

[Parameter checks](robust.txt) · [Proofs, assumptions and reproduction](METHODS.md)

## Decision

Retain the paired example as a constructive test and the early sixth advance as a counterexample. A useful next step is to let the existing motion and transfer rules generate the visits and the payer order. The measure of success is whether the same physical rule gives a common count when supplies differ, can use available funding without a designated payer stalling, and preserves the probabilities of everything B can report. A rule that merely chooses successful routes after the calculation would miss the question.

Existing rules, grades and falsifiers remain unchanged.
