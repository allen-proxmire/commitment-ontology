# Can two places find each other again after their connection disappears?

**Yes, if other connections survive and we allow moving supply to change partners.** In this test two places could become neighbours again even though nothing remembered their old connection. That also meant a former neighbour had no advantage over an equally reachable stranger.

[How the tests work](METHODS.md) · [Previous study](../rejoining/REJOINING.md) · [Rules under study](../../TECHNICAL_APPENDIX.md)

## 1. What remained after we stopped feeding the link?

In the previous test a neighbour could lose its place in line while the route stayed open. Here we took the moving unit off the direct link and deleted the link itself. We kept the withdrawn unit out of circulation throughout the trial.

Imagine A and B are each still exchanging supply with M. When both moving units arrive at M together, we allow M to keep the A–M connection and redirect the other unit into an A–B connection. M–B then disappears. A switch costs M an eighth of a unit in our example. This three-place move is a proposal. CO says that a relation needs its feed. It leaves open how such a move would be made.

The switch can bring A and B together without asking who they used to be connected to. It also has a price beyond the operating expense. **Somebody gives up an existing connection.** The number of live links stays the same.

### Why the rhythm matters

With only two links in the detour, two regular deliveries can always miss each other. If one reaches M whenever the other is travelling away, they never meet. With random starting directions, exactly half the starts have this problem. Occasionally taking an extra beat can get the deliveries back in step. On this two-link detour the chance of reconnecting by beat 16 rises from 50% to 92.34% with a 10% chance of an extra beat on each new trip.

![Reconnection versus continued presence with a four-step detour](returns.svg)

With a four-link detour and ample operating funds, 19,809 of 20,000 runs with occasional delays brought the pair back together by beat 64. Only 8,054 had that link at the end. With just one switch available to each place, only 6,141 runs brought the pair back together at all.

Timing variation can break a stalemate. It can also break up a connection that just formed. A longer detour adds work. Across a gap of four links, at least three switches are needed to make the two ends direct neighbours. In successful runs with occasional delays and ample funds, the network spent an average of 7.18 switches getting there, including changes elsewhere.

If we also cut the only remaining detour, the pair never met. There is a simple reason. Every switch needs two connections that already meet somewhere. No sequence of those switches can join two completely separate groups. That would require some other means of making contact.

### Does the former partner get preference?

We gave the detour a fork. The two tips were equally far away. One had been directly connected to A before the withdrawal. The other had never had that direct link.

| First direct connection to A | Runs out of 20,000 |
| --- | ---: |
| Former neighbour alone | 9,962 |
| New neighbour alone | 9,980 |
| Both on the same beat | 39 |
| Neither by beat 64 | 19 |

Then we changed which of the two tips had the old link, left exactly the same stock at A after withdrawal, and replayed the same random choices. **Every movement agreed in both versions.** The old relationship left no distinguishing trace in the surviving state we gave the model. Real differences in remaining stock, rhythm or routes could change that answer.

## 2. What could B learn before accepting the next delivery?

The earlier test gave us two histories with arrivals on exactly the same five beats. The unit that came on beat 79 was from C in one history and D in the other. B had to fill C's place on beat 110. The arrival times alone could never settle whether C would stay.

This time we gave every delivery the same starting shape. Each step along a route cycles the shape through three possible forms. On routes of 33, 34 and 35 steps the arrivals look different. B can compare the incoming shapes with the shape it already holds. It needs no list of names. We chose three forms specifically to separate these three lengths. A route of 37 steps would look just like one of 34.

**The clue says which journey the delivery resembles.** If the routes stay reliable, that can tell B whether the old partner is offering again. If the two routes can secretly trade their effects on the delivery with equal probability, even perfect access to all five shapes leaves B at 50% on the two equally likely histories. This is a limit on the information available in that example.

### What if B acts on the clue?

