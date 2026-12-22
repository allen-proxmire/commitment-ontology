# What can the next event read?

[Plan](DESIGN.md) · [Earlier results](../inherited_order/INHERITED_ORDER.md) · [CO appendix](../../TECHNICAL_APPENDIX.md) · [Moving boundaries](MOVING.md)

**Two histories can leave the same amount of record at every station and still be distinguishable.** In this example two marks suffice. A later action can respond to a difference between the histories even though all the totals agree. We also found a way for a failed relationship to help another continue, through the timing of a final release.

These are calculations in supplied models. They neither derive the models from CO's primitives nor change CO's rules, evidence grades or falsifiers.

## 1. What would it mean for ħ to be memory?

In the appendix, C1 and C4 assign ħ to what one commitment engages. P3 releases the previous engagement less the amount retained. C3 proposes δħ as the amount retained per repeat. If the only draws are repeats at fixed δ, the increment in record after $n$ repeats is $n\delta\hbar$. A record total can therefore answer a question such as “how many repeats occurred?” under those conditions. With other expenses mixed in, even that inference needs more information.

Now ask **which of two equally costly histories occurred?** A fixed amount per repeat gives identical answers for equal counts. Something that can still differ must carry that distinction. A spatially or temporally resolved record could do so. Here we test the arrangement that is still active. The [earlier record and clock tests](../record_clock/RECORD_CLOCK.md) motivate keeping these questions separate.

### Write once, then let the arrangement move

Start with eight entries in order around a ring. In round one, positions 1 and 2 can trade, 3 and 4 can trade, and so on. In round two shift the pairs by one position, wrapping around. Alternate these rounds. Name an exchange by the first position of its pair. At each of the first four rounds choose exactly one exchange and leave the other pairs alone.

| Write | Exchanges in order | Surviving order | Positions of the two lowest ranks | Separation |
|---|---|---|---|---|
| I | 1, 2, 3, 6 | 2 3 4 1 5 7 6 8 | 1 and 4 | Odd |
| II | 1, 6, 3, 2 | 2 4 1 3 5 7 6 8 | 1 and 3 | Even |

The code numbers positions from zero. Each edge has the same number of trades in both histories. The visits, stays, trades and elapsed rounds agree at each station when totaled. Assume fixed prices by operation and site and identical repeat counts per visit. Both local bills then agree, including any fixed repeat charge. We have not matched time-stamped lists or the paths of individual ranks. The write is prepared externally.

Mark entries 1 and 2 identically. On a scan, toggle one bit for each mark found at an odd position. An odd separation toggles it once. An even separation toggles it twice or zero times. This works from any starting point on the even ring. It needs neither the other ranks nor the order in which the marks appear. With equally likely writes this observable initially carries **one bit**. A reader restricted to the matched totals scores 50%.

After writing, let the first pair choose fairly whether to trade. Each further pair in that round copies its predecessor with probability $r$ and otherwise makes a fresh fair choice. Repeat for 16 rounds per local turn. At $r=1$ every mark either stays put or moves one position. Both change position parity together. Their separation therefore keeps its parity for every possible sequence of whole rounds, for as long as those rounds run.

The [previous score](../inherited_order/INHERITED_ORDER.md) gives an independent check on consequences. Count each new lowest rank until either mark appears, excluding the marks. Initially both scores are zero. Under perfect copying each write explores eight equally weighted arrangements in the long run. Their mean scores are 1.375 and 1.125, giving **17.19% and 14.06%** chances of keeping the next send at the same end. This reader uses the full ranks. This comparison shows the histories can affect a later action. It does not establish parity as the sole cause of that score difference.

A controller that knows the write can also reverse its four trades, with an idle round before and after for matching alignment. Both local orders then agree despite more paid activity. The controller had to know which inverse to apply. No global erasure follows.

![Two marked positions and the probability of recovering the write as copying changes](marks.svg)

### How long is the difference readable?

Compute the transition probabilities of all 28 unordered pairs of positions by summing the 16 possible patterns of trades in each round. The other six entries cannot affect those transitions. With equal prior probabilities and respective chances $p_1,p_2$ of odd separation, optimal success from that observation is $(1+|p_1-p_2|)/2$. With both positions available, replace the absolute difference by the total variation distance between the two position distributions. The calculation uses finite matrices in floating point, without random sampling.

