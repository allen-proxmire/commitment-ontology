# What can a neighbour tell when the same link is used again?

**The same link can carry the next signal even after the previous signal has become impossible to identify from the link itself.** In this model the receiver can read the difference while it is happening. It needs a way to compare two of its own readings. It never has to ask what time it is elsewhere.

These are tests of proposed mechanisms in Commitment Ontology (CO). The first two use the same two clocks. The gravity and reversibility tests use separate models. No experiment here measures a real particle.

## 1. Reusing the relationship and finding the old message

Think of the two particles as taking turns being a drain and a pump. Each takes one unit of free possibility to renew. When it releases what it previously held, half a unit comes back into circulation and half stays in record. The two returns together replace the unit that the link sent.

That gets the **link** ready again. It still leaves a hole at the sender. A finite reserve supplies one whole unit there after each completed exchange, until it runs out.

We ran the same pair through 1,024 exchanges with a fixed return route. No one restarted either clock or repositioned the link. Of the 1,026 units initially available, 1,024 went into record. Two were still free, scattered in amounts too small to pay for another renewal. A thousand extra beats produced no more exchanges. The two held units and the one circulating on the link were counted separately throughout.

Then we put a rotating pattern of short and long return routes at the reserve. The mechanism advances one place whenever it releases a unit. It can play its pattern over and over on the initial supply. We supplied the pattern at the start. The model does not explain why a particle would choose it.

Each of 256 different eight-bit messages used the same number of short and long routes. At the end we looked in several places for which message had been sent.

| What we inspected | How many cases we could still tell apart |
| --- | ---: |
| Both clocks, the link, the stocks, the final date and the amounts in record | 1 |
| Those same things plus a switch that remembers whether the number of zeros was odd or even | 2 |
| The pattern still on the rotating selector | 256 |
| A complete log of the receiver's immediate or delayed responses, if kept | 256 |

The most important distinction is between **how much has happened** and **which history happened**. Counting the permanent deposits tells us how many renewals took place. Here that count alone says nothing about the order of the routes. There could be other features of a physical record. This calculation keeps only amounts.

In a separate long run the selector played eight prepared bits 128 times. The receiver identified every one of the 1,024 bits without an outside reset. Repeating a stored pattern creates no new choices. The repeated run checks that the mechanism still works.

## 2. What the receiver can tell on its own

Imagine needing 108 units of progress to renew. You reach 110 and carry 2 forward. That leftover progress gives you something to compare with your next reading.

![Two routes give the same renewal dates and different intermediate readings of 4 and 0.](readings.svg)

In the left example, the first delivery comes a little early. The receiver has to wait one more beat. In the right example it can renew immediately. **Both renew on beat 68.** Looking only at the dates of renewal misses the whole difference.

We found two ways to use this.

- **Keep one previous reading.** On the seven-position dial a short route moves the reading forward two places. A long one moves it back two. The receiver can identify each delivery separately, starting anywhere on the dial. It passed all 256 eight-delivery patterns at all seven starting positions. The rule also worked when we varied the progress needed for renewal from 107 to 109.
- **If only immediate or delayed responses are readable**, send three short returns followed by three long ones, or the reverse. Among the first three deliveries, zero or one immediate renewal means short first. Two or three mean long first. The last three bring the receiver and its tally back to their starting positions at the chosen speed. All 448 six-bit message and starting-position tests passed. This version needs to know where a block begins. Its tally can drift if the speed changes.

The receiver is using its own progress as a reference. We have assumed a way to read and remember that progress. We have yet to show how the particle builds such a memory out of its existing resources. A faster receiver that is always ready missed a simple timing shift entirely in the readings we tested.

What the receiver can learn is limited. It can distinguish two histories of **its own supply**. A short route delayed by one extra beat looks exactly like a long route. Even a perfect reading would not tell it which neighbour was responsible, what the neighbour intended, or the outcome of an unresolved engagement.

## 3. Do the fluctuations give the clock slowing needed for gravity?

A separate three-dimensional calculation gives a useful warning. Far from a single consuming site, doubling the distance approximately halves the slowdown. The size of the effect depends on what the clock responds to.

| Distance in lattice steps | Slowdown inferred from the static field | Slowdown of a passive clock sampling each round |
| ---: | ---: | ---: |
| 4 | 8.44% | 5.35% |
| 8 | 4.25% | 2.63% |
| 16 | 2.14% | 1.31% |
| 32 | 1.08% | 0.66% |

Farther away, the dips become rarer. Each dip is still just as deep. If the clock adds up the free share it sees each round, the predicted slowing far away is about **39% smaller** than the static formula gives for the same averaged flow field. A second clock that actually consumes stock gives a third answer.

These percentages belong to the chosen two-level supply model. They are not measurements of gravity or an error estimate for CO in general. We need a reason why a real clock would sample one particular average. Matching the distance dependence alone leaves that question open.

## 4. Does losing the ability to undo a signal mean engagement?

In a reversible two-alternative test, letting just one perfect copy escape prevented the original pair from fully undoing the transfer on its own. Bring that copy back and reverse its interaction too, and the original interference returns.

We also split a clue between two pieces so that either piece by itself said nothing. Keeping access to just one piece and the original system was then enough to undo the transfer. **What matters is what the pieces beyond reach can reveal together.**

Local loss of control can occur well before CO's proposed electromagnetic condition for engagement. We found no way to infer that condition from the number of copies or from local failure to undo the transfer. The timing experiment does not establish that a particular quantum outcome exists or is readable before engagement.

## What to try next

1. Make the previous reading live in an existing physical part of the relationship. Count what it costs to write, compare and reuse it, including any displaced information.
2. Let two neighbours compete for the same supply. Test whether the receiver can distinguish who caused a dip when different histories produce the same arrival time.
3. Build a clock that draws on the fluctuating stock while it measures it, and compare clocks of different speeds in the same field.
4. Track which electromagnetic transfers actually qualify under C8 while independently testing how much interference can be restored.

[Derivations, code and replay instructions](METHODS.md) · [Previous relay study](../moving_clue/MOVING_CLUE.md) · [Research workspace](../README.md)

No foundational rule, grade or falsifier has changed.
