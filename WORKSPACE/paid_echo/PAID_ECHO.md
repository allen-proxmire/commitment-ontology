# What does it cost to change the wave?

**The one-beat difference survives a controller that spends possibility and exchanges energy with the wave. A harder problem appears when another clock can read the result.** In the proposed sharp rule, that clock sometimes tells apart two inputs that ordinary quantum mechanics cannot reliably distinguish.

This extends [the phase test](../phase_memory/PHASE_MEMORY.md). It tests a way of applying CO's free-share rule to a wave spread over two places. That application is provisional. All numbers below are calculations in model units.

## 1. Make the controller pay

A controller starts with two units. It sets one aside and uses the other to run its own clock. Start that clock halfway to its first renewal or start it at zero. The same hardware then fires on beats **1 and 4** or **2 and 5**. Each firing leaves half a unit as record. After both firings the controller has one free unit, one unit in records and no unfinished progress in either run.

The old calculation simply flipped the sign of the wave on the right. That operation can change the energy of the moving wave. Even attaching a separate battery to the right side alone cannot implement that exact sign change while strictly conserving the specified free energy at the switch. The [short proof](METHODS.md#1-what-the-switch-can-do) depends on the two places still being coupled.

We therefore tested a different switch. It exchanges energy between the two modes of motion and a store with three possible energy levels. Whenever the wave gains energy the store loses the same amount, and vice versa. The second switch undoes the exchange. We charge the controller for its renewals separately. CO supplies no conversion here between those record costs and the store's energy levels.

By beat six, the **entire wave and energy store** agree in both runs. So do the sampled stocks, shipments, transfer credit, completed renewals and final controller balances. Clock A has already paid three times. The difference is in the progress it earned while the store was involved.

| Controller fires | Progress after beat 6 | Ready on beat 10, before payment | Fourth payment |
|---|---:|---:|---:|
| 1 and 4 | 0.13019 | 1.02106 | Beat 10 |
| 2 and 5 | 0.10485 | 0.99573 | Beat 11 |

The old ideal signs gave 9 and 8 in that order. The new device changes both the dates and their order. Of 1,800 starting angles tested, 84 gave different dates. Most agreed. This grid counts examples, not the likelihood of a physical effect.

**Where could the information hide?** Someone watching the controller on beat one could read whether it had already made its first record. A permanent timestamp would also tell them. A final total of one unit in records cannot. When the controller sent its remaining unit back to the pair, the link's transfer credit also retained a difference. In that test, matching free balances alone would have been misleading.

This device uses a coupling across the two places and an assumed trigger. We have not derived that coupling, its switching mechanism or the common beat from CO. The calculation establishes a possible energy exchange and a balanced stock account. It does not establish that every physical part ends in the same state.

[Device calculations](device.txt) · [Angle sweep](audit.txt)

## 2. Can a shared clock make a definite decision?

There is a way to recover **average progress** from the wave when we know the control history. We calculated how strongly each place contributed on each earlier beat, including the energy store. Adding those contributions gives one quantum observable. Its average matched the clock calculation through the fourth renewal for every tested starting angle. A gentle probe also recovered that average in the limit of weak coupling.

An average answers a different question from whether this single clock has reached one whole unit. To see the problem, hold the controller fixed on 1 and 4. Change only the input angle by one degree. B samples the supply between A's ninth and tenth beats. Later the same two new units arrive in both runs.

| Input | A's progress at beat 9 | A pays on | B renewals by A beat 13 |
|---|---:|---:|---:|
| 81° | 0.99799 | 10 | 1 |
| 82° | 1.01251 | 9 | 2 |

If B's count is readable without error, it tells us with certainty which input was used. With only one copy and equal odds, ordinary quantum mechanics permits at most **50.87%** success here. Making the inputs closer drives that limit toward a coin toss while the sharp rule can still give a perfect answer.

There is a second way to see it. Mix 81° and 171° equally, or mix 82° and 172° equally. Either preparation gives exactly the same local quantum state. Running the sharp rule separately on each pure input predicts a second B renewal **half the time** for the first mixture and **every time** for the second. No ordinary measurement on that local state alone can do this.

This objection applies if the rule acts on each pure preparation and its result becomes accessible. Extra preparation information, physically hidden counts or a different law for unresolved systems change the question. No faster-than-light communication experiment has been demonstrated.

[Readout tests](readout.txt) · [Assumptions and proof](METHODS.md#2-the-readout-test)

## 3. Give the clock a chance to renew

We constructed a measurement with four possible dates for the fourth payment. More progress makes earlier payment more likely. It always chooses one date between beats 8 and 11. In the example above the chance of paying by beat 9 rises from **49.90% to 50.63%**. Both equal mixtures yield the same distribution over all four dates.

![Comparison of unfinished progress and the two timing rules](timing.svg)

In the right panel we pause A after its fourth payment and keep the next reservation. That isolates what B can learn about this one payment. The earlier table lets A continue.

There is a price. In one balanced interference test, ignoring the date left **92.86%** of the initial contrast with the chosen measurement. At zero sensitivity all contrast remained and the date conveyed no information. This is one working measurement for one decision. It changes the exact threshold rule and leaves the next cycle's progress unresolved.

[Measurement calculations](meter.txt)

## 4. Where would two unequal clocks get their supply?

The [earlier cycle](../phase_memory/PHASE_MEMORY.md#4-can-two-different-clocks-keep-going-while-the-link-is-active) needed some half-unit deliveries. We gave the source a finite stock of whole units and let it respond to the balances after each beat. For a half-unit request an auxiliary device takes a whole unit, retains half as record and releases half locally. That device is an added assumption.

Over 21 A beats, the source spends **14 whole units**. The two clocks leave 9.5 in records and the auxiliary devices leave 4.5. Nine whole units travel internally. The cycle ran 100 times at each of three transfer strengths with enough fuel. Give the source only 14 units and the first unbalanced sample comes on beat 24.

The arithmetic also rules out indefinite renewal in any closed finite supply under these rules. Every renewal permanently removes a positive amount. Moving the rest around cannot replace it. The service explains one way to distribute a reserve. It still needs that reserve.

[Source tests](source.txt) · [Correction to the prior cycle boundary](METHODS.md#4-service-and-the-cycle-boundary)

## Decision

The priority is to test whether **a second clock can physically read a renewal before engagement** under CO's own rules. If it can, the sharp weighted rule tested here has a serious consistency problem. If it cannot, the theory needs to say which changes in supply remain unavailable and when they become accessible. The next calculation should follow two consecutive decisions with the same physical memory and track what happens to interference, the unused progress and the second clock after each.

No core rules, grades or falsifiers have changed.

[Methods and reproduction](METHODS.md) · [Workspace](../README.md)
