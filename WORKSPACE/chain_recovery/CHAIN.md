# What can we build from a single exchange?

**Five clocks can recover their timing relative to one another while all five keep a trace of the disturbance.** In one controlled test the middle clock started 0.10 time units early. Twelve exchanges later, each clock was about 0.030 early on average. The difference between their shifts had almost disappeared.

[Calculation and tests](METHODS.md) · [Previous two-clock result](../exchange_rhythm/RHYTHM.md) · [Reproduction script](verify.sh)

![A shift applied in the middle spreads to both ends. The five clocks settle toward a common advance.](shift.svg)

In this comparison the shifts are measured against a second chain with identical travel times and identical starting supplies. The initial lead reached the adjacent clocks in the first round and both ends in the second. After twelve rounds, the average difference between the largest and smallest shift **within each chain** was 0.00045. The curves would look similar if different trials simply cancelled on average. The small spread within trials rules out that explanation here.

## The whole picture

Try standing at one particle and following one arriving unit of possibility.

1. **It feeds me.** While it stays, my clock runs faster. What I can do next changes.
2. **It occupies a place.** A second offer may have to go straight back. My relationship with you can therefore change what happens to a third party.
3. **I renew and release it.** When that happens depends in part on when it reached me. My own timing now affects yours.
4. **I have spent something.** Even if the same number of units is circulating, I have less reserve for future commitments. My response to the next arrival can change.

This connects [finite circulation](../living_exchange/LIVING_EXCHANGE.md), [what a refill reveals](../supply_information/SUPPLY.md), [competition for an opening](../opening_window/OPENING.md) and [timing between two clocks](../exchange_rhythm/RHYTHM.md). These studies use related models with different assumptions. An outside reader can find information in a return time even when the receiving particle has no way to use it. Here an arrival affects the next departure simply by changing how fast the recipient progresses.

**One useful thing to measure about a relationship is how much an earlier event here advances the next event over there.** We can also ask what happens to that influence when another neighbour is present. That second question matters because a particle has one renewal to which several relationships may contribute.

## How one relationship becomes several

Suppose a particle has just renewed. It receives one unit from the left and then another from the right. During its next cycle it runs at three speeds. It starts with its own reserve, speeds up with the first arrival, then speeds up again with the second.

If both arrive before renewal, we can calculate exactly how the timing of that renewal responds. The particle's own previous timing gets one share of the influence. The first arrival gets a share proportional to how much it increased the speed. The second gets a share proportional to the additional increase it produced. **All three shares add up to one.**

So if one clock advances and the others stay put, the next change in timing lies between those extremes. If the ordinary exchange pattern continues, the differences narrow along the chain. A shift shared by everyone passes straight through. The average shift need not equal the initial lead divided by five.

This is the part that generalizes. It works with many increasing clock laws. The exact shares depend on the law. The calculation requires a rule for how two arrivals share one particle. Isolated pairs by themselves cannot tell us that rule.

## 1. Give each neighbour a place

First we repeated the previous half-cycle setback test at the same mean one-way travel time of 0.40 with two units per route. We measured whether the disturbed neighbour recovered its timing relative to the hub within an eighth of a cycle.

| How the hub handles visitors | Two neighbours | Five neighbours |
| --- | ---: | ---: |
| One shared place | 32.5% | 26.2% |
| One place each, speed increases only for the first | 99.0% | 99.1% |
| One place each, each arrival contributes to speed | 94.5% | 62.9% |

This scores a single relationship and overlooks whole missed cycles. Each rule also changes which histories qualify for the setback. The next test uses a stricter measure.

## 2. Disturb the middle of a chain

We put five particles in a line, with two circulating units per link. We shifted only the middle clock by half a cycle, backward when it was at least halfway through and forward otherwise. We compared it with an untouched copy under the same rule. Each of the four relationships had to return within an eighth of a cycle of its previous timing relative to the copy. We included missed or extra payments in the count.

With the same rules in place from the beginning, **53 of 10,000** chains recovered with one place. **8,063 of 10,000** recovered with separate places and a speed increase for each visitor. In 7,685 of the latter runs, a measurable change reached at least one end and all four relationships passed at every check over the last two time units. Only 4,022 had all five individual clocks back within an eighth of their undisturbed readings at the end. A group can regain its relative timing while carrying a common shift.