| Choice to copy | Read separation after 16 turns | Read both positions after 16 turns | First turn below 75% from separation |
|---|---:|---:|---:|
| 100% | 100% | 100% | Never under this rule |
| 99.9% | 86.53% | 95.14% | 37 |
| 99% | 54.07% | 64.39% | 4 |

With the same 72 paid hops per turn at 0.0001 per hop, all three spend 0.1152 after 16 turns. Here reliability was varied independently of price. Even at the same expense, different readers recover different amounts. Failure of one readout cannot establish that all traces are gone.

### Pay for better copies

For a concrete price rule, let each transmission of the preceding choice independently flip it with probability 5%. Send it an odd number $k$ of times and take the majority. If the chance of a wrong majority is $e$, the resulting agreement probability is $1-e$. In the preceding copy-or-draw model that is $r=1-2e$. Each extra observation costs a return hop and a new forward hop. The carrier makes $72+96(k-1)$ hops per turn, covering 48 decisions to copy. Use the [previous carrier](../traveling_cues/carrier.py) time of 0.005 and expense of 0.0001 per hop.

Give the reader one free unit for hop charges. Count consecutive completed turns with separation success at least 75%, a chosen benchmark. Stop at exhaustion or the first failure.

| Transmissions per decision | Time per turn | Turns affordable | Turns meeting both budget and accuracy |
|---:|---:|---:|---:|
| 1 | 0.36 | 138 | 0 |
| 3 | 1.32 | 37 | 2 |
| 5 | 2.28 | 21 | 15 |
| 7 | 3.24 | 15 | 15 |
| 9 | 4.20 | 11 | 11 |
| 11 | 5.16 | 9 | 9 |
| 13 | 6.12 | 8 | 8 |

Five and seven tie for completed readable turns here. Seven buys more elapsed time by slowing the turn. This is a charge for transport only. The carrier, initial write and marks are supplied. The scan uses its existing final lap. Holding the sign, tallying votes and reading are assumed reliable without extra processing charges.

The earlier relay allows just **0.40** per decision. That leaves eight extra hops. We tested every fixed allocation of at most two extra pairs of transmissions among 48 decisions, including both at the same decision. Across 1,225 plans the best first-turn success was **59.71%**. This rules out this particular repetition strategy at the stated noise, speed and accuracy. Other error models, adaptive plans and other readouts remain open.

[Calculation](bit.py) · [Probabilities and budgets](bit.txt)

## 2. Can incoming motion tell A which relation needs help first?

Two units are approaching A, one from B and one from C. Each arrival must have a replacement moving on its branch by the instant it lands. A needs two ticks to respond. Each tick lasts 0.01. A has 1.15 free units and one held unit. B and C each have 0.425 free. The total is five. Each initial arrival time ranges from tick 2 through 100, giving 9,801 ordered cases.

Give each receiving port a contact region. Entry announces presence on that branch. The port pays even if the attempt fails. The scheduler gets the contact after a delay and receives no arrival time. At the initial snapshot a unit already inside the region first registers at tick zero. Thus the environment schedules contact at the later of zero and landing minus reach. The model assumes contact can influence the receiver that early. A point receiver learning of the arrival only at landing has no such lead. No propagation law for a physical detector has been derived.

| How A decides | Both first handoffs succeed |
|---|---:|
| Earlier benchmark with both deadlines supplied | 3,306 |
| Earlier benchmark always serving B first | 1,653 |
| Respond only at landing | 0 |
| Two ticks of warning at 0.001 per contact | 3,306 |
| Same warning with one tick of delay | 0 |
| Five ticks of warning with three ticks of delay | 2,970 |
| Two ticks of warning at 0.020 per contact | 306 |
| Two ticks of warning at 0.030 per contact | 0 |

The first two rows rerun the [earlier scheduler](../inherited_order/hub.py). Blind action can succeed by chance. The zero rows concern a rule that waits for a signal. At the standard price and two ticks of warning the local rule matches the deadline benchmark **case by case**. The first landing must clear for 40 ticks, then A needs two ticks to act. An arrival gap of at least 42 ticks suffices. A late signal cannot be rescued by having spare funds. For the five-tick region the earliest arrivals already inside at the snapshot lose part of their warning.

## 3. Follow both relationships until they stop

In all 3,306 successful five-unit cases each branch gets one new departure. Neither outer place can answer. Even redistributing the two free units would fail to fund both outer replies under this rule. Each outer place needs 1.054 available before its first receipt clears. Together those two starting requirements already exceed two. At the example arrival times 0.18 and 0.60, after settlement there are still **1.836 free units**, three held and 0.164 in record.

