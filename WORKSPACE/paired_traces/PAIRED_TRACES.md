# Can the fluctuations left by a broken relationship help two places find each other again?

**Yes, with an important condition.** When we let the remaining supply fluctuate on its own, a former partner had no reliable advantage over an equally busy stranger. When we let two places compare the timing of those fluctuations, they could sometimes rule out a stranger. Using that clue made the former partner much more likely to get the first connection. It also left more places waiting.

[Methods, assumptions and checks](METHODS.md) · [Earlier route test](../live_routes/LIVE_ROUTES.md) · [Earlier study of contact loss](../after_break/AFTER_BREAK.md) · [Simulation files](.)

## 1. What survived the break?

Imagine a particle exchanging possibility with two neighbours. Each passing unit temporarily ties up a small portion of the local supply. The portion becomes free again after 16 beats in the main example. For a while, a place that has handled more traffic tends to send its next unit more slowly.

We let the traffic run for 48 beats. Then we removed a direct connection and its moving supply. The two places could still reach each other by going through a third place. We left all their other deliveries in motion and let the temporary holds expire naturally.

### Did the old partner come back first?

When only one candidate had had an extra connection, it came back first in **48.9%** of 200,000 trials. The stranger got there first in 51.1%. The extra traffic left the old partner a little slower in this example.

We then gave the stranger a previous relationship of its own, so both candidates had handled comparable traffic. We removed both direct links at once. The old partner got there first in 49.91% of trials and the stranger in 49.71%. The rest tied or never connected within the test.

There was still an effect of the past. When we switched which two places had previously been partners and replayed the same random choices, the first result changed in **16.5%** of those trials. Sometimes the change helped one candidate, sometimes the other. A past relationship can affect what happens next without giving its former participants a reliable advantage.

### A clue that only appears when the two histories are compared

Before the break, each candidate and the receiver had two connections. Each connection carried a single moving unit. Suppose I received two units on a particular beat. One had to come along the link I shared with my partner. Could my partner also have received two units on that very beat?

**No. Our shared unit cannot arrive at both ends at once.** If we both received two, we can rule out that proposed partnership for the period in question. We needed no names on the units to make that deduction.

That simple check ruled out about 12% of strangers. Looking at the full sequence of quiet beats, single arrivals and double arrivals allowed a stronger test. Could a single shared unit have gone back and forth in a way that fits both histories, while each of us also had our other connection?

When no such journey fits, we can rule out the stranger. When a journey fits, either person could still be a stranger. The test can exclude some candidates with certainty under its assumptions. It cannot certify a unique identity.

### Did using that clue actually help?

We let the meeting place compare two histories before redirecting a moving unit to create a new link. It could refuse a connection if the histories were incompatible. In the comparison run it did the same work and ignored the answer. Neither version was told who the former partners were.

![First connection and eventual connection as the amount of history increases](first.svg)

| Outcome within 64 beats | Ignore the comparison | Use 16 beats of history |
| --- | ---: | ---: |
| Former partner connected first | 49,939 | 70,300 |
| Stranger connected first | 49,676 | 25,311 |
| Both first on the same beat | 102 | 20 |
| Neither connected | 283 | 4,369 |
| Former partner connected at least once | 95,079 | 91,622 |
| Former partner still connected on beat 64 | 40,167 | 50,373 |

Each column covers 100,000 trials. The last two rows overlap the first four.

**The biggest effect was turning away strangers.** The former partner got through by beat eight in 33.3% of the ordinary runs and 33.7% with the comparison. Its early return rate barely moved. With a four-step detour the cost became especially clear. Using the clue raised the former partner's first-place share from 46.6% to 57.7%, but the chance of neither candidate getting through rose from 6.3% to 24.3%.

As a check, we exchanged the two candidates' stored histories while keeping their actual traffic in place. Now the stranger got through first in 69.8% of the short-detour trials. The preference followed the information.

## 2. What can a delivery tell another particle?

This time the messages travelled by riding the moving units in the changing network. A message waited when there was no departing unit and could change carriers at a meeting place. We tried one source at a time in otherwise identical runs.

