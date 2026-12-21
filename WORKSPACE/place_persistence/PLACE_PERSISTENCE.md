# Can a place pass on its relationships before it disappears?

21 December 2026 · Follow-up to [the last relationship](../last_relation/LAST_RELATION.md) at `1de6f39`. Research comparisons only. No changes to CO's rules, grades or falsifiers.

**A network can lose the ability to replace a place well before it loses the ability to keep that place connected.** In one six-link test, upkeep alone was affordable for 66 rounds. The latest successful start for transferring the six contacts was after round 25. Even that transfer needed a new rule directing possibility into the replacement. The existing logarithmic current did not provide it.

The example preserves the list of connections after renaming one endpoint. Its balance changes. A permanent record of what happened at the old endpoint is a separate problem.

![A six-link transfer and the latest successful start under different funding assumptions](takeover.svg)

## 1. Does a place itself cost anything to maintain?

[Budget comparison](places.py) · [Output](places.txt)

The [technical appendix](../../TECHNICAL_APPENDIX.md) gives a relation a circulating stock. The conservation candidate retains places and their records. Neither that stock requirement nor C3's charge for a commitment proves a recurring fee for the existence of a place. A process can also keep moving reversibly with no permanent loss. The following costs are deliberately added to test what could distinguish the possibilities.

Start each place at five units. Reserve half a unit for each incident link. Compare two rules chosen to agree on a six-link web.

- **Links only.** Each whole link costs 0.01 per round, divided equally.
- **Mixed.** Each place costs 0.015 per round and each whole link costs 0.005, divided equally.

| Links at a place | Backing held in circulation | Affordable rounds, links only | Affordable rounds, mixed |
|---:|---:|---:|---:|
| 1 | 0.5 | 900 | 257 |
| 2 | 1 | 400 | 200 |
| 4 | 2 | 150 | 120 |
| 6 | 3 | 66 | 66 |
| 8 | 4 | 25 | 28 |

For degree d the bill per place is $s+de/2$, where s is the place fee and e is the whole-link fee. Observing only d = 6 fixes $s+3e$. A fixed fee per **use of an endpoint** is also indistinguishable from a change in the link fee when each link uses both ends once. A separate fee per **place** can be distinguished by varying d while keeping the number of places and round convention fixed. For twelve places, reducing d from six to two changes the total bill from 0.36 to 0.12 or 0.24 respectively.

An isolated place presents a deeper problem. A charge every round presupposes something that marks a round. If the last local commitment has ended, using a remote clock to keep billing an isolated place adds a timing rule. The arithmetic does not show that such a fee exists. A place might persist as a record holder without further activity.

## 2. Can the balance move over a real path at a finite rate?

[Transfers](relay.py) · [Trace](relay.txt) · [Signed flow](flow.py) · [Output](flow.txt)

Begin with A and B at five each. Compare a trial storage ceiling of five per place with ceilings of six, eight and ten. This is a limit on the amount stored. The energy bound in P2 is tested separately in section 4. Each link can transfer up to one unit per step, or half a unit in the slower case. Amounts are divided in increments of 1/2000, a mean-flow approximation. This does not implement indivisible one-quantum trajectories.

Try moving A's entire balance into B before any new place exists. At ceiling five, B can accept only what its own upkeep frees. The specified greedy transfer stalls after 450 paid steps. A still holds 0.5 and B holds five. At ceiling ten it succeeds in five steps, leaving B with 9.94. A single recipient with ceiling five cannot keep more than five of the initial ten, regardless of schedule.

Now allow B to make C **before** A retires. B supplies 0.5 to C, backs its own new half-link and pays 0.01 for creation. A sends to B while B sends to C using only what B had at step start. No incoming amount can traverse two edges in one step. Charge upkeep on every live link and a separate 0.01 at closure. The last transfer can use A's released backing. The successful one-unit, links-only trace is below.

| Step | A | B | C | Accumulated charges |
|---|---:|---:|---:|---:|
| Creation | 5.00 | 4.49 | 0.50 | 0.01 |
| 1 | 3.995 | 4.48 | 1.495 | 0.03 |
| 3 | 1.985 | 4.46 | 3.485 | 0.07 |
| 5 | 0 | 4.88 | 5.00 | 0.12 |

