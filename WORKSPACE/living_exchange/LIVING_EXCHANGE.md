# Can the same circulating supply keep two particles going?

**It can pay for real renewals at both ends and make the particles wait without an imposed interruption.** A closed pair eventually runs short if every renewal permanently consumes a fixed amount. We also found that two clocks can have related rhythms even when changing one has no effect on the other.

[Methods and checks](METHODS.md) · [Previous cycle experiment](../cycle_recognition/CYCLE_RECOGNITION.md) · [Earlier conservation argument](../maintenance/MAINTENANCE.md)

## 1. A moving unit pays for both particles

Previously each particle had its own refill supply. A neighbour's delivery temporarily locked some of it away for a prescribed time. We removed that timer and both refill stores.

Imagine you are particle A. You have 0.75 units free and one unit engaged in your present cycle. You finish the work of the cycle, but renewing requires a whole free unit. You must wait for the unit travelling from B.

When it arrives you engage it. Your old unit is released. In this example, 0.25 becomes permanent record and 0.75 becomes free again. You add 0.25 from your own supply and send one whole unit back to B. You now have 0.50 free.

The exchange maintains one unit in motion. Its contents can change at every renewal. If you are still working when it arrives, you simply return it. Whether the other particle has to wait now depends on travel, readiness and what remains available. We did assume immediate return and the requirement for a whole unit at renewal.

![Six renewals in a closed exchange](six.svg)

In the [worked example](example.txt), A is ready at time 0.15 and renews when the unit arrives at 0.30. B is only 90% ready at 0.60, so it returns the unit. B is ready by 0.70 but cannot renew until 1.20.

After six renewals the two places together have 1.5 units in record, two units still engaged, one in motion and zero free locally. All 4.5 starting units are accounted for. In our model the moving unit can keep crossing because the return rule costs nothing. Neither clock makes further progress.

### Do the particles influence each other?

We changed only how far A had progressed in its cycle, keeping B, the initial movements and each journey's travel conditions identical in both copies.

With immediate returns and fixed travel conditions, B's delivery schedule stayed exactly the same. **Shared traffic can make two clocks look familiar to one another without letting A change B's rhythm.** An outside reader could pick out previously paired cycles about 65% of the time in one test. Looking only at whether the next incoming unit was used gave about 51%.

Then we kept one unit in motion and allowed a second to stay at the receiving place until it renewed. The amount of time it stayed followed from the clock's progress and available supply. We compared this with two units that both turned around immediately.

| Effect of changing A's starting progress | Both return immediately | Second can stay until renewal |
| --- | ---: | ---: |
| B's renewal times or count changed | 0% | 96.3% |
| B completed a different number of renewals | 0% | 24.4% |
| Average combined renewals in the original run | 23.07 | 29.50 |

Each column covers 30,000 paired runs of 16 model time units. A second sample gave 96.3% and 24.3%. The timing measure is sensitive to small shifts. The count is a stricter test.

The important change was that **when A finished determined when possibility became available to B**. A second moving unit alone gave no such effect. In a different test even one unit could have an effect if we made travel time depend on what the sending place had left. Neither extra rule has been derived from CO.

## 2. Can compatible rhythms last indefinitely?

There are two separate questions.

- **Can the connection keep carrying possibility?** Yes in the ideal example with costless returns, provided a whole unit is still moving. Other starting amounts can leave an end unable to assemble the next return and the link breaks.
- **Can both particles keep renewing?** No in a finite closed pair if every renewal permanently costs at least a fixed positive amount. Timing affects when the supply runs short. It cannot replace the amount retained as record.

As a check we set the permanent cost to zero. For the one-unit exchange, positive local free stocks and bounded crossing times then guarantee continuing renewals. The two rhythms need not match. This control sets aside CO's record cost.

## 3. Where could replacement supply come from?

For every amount permanently retained, continued operation must eventually bring in that much usable possibility, or reduce the amount working somewhere else. Conservation tells us how much is needed. It cannot select a source or make it deliver on time.

We gave each place a finite neighbouring supply and let whole units move in response to differences in free stock. We compared the same starting resources with the shared unit either moving or set aside.

| Test with 10,000 runs each | Both renewed during the final four time units and the test reached time 32 |
| --- | ---: |
| Neighbouring supply disconnected, shared unit moving | 0% |
| Neighbouring supply connected, shared unit set aside | 27.0% |
| Neighbouring supply connected, shared unit moving | 96.9% |

These numbers use one supply size and transfer rate. A wider range is in the [results](surroundings.txt). The outside supplies were finite. This is a demonstration of longer service, with an added transport rule. It gives no unlimited source and no proof of indefinite renewal.

## 4. Can the relationship protect information?

We put one simple distinction into A's starting cycle. Was A in the first half or the second half? We changed no other initial condition and sent no label. An outside reader then tried to answer that question using only B's current cycle position.

- With immediate returns, the reader scored 50%. This is guessing.
- When the second unit could stay until renewal, it scored **64.8%** at time 16. A fresh sample gave **64.7%**.
- With much greater variation in travel time, the score fell to 56.1%.
- When the time of reading was uncertain by up to half a typical cycle, a separate test gave 54.3%.

We then removed both travelling resources, including the extra unit if it was waiting at a place. In a separate sample B's progress gave 64.4% at separation and 61.5% one cycle later. By four cycles apart it gave exactly 50%. All the receivers had reached readiness and lacked a whole unit to renew. That alone could reflect the common stoppage.

### Keep them active but separate

We used the same two whole units again, this time sending one around a private return path for each place. Each now received its own unit back and could renew independently. No further delivery could travel from A to B.

| Time since separation | Reading A’s starting half from B’s progress | Independent repeat |
| ---: | ---: | ---: |
| At separation | 64.6% | 64.6% |
| 2 | 60.2% | 60.2% |
| 4 | 59.5% | 59.2% |
| 8 | 57.0% | 56.9% |
| 16 | 53.5% | 53.5% |

By time 4 every tested receiver had renewed at least once on its own. **A clue about A survived in B after contact ended and after B renewed independently.** It weakened substantially. We imposed the separation and the private routes. The time column uses the model's reference period, not a count of actual renewals.

So far the evidence supports **a temporary trace carried by an ongoing exchange**. It does not establish a permanent record, a particle's ability to decode the trace itself or knowledge of a commitment before any influence arrives.

## The next decisive test

Let both moving units obey the same local rule. Find out whether one can remain available for the next renewal while the other keeps the relationship alive, without assigning them different jobs beforehand. Then test whether a third particle can detect the surviving clue through an ordinary exchange with B, without an outside observer who knows when to look.

The foundational rules, evidence grades and falsifiers are unchanged.
