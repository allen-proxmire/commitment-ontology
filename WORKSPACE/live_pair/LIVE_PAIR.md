# Can a second clock feel an unresolved cost?

22 December 2026 · [Test plan](DESIGN.md) · [Rules, proofs and reproduction](METHODS.md) · [Earlier test](../record_access/RECORD_ACCESS.md)

**In this two-place model a difference survives while supply runs continuously. It shows up in who has to wait.** At the example settings everyone eventually gets a first renewal. Even without an outside clock we can tell which happens first, the second chain's renewal or the link's third shipment.

This exposes a problem for a specific combination of assumptions. Suppose an unresolved particle repeatedly picks a fresh place, each cost immediately changes what other things can spend there, and the other things can retain the consequences. Under those conditions the model can tell apart two ways of preparing the same quantum state. The calculation gives us a way to reject proposed rules for CO. It does not establish a detectable effect in nature.

## 1. Let both clocks run and let the link refill them

Start two places with 1.75 free units each. Each chain already holds one unit. A renewal needs a whole new unit before the old one comes back. Half comes back free and half becomes record. Chain A can draw on either side. B always needs the left side. Both clocks respond to availability. The link continuously accumulates progress toward moving a whole unit, with a delay before delivery.

Compare two preparations of A. Keep B, the stocks and the link identical.

- **Localized mixture.** Half the runs start on the left and half on the right. A stays on that side.
- **Superposition mixture.** Each run has equal weights on both sides. Half have a plus sign between the alternatives and half a minus. Test what happens if A makes a fresh independent draw at each renewal and neither sign affects supply.

Both give the same quantum state when the preparation label is unavailable. With the same surroundings and no other information, ordinary quantum mechanics gives the same probabilities for any fixed subsequent experiment. Here is where the proposed spending rule departs from that requirement.

| A's first two costs | Localized mixture | Superposition mixture | Free on left at B's request | Can B pay immediately? |
|---|---:|---:|---:|---|
| Left, left | 50% | 25% | 0.75 | No |
| Left, right | 0% | 25% | 1.25 | Yes |
| Right, left | 0% | 25% | 1.25 | Yes |
| Right, right | 50% | 25% | 1.75 | Yes |

**Two whole units had already arrived in every history**, one in each direction. The link was busy. In the two mixed histories A even had to wait for a delivery. The two transfers balanced out by the time B asked. Only the two left costs together left B short.

![Cumulative probability of B renewing. Both mixtures reach 100 percent by time 3.25.](payment.svg)

| Question in this run | Localized | Superposition |
|---|---:|---:|
| Was B funded on its first request? | 50% | 75% |
| Did B renew before the link sent its third packet? | 50% | 75% |
| Had B renewed by time 2.95? | 50% | 75% |
| Had B renewed by time 3.25? | 100% | 100% |

The order test avoids choosing an outside deadline. Reading that order would still require some physical way to compare or retain the events. The second line is a statement about the simulated histories.

### How much survives changes to the rules?

We chose conductance 3 from a scan to show a case with completed deliveries. We also ran 810 combinations of conductance, travel delay, starting balances and starting clock progress. In **404** of them at least one whole transfer arrived before B requested anything in every history.

| Among those 404 settings | Different probabilities | Of these, superposition had the lower probability |
|---|---:|---:|
| Funded at the first request | 375 | 1 |
| Paid by 2.95 | 167 | 7 |
| Paid by 3.50 | 7 | 0 |

These counts describe this grid. They give no estimate of how frequent the effect would be in nature.

- Weighting each fresh draw by the current rate at that place, a reading motivated by C10, changes the example to **50% versus 71.77%**. In the 404 cases the first attempt differed in 381.
- If the old holding returns to its previous place, initially right for A, the example reverses to **100% versus 75%**. With 2.25 free on each side instead, both reach 100% by 2.95 at the same conductance.
- With continuous divisible flow and instant delivery both pay by 2.95 in the example. Payment times still differ. With separate nominal beats both are at zero by 2.95 and reach 50% versus 75% by 3.25. In that version the late histories have yet to ask.

The robust concern is distinguishability. The direction, size, and duration of a difference depend on the dynamics. A first delay alone gives no evidence of a relationship dying permanently.

[Live model](pair.py) · [Link scan](pair.txt) · [Survey](survey.txt) · [Independent timing checks](steps.txt) · [Event order](witness.txt)

## 2. Can the cost remain unresolved?

At the example settings there is a stronger result than the percentages. Keep the same chance of drawing left at each of the two renewals. Keep the rule that only two left draws delay B past 2.95. Then