The accounting works. The direction of travel is a problem. Five of ten sends in this trace start at a place with no more stock than its recipient. With no additional held share, P1's net flow cannot point that way. Using the signed log currents on both links instead, starting after the same creation, the links-only run reached its first unaffordable proposal after 317 steps. All three places still held possibility. Allowing a separate final release of up to one unit did not fix that run.

**An obstruction even if the earlier scheduling changes.** Write a and b for A's and B's starting free amounts at the last step. With the existing two links at B, equal sharing and A still connected, $a\ge0.5$ and $b\ge1$. In this test total stock equals free stock and unit conductance applies for one step. The largest positive P1 export from A is $\max(0,\ln(a/b))$. Emptying A requires $a-c$, with c the local payment on the final step. Here c is 0.015 or 0.0275.

- If $a\le b$, the allowed outward current is zero.
- If $a>b$, then $\ln(a/b)\le\ln a\le a-1<a-c$.

Changing the order of earlier sends cannot close that last gap under these assumptions. This result applies to deterministic net stock flow over this step. A stochastic hop law, another conductance, a release event distinct from transport or an additional receiving path would require a separate test. The successful directed runs supply a transfer rule in addition to P1.

## 3. How early must a replacement begin?

[Two successive replacements](window.py) · [Output](window.txt) · [Cubic neighborhood](replace.py) · [Output](replace.txt)

### Keep a live connection through the transition

In the pair example, replace A and then B by repeating the same operation from B to C to a new D. The result is C linked to D, with neither original endpoint left. At ceiling five, unit transfer rate and links-only costs, this takes ten transfer steps in addition to the two creation acts. The new endpoints retain a combined 9.76. Waiting on the original link for 687 paid rounds still allowed the two replacements. At 688 the prescribed schedule failed, even though the original link alone could have lasted 900 rounds. These are latest starts for this rule, not optimized limits over all possible schedules.

Repeating the directed operation immediately allowed 86 individual replacements at unit rate and 53 at half rate. The mixed fee gave 37 and 21. These counts describe successive endpoint changes in a single connected path, not fresh universes.

### A site with six neighbors

Use periodic grids of 64 and 512 places. Start after t rounds of uniform maintenance, so each place has $5-0.03t$. An old place opens a temporary link to a new one, funds the new half and charges 0.01. The original six contacts remain funded at that moment. This alone requires at least 4.01 at the old place, so after 34 rounds opening is impossible. At round 66 there is 3.02, enough to maintain the original backing and only 0.02 spare.

Transfer one existing neighbor per step. Each neighbor can redirect its backing at the switch, or, under the stricter comparison, must be able to cover both contacts at the switching instant. The half-rate trial includes one preliminary transfer step because half a unit alone cannot fund the next half-link and that step's upkeep. Retire the old place once its six contacts have moved and the remaining balance can cross in one step. All other places keep paying and have zero imposed net redistribution. Neighbor introductions are supplied. There is no model here for message latency, propagation of a metric or the gradual joins of expansion.

| Whole-web payment model | Maximum transfer per step | Latest start with direct switch | Latest start with both contacts covered |
|---|---:|---:|---:|
| Links only | 1 | 25 | 8 |
| Mixed | 1 | 23 | 6 |
| Links only | 0.5 | 23 | 7 |
| Mixed | 0.5 | 21 | 4 |

Both grid sizes gave the same table. The test scans all starts from 0 through 66 under the stated schedules. The stricter comparison also requires the old endpoint to cover the departing link until the switch. No additional full round of overlap is billed.

One threshold can be checked by hand. From creation through the sixth switch, the old and new endpoints collectively cover six external half-links and two internal halves. That requires four units. Their combined links-only charge per step is 0.04. After six steps their initial amount must therefore cover $4+0.01+6(0.04)=4.25$. That is exactly the balance after 25 waiting rounds. At the next start it is 4.22. This is a resource constraint before the final release, not a numerical tolerance effect.

At the earliest start the unit-rate transfer finishes in seven steps. The new site has 4.70. The resulting unweighted adjacency is exactly the original adjacency after replacing one name. The changing balances and the transitional seventh contact distinguish the histories. A final snapshot of who is connected to whom cannot establish that the original place survived or disappeared.

