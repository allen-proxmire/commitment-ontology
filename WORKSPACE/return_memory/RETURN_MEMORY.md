# Can the return itself carry the clue?

**In a prepared example, yes.** We made the time at which a return became available depend on the receiver's current progress. The return then changed when the next delivery arrived. That allowed the receiver's later state to reveal something about its earlier state without a separate memory device.

There is a limit. We had to supply a rule connecting progress to release timing. When all three clocks started independently, the best score in the timing rules we searched fell from **87.5% to 72.6%** for identifying the first neighbour. The tests concern possible mechanisms in Commitment Ontology. They do not establish what an actual particle knows before engagement.

## 1. Following one yes-or-no fact

A and C need the same supply. Whichever goes first makes a delivery to B possible. B renews, releases half a unit locally, and can thereby give the waiting neighbour enough to act. Each of the two deliveries can suffer one extra beat of delay.

The [previous test](../return_test/RETURN_TEST.md) needed B to remember whether its first renewal left exactly 3 units of progress. This time we removed the switch that remembered the answer.

In one version, B's return becomes available to the neighbours as soon as B's progress reaches 4. The same rule works for all three possible starting readings.

| What B has left | When the return is made available | Why |
| ---: | --- | --- |
| 4 | Immediately | Already at 4 |
| 3 | One beat later | Progress rises to 6 |
| 0 | Two beats later | Progress rises to 3, then 6 |

The return spends the wait in a local pool. Once it becomes available, it can change the second neighbour's renewal time and the date of the next delivery. B only uses what is happening now. All three clocks, both routes and the stock in transit remain in the accounting.

**This recovered the previous score of seven correct guesses out of eight, but it lost the exact yes-or-no fact.** For example, the final reading 4 can follow an earlier 0 or an earlier 3. Counting successful guesses alone would have hidden that difference.

### Can the exact fact survive?

We found a second timing rule. Picture seven positions on a dial. Open the return path when the current position is 0, 2 or 5. We chose that pattern by searching the model. CO has yet to explain why a relationship would have those openings.

We also let the neighbours require 114 units of progress instead of 112. Those two extra units keep the first winner from becoming ready again before the waiting neighbour acts. In the eight prepared cases the result was exact.

| First leftover progress | Possible final readings |
| ---: | --- |
| 0 | 1, 2 or 5 |
| 3 | 0 or 4 |
| 4 | 1 or 5 |

If the final reading is 0 or 4, the earlier reading was 3. **All eight cases preserve the answer.** Identifying the first neighbour still succeeds in seven of eight because two different causes can produce the same local history.

We tested whether B can act on that distinction. Give it three more units, one after each of three specified waiting intervals. On the last delivery, B renews immediately exactly when the original answer was yes. This demonstration costs three more whole deliveries and uses a prepared schedule. The response is an ordinary renewal decision.

With the original 112 threshold, the longer return delay can allow the first winner to draw again. None of the 18 return schedules that guarantee the other neighbour acts in time kept the exact answer in the final reading in all eight cases.

## 2. Letting the particles start independently

We removed the assigned first winner. Each particle began partway through its own cycle and acted when its own clock and available supply permitted. We included both possible orders of the neighbours' beats, so neither name had priority. We checked every combination of the chosen starting values, beat orders and travel delays, **10,838,016 cases per timing rule**.

![The fixed delay scores 60.5%, the threshold of four scores 59.3%, and the cyclic rule scores 72.6% on independent starts.](timing.svg)

Sometimes the first winner acted twice. Its donor had already been depleted, so no second shipment reached B. We gave a coin toss to every such case. That keeps the difficult cases in the total without assuming B knows when a missing delivery will never come.

| Return timing with independent starts | Chance of identifying the first neighbour from B's final reading |
| --- | ---: |
| Fixed one-beat wait | 60.5% |
| Open at progress 4 | 59.3% |
| Best fixed wait tested, three beats | 63.5% |
| Best single threshold tested, progress 8 | 65.3% |
| Open at dial positions 0, 2 or 5 | 72.6% |
| Same cyclic rule with identical routes | 50.0% |

The seven-position rule matched the best result of all 279,936 ways of assigning a wait of zero through five beats to each of seven first readings. Checking the current position was enough to implement those waits. No separate timer had to remember which wait was chosen. The score assumes the best interpretation for this particular set of starts and travel times. We selected the rule on those same cases.

For the cyclic rule, being able to inspect **both** readings instead of just the final one improved the score from 72.62% to 72.73%. That small difference is specific to this rule. We also found other timing choices where keeping both readings helped much more.

The relationship can influence what becomes knowable. It cannot provide a name when swapping the two neighbours makes every local experience identical.

## 3. Do different clocks slow equally on the same network?

We used the same three-dimensional supply network, consuming neighbour and shipment rule across five clock speeds. Each clock accumulated progress continuously and was compared with itself running alone.

| Clock speed in model units | Slowdown next to the consuming neighbour over 128 rounds |
| ---: | ---: |
| 0.25 | 9.37% |
| 0.5 | 10.62% |
| 1 | 13.32% |
| 2 | 19.79% |
| 3 | 21.72% |

**These clocks did not slow equally.** The slowest clock spent almost half the transport rounds with exactly one unit left. We closed its port during those rounds to keep whole shipments and prevent emptying a place completely. The fastest clock always completed both renewals before transport. The clocks therefore experienced the network differently.

That new port rule matters. These are finite runs at one lattice step of separation. They do not measure gravitational time dilation or settle the earlier far-away discrepancy.

## 4. Can the supply pay for a light response?

We replaced the externally imposed pulse with a moving supply state. Its position affects a charged pair of sites. In turn, the charged system changes how the supply moves. After preparation, the joint system evolves with a fixed energy budget.

With the supply energy carefully matched to the charged system and its light mode, nearly all the available excess energy entered the light mode at the chosen comparison time. It then flowed almost entirely back. Total energy stayed constant to numerical precision.

The strongest caution came from removing the tuning. With the original energy difference between the two locations left uncompensated, the light response was less than one millionth of a photon on average over every sampled instant. Even changing the matched energy by 1% reduced the response at the comparison time to about one fifth of a photon.

We have a reversible example of energy exchange. We do not yet have a reason for ordinary returned possibility to possess the required energy difference. The model also assumes how local supply affects the charged motion. It gives no permanent detector outcome.

## What to test next

1. Make the return timing follow from the actual travel and refill of a link. Test whether a useful timing rule survives without choosing special dial positions.
2. Repeat the autonomous competition through many exchanges. Track whether the clues survive depletion and changes in which neighbour is ready.
3. Change the treatment of the intermediate one-unit balance and increase the distance and duration. Find out which differences among clocks survive.
4. Derive the energy available in a return from the same process that moves the supply. Check whether it can excite light without an independently chosen energy offset.

[Methods, assumptions and replay](METHODS.md) · [Previous experiment](../return_test/RETURN_TEST.md) · [Research workspace](../README.md)

Foundational rules, grades and falsifiers are unchanged.
