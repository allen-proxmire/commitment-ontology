# What remains when the last relationship ends?

Follow-up to [the renewal tests](../renewal/RENEWAL.md) at `45c37a7`. These are experiments in WORKSPACE. No change to CO's rules, grades or falsifiers.

**A place can lose its position and still have a history.** If there is no route from it to anything else, nothing in the surviving web can locate it by exchanging signals. A model can still keep a balance and a record there. Erasing that distinction changes what a future event can use.

The most important result for a cycle is about timing. A dying relationship can pass on its remaining possibility in its last act. If all contact has already disappeared, a local rule that requires an existing contact has nothing to act on. The experiments below separate these cases.

## 1. Can the final exchange release its own feed?

[Exact balances](last.py) · [Output](last.txt)

A link backed by half a unit from each end contains one unit already counted in the total. Dropping it makes that unit available for other uses. Adding another unit would count it twice. No later refund or clock is needed to change its availability at closure.

Consider the final pair from the previous uniform release run. Together they started with ten units, now split into one of possibility and nine of record.

| Operation on the pair | Possibility after | Record after |
|---|---:|---:|
| Release its backing without a charge | 1.00 | 9.00 |
| Release it and charge 0.01 for the final event | 0.99 | 9.01 |

Paying from the released share is an added assumption. Under a rule requiring spare payment in advance the second operation would be blocked. Neither operation recycles any of the old nine units. In a trial where making a new pair costs 0.01 per new place plus one unit in circulation, the minimum starting amount is 1.02. Even a costless final release in this example falls short.

In the old 512-place example the final 256 pairs were already separate. With the terminal fee they would yield 256 amounts of 0.99. Their sum of 253.44 could fund 248 pairs **if** combined. Separately they can fund none. Arithmetic supplies no route between them.

### Can the last two places know they are the last two?

[Exhaustive graph tests](contact.py) · [Output](contact.txt)

Check every simple undirected graph on six labeled places. Of 32,768 graphs, 885 contain at least one pair connected only to each other. In 870 of those, at least one other link exists elsewhere. A local observer on the pair cannot distinguish these cases by communication. This is a count of graphs, not a probability model for the universe.

The argument holds at any size. Place a second disconnected copy beside a pair. Every observation the first pair can make through its links remains the same. If its final act starts something new, the second copy can do so too. A local final event belongs to its connected region. A single universal restart would need an account of how disconnected regions participate.

## 2. Can a relationship form without a prior map?

**An introduction through a third place.** Let two places connect if they already share a neighbor. Repeat until no further introductions are possible. This added contacts in 32,565 of the six-place graphs and merged previously separated regions in zero. Every new link replaces a pre-existing two-step route. By induction, no sequence of these introductions can cross a break. The test ignores costs and therefore permits even more introductions than limited feed would allow.

**Choosing among identical isolated places.** Suppose twelve places survive with five units each, no contacts and no other distinguishing features. An instantaneous deterministic rule using no labels must treat all unordered pairs alike, since any one can be relabeled into any other. It can select no links or all 66. All 66 require 5.5 units per place under equal sharing. Even arbitrary sharing cannot cover 66 links with just 60 units. The symmetry argument concerns the whole output graph on the existing places. A rule that creates fresh places together, uses surviving differences or samples randomness has different inputs.

For comparison give a random matching procedure access to all twelve places at once. Pair each place once per layer, merging duplicate contacts. Over 2,000 draws for each layer count, the numbers of connected webs were 0, 756, 1,851 and 1,991 for one through four layers. The procedure needs no coordinates. It does need access to every candidate partner. That reach is unexplained after the last contact has gone.