Give the same active snapshot four more free units. Keep contact at two ticks and 0.001. Count new departures, excluding the two incoming units. Each row below gives the same result across all 3,306 arrival pairs, sorting the branches by arrival time and swapping their names as needed.

| Free at A | Free at each outer place | Earlier / later handoffs | Same test holding back the final release at A from a stopped branch |
|---:|---:|---:|---:|
| 1.150 | 2.425 | 2 / 13 | 2 / 2 |
| 1.200 | 2.400 | 13 / 2 | 4 / 2 |
| 1.450 | 2.275 | 8 / 9 | 8 / 8 |
| 1.550 | 2.225 | 7 / 7 | 7 / 7 |
| 2.000 | 2.000 | 3 / 3 | 3 / 3 |

**How a stopped branch helps.** In the first row, take C first at 0.18 and B at 0.60. Both outer places reply. At 2.18 A cannot send back to C, so that relation lapses. At 2.58 the incoming unit from C completes processing. This frees 0.99 of A's previous holding. B needs its reply at 2.60. The release arrives exactly in time to start that action. Keep the 0.99 separately accounted for and inaccessible and the longer run disappears. The ledger tracks what was released by the event. It makes no claim about the identity of the released unit belonging to C.

![At fixed total, small transfers across a threshold reverse which branch lasts longer](switch.svg)

### Why the switch occurs

Let $a$ be A's initial free balance in ten-thousandths and $u<v$ the landing ticks. Use the two-tick contact rule and $v-u\ge42$. Assume both first replies from the outer sites are funded, and the two first sends occur on time. By the earlier branch's third departure attempt, A has spent two launches, two landings with contact, another landing with contact and $200+u$ ticks of upkeep, gaining two releases. Its balance is

$$
a-2(10200)+2(9900)-3(110)-(200+u)=a-1130-u.
$$

The threshold is 10540. The earlier branch therefore gets its third send if $a\ge11670+u$. If it gets that send, the later branch faces another launch, another release and another contact and landing. Its corresponding threshold is $a\ge12080+v$. If the earlier send fails, the release can still clear and the later branch saves the entire 10200 launch cost.

For arrivals 18 and 60 the two thresholds are 1.1688 and 1.2140. Move just 0.0001 from the earlier side to A at the first threshold and the earlier branch goes from 2 to 13, the later one from 13 to 2. The code verifies the third-send inequalities immediately below and at both thresholds across **13,224** trials, holding B fixed at 2.40 and adjusting C to keep nine units. The derivation explains which third send is funded. The later totals come from continuing the simulation.

This switch depends on the imposed readiness cutoff and exact timing. The local rule has no lasting preference for a named side. These controls show competition for a common stock and a release that can aid a surviving branch. They do not show purposeful cooperation or self-sustaining operation.

### Ledger and scheduling

Each trip takes 100 ticks and moves one unit at a 0.02 launch charge. Landing costs 0.01. Each place pays 0.0001 per tick through final clearance. Arrivals at a place clear serially in 40 ticks each. A first receipt establishes a holding. Replacing a holding releases 0.99 and records 0.01. A receiver queues contacts in order, with B first on a tie. It starts a two-tick response when ready and checks 1.054 again at departure. A failed branch cannot restart. Each tick processes clearances, landings, contacts, requests, sends and coverage checks in that order. Queued funds are not reserved. Pending units include processing. The integer ledger checks nonnegative balances and conservation including held, pending, free, set-aside and recorded amounts. Initial motion is supplied. The code does not grow this network from scratch.

[Simulation and threshold checks](reach.py) · [Trace and sweeps](reach.txt)

## 4. Move the mirror boundaries

[The separate field calculation](MOVING.md) distinguishes staying near a place from following a moving pattern. A mild disturbance removed the extra exact zeros while most of the weight stayed near the boundaries. A moving patch could leave much of the weight behind.

## Where the next test can fail

First let **the same paid process** maintain the marks and make a handoff decision. Require the reader to act before the existing deadline and compare it with an equally costly reader given only totals. Second, vary the contact time and readiness cutoff and check whether the final release still changes survival. The striking switch above could be fragile under small timing errors.

## Reproduce

Use Python 3.12, NumPy and Matplotlib with the sibling workspace folders in place. Run from this directory with assertions enabled. The scripts are deterministic. Floating point libraries can change last digits.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in bit reach moving; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figures.py
~~~

[Figure source](figures.py)
