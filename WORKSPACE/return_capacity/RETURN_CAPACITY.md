# What has to be available when a memory is needed?

[Plan](DESIGN.md) · [Previous ring result](../memory_and_survival/MEMORY_AND_SURVIVAL.md) · [CO appendix](../../TECHNICAL_APPENDIX.md) · [Mirror calculation](BALANCE.md)

**A memory can fail even if every unit of possibility comes back.** A unit that returns too late cannot help with the event that needed it. In the other direction, a perfectly readable memory can give bad advice when the process that produced it has changed.

The main result is an exact minimum **working stock** for one reader and one coordination rule. We separately test what happens when returns leave a permanent trace. These tests change no CO rule, grade or falsifier.

![Timing of two reusable units and success when earlier activity generates the next arrivals](returns.svg)

## 1. Let availability determine reliability

Put two marks on an eight-position ring. They start three positions apart in one history and two apart in the other, with uniformly random orientation and equal prior probability. Each round visits four disjoint pairs. Shift the matching by one position each round.

- With a carrier, all four pairs follow the same fair decision to trade or stay. Starting that tour ties up one whole unit for $L$ rounds. The instruction reaches the four pairs in its round. The rest of the delay is the time to recover the carrier for reuse.
- Without a carrier, each pair chooses independently. A controller can also save a unit by deliberately choosing this option. Its schedule cannot depend on which history was written or the subsequent swaps.
- After 16 rounds, the reader needs one unit at slot 17 for a final tour. It sees both marked positions. It knows the policy and the return law. It gets no intermediate history. If the read cannot start on time it guesses. A return at the start of a slot is available immediately.

There is no coin toss for whether a shared instruction succeeds. It works whenever sent. The carrier rule and the independent fallback are mechanisms supplied to this test. They are inspired by whole engagements and release in C1, C4 and P3. They have not been derived from those rules.

### Spending more often can preserve less

Two units, both returning after three rounds, give a particularly simple comparison. Use one whenever available and the reader is correct **50.39%** of the time after eleven coordinated rounds. Coordinate only odd rounds and eight coordinated rounds give **75%**. Both policies fund the read. Every unit is returned in full.

The first policy leaves rounds 3, 6, 9, 12 and 15 independent. Both kinds of pairing are exposed. The second policy lets only one kind make independent decisions. Color the four pairs of that kind alternately blue and white. The marks can move without losing whether they are in like or unlike colors. That distinction carries enough information for the 75% result.

We also gave each loan an independent return delay. When the delay is equally likely to be 2, 3 or 4 rounds and the pool holds two units, using one whenever possible gives 50.38% accuracy. Protecting odd rounds guarantees 75%. The calculation propagates all reachable loan accounts and both mark distributions. It adds over the unseen loan histories **before** choosing which write to report.

### How much must be on hand?

The [previous proof](../memory_and_survival/MEMORY_AND_SURVIVAL.md) showed that at least 75% accuracy requires coordinating every round of one of the two matchings. Coordinating all rounds gives perfect accuracy. Even one independent round caps accuracy at 75% under this rule.

For $2m$ rounds and one final read, let $d$ be the fraction of each loan that stays behind on return. Free remainders are pooled. A new loan always needs a whole unit. For the 75% target set

$$
N=m+1,\qquad k=\min\big(N,\lceil L/2\rceil\big).
$$

For perfect accuracy use $N=2m+1$ and $k=\min(N,L)$. For both targets the minimum starting stock is

$$
\boxed{S_{\min}=k+d(N-k).}
$$

**Why it works.** At the read slot there must have been at least $N$ loans including the read. In the preceding $L-1$ slots, truncated at the start of the experiment, at least one matching had to be fully covered. Including the read, at least $k$ loans must still be out. If $n$ loans have started and $h$ remain out, they require $h+d(n-h)$ units from the initial stock. This increases or stays constant with both counts for $0\le d\le1$. That gives the lower bound. Coordinating the odd rounds and starting the read in the next odd slot attains it. There are never more than $k$ outstanding or more than $N$ total. For perfect accuracy launch in every slot. This argument also gives a worst-case guarantee for delays bounded by $L$ when all loans taking the longest delay is allowed. A target averaged over random delays is a different question.