A simple clue about how busy the source had been gave 99.7% accuracy when the former partner was the only busy candidate. Giving the stranger just as much previous work brought that score back to 50%. The reader was detecting workload.

With equally busy candidates, the useful information was in the **fit between two histories**. Here are the results when the only choices were the former partner and the stranger. We gave both answers equal weight and counted a compatible history as a guess for the former partner.

| Information available at the receiver | Correct guesses among deliveries |
| --- | ---: |
| Arrival time alone | 49.9% |
| Number of steps, cycling through three shapes | 50.0% |
| Exact amount held at the source's first departure and at the receiver at the break | 53.4% |
| Compare 16 beats of double arrivals only | 56.0% |
| Compare 16 beats of any arrival or none | 74.2% |
| Compare the number of arrivals on each of 16 beats | 80.5% |

The last check received 83,559 messages from the former partner and 83,653 from the stranger, out of 100,000 attempts from each. It ruled out **51,036 strangers and zero former partners**. It left the remaining 32,617 strangers possible. Deliveries that did not arrive within 64 beats are excluded from these accuracy scores.

Among messages that arrived before a new direct connection could carry them, the same comparison scored 80.2%. An indirect route had already carried information to the receiver. This gives no evidence of learning about a distant commitment before any physical influence arrives.

### Where the clue breaks down

A single wrong entry in the transmitted history brought the full test down to 54.9%. If the reader allowed for a possible one-beat difference between clocks in either direction, it scored 59.6%. With a possible four-beat difference, it scored 51.1%.

The crucial assumption is that the temporary holds have individually readable release times. We let a place keep a copy of that schedule and send it intact. The comparison uses up to 16 counts with three possible values each. A single reading of total free supply contains far less information. CO has yet to explain how these readings would be retained, transmitted, synchronized and paid for. The model also assumes one moving unit per link and a specific range of travel times.

**The interesting possibility is that two places could carry complementary traces of having interacted, even when none of the travelling units has a name.** How much of that trace is physically accessible remains open.

## 3. Do commitments naturally keep whole transfers working?

Each renewal replaces one held unit and gives back the previous unit less the part kept as record. If that part is half a unit, one renewal changes the fractional remainder. A second renewal restores it. Moving a whole unit between places can never fix a difference in their fractional remainders.

We tested six clocks that could renew at different times. In the half-unit example with unequal supplies and starting phases, the clocks regained matching remainders thousands of times. But they matched on only 12.6% of sampled beats. About 15.7% of unequal pairs considered for transfer could not send a whole unit while keeping the assumed minimum.

Matching can recur. The ordinary renewal rule did not keep the clocks aligned. We still need an explanation of how the ratio rule works during the intervening beats.

## 4. What happens when a receiver runs out of blank storage?

We gave a receiver eight storage positions in total and offered it 64 deliveries. An empty position accepted a delivery with about a 59% probability, chosen to match one earlier example. A full position could not take another one. The receiver rotated through the available positions without erasing them.

On average, it stored **7.99 deliveries**. About 50 offers reached an already occupied position. The other 5.57 failed even though a position was free. With a fresh position for every attempt, it stored 37.71 on average.

There is a second problem. With four positions, a single capture on attempt one and a single capture on attempt five can leave exactly the same final contents after eight attempts. The bank retains the amount, but loses the distinction between those histories. The outgoing carriers still distinguish them in this reversible example. Nothing here derives a permanent CO record.

## What I would test next

1. Make the local supply itself produce the readable trace. Remove the saved schedule and test how much recognition survives using only changes a particle can physically sense.
2. Drop the shared clock. Test whether a delivery can bring enough timing information to align two histories, and count the cost and disturbance of reading it.
3. Look for a local process that collects the fractional returns without changing the meaning of free supply in the ratio law.
4. Follow the outgoing carriers back into a finite receiver and ask how much history survives repeated reuse when they can return.

These are exploratory results from proposed mechanisms. No foundational rule, grade or falsifier has changed.