**Preserve a route while retiring a place.** [Handoff code](handoff.py) · [Output](handoff.txt). Before a place disappears, it can pass its balance and introduce its contacts to a surviving neighbor. This is graph contraction with one trial payment of 0.01. It is a new rule. If their degrees are a and b, at most a + b − 2 contacts remain at the merged place. The two old balances cover at least (a + b)/2, so the new requirement is lower by at least one. Barring a ceiling, this covers the fee. Other neighbors keep their degree or lose a duplicate link. Remaining routes stay connected.

We checked 244,800 single contractions on the six-place graphs, one orientation per eligible edge, starting exactly at the feed floor. Every one preserved the number of components and the budget. When both ends have degree one, use the terminal release instead of contracting into a stranded singleton.

For eight places with five units each arranged as two squares connected by a bridge, 100 random contraction orders all yielded one final amount of 39.93. Cut the bridge first and each square yields 19.97 independently. A ceiling matters. At a trial ceiling of 10 per continuing place, zero of 100 connected runs completed. At 20, 55 completed. At 25, 63 completed. These are stress tests of total stock, not implementations of P2's energy bound. Handoffs here are atomic and can move large balances. Finite transport rates, capacity and the possibility of forced commitments remain open.

## 3. What makes an isolated place a place?

[The web](../../OPEN_DIRECTIONS_notes/the_web.md) gives a place no independent position in a drawing. The [technical appendix](../../TECHNICAL_APPENDIX.md) separately keeps places, with record held at them, in the current conservation candidate. C1 requires adjacent feed for an ordinary repeat. C7 describes the beginning from possibility in no place. No rule there identifies losing a last neighbor with returning to that initial condition.

| What survives isolation? | What remains meaningful? |
|---|---|
| A place with its balance and record | Its history and individual budget remain. No route locates it relative to another region. |
| An anonymous collection of balances and records | Names and positions disappear. The number of separate accounts and how resources are divided survive. |
| Just totals | How much remains survives. How it was distributed and where events occurred are lost. |

Removing inactive isolates before the introduction experiment gave exactly the same surviving contacts as removing them afterwards, for all 32,768 graphs. This limited equivalence relies on a rule that cannot act on those isolates. A future local capacity event, birth or new access rule could distinguish the alternatives.

Take two sites with one unit each including records. Let each retain 0.50 possibility, or let one retain 0.25 and the other 0.75. Both histories have one unit of possibility and one of record. If an external offer to connect arrives and each end must contribute 0.50, only the first arrangement can accept. Across balances from 0 to 1 in steps of 0.01, 50 of 201 possible combined amounts admit opposite answers depending on the split. A shared budget or unequal contributions would change that test.

This is why “something happened here” deserves care. Identical record units need no serial numbers. The distribution of those units can still distinguish histories. Retaining just the sum is a substantive change to the current rule.

## 4. Can one web give rise to another without a timer or a saved map?

[Event-driven model](cycle.py) · [Output](cycle.txt)

Try a continuation of the final act. The only data from the old web passed to the new one is an amount. No places, parent pointers, coordinates, elapsed time, archived records or old random choices are supplied as its initial geometry. An external audit counts amounts and events. The program picks an order for enabled actions. This supplies no physical theory for how the order is selected.

1. In the closing event, if the amount covers 1.02, make two fresh places together, pay 0.01 per place, and split the rest as evenly as possible. Their first relationship is explicitly supplied. If the amount is insufficient, no new place is made.
2. Each newly made place with at least six units keeps two and uses the rest to create two children, paying 0.01 per child and dividing what remains. Each child has a connection to its maker. Branching is tried only once per new place.
3. In the first comparison a finished leaf can return its balance to its parent and retire for 0.01. Once both original partners have no children left, they can close and pass the balance forward for 0.01. New parent relations exist only during that episode.

The old places vanish in the alternative model. The auditor keeps only the total charged to record. We have not explained a physical carrier for that record after the old places are gone. C7 motivates asking about an immediate transition, but its over-capacity beginning, particle content and net counts are not implemented. An insufficient terminal balance with no successor is a failure of this trial rule to continue, not a proposed stable solution of C7.

