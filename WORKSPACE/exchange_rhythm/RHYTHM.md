# Can exchange bring two clocks back into rhythm?

**Yes, in a simple case.** Two simulated particles started at unrelated points in their cycles. Each sped up while it held a visiting unit of possibility and sent the unit back when it renewed. With two units moving between them, the particles usually came into step. When we set one back, they usually recovered. Neither particle had a rule telling it when its partner would renew.

[Calculation and reproducible tests](METHODS.md) · [Previous study of the opening](../opening_window/OPENING.md)

## Why a particle that falls behind can catch up

Imagine you and I each send a unit when we renew. I go first. My unit is already on its way to you while I wait for yours. If the trips take equal time and the two units pass each other in flight, you wait less time after your renewal for my unit than I wait after mine for yours. You spend more of your next cycle with extra supply. That helps you catch up.

This needs a particular arrangement. Each of us must receive the other's unit while we still have use for the speed increase. One unit shuttling between us gives a different rhythm. We take turns.

### We disturbed the rhythm

We made two copies of the same run. In one copy we set one particle back half a cycle. We then measured how far the timing **between** the particles differed from the untouched copy. This allowed them to recover their relationship even if both had shifted relative to the outside clock.

![Mean timing error falls rapidly when the clock responds to supply](recovery.svg)

In 2,786 trials where we could apply the full setback, the average error dropped from half a cycle to 0.080 cycles after two time units. After eight time units, **2,460 of 2,786 pairs (88.3%)** were within an eighth of a cycle of the untouched relationship. The two batches gave 88.4% and 88.2%.

All three versions exchanged units and paid for renewals. The two controls removed the change in speed when a visitor arrived or left. At the speed associated with an empty place, 0 of 2,786 recovered by this measure. At the speed associated with a full place, 110 did. The speed response matters in this setting.

With a second neighbour competing for the same place and two units per route, recovery fell to 32.5%. With five neighbours it fell to 26.2%. A random relative phase would fall within an eighth of a cycle about 25% of the time. We have a good explanation for a pair and a serious obstacle to extending it to a crowd.

### The same calculation predicts when the lead changes hands

The [previous calculation](../opening_window/METHODS.md) told us how much time a particle gains from receiving supply earlier. Apply it once on each side of an exchange. With equal speeds, equal reserves and equal travel times, the old lead is multiplied by

$$
1-\frac{2}{(1+F)^2},
$$

where F is each particle's free reserve in whole units just after payment and release. At $F=\sqrt{2}-1$, about 0.4142 of one unit, the old lead cancels. Below that level the particle that was behind can pull ahead. The number comes from the chosen clock law.

| Payments already made | Reserve in parts of 1,024 | What became of a 0.05 lead after one exchange |
| ---: | ---: | --- |
| 1 | 744 | Same particle led by 0.01645 |
| 10 | 456 | Same particle led by 0.00213 |
| 11 | 424 | Other particle led by 0.000011 |
| 12 | 392 | Other particle led by 0.00230 |
| 20 | 136 | Other particle led by 0.02793 |

The tests also let travel time fluctuate independently in both directions. After 11 payments the average absolute gap was then 0.02689. Repeating each trip with and without the original lead isolated its tiny remaining effect. **An exchange can remove nearly all of the old difference while creating a new one.** In ordinary runs the actual gap shrank in only about half the eligible exchanges. The calculation predicts how much of the previous lead carries forward.

## Do particles arrive when the place opens?

Sometimes. We went back to the case where C sends an offer to B while others compete for one place. Holding the offer costs B an early opportunity and can create a later opening for C. We compared C's real follow-up times with those same times reassigned among similar runs, keeping the complete set of next trips intact.

| Units per route | Eligible first offers | Follow-ups in early loss | Follow-ups in later gain | Later gain expected after shuffling |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 23,840 | 0 | 0 | 10 |
| 2 | 14,225 | 1,589 | 65 | 202 |
| 3 | 10,610 | 3,958 | **444** | **252** |

With three units the particles reached the useful interval about 76% more often than expected. They still arrived in the early loss interval almost nine times as often as in the gain. With two units they tended to miss the useful interval. The opening is a real feature of this model. Its usefulness depends on how much is circulating and when it comes back.

### Was B more available, or did C come back at a better time?

We changed the two travel directions separately. Here is a case with one rival and one unit per route. New trips from B to C averaged 0.65 time units and trips back averaged 0.25. We froze the comparison at each of the two actual return times. Each column uses exactly the same observation time for both rows in each trial.

| What B did with the first offer | B open at the return time produced by holding | B open at the return time produced by sending back |
| --- | ---: | ---: |
| Held it | 10,439 | 6,709 |
| Sent it straight back | 11,597 | 9,333 |

Of 13,501 eligible starts, holding won **1,106 extra successes overall** when each history ran on its own schedule (10,439 versus 9,333). Yet B was less often open after holding at either matched time. C came back at a better time. With both directions set to 0.40, the overall result swung to 953 fewer successes. This is one way the exchange changes its own future without either particle knowing that future.

## How much reserve does a particle need?

We calculated how many renewals C could have to pay for while an offer travels to B, waits there and returns. We used C's progress, speed, reserve and an upper bound on travel and waiting. We also tried protecting twice that long.

Across six route layouts with 15,000 starts each, the one-trip allowance still let the previous timing policy run out of funds 86 times during the longer test. The two-trip allowance had no such stops. But under both allowances, the timing policy cost C renewals on average compared with waiting under the same allowance. The earlier ten-payment cutoff did better on that comparison. We can price a specified period of protection. We still need a reason the system should protect that particular period.

## When should redistribution stop?

We let a particle remember whether it had received supply from, or redirected supply toward, its other neighbour since its last renewal. If so, it left that route alone. This memory is a new assumption.

| Of 2,959 previously coordinated chains, how many stayed coordinated? | Random allocation | Prepared allocation |
| --- | ---: | ---: |
| Leave units on their own routes | 903 | **1,305** |
| Redirect toward any empty place | 1,099 | 1,106 |
| Check traffic since the last renewal | **1,141** | 1,147 |
| Require two renewals of silence | 987 | 1,161 |

With random allocation the short memory cut redirections from 14,463 to 10,302. Waiting two renewals cut them to 3,291 and lost much of the coordination gain. An empty place can simply mean supply is already on the way. Recent traffic helps distinguish the cases, but the particle still interferes too often when the routes begin well supplied.

## What to test next

1. Test whether a particle with two neighbours recovers its rhythm if each neighbour has a separate place. Keep the same circulating supply and check how much speed the second visitor contributes.
2. **Test whether a disturbance can be corrected along a chain.** Shift the middle clock, then measure what happens one and two links away. Compare shared and separate places and track both timing and payments.
3. Vary the speed law. Check which laws predict a reversal of the lead, and whether the reversal survives fluctuating reserves.
4. Test whether the time since a return can distinguish a well supplied route from a neglected one without a preset waiting period.

These are deductions and simulations inside a finite model. They establish no physical exchange of possibility in nature and no advance knowledge of another particle's commitment. Release at renewal, the clock law and the accounting rules are supplied assumptions. CO's foundational rules, grades and falsifiers are unchanged.