**Excess chance that B pays on time = half the chance that A switches sides.**

The reason is simple. Left then right and right then left must be equally frequent to keep both individual draws balanced. Every left then right is a case rescued from a double left. No right then left turns a success into a failure. Even a little switching makes a difference. The [proof](METHODS.md) works for unequal left and right weights as well, under those same conditions.

| How the model charges A | Localized | Superposition | What happens |
|---|---:|---:|---|
| Draw afresh at each renewal | 50% | 75% | Switching gives extra successes |
| Split each acquisition and return across the two places by weight | 50% | 100% | Dividing the cost keeps the left balance above threshold |
| Keep a full history conditional on each position alternative | 50% | 50% | Each alternative pays from its own available balance |

Simply remembering one side for both costs fixes this one deadline. It still fails at time **3.15** if A's clock keeps using both sides' average availability. B has paid in 100% of localized runs and 50% of the modified superposition runs. **The clock and the supply history have to be considered together.**

The third row goes further. Evolve the left and right possibilities separately, including the clocks, transfers and records, and preserve their amplitudes. In each alternative the full cost is paid exactly once. Neither can spend the other's balance. An engagement that distinguishes the alternatives finds the corresponding history. This borrows an idea from [MATTER, “What a relation carries”](../../PHYSICS/MATTER.md), which already uses values per configuration for a different problem. Extending that idea to stock is a proposal.

There is a price. If B reliably says which side A was on, A alone loses its interference in this model. The joint state can still be coherent. A permanent record and the physical process that would make it irreversible need further explanation. Different renewal times also raise a problem for C10's single count. This construction passes a quantum consistency check while leaving those CO questions open.

Finally we selected one of A's two fresh draws at random as a proposed later position result. Both preparations gave 50% left. Asking **“left and B already paid?”** gave 0% versus 25%. A correct position ratio alone can hide an incorrect relationship between results.

[Configuration and joint checks](config.py) · [Results](config.txt)

## 3. Can the relationship carry a reserve?

We gave the relationship one prepaid unit from a named sponsor. Later advances alternate between the two places. A renews from that reserve and pays an adjustable maintenance charge. Every advance reduces spendable stock elsewhere. Permanently spent amounts stay charged to the sponsors. Unspent amounts can be returned at the end.

At an extra one eighth per A renewal, starting at 1.75 each, A completed twice and B still had no renewal by time 7. Starting at 2.75 each gave A four and B two. The reserve can protect a renewal while making another chain wait.

A reserve by itself leaked information through the timing of top-ups. Giving A the same clock rule for all preparations removed the difference across 108 settings **by construction**. The common rule needs justification. Settlement can also leave the eventual chosen side unable to pay for its next renewal.

There is a firm accounting limit. If a permanent cost has already been written at left, a later right outcome cannot make that earlier entry disappear while all local records only grow. The same applies in reverse. To allow either outcome to inherit the entire earlier cost, the model needs a genuinely unassigned account until then, or a different interpretation of the earlier records. A sponsor arrangement works if the sponsors keep their charges.

[Reserve and settlement](reserve.py) · [Results](reserve.txt)

## 4. Does anything have to read a record?

Leave B dormant. A and the link keep going. Compare left then right with right then left. Both places have 1.25 free, both have recorded 0.5, A's clock progress is identical and nothing is in flight. A next renews on the left at exactly the same time in both runs.

| Earlier order | Progress retained by link | Next dispatch | After clearing only that progress |
|---|---:|---:|---:|
| Left then right | +0.229872 | 4.472331 | 4.322331 |
| Right then left | −0.229872 | 4.172331 | 4.322331 |

The link remembered the order through unfinished work. Resetting that work at A's second renewal removed the entire 0.30 difference. This memory is changeable. It differs from the permanent amount kept under C3.

C3 already says a renewal leaves record. No separate reader is required by that bookkeeping. A later physical distinction requires something that still behaves differently. Here the same relationship can do that work before any third system arrives. We have demonstrated a possible carrier of memory under an assumed link rule. We have yet to derive that rule or show that every permanent entry is readable.

[Event traces and intervention](witness.py) · [Results](witness.txt)

## Decision

Keep the live two-place example as a test for any replacement rule. Stop expanding the parameter scan for now. The next useful calculation is to let A's two alternatives **recombine**. Require one conserved budget per alternative, an explicit account of which information survives in the link, a single CO renewal count or a clear reason it fails, and a joint prediction for B and A's interference. Compare a reversible transfer with one that leaves a permanent entry. That would test whether an unresolved cost can be paid without silently resolving the particle.

Existing rules, grades and falsifiers remain unchanged.
