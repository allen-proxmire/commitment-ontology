# Can a particle keep going without scheduled refills?

**Yes, for as long as the surrounding network can supply it.** In a closed cube, a clock used up its own spendable stock in six renewals when we disabled transfers. With transfers enabled it eventually completed **750 renewals**. We never told a neighbour when to send. We put the same amount at every place at the beginning and added nothing afterwards.

This is a test of [Commitment Ontology](../../TECHNICAL_APPENDIX.md) (CO). It continues [the drain and pump experiment](../drain_and_pump/DRAIN_AND_PUMP.md), which kept the supplier full from outside. Here we removed that help. All numbers describe models.

## Where the next tick came from

The clock in the middle of the cube drew on the supply at its own place. Each time it renewed it took one unit, returned half a unit from its previous commitment and left the other half in record. The shortage grew. CO’s proposed rule for flow made the neighbouring places start sending. Those places then drew on their neighbours.

The first delivery overshot. Six neighbours sent together, and some of the supply went back out. The clock had to wait on beat 16. It renewed again on beat 17. Across the first 600 beats it completed 404 renewals and had just that one beat when it was ready but short of supply.

By then 214 units had been sent in and 14 sent back out. The clock had started with 3½ units. The net 200 coming in paid for most of the 202 units left in record. It had 1½ left at home.

| Arrangement | Places | Renewals in the first 600 beats |
|---|---:|---:|
| Transfers switched off | 125 | 6 |
| A straight line | 125 | 134 |
| A square sheet | 121 | 369 |
| A cube | 125 | 404 |

The line and the cube began with the same total. The difference was how quickly the middle could reach it. The cube had more routes, more links and shorter distances. This comparison does not isolate dimension by itself, and the cost of keeping each link in existence is outside these numbers.

In the cube the last renewal came on beat 2,518. Half a unit was left at each place. The rules move whole units and require a positive balance, so those leftovers could no longer be used. The clock kept itself supplied by drawing on a wider area. **It never made new possibility.**

## How far can the pump reach?

Imagine extending the cube in every direction, with the same initial supply everywhere. Two assumptions about the journey give very different answers.

**A unit can travel without any of it being permanently spent on the journey.** In one version I can show mathematically that the clock always has enough available to continue. Even making it pay for a renewal every beat would leave it more than 1.88 units at home. The clock still renews in whole units. This proof allows the network to move fractions between places. The corresponding infinite network with whole shipments remains open.

**Each hop permanently costs the sender an extra fixed share.** Now every place farther out must supply a little more to deliver the same amount. The number of available places grows with distance, but the cost of repeated handoffs eventually grows faster. Even an infinite cubic network with bounded starting stock per place has a finite limit on what it can deliver to one fixed clock.

Here is what that cost did in our small cube.

| Extra amount spent per unit per hop | Renewals in 600 beats |
|---|---:|
| None | 404 |
| 1/64 | 356 |
| 1/16 | 171 |
| 1/8 | 111 |
| 1/2 | 30 |

This is why the distinction in CO between possibility kept in motion and possibility permanently turned into record matters. We added those hop costs as a test. **Whether ordinary passing uses anything up permanently is the most consequential open question from this round.** Births of new places, a moving source and the release of previously unavailable stock would change the problem.

## Can my unfinished tick remember what my neighbour did?

Yes, in a specific sense. We changed only how close one particle was to its next renewal. A shipment reached the other particle one beat sooner in one run. The receiving particle had yet to complete its first renewal of the experiment.

By the end of beat 7, here is what remained.

| What we checked | Earlier delivery | Later delivery |
|---|---:|---:|
| Supply at the sender | 1.375 | 1.375 |
| Supply at the receiver | 2.5 | 2.5 |
| Renewals at the sender | 4 | 4 |
| Renewals at the receiver | 0 | 0 |
| Units still travelling | 0 | 0 |
| Receiver’s progress | **90%** | **85%** |

The next beat gave the receiver another 12½ percentage points in both runs. One reached 102½% and renewed. The other reached 97½% and had to wait until beat 9.

**The extra progress was the memory.** The receiver needed no second clock, timestamp or separate storage unit to act differently. We charged the sender an extra eighth of a unit for each transfer. The relationship still had its own unfinished transfer calculation, and the sender's internal progress also differed. Neither enters the receiver's decision on beat 8.

The result also appeared with the earlier clock rule, at about 83% versus 80% progress. Many other starting points produced no difference in the next renewal time. We have shown a way a particle can carry the effect of an earlier shortage or surplus. A particle could not reconstruct who caused it from progress alone. These runs compare different initial conditions and do not establish that a quantum outcome was known before engagement.

## Will two clocks fall into step?

Sometimes they drew closer. Stronger exchange could also push them farther apart. With equal nominal rates, six of 240 starting pairs renewed on exactly the same beats for the last 16 beats of one test. We found the very same count with transfers disabled. In another setting, 60 pairs took turns perfectly over that interval even though no shipment occurred.

Seeing a rhythm is weak evidence that a relationship produced it. We found no general tendency toward lasting synchronization or alternation.

## Do the fluctuations slow time?

The distinction here is between **having less available on average** and **having an uneven supply around that average**.

In the static clock comparison used by CO, a clock receiving 60% and then 80% of its reference supply makes the same total progress as one receiving 70% twice. Fluctuations can still affect *when* it crosses the next threshold. In the earlier curved response model, fluctuations also reduce average progress at fixed mean supply.

We found a sustained reduction in the central clock's average free share in the smooth transfer test. That is consistent with the assumed clock rule. It does not derive gravitational time dilation from fluctuations or show that all physical clocks respond alike.

## Where to go next

I would first try to settle whether whole shipments can keep the central clock going indefinitely in the lossless infinite case. Then compare the same calculation with a circulating unit that must physically carry the transfer information and account for its motion. That would test whether the pump and the relationship’s memory can really be the same activity.

[Calculations, proofs, assumptions and replay instructions](METHODS.md) · [Research workspace](../README.md)

No foundational rule, grade or falsifier has changed.