| Delay in rounds | Stock for 75%, full return | Stock for 100%, full return | Stock for 75%, 1% retained | Stock for 100%, 1% retained |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1.08 | 1.16 |
| 2 | 1 | 2 | 1.08 | 2.15 |
| 3 | 2 | 3 | 2.07 | 3.14 |
| 4 | 2 | 4 | 2.07 | 4.13 |
| 5 | 3 | 5 | 3.06 | 5.12 |
| 17 | 9 | 17 | 9 | 17 |

All 65,536 fixed schedules were checked with integer accounts for each delay 1 through 18 and five retained fractions, at both targets. With a three-round delay and 1% retained, a stock of 2.06 can fund all eight odd rounds. **It then cannot fund the read.** At 2.07 the same schedule reaches 75%.

### A lifetime prediction and the limit of the argument

At stock 2.07 and delay three, the formula for $m\ge1$ reduces to $2+d(m-1)\le2.07$. The maximum even number of rounds before a single final read is 16 at 1% retained, 142 at 0.1%, and 1,402 at 0.01%. With complete return there is no finite upper bound in this idealization. This comparison is for one read at the end. Repeated reads need their own accounting.

This separates **temporarily occupied possibility** from **possibility permanently converted to record**. The working requirement survives at $d=0$. That zero-loss control sets aside C3's retention and any travel draw for these internal tours. It tests what timing alone can force. A different default, such as a standing instruction for every pair to exchange together, can preserve the parity of separation without these tours.

There is no derivation of a positive δħ here. A tour is not yet identified with a CO repeat. Even if each tour were one repeat engaging ħ, the formula permits arbitrarily small positive retained fractions. Given an independent stock, lag and lifetime measurement, it could instead bound the allowed fraction within this mechanism. No physical data were used.

[Enumeration, random delays and lifetime checks](loans.py) · [Results](loans.txt)

## 2. Let the same events write the memory and produce the next arrivals

Previously we supplied a probability that an earlier order would repeat. Here the second arrivals are the returns from the first exchanges. The order can be preserved, compressed into a gap too small for two replies, or reversed.

Take the 3,306 ordered pairs of first arrival times from ticks 2 through 100 that are at least 42 ticks apart. This deliberately conditions on two feasible initial handoffs. Write $u<v$ for the times. A has 1.27 free and one held. Each outer place has 2.425 free and one unit on its way to A. Total stock is 9.12. We chose the extra headroom at A so that one unit is available for memory after initial settlement and so that the tested second sends are limited by timing.

1. Each first arrival gets the [previous paid two-tick warning](../retained_information/RETAINED_INFORMATION.md). A responds at landing. Each outer place responds the same way 100 ticks later. The last warnings are at the outer places. A gets none for the returning pair.
2. On the ring, prepare the common first trade at position 1. B's arrival triggers the trade at 2 and C's at 6. Clearing the earlier arrival triggers the trade at 3 in between. These are exactly the two earlier writes. Position numbers start at one. The trigger addresses are part of the model. As before, the reader has no absolute write orientation.
3. The first two receipts clear by tick 140. At tick 141 A starts the 16-round test with one reusable unit from its own balance. Rounds are three ticks apart. The odd-round policy borrows for six ticks at a time. The last loan starts the read at 189 and returns at 195. At 200 A chooses the branch recalled as first and responds at 202. It can reply to the other branch 42 ticks after the earlier return lands if that branch is still covered. The short wait between readout and actuation is supplied.
4. Allow each trip back to A to take 100 ticks plus an independent uniform integer delay from zero through $J$. The next arrival times are $u+200+b$ and $v+200+c$. No repeat probability is entered. The same first departures that set the spacing also selected the write.

The earlier branch is still serviceable first if the new gap $v-u+c-b$ is at least 42. A value at most −42 favors the opposite choice. Anything in between means neither first choice can sustain both handoffs. With $s$ and $r$ the probabilities of the two serviceable orders, a reader with accuracy $a$ achieves $as+(1-a)r$. We average over both branch assignments. The memory's internal random choices are independent of the trip delays.

| Largest extra delay $J$ | Blind first choice | Ring, one unit | Perfectly kept first order | Both deadlines known |
|---:|---:|---:|---:|---:|
| 0 | 50.00% | 75.00% | 100% | 100% |
| 40 | 40.24% | 60.36% | 80.48% | 80.48% |
| 100 | 33.29% | 49.78% | 66.28% | 66.58% |
| 160 | 33.94% | 47.39% | 60.84% | 67.87% |