### What if every version starts from exactly the same condition?

We first ran 6,000 new chains with one shared place. At the instant of the disturbance, we copied the same stocks, payments, clock positions and units already in flight into every comparison. Each row has its own undisturbed twin. Interior sites can now have two places. End sites still have one.

| Rule after the change | All four relationships recovered | Change reached both ends by time 12 and recovery held at all nine final checks |
| --- | ---: | ---: |
| Keep one shared place | 29 | 0 |
| Two interchangeable places, release both together | 1,225 | 805 |
| One per neighbour, release the oldest only | 469 | 50 |
| One per neighbour, release together | **2,522** | **1,788** |
| One per neighbour, release together, speed increases only for the first | 2,611 | 1,454 |

The same stores of possibility behaved differently depending on **who could occupy each place and which units left together**. Returning just the oldest visitor produced more total renewals on average than releasing both together, yet restored the timing much less often. Payment count and coordination answer different questions.

### How far does the calculation reach?

In a new set of 8,000 random starts we asked whether we could tell at the moment of the disturbance that the next round would work in the orderly way needed by the calculation. We used current positions, scheduled arrivals already in flight and a lower bound on travel time. We had no access to the durations of future launches in making this check.

At mean travel time 0.40, the check flagged 1,792 starts. **1,790 recovered.** Among the 6,208 it left unclassified, 4,611 recovered as well. So the test recognizes only part of the successful behaviour. At 0.65 in the earlier batches only 365 of 611 flagged starts recovered. Guaranteeing one orderly round does not guarantee the next.

The effect also depends on supply. In the original 10,000-start test with separate places and ordinary speed changes, recovery at 0.40 went from 1,530 chains with one unit per link to 8,063 with two and down to 243 with three. More supply can disrupt the pattern of exchange.

## 3. Which results survive changing the clock law?

For two equal clocks exchanging one unit each, the lead changes hands when the speed with a visitor exceeds twice the speed without one, assuming equal trips and arrival before readiness. The earlier value of 41.42% of one unit is where those speeds have a two-to-one ratio under the original law.

We tried five laws. The point of cancellation moved in four and disappeared in the fifth. Even with the original law, temporarily shifting a fraction of supply between the clocks near that point led to reversal of the old lead's contribution in just 1,971 of 4,000 paired tests. The speed ratio explains the reversal. The specific reserve level depends on the model.

## 4. Can a route regulate itself without a preset waiting time?

We let a replacement particle compare how long the other route had been quiet with the average gap between arrivals on the busy route. It measured time in its own cycles. If the quiet interval exceeded that average it could redirect a surplus unit. An unseen route got one opportunity to start.

Among 2,262 previously coordinated chains with 19 circulating units and randomly distributed replacement supply, this rule cut redirections from 11,030 to 8,635. The number retaining coordination changed from 881 to 885. That four-chain difference is inconclusive. With the prepared distribution, leaving the routes alone still did best. Without the initial opportunity for an unseen route, 291 random starts ended with an empty replacement link. A particle cannot measure the usual time between arrivals on a route that has never delivered.

## Where is the finish line?

A limited mathematical goal is now within reach. Starting with the local assumptions, predict the next renewal, the passage of a timing change across several links, and the conditions under which that prediction stops working. We have a result for orderly exchanges, a test that detects some of them, and many successful recoveries outside its reach.

A deeper question remains. **Why would a particle have one place per relationship and release the occupants together?** The pair experiments cannot distinguish several rules that give dramatically different chains. Establishing which rule follows from CO, or explicitly adding one as a new assumption, is a separate step.

Finally, connecting this to nature requires a physical reading of the model quantities and an observation that distinguishes the resulting prediction from alternatives. Reproducing our own equations is an internal check. The existing CO rules, grades and falsifiers are unchanged.

### Next investigations

1. Explain the unclassified recoveries by following the first bounce, missed cycle or change in arrival order.
2. **Determine whether separate places and common release can follow from commitment and conservation with no neighbour labels supplied.** Try to construct two equally admissible rules that disagree.
3. Test longer chains and loops, including a common delay applied everywhere as a control.
4. Price the storage of route history and compare its benefit with the cost of simply leaving supply where it is.