A ring, a star and two linked squares with the same initial eight budgets all passed forward 39.93 under unrestricted handoff. The first new episode made 14 places in total. Depending on event order, six to fourteen were present simultaneously. Testing two extreme orders and twelve random orders gave identical total births and expenditures for each episode. Different old shapes can therefore lead to the same outcome under this **stipulated** loss of memory.

With no recurring maintenance fee between creation and return, 555 episodes completed before only 1.00 remained. Of these, 366 made just a pair. Three children instead of two gave 550 episodes. Charging nothing allowed 1,000 repetitions with identical total stock, and the same numerical budget would continue by construction. This control abandons a permanent cost for these acts. In general a closed finite stock and a strictly positive minimum retained amount per episode bound the number of episodes. The program's counter cannot explain the physical arrow of a zero-cost recurrence.

### Put ongoing maintenance back in

[Depletion](attrition.py) · [Balances](attrition.txt) · [Reapply to successors](continuation.py) · [Results](continuation.txt)

![Final amounts in the 72 depletion runs and the thresholds for a fresh pair and further growth](last_exchange.svg)

Start at five units per place on periodic cubic networks. Use twelve random event orders on each of three sizes under each policy. Select an existing link for renewal, paying 0.01 total. The first policy requires 0.005 from each end. The second lets a solvent end cover its partner. If renewal fails, the poorer end hands off to the other, or the final pair closes. A handoff or terminal event costs 0.01. Stock accounting uses steps of 0.005. There is no separate P1 redistribution. The same maintenance and handoff rule applies to new relationships after their endpoints have made their branching decision. Only enabled events are ordered, with no simultaneous universal round.

| Initial places | Each pays half, median final amount | New pairs funded | Episodes growing beyond a pair | Either can cover, new pairs funded |
|---|---:|---:|---:|---:|
| 64 | 4.00 | 12/12 | 0/12 | 0/12 |
| 216 | 4.855 | 12/12 | 1/12 | 0/12 |
| 512 | 9.685 | 12/12 | 4/12 | 0/12 |

With separate payments, a link can fail while its better-funded partner still has a surplus. All 36 runs had at least 1.02 left. Only five provided enough for further branching. Those five made six places and then one additional pair. The other 31 made only a pair. Every run eventually stopped with 0.99. These counts are specific to the chosen initial states, order sampling, and rules. For example, the largest single-site stock encountered was 59.86. The model has no enforced capacity ceiling in this comparison.

With shared payments the last two places keep going until their combined surplus is below 0.01. Their remaining stock is an integer multiple of 0.01 because every event removes a whole 0.01 from the system. The final pair therefore has exactly 1.00 before closure and 0.99 afterwards. No successor can start. The common outcome has an accounting explanation.

For a direct comparison, the same starting amount of 39.93 that supported 555 episodes under prompt leaf return left just 1.12 after the first episode with ongoing separate payments in the reference run, enough for one further pair. The large count depended on how soon the relationships retired.

## Decision

The experiments support a distinction between an ending that **hands something on** and an empty state that somehow acts later. The first can be modeled without waiting for a clock after the last contact. It still needs a mechanism that selects and funds the first new relationship. The second lacks an initiating event under contact-only rules. Neither establishes a recurring universe.

The next test is to replace atomic transfer with finite, capacity-limited passage while the old contact still exists. A successful local rule must explain when retirement begins, whether a recipient can accept the balance, and what retains the record if its original place disappears. In particular, test whether a still-active place can divide into two before the last contact is lost. This would use a physical participant already present at the transition.

## Reproduce

Python 3.12 and Matplotlib 3.10.8 with NumPy 2.3.5 for the figure. All calculations use the standard library. Run in this directory. The continuation reads the preceding depletion results.

```sh
for t in last contact handoff cycle attrition continuation; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Chart code](figure.py) · [Chart](last_exchange.svg)
