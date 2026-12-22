# Can whole units keep a particle going?

**Yes, under two specific rules for how neighbours pass possibility.** Neither rule schedules a delivery or adds stock after the start. One guarantees that the clock will always renew again. The other gives a positive average rate over unlimited time, even though there is no upper limit on how long the clock might wait between deliveries.

Both examples need an unlimited surrounding network, stocked from the beginning, and no permanent loss on the journey. The clock still leaves half a unit in record each time it renews. The examples extend [the previous supply tests](../autonomous_supply/AUTONOMOUS_SUPPLY.md). They use different ways of handling competing transfers. The original version allowing many simultaneous arrivals at one place remains open on an infinite network.

## 1. How can a whole unit arrive without a scheduled refill?

Start with everybody equally supplied. One clock begins using possibility. Each neighbour that supplies it becomes a little shorter itself. This spreads the demand.

**First test — let a place take part in only one transfer at a time.** We kept the previous clock and the running comparison between neighbours. We allowed a shipment only while its sender still had more available than its receiver. Each place could participate in one shipment per beat.

Suppose the clock stopped permanently. Its immediate neighbours would eventually have to run out of spendable units too. Otherwise, sooner or later, one of them would supply it. The same reasoning applies to their neighbours, all the way out.

Here is the catch. Under this rule, after the final renewal, moving a whole unit to a poorer neighbour cannot increase the total shortage below the starting level. There would be only a finite shortage to spread around. It could never empty every place in an infinite network. The assumption that the clock stopped permanently leads to a contradiction.

That proves the clock keeps getting another turn. We still need a separate argument for how frequently.

**Second test — let each pair agree locally.** Each place starts with 1½ units. One whole unit is available to ship. The remaining half stays there. At home, the first renewal brings the supply down to 1, and the second brings it down to ½. A shipment can replace both losses.

Every three clock beats, each link gets a fresh random priority. Two neighbours can exchange a unit only when they both pick the same link. A unit goes from the fuller end to the shorter one. The places never receive a list of delivery dates. We chose the three-beat interval to allow both renewals to finish. The chance of movement on a link gives CO's proposed ratio flow on average at the supply levels in this test.

In three dimensions, the clock gets two renewals in about **36 out of every 100 rounds** over the long run. It gets none in the other rounds. On average that is about 24 renewals per 100 clock beats. That number belongs to this particular model.

| Surroundings | Calculated average renewals in 128 rounds | Simulation average over 1,024 runs |
|---|---:|---:|
| Infinite line | 29.44 | 29.46 |
| Infinite square grid | 75.67 | 75.77 |
| Infinite cubic grid | 102.12 | 101.75 |

Each test starts with enough supply for the first two renewals. The calculation tracks how often the movement brings a previously unused unit to the clock. The simulation independently moves the shortages through the network. The agreement checks the calculation. The proof of continuing supply comes from the mathematics.

In a line or sheet, the long-run fraction of productive rounds falls to zero under this rule. In three dimensions there are enough routes for fresh supply to keep arriving at a positive average rate. This does not establish why physical space has three dimensions.

## 2. How much can a particle remember?

Remember the [two particles](../autonomous_supply/AUTONOMOUS_SUPPLY.md) where one receiver was 90% through a tick in one history and 85% through in the other? We followed both histories farther.

| Beat | Earlier delivery | Later delivery |
|---|---:|---:|
| 7 | 90% | 85% |
| 8 | Renewed, 2.5% into the next tick | 97.5% |
| 9 | 12.5% into the next tick | Renewed, 4.375% into the next tick |
| 27 | Ready and waiting | 85% |
| 31 | Ready and waiting | Ready and waiting |

Both eventually ran short. Once both were waiting at the same point, the receiver's progress no longer revealed which history it experienced. The sender and the link still differed.

We also gave a receiver six earlier occasions of high or low supply, followed by an identical seventh sample. The 64 possible histories gave only seven amounts of unfinished progress. In this test the particle carried forward how many high occasions there were. It lost their order. Depending on the supply afterwards, watching only the time of its next renewal separated those seven amounts into four or five groups.

**The most revealing case was in the new whole-unit model itself.** Look at the last three beats below. Both histories have the same amount available when that round begins. Both clocks renew twice. The timing of the second renewal is different.

![Two histories use six renewals each. The last renewal occurs on beat 15 in A and beat 14 in B. Both finish with the same progress.](timing.svg)

The previous round left one clock ready and waiting and the other partway through a tick. That difference affected the timing of the next round. By the end of it, both clocks had exactly the same progress and count. A further interaction sensitive to the timing could have picked up the difference while it lasted. We did not add a detector or demonstrate a quantum measurement.

## 3. What must it cost to maintain a relationship?

We counted one unit moving back and forth on each link separately from the possibility it helped transport. In a finite cube 300 such units made 300,000 crossings while the clock renewed 244 times. The same 300 were still in circulation. We assumed that motion was reversible and carried no permanent charge. This checks the accounting, leaving the physical cost of motion and selection open.

We then charged every link for staying active, even during a lull. If every link of a cubic network permanently spends 1/64 of a unit per round, and each place starts with 1½ spendable units, the whole network can keep every link operating for **at most 32 rounds**. This bound even allows spending the half-unit reserve. It applies to an infinite uniform cube too, because the maintenance bills grow throughout the surrounding volume.

That result concerns keeping every link active. A network that lets some links go idle is a different question. Charging only for each delivered unit gives the [earlier limit on how much can reach one clock](../autonomous_supply/METHODS.md). CO's candidate stock of possibility in motion and a permanent expense on every crossing have very different consequences.

## 4. Can individual ticks be uncertain while the average stays predictable?

Yes. After the initial two renewals, the chance of getting another shipment on the first attempt is about 55%. If it arrives immediately, the chance on the following attempt falls to about 45%. One neighbour has just given up its unit. The recent past affects the next opportunity.

The model produces irregular intervals and a predictable long-run rate. It also permits arbitrarily long gaps. The random choice of links was an input. These results establish ordinary timing uncertainty in the model. They do not derive quantum probabilities, interference, or the C8 engagement rule.

## The next question

Can the two strongest results be combined? Keep the first test's deterministic transfer decisions, remove the second test's three-beat grouping, and ask whether the clock still maintains a positive average rate when transfers and renewals can interrupt each other. Alongside that test, check whether another particle can retain the temporary one-beat difference after the first clock has lost it.

[Proofs, assumptions and reproducible calculations](METHODS.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md) · [Research workspace](../README.md)

No foundational rule, grade or falsifier has changed.