These percentages cover **both next handoffs**. The 75% ring read accuracy stays constant in this table. At $J=100$ about a third of the pairs are too close even for perfect advance knowledge. That accounts for most failures of the intact memory. Reversals become more important as travel variation grows. Randomly swapping the meaning of the readout with probability one half removes its advantage at every tested delay range.

For a first gap $g$ there are $99-g$ possible earlier times. For delay difference $z$ there are $J+1-|z|$ delay pairs. The code sums these weights with exact rational arithmetic. It also checks 29,754 event replays, including both choices, boundary gaps and sampled delays, against the timing rule. Readout probabilities and the handoff ledger are combined analytically. The ledger checks the write sequence, stock conservation and readiness. It does not sample hidden ring histories.

**Accounting limits.** Initial motion and ring hardware are supplied. The local trades and write triggers have no extra draw. Only the internal memory loans return in full. The surrounding hub retains the prior 0.02 launch, 0.01 landing, 0.001 warning, 0.01 release charge and 0.0001 upkeep per place per tick. Each launch also engages one traveling unit. Processing is serial at 40 ticks, the launch threshold is 1.054, and arrivals precede sends on a tie. We stop new activity after testing the next replies and settle outstanding receipts. This is one feedback cycle with a scheduled decision time. The initial arrivals, the response rule and the delay law remain supplied.

[Exact counts and event ledger](echo.py) · [Results](echo.txt)

## 3. Two places, one relationship, one unit

Use a pair of sites A and D as an alternative register at the hub. A unit held at A means one order, a unit held at D the other. The later clearing identifies the last branch and therefore the first. The ideal latch takes the unit at that clearance, sometimes earlier than the ring's first loan, and returns it at tick 195. The write and reliable read are supplied. The two sites describe the memory alone. The traffic being predicted still uses the two outer branches.

**An intact latch wins.** It identifies the order perfectly and gets 66.28% dual handoffs at $J=100$. Reset both states to the same blank register with no other trace available to the reader and the result falls to the blind 33.29%. Holding a position is a storage benchmark. It does not demonstrate ongoing passage across the link.

For an active comparison, start at one end or the other and send the same unit back and forth immediately on arrival. Look at A once after 16 slots, just before the next departure. No observer counts earlier arrivals. Each leg takes one slot or independently takes two with the listed probability. Knowing the motion law, choose the more likely history from presence or absence. A stronger reader also knows the destination and remaining travel time. This motion calculation starts from a prepared state, with no charges for travel. Its handoff percentages combine the snapshot accuracy with the timing law, conditional on releasing the unit in time.

| Chance of a two-slot leg | Local accuracy | Full motion state accuracy | Both handoffs using local read, $J=100$ |
|---:|---:|---:|---:|
| 0% | 100% | 100% | 66.28% |
| 2% | 76.22% | 76.77% | 50.59% |
| 5% | 58.89% | 59.39% | 39.16% |
| 50% | 50.21% | 50.28% | 33.43% |
| 100% | 100% | 100% | 66.28% |

Both regular speeds work. Uncertainty in the number of completed crossings makes position ambiguous. The ring also suffers if its own returns vary. With only one unit and equally likely delays of two or three slots, its odd-round policy falls to 50.38% read accuracy. The experiments grant different mechanisms different forms of reliability. No universal ranking follows.

[Exact two-place calculation](two.py) · [Results](two.txt)

## 4. Can the mirror sectors restore their own balance?

[The separate field calculation](BALANCE.md) allows the two sectors to exchange weight. Equal shares can recur while the original localized state disperses. The previous fixed-weight equations could not test that distinction.

## Next falsifiable comparison

Keep the same two-site register, ring and traffic under one common timing disturbance, closing the write and read intervals as well as the storage interval. Give the observer only the events the link itself supplies. Then vary how much of A's working stock is simultaneously needed for an unrelated handoff. This will test when reserving one unit to remember costs more service than it saves.

## Reproduce

Use Python 3.12, NumPy, SciPy and Matplotlib with sibling directories in place. Run here with assertions enabled. The sampled event replays have a fixed seed. Last numerical digits may differ by library.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in loans echo two balance; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~

[Figure source](figure.py)
