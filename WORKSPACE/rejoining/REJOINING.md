# Can a neighbour lose its place while it still has possibility?

**Yes, in this model. And the same neighbour can win its place back.** The clearest cases came when three neighbours could supply B faster than B could use all their deliveries. We also found two histories where B received exactly the same sequence of anonymous arrivals, yet ended up with different partners.

[Methods and checks](METHODS.md) · [Previous handover test](../open_lane/OPEN_LANE.md)

## 1. Staying, leaving and coming back

Previously a pair kept its place until it ran out of usable supply. This time the same neighbours A, C and D stay in the simulation. Each has its own supply and clock. B has two receiving places. A neighbour is active when one of its units occupies a place. When B uses a unit, the earliest eligible delivery waiting at B gets the opening. That may be another unit from the same neighbour.

Consider three ways a neighbour might lose its place. Its next unit might be late. Two units might arrive together. Or the neighbour's next whole unit might already be there, with a rival's unit ahead of it. We counted the last case separately. It is the clearest evidence of competition for access while both have supply.

| Progress B requires per renewal | Immediate changes of partner | Rival arrived strictly earlier with both units waiting |
| ---: | ---: | ---: |
| 108, the previous threshold | 50 | 0 |
| 216 | 1,400 | 0 |
| 324 | 7,627 | 281 |
| 378 | 9,505 | 4,242 |
| 432 | 11,800 | 3,545 |
| 540 | 6,400 | 0 |

Each row covers 25,600 renewals in 320 runs. A larger threshold means B needs more progress before it renews. The effect appears over a range of rhythms and disappears again. We selected 432 for detailed comparisons because it showed both retention and displacement in contested openings. It is an exploratory example, four times the previous threshold. The earlier threshold produced no such displacement in this sample.

At 432 the 3,545 displacements occurred across 276 runs. All displaced neighbours returned by B's next renewal when their waiting units kept their places in line. Giving the established neighbour first refusal eliminated those displacements. Travel and readiness determine who is available. The rule for allocating the opening matters too.

### Make the displaced neighbour start again

We repeated the test on a fresh sample. This time a rejected delivery travelled home, and its source had to make a fresh draw before sending another unit.

- Across 384 runs, 89 produced at least one strict displacement. There were 2,215 such events.
- Every displaced neighbour was back by B's second subsequent renewal. Actual absence averaged 73.8 beats.
- With an extra supply held ready at each source, there were 736 such events across 28 runs. In every one, the losing neighbour also had at least one whole unit still available at home.

This is temporary loss of an active place. The routes and neighbours continue to exist. We have not derived the destruction and creation of a fundamental CO relation. We assumed the two receiving places, independent routes, a finite reserve and the admission rule.

## 2. What can B learn about its partners?

![Two histories with the same arrival dates but different active partners](handover.svg)

On beat 70, B holds units from A and C in both histories. C's place comes up for renewal on beat 110. Two whole units are waiting. The one that came on beat 79 gets the opening.

**The timing alone cannot say whose unit it was.** The routes have the same lengths in both histories. B's own progress, fuel, occupied-place counts and the anonymous arrival and payment times also agree through the decision. The difference lies in which source produced each of the last two arrivals.

We can still ask how much B could usually infer. We trained a reader on one set of runs and tested it on others. It used B's own progress when an offer arrived, the number of offers and other local readings. It received no source names or outside clock.

| What the reader could use | All immediate handovers | Both the established neighbour and a rival had a unit waiting |
| --- | ---: | ---: |
| B's progress, operating fuel and carrier position at renewal | 55.9% | 62.9% |
| B's progress at the most recent arrival | 81.0% | 66.4% |
| Three recent arrival summaries and current queue size | 96.1% | 66.4% |

The test gives equal weight to recognizing a change and recognizing a continuation. Guessing scores 50%. These results at threshold 432 show how a broad score can conceal the difficulty of a genuine contest. The reader measures available information. We have yet to build and pay for that reader inside B.

### Does the past change the active pair?

We compared 512 pairs of runs at threshold 432. Each copy was identical through B's 64th renewal. In one copy B then spent an extra eighth of a unit. We let an odd fuel balance delay a ready payment by one beat.

In about **89%** of the paired runs there was at least one beat when both copies had two active neighbours and the pairs differed. Many differences lasted only a moment. In **41 of 512 runs, or 8.0%**, the different pairs persisted for at least eight consecutive beats. With the fuel-sensitive delay disconnected, the extra expense produced no such difference.

In one example, B held units from C and D in the ordinary run and A and C in the extra-expense run for 40 consecutive beats. The pairs agreed again on beat 2,949. All three neighbours supplied at least one of the next eight payments in both versions across the entire 512-run test.

So a past expense can change who participates **right now** under the chosen delay rule. We saw no permanent exclusion in that test. The arrivals convey information about activity that has already reached B. They do not reveal a future quantum outcome before engagement.

## 3. What sets the capacity of a receiving place?

A whole-unit transfer needs enough supply at one end and enough room at the other. In the earlier clock network, we required each end to keep at least half a unit.

Suppose the two ends have 1 and 0.5 units. The ratio rule points from the fuller end to the emptier one. Sending a whole unit would leave the fuller end empty. That violates our assumed minimum. Enlarging the receiving end cannot fix this example.

There is a separate problem at the upper limit. With 1.5 and 1 units, the lower end must be able to hold 2 to accept the transfer. This explains why changing the capacity affected the clocks so strongly.

**We can derive conditions for a permitted transfer. We still cannot derive a unique capacity.** The simple clock rules sometimes block every transfer in the direction the ratio law calls for. This conflicts with treating that law as an exact demand for positive current at every unequal pair with positive conductance. Whether the law describes an average, permits temporarily closed links or needs different stock rules remains open.

## 4. Can a receiver pay for storing a delivery?

We replaced repeated position checks with a model in which a unit can either return to the source side or enter a distinct state representing capture at B. Entering that state costs energy. A travelling excitation carries away the remaining motion energy. One fixed interaction governs the process throughout.

| Energy cost per captured unit | Fraction captured | Time for half the eventual outgoing signal to pass a fixed point |
| ---: | ---: | ---: |
| 0 | 59.45% | 846 |
| 0.02 | 58.93% | 842 |
| 0.04 | 57.36% | 856 |
| 0.08 | 31.55% | 980 |
| 0.16 | 0% | No transmitted signal |

The packet carried 0.0952 units of energy on average. At a storage cost of 0.02, the incoming energy paid for the stored state, internal excitation and outgoing motion. No scheduled inspection supplied extra energy. The timing column includes travel to a distant point in this separate wave model. Its units have no established conversion to the competition beats.

We assumed the capture mechanism. The underlying evolution is reversible. This gives a candidate for energy-paid storage. Irreversible detection, a permanent record and CO's engagement criterion are still open.

## What to test next

1. Let an unused route lose its own moving supply. Test how it can form again after the route itself has gone inactive.
2. Give B a physical way to distinguish returning sources. Measure the supply cost and whether using the clue changes the competition.
3. Determine which interpretation of the ratio law can describe whole transfers without imposing an arbitrary port capacity.
4. Test how long the receiver keeps its stored state with a finite outlet and what it costs to reuse it.

The foundational rules, grades and falsifiers are unchanged.
