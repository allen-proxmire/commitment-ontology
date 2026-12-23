# Can one exchange prepare the next opening?

**Yes, under specific timing conditions in this model.** C's first offer can occupy B while another unit passes by. The supply B is holding also speeds its cycle. B can then renew and release the first unit just in time for C's next offer. In the clearest cases the second offer reaches B before the first unit has made it back to C.

[Methods and data](METHODS.md) · [Previous refill study](../refill_action/ACTION.md)

## What the first offer changes

Imagine you're C. When you renew, you send a whole unit of possibility to B. The flow from B toward A refills your supply. On that refill you send a follow-up.

We replayed the same start three ways, keeping all six mobile units in the system. In the first replay B holds your offer and its clock speeds up as usual. In the second B passes the offer straight back. In the third B holds the unit but we turn off that unit's contribution to the speed of B's clock.

![Who occupies B when C sends a second offer](opening.svg)

In this [one recorded example](example.txt), B receives the first offer at 0.474. You send again at 0.585, when you're about 79% through your cycle. A's unit reaches B at 0.645. Your follow-up reaches B at 1.046 in every replay.

- **B holds the offer as usual.** A finds the place taken. B renews at 1.015 and your next offer finds room 0.031 time units later.
- **B passes the offer back.** A takes the empty place. B is still holding A's unit when your follow-up arrives.
- **B holds the offer without speeding up.** A finds the place taken, but B is still holding your first unit when the second arrives.

This example was selected to show the mechanism. The counts below measure how often the effect occurred.

### Returning to the earlier 3,998 cases

In the previous midpoint experiment we found 3,998 cases in which C refilled during its last quarter and B was still holding its first offer at that instant. We repeated the experiment on new starts and found another 3,927 such cases. The same original histories are used for every row within a column.

| What we changed | Follow-ups accepted in the earlier 3,998 cases | In the fresh 3,927 cases |
| --- | ---: | ---: |
| Ordinary exchange | 1,975 | 2,016 |
| B sends the first offer straight back | 750 | 732 |
| B holds the first offer without gaining speed | 0 | 0 |
| The returning first offer passes C and continues to A | 1,975 | 2,016 |

Changing how C handled the returning unit had no effect here for a simple reason. **In every one of these ordinary midpoint cases the follow-up reached B before the first unit could return to C.** The change had already happened at B. C could refill from other traffic.

Some interventions changed the time of the follow-up. We repeated the comparison using only the 3,843 fresh cases with identical follow-up arrival times across all six variants. Ordinary holding gave **50.5%** acceptance, immediate return **18.4%**, and holding without the speed contribution **0%**. Of the 1,382 ordinary successes that became failures under immediate return, A held the place in 1,340.

We also varied how much the held unit contributed to B's speed. Among the fresh 3,927 cases, the numbers accepted were 0, 0, 199, 1,091 and 2,016 as that contribution increased from zero to full in quarters. The inventory stayed the same. These artificial controls test a clock rule already assumed by the model. They do not derive it.

### The effect reverses earlier in the cycle

The last-quarter cases were selected from the ordinary run. They are especially favourable to this effect. Here are **all 30,000 fresh midpoint starts**, grouped by when C refilled in that original run. Each replay sends a follow-up at its own refill.

| C's original refill time | Ordinary holding at B | Immediate return at B |
| --- | ---: | ---: |
| Last quarter | 49.0% | 27.6% |
| First three quarters | 21.4% | 32.9% |
| All phases together | 26.9% | 31.8% |

Holding the earlier offer can make the next arrival too early. The advantage depends on both movements being timed well. With changing distances the comparison among the 788 fresh, time-matched, late cases with the first offer held was 39.2% versus 31.6%. Turning off the speed contribution still allowed 3.7% through there.

One implication for the original question about what C can learn before engagement is quite precise. C's local timing can help C act before an opening occurs, even before its first unit comes back. The model gives C no preview of B's next decision. The previous interaction has already affected B, and ordinary traffic supplies C's next opportunity.

## Can the group benefit too?

