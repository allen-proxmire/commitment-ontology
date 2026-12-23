# What changes when a third particle arrives?

Two particles can already exchange possibility, fall out of step and recover. A third gives the middle particle a new problem. **Taking more possibility from one neighbour can close an opportunity for the other.** We can put a time on that trade.

[Calculation, controls and data](METHODS.md) · [Earlier chain study](../chain_recovery/CHAIN.md)

## 1. How possibility becomes an opportunity

Imagine you are the middle particle. The neighbour on your left sends two units. The one on your right sends one. You have room for two visits and you renew faster while more supply is with you.

![Two identical arrival schedules. Accepting both left arrivals moves the renewal ahead of the right arrival.](opportunity.svg)

If you keep both units from the left, you renew at 0.6842. The unit from the right arrives at 0.7200. It can still help with a later cycle.

If you send the second unit straight back to the left, you slow down. Now the right unit reaches you before you renew at 0.7509. There is still just **one commitment** at the center. Both neighbours helped set its timing.

There are two different things you can offer the neighbour on the right.

- **Room.** You could keep both left units for now and send one back if the right unit arrives while you are still working.
- **Time.** You could decline the second left unit immediately. That keeps the cycle open longer. By the time the right unit arrives, it might already be too late to do this.

In 199,933 qualifying examples with that order of arrivals, making room on demand let both sides contribute in 111,261 cases. Reserving room from the beginning raised that to 132,441. In the extra **21,180** cases the difference was the time bought by declining the extra supply. These are constructed timing tests. Their frequencies depend on the chosen arrivals.

For this experiment, an opportunity means that some of a neighbour's possibility **can still get here, be admitted and change this particular commitment**. It depends on the remaining time as well as the available amount. We can measure it without adding a new substance to CO.

## 2. Does commitment require a separate place for every relationship?