We ran the earlier three-neighbour competition for 49,152 renewals in each setting. B paid an extra eighth of a unit whenever it compared two waiting offers. If exactly one matched the outgoing shape, B could give it priority. Otherwise the earlier arrival won. We counted occasions when a rival arrived strictly earlier and took the place even though the current partner's next delivery was also waiting.

| How B chooses | Such losses |
| --- | ---: |
| Earlier arrival, no comparison | 6,519 |
| Pay for the comparison but keep the earlier arrival | 6,519 |
| Prefer a match, two shapes | 2,887 |
| Prefer a match, three shapes on stable routes | 0 |
| Prefer a match, three shapes with 10% of launches randomized | 784 |

With three stable shapes B made 12,078 comparisons, spending 1,509.75 extra units across 512 runs. It still changed partners 12,380 times. Recognition cannot make a late delivery arrive in time. When every launch started in a random form, B's unique matches were right 2,107 times and wrong 2,108 times. Even a useless clue can change the competition if B acts on it.

The price is illustrative. In the ordinary timing rule the fee alone left the choices unchanged. When an odd fuel balance delayed a payment, paying just to look changed which pair was active after 3,360 of 49,152 corresponding renewals.

These tests concern a delivery **already at B, before B selects it**. Reading a shape requires a local interaction. We have no demonstration that B can inspect an unengaged commitment remotely, predict an undecided result or identify the original source of bare possibility. The route and competition tests are separate models.

## 3. Can whole units obey a smooth ratio rule?

They can under one useful condition. Suppose every place has half a unit left over plus some number of whole units. If two places differ, the fuller one has at least one whole unit more. It can always send one and keep its half. The receiving end cannot end up above the old higher level. Let the ratio set how frequently the transfer occurs. Then the expected current follows the rule exactly, without selecting a particular upper limit.

The trouble returns as soon as a local expense leaves one place with 1 and another with 0.5. The first cannot send a whole unit and still keep half. CO's fractional holds and expenses give us no guarantee that all places keep the same remainder.

We also tried carrying a running balance of requested flow until a whole transfer was possible. In a repeating example the rule called for 6,356.11 units and 6,356 crossed. Erasing the balance every cycle gave zero. Doubling the demand called for 12,712.22 units, but only 10,000 could cross. **A running balance needs somewhere to persist and enough later opportunities to pay it off.** Neither cure yet covers the full clock model.

## 4. Can the receiver keep a delivery permanently?

We closed the far end of the outlet in the earlier wave test. A disturbance could leave the receiver, bounce off the end and return. The probability of finding the receiver in its stored state then fell sharply.

| Outlet length | Time 800 | Time 1,400 | Time 2,250 |
| ---: | ---: | ---: | ---: |
| 12 | 57.13% | 4.07% | 0.61% |
| 24 | 58.09% | 13.44% | 3.79% |
| 48 | 58.09% | 58.92% | 13.01% |
| 96 | 58.09% | 58.92% | 58.93% |

A longer outlet bought more time. The wave calculation uses its own time units. The percentages are separate readings of the evolving state, with no repeated measurements during the run.

We can clear an ideal storage indicator by exchanging its state with a fresh blank one. The other indicator then carries the information and the stored energy. This uses a blank and leaves the travelling disturbance to deal with. We still need a physical account of where those blanks come from and what keeps the disturbance away. CO's permanent record remains an assumption.

## Next tests, in order

1. Let the former connection leave a real difference in the remaining supply or rhythm. Compare a former partner with an equally reachable stranger again, with no names or remembered addresses.
2. Carry the shapes through the actual changing network. See whether B can recognize a partner across a break and what a local comparison does to the delivery.
3. Track the fractional leftovers through holds, releases and payments. Check if any physical store can keep the transferable stock in whole steps.
4. Run repeated deliveries through one receiver with a limited supply of blanks. Count lost records and the resources needed to get ready again.

These are exploratory models. The foundational rules, grades and falsifiers are unchanged.
