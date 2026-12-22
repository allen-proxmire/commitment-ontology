# Can one particle keep a clue that another has lost?

**Yes, in the model.** A difference lasting one beat can change how far a second particle gets through its own tick. By the time that second particle renews, the first particle can have exactly the same progress, count and available supply in both histories.

We tested two particles sharing a supply and then two particles at separate places. These are calculations inside proposed versions of Commitment Ontology (CO). We have not observed a particle reading another particle’s history or predicting an unresolved outcome.

## 1. The clue moves to the second particle

Start with the [two histories from the previous experiment](../whole_supply/WHOLE_SUPPLY.md). In both, a fast particle completes six renewals. Its sixth comes on beat 14 in one history and beat 15 in the other.

Now put a slower particle beside it from the beginning. It has no access to the fast particle’s clock, the handoff history or the identity of a supplier. Its own clock advances according to what is available when it takes a turn.

By the end of beat 14, the slower particle has made exactly the same progress in both histories. If the fast particle renewed on beat 14, it has already drawn down the supply. If it renews on beat 15, the slower particle encounters more possibility just before that renewal.

![The receiver has made 51 steps in both histories by beat 14. It reaches 55 or 53 on beat 15. An equal final gain takes it to 61 or 59, with 60 needed.](receiver.svg)

At the end of beat 15, all five places have matching supplies. The fast particle has the same count and progress in both histories. No unit is travelling. The slower particle has completed no renewals yet. **Only its unfinished progress differs among the variables retained in this model.**

Give both versions of that particle another six steps. One reaches 61 and renews, carrying one step forward. The other reaches 59 and waits.

We swapped only what the receiver encountered on beat 15. The result reversed. When we gave both receivers the lower amount on that beat, both waited. Reversing which particle had first access to payment left the original difference intact.

### Can the receiver tell what happened?

Only partly. We checked all 1,024 sequences of neighbour choices in this small network. In 42, the sender and the supplies ended in the particular condition shown above. Here is what the receiver did next.

| Sender’s sixth renewal | Receiver renewed on 16 | Receiver waited |
|---|---:|---:|
| Beat 14 | 0 | 6 |
| Beat 15 | 12 | 24 |

In this selected group, a renewal on beat 16 always went with a later sixth renewal by the sender. Waiting was ambiguous. In 24 cases, older shortages had already put the receiver farther behind. The other 982 sequences do not meet the same comparison conditions.

This is a limit on what a particle could infer. A clock can carry an effect of its neighbour’s activity while losing most of the history that produced it.

### Does the clue travel between separate places?

We put the slower particle at the place supplying a whole unit to the first. An earlier shortage triggered an earlier request. The request took one beat to reach the supplier. The supplier then sent the unit, leaving less for its own clock.

By the end of beat 16, both suppliers had the same amount left, and one whole unit was in transit in either case. One supplier was 83 steps through an 85-step tick. The other had reached 81. Both gained three steps on beat 17. Only the first renewed.

Here the relationship also retained a clue in the age of the shipment. The result survived a charge for sending the unit. It depends on the added request mechanism, which we have yet to derive from CO.

## 2. Why three dimensions mattered

We widened the test to include different strengths along different directions, connections extending a finite number of places and some deterministic transfer rules. For the class we could prove something about, a line or a sheet cannot keep one fixed clock supplied at a positive long-run rate. The clock might still renew infinitely often, with ever longer waits on average.

In three dimensions a positive rate is possible. Keeping the overall chance of moving the same, we found the following rates in one family of models.

| Relative ease of movement along the three directions | Renewals per 100 beats in the long run |
|---|---:|
| All three equal | 23.98 |
| Third direction one tenth as strong | 19.16 |
| Third direction one hundredth as strong | 14.11 |
| Two directions one hundredth as strong | 5.57 |

The reason for the restriction became clearer when we deliberately broke it. On a line, alternating which pairs exchange lets fresh units arrive every round. That arrangement creates a steady inward stream even where the long-run supply comparison gives no driving difference. It falls outside the assumed flow rule.

**Three is the minimum dimension for this class of supply rules.** This gives no general proof that physical space has to have three dimensions.

## 3. Can the same average rate arise without randomness?

Yes. We constructed a deterministic way to choose shipments. It considers where a shortage will matter most to the clock and how far each link is ahead of or behind the amount called for by the flow equation. With competing shipments settled in a fixed order, the long-run rate equals the earlier random model’s **about 24 renewals per 100 beats**.

The distinction matters. The average rate by itself cannot tell us whether the individual decisions were random.

This construction still uses the earlier three-beat grouping. It needs extra calculations, growing numerical precision and a way to settle competing requests. We have not paid for those operations or shown that the simpler CO rule implements them. The conclusion comes from a long-run bound. The first 96 rounds alone give very different rates.

## 4. Can the fluctuations produce interference?

We let the same small timing difference change the relative phase of two waves. When the waves could already interfere, the fluctuation shifted the chance of one output by about 1.67 percentage points at the chosen coupling. When we began with an ordinary mixture, the shift was zero.

A second check asked whether the two histories themselves could interfere. A perfectly readable surviving mark of which history occurred removed their interference in the ideal balanced test.

This gives us a useful distinction. **Supply fluctuations can shift an existing interference pattern. We have not shown them creating the ability to interfere.** The sharp yes or no from the clock model would also need more physical information than the small wave shift alone supplies.

## What I would test next

First, make the receiver pay for retaining and using the clue while keeping both possible histories in one reversible model. Check which timing information can reach another interaction before CO’s proposed engagement conditions are met. Then simplify the deterministic transfer rule and test which parts of its bookkeeping are actually necessary.

[Methods, proofs and replay instructions](METHODS.md) · [Research workspace](../README.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md)

All results remain in the research workspace. No foundational rule, grade or falsifier has changed.