I went back to [CO's rules for possibility and commitment](../../TECHNICAL_APPENDIX.md). C1 and C4 specify a whole unit for the renewing commitment. P3 and C3 describe release and the part kept as record. In these simulations the visiting units are in the free stock and can affect the clock before renewal. Treating two visitors as two units engaged by a single commitment would confuse those roles.

If I have two visiting units when I renew, the old engagement supplies most of one unit back, I engage a new whole, and the debit comes out of stock. That accounting allows me to send two whole units out if I have the debit covered. It also allows me to send one now and keep the other available. The balance alone cannot decide between the two.

**Here is what actually requires a distinction between neighbours.** Suppose the rule says accept one unit from each side, returning any duplicate. After one unit arrives, imagine two histories identical in time, total supply and clock progress. In one history it came from the left. In the other it came from the right. The next arrival is from the left in both histories. One calls for returning it and the other for keeping it. A rule seeing only the total and the clock has to give the same answer in both.

A physically occupied entrance could supply the missing distinction. The particle would need no name for its neighbour. But a separate entrance that retains this information is itself structure we need to explain. This is a conditional requirement for that particular behaviour. Conservation alone allows other behaviours.

### What did the alternatives do?

We first ran each chain with one shared place at each site. At the instant of a half-cycle disturbance, we copied exactly the same starting conditions for every rule. Each comparison also had an untouched copy under its new rule. All links had to recover their relative timing within an eighth of a cycle, counting any extra or missed renewals.

| Rule after the disturbance | Three sites recovered out of 6,000 | Five sites recovered out of 6,000 |
| --- | ---: | ---: |
| One shared place | 569 | 37 |
| Two places, either neighbour can fill both | 1,694 | 1,215 |
| Two places, forget origins at renewal, split a pair between exits | 1,688 | 1,570 |
| Allow borrowing until the other neighbour needs a place | 1,927 | 2,132 |
| One place per neighbour, release both together | **2,507** | **2,463** |
| One place per neighbour, release only the oldest at renewal | 1,365 | 419 |

The rule that forgets origins uses a fair coin for a single outgoing unit. It can redistribute units among links. The borrowing rule preserves each link's supply. Both give counterexamples to the idea that coordination is impossible without permanently reserved places.

### Do both units have to leave at the same instant?

We kept one place per neighbour and let one visitor stay usable a little longer. The other left at renewal. With five sites the number of recoveries was 2,463 with simultaneous departure, 2,476 after a delay of 0.02, 2,371 after 0.08 and 289 after 0.32. The small increase at 0.02 does not establish an improvement. It shows that some delay is tolerable.

The starting history matters too. When the separate places were already in operation before the disturbance, the corresponding counts were 4,804, 4,757, 4,376 and 342. **How long the remaining unit continues to feed the clock matters.** Merely adding 0.32 to one trip after both units stopped feeding the clock retained 2,624 recoveries in the latter setting.

## 3. Why did the earlier calculation miss 3,042 recoveries?

We had required six orderly rounds beginning exactly when the middle clock was disturbed. Some chains pass units back and forth irregularly first. They can settle into a predictable sequence later.

We searched for three consecutive rounds that the earlier timing equation could describe. At quarter-unit checks we found such a sequence in 3,038 of the 3,042. Checking more often and later located one in the remaining four. In a fresh set we found three rounds in 3,085 of 3,086 previously unclassified recoveries. The last one gave us two. This is retrospective. Some unsuccessful chains also went through orderly rounds.

### Can we recognize a promising recovery while it is happening?

On 8,000 new trials we checked whether both copies could complete one orderly round, using only their current states, flights already scheduled and the shortest possible future trip. We stopped at the first such moment, checking through 4.5 time units after the disturbance.

| First time the test passed | Chains | Recovered by the end |
| --- | ---: | ---: |
| Immediately | 1,888 | 1,886 |
| Later, with each site's payment count equal to its counterpart | 4,661 | 4,558 |
| Later, with at least one count different | 1,106 | 0 |
| No qualifying moment in time | 345 | 5 |

The most interesting comparison is the two middle rows. Two chains can both be ready to resume an orderly pattern but be a payment apart. An orderly rhythm can preserve that difference. The recovery test itself counts missed payments, so we also checked whether this merely recognized chains already back in step. Of 4,312 still out of step when the later test passed with matching counts, 4,213 subsequently recovered.

This is a comparison by an outside observer who has both histories. The simulated particles cannot inspect an alternative history. The figures are for two units per link and mean travel time 0.40. At shorter and longer travel times the separation was weaker and there were exceptions.

## 4. Longer chains and loops

With one place per neighbour, 1,537 of 2,000 seventeen-site lines and 1,538 of 2,000 seventeen-site loops passed the final check. Yet in neither set did the farthest sites shift by as much as a sixteenth of a cycle by the earlier reach check. A smaller change was measurable in the follow-up test.

That distinction matters. **A disturbance can settle near the middle before a large effect reaches the ends.** Counting all the links that look right at the end can give too much credit for links that hardly moved. We also charged the extra link in a loop against the same total supply in a separate comparison. Closing a loop did not always help.

## 5. Did the surviving shift become a record?

In the previous controlled experiment the middle particle started 0.10 time units early. After twelve rounds, all five were about 0.030 early on average relative to their undisturbed copies.

We found an interval in **every one of 8,000 paired runs** when all five particles in both copies had made exactly thirteen payments, including the initial one. Each had put exactly 416 parts into record. The timing differences were still present in the renewal histories. No reading of those five record amounts could tell the histories apart at that moment.

In a different set of 8,000 random starts, 6,361 chains recovered their relative timing. Of those, 4,600 also had identical amounts recorded at every site at the final observation. In the others the counts differed. The counts can carry evidence of an event when it changes how many renewals have occurred. This experiment gives no guarantee that a count difference persists.

**A timing trace and a permanent record are distinct in this model.** To claim a permanent record of the disturbance itself, we would have to show what stores the distinction and how a later physical event can read it. Our clocks store cumulative debit amounts. The simulation log of exact times is an observer's extra information.

## Next questions

1. Can one particle recognize that a neighbour missed a renewal using only what actually returns? Compare detection with the cost of retaining a timing clue.
2. **Can the opportunity for another neighbour arise from possibility already in transit?** Replace the reserved place with an explicit incoming path and test whether its occupation alone supplies the distinction.
3. Measure how far disturbances of different sizes travel before fading, keeping total supply fixed when comparing a chain with a loop.
4. Add a third clock as a physical witness and ask whether a passing timing difference leaves an independently readable debit after the original pair resynchronizes.

These are finite model results. They use a supplied speed law, schedules, paths and routing alternatives. They do not establish a physical need for three particles to make a commitment or demonstrate that nature uses these rules. The foundational rules, grades and falsifiers remain unchanged.