We found a small gain at the midpoint using a combination of restraint and quick release. We gave both the comparison and the new rule the same reserve protection. When fewer than ten record payments remain, C lets new arrivals pass toward A. With enough left, the selected rule makes two changes.

1. When C has two wholes and only ten or eleven payments left, let a third arrival continue to A if C is in the first three eighths of its cycle.
2. When C has one whole and a refill arrives in the **last eighth** of its cycle, send a follow-up to B immediately, paying for the refill and the dispatch.

Otherwise keep the usual rule. C only needs the amount it has and its present cycle position. We chose the rule from simulations, so its selection is still external.

| Average change per 100 starts | First 20,000 tests | Second 20,000 tests |
| --- | ---: | ---: |
| Renewals at A | +5.19 | +5.05 |
| Renewals at B | +2.19 | +1.86 |
| Renewals at C | +1.51 | +1.33 |
| All renewals combined | +8.88 | +8.23 |
| C's offers accepted by B | +4.04 | +4.35 |

That is about **0.46% more renewals overall** and **3.9% more accepted offers** relative to the same protected comparison. These are average gains. Individual histories can lose. More renewals also consume more of the finite reserve.

In another 20,000 starts, letting selected arrivals pass helped the group's renewals but reduced accepted offers. Sending early alone increased accepted offers but reduced group renewals. Combining them improved both. The combined result depended on reserve size and distance. With changing distances, group renewals rose while accepted offers fell. Lowering the reserve threshold at the midpoint also cost C renewals. We have a working example under limited conditions.

## Can the relationships distribute supply themselves?

We allowed two working replacements to redirect an excess arrival toward their other neighbour whenever the local waiting place for that neighbour was empty. They could see only the two places at their own site. We supplied the available routes. The particles decided where to send the excess.

At a budget of 19 circulating units, 1,804 chains had previously kept close time. We counted how many did so again.

| Starting arrangement | Leave the distribution alone | Let the particles redirect excess |
| --- | ---: | ---: |
| Random distribution with both ends supplied | 886 | 1,108 |
| Separate ends, initially three units and four | 1,148 | 1,137 |
| Three at each end and one between the replacements | 1,249 | 1,099 |

The local rule helped repair uneven starting conditions. It also moved supply away from a good arrangement. When the replacements started with no units between them, the local rule ended with a working link in every short-route trial, but at 19 units it never finished with three on each end. Being able to start a relationship and knowing how much to give it are separate problems.

## Can recognition adjust to a changing delay?

We let the time between a drop in supply and the response vary from event to event. Each particle could estimate how far its own clock would move during the longest allowed delay. A faster clock then gets a wider window in which a withdrawal might still be a renewal.

| Rule for recognizing renewal | Rings passing out of 6,000 with delays from 0 to 0.08 |
| --- | ---: |
| Require a reading in the first eighth | 766 |
| Use a fixed window wide enough for the fastest clock | 2,059 |
| Adjust the window to the current clock speed | 2,109 |
| Know the true cause of the drop, with the same variable delay | 2,077 |

The adjustable rule flagged 11,566 unrelated drops, compared with 30,267 for the wide fixed rule. It also missed 4,526 genuine renewals, while the wide rule missed none. The small difference in ring counts is a separate outcome from recognition accuracy. Even a detector that knows the cause has to wait, and the response itself changes the traffic. The adjustable rule assumes the maximum possible delay is available.

## What to test next

1. Derive the interval in which B is open from its rate, the first release and the next competing arrival. Test the prediction on unseen histories.
2. Let B's ordinary interaction rule apply to every arrival equally and vary the competing traffic from A. Measure how often the timing effect survives without selecting late cases.
3. Look for a reserve rule that shares the benefit across changing distances without relying on one narrow cutoff.
4. Test whether local redistribution and recognition can stabilize each other when both supply and response time fluctuate.

This study concerns a finite simulation. Its single waiting place at B and the way extra free supply speeds the clock are consequential assumptions. It establishes no physical foresight or autonomous learning. CO's foundational rules, evidence grades and falsifiers remain unchanged.