## 4. Does C7 supply the beginning after an ending?

[Capacity and record checks](capacity.py) · [Output](capacity.txt) · [The beginning](../../OPEN_DIRECTIONS_notes/the_beginning.md)

CO distinguishes first commitments in no place, later commitments forced by over-capacity, and births during expansion. The first commitments divide an already existing total, leave the first places over capacity and set the initial net counts. A later forced commitment passes on the count. Expansion births introduce a new share and join gradually. The closed transfers above instead divide an existing local balance. They do not automatically qualify under any of these procedures.

**A conditional stock bound.** If each of the final two places has at most K, their combined stock cannot make two new places each strictly above the same K without additional input. Fees only tighten the bound. Concentrating everything in one place is a different case. This argument concerns a stock ceiling. In the actual appendix P2 counts local energy above vacuum in the frame where it is least. Record and the held share as such do not count toward it.

### A possible trigger while a place still exists

Use the two-beam comparison already given under “Capacity restated” in the appendix. Normalize the trial energy threshold to one and absorb the cell volume into the energy amounts. For two ideal null beams present in the same cell with reference-frame amounts a and b meeting at angle $\theta$, the least-frame amount is

$$
E_{\min}=\sqrt{ab}(1-\cos\theta).
$$

The code checks this expression for 18,000 combinations by transforming the two contributions into their common zero-momentum frame, where they are equal and opposite. An isolated parallel beam has infimum zero. This comparison uses the appendix's stress-energy reading. It does not assign an energy to a unit of relationship backing.

| Two overlapping beams of 0.75 each | Least-frame amount | Above one? |
|---|---:|---|
| Same direction | 0 | No |
| Right angle | 0.75 | No |
| 120 degrees | 1.125 | Yes |
| Head-on | 1.50 | Yes |

The threshold is crossed above 109.47 degrees in this example. Two head-on contributions of 0.50 each reach exactly one and do not exceed it. These numbers are illustrative, not a measurement of CO's unknown capacity.

Timing matters. Send two opposed one-step pulses across paths of two through eight sites at one hop per step, with no reflection. On a three-site path they meet in the middle. On a two-site path with simultaneous departure they exchange ends without co-occupying a sampled site. Shifting a launch by one step reverses that result. Spreading the same energy evenly across two samples keeps the peak at or below 0.75. This sensitivity to where and when the calculation samples energy prevents a robust physical claim from the discrete test. A finite-volume and finite-duration treatment is needed.

A crossing at an existing place supplies a candidate **local forced commitment** under P2 and C7. The experiment has not shown that a dying relationship emits such beams, that a crossing establishes the required contacts, or that it reproduces a first commitment.

### What would carry the old record?

The previous final pair could have one unit in circulation and nine in record. Paying 0.01 at closure leaves 0.99 and 9.01 respectively. Calling only the 0.99 “possibility in no place” leaves the 9.01 to be accounted for. Erasing it loses that amount from the closed ledger. Converting it back violates monotone retention. Keeping it on the old places preserves the current location rule but leaves places. Moving it to a successor or a separate archive adds a carrier rule and requires an account of which earlier events remain distinguishable.

The simulations keep charges in an external audit total. That is a check on arithmetic, not a proposed physical archive. Their reference steps order overlapping operations. They provide no independent time mechanism once all activity has ceased.

**Decision.** The strongest supported possibility is continuity through a local event while an old relationship is active. The current rules do not identify an isolated record holder with no place, or a later forced commitment with a new universal beginning. Repeating the initial event would also require specifying what happens to the inherited net counts. No cyclic reset has been derived.

The next decisive test is to assign an explicit transported stress-energy and a finite interaction volume to an actual retiring link. Follow the same transfer through three checks. Does it obey the stock current, cross the physical capacity threshold independently of sampling phase, and leave the old record somewhere that the rules allow? A failure on any one of those would rule out that proposed mechanism.

## Reproduce

Python 3.12.16 with the standard library for calculations. Matplotlib 3.10.8 and NumPy for the figure. Run from this folder.

```sh
for t in places relay window flow replace capacity; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure code](figure.py) · [Takeover schematic and results](takeover.svg)
