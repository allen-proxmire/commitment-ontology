# How the return and group tests work

[Plain report](LEARNING.md) · [Earlier timing study](../emergent_rhythm/METHODS.md) · [CO appendix](../../TECHNICAL_APPENDIX.md)

Run `sh verify.sh` in this directory using Python 3 and g++ with C++17. It compiles six programs in a temporary directory and compares all logs and the [figure](choices.svg) against regenerated output. [Figure script](figure.py). Platform differences can affect floating-point output.

## Accounting and scope

Both simulations use the [earlier site and random number definitions](../equal_feeds/units.hpp). For each clock the initial fractional stock is 776 parts with U = 1024 parts per whole. Each starts with independent uniform progress in [0,1) and speed factor s in [0.97,1.03]. The continuous progress rate is (7/3)s F/(1+F) with F measured in wholes. Progress caps at one until the place has a free whole. Renewal engages one whole, releases the previous engagement less the permanent cost, resets progress and adds to the count. All standard runs check the integer balance of free, moving, withdrawn and recorded stock after each event. Each continuing engagement accounts for one additional constant whole outside that balance.

Ordinary trip lengths in time are d times a uniform factor from 0.8 to 1.2. Initially each moving unit has an independent destination and uniform residual fraction of an independent trip. The calculations are exploratory choices motivated by C1–C3 and the candidate moving-feed condition of C7/P7a. We impose reciprocal trips, a storage policy and a local progress law. They do not implement P1's full net current, P6's travel draw, or a microscopic mechanism for memory. Rates and travel times are dimensionless. The two studies use distinct networks and budgets.

## C's observation and decision

[Event engine](feedback.hpp) · [Policy comparisons](learn.cpp) · [Log](learn.txt) · [Full cost comparison](lifetime.cpp) · [Log](lifetime.txt)

A and B each hold at most one incoming unit. Occupied sites immediately send excess arrivals back on their incoming route. If empty, the site uses the unit now when ready, or keeps it until renewal. Each outgoing whole follows its return route. B having an empty slot on arrival counts as a successful offer, including immediate use. This statistic measures access, with no claim of net benefit to A, B or C.

C starts with two additional free wholes. One can leave as an offer while the other lets its clock run. C renews and pays from time zero. After a uniform arming time between 4 and 10 it responds to the first B-to-A crossing at fraction p of that route. The crossing time is computed by the engine. A returning offer has two independent trip durations each distributed as p times a fresh full trip, with a possible wait at B. There is just one offer outstanding on this distinct side path. Its return frees C to react to the next main crossing. No offer carries an identity. The distinct path and the rule for sending back on the incoming path give C a physical distinction. The side path is a temporary exchange. Continuous movement is checked on the main route as a whole, without treating the two portions as separately maintained links.

| physical | Trigger and alternatives |
| ---: | --- |
| 0 | The unit passes undisturbed. Send immediately or on C's next renewal. |
| 1 | Hold the arriving main unit at C until C renews, counting it in free stock. Forward a whole toward A with the residual travel time. Send the separate offer then or one local renewal later. |
| 2 | The main unit passes undisturbed. Use the same two renewal boundaries as timing choices in mode 1. This separates an added delay rule from physical storage. |

Only one main unit may stop at C. Other crossings pass through. In mode 1 the arrival itself changes C's balance and rate. Forwarding and routing are specified rules. We have removed passive observation of the trigger in this mode, while retaining assumed local switching and counting abilities. At most one main whole can be held at each of A, B and C. With four originally circulating, at least one therefore moves. The previous passive case works with three. A direct comparison of modes 0 and 1 also changes the timing choices, stock or positions. The four-unit mode 2 control uses the same three positions as mode 1. On seed 219063 its learned and shuffled scores were 50.76% and 49.30%, versus 59.05% and 54.37% with the physical stop.

### Training and evaluation

Randomize the first action, alternate for eight offers per action, then select the action with the larger total delay in local eighths. Ties use a fair draw. The local reading is the difference of 8n + floor(8x) at return and launch. It needs no world time. In mode 1 both actions launch at progress zero. The required memory can be bounded in these runs by counting elapsed eighths, storing a signed difference of the training totals, the action and the trial count. Each round trip used fewer than 64 eighths, checked by assertion. At eight examples each, a signed ten-bit difference covers ±504. The implementation uses ordinary integers. Each launch and response adds an assumed record charge equal to one renewal's debit. This proxy leaves the actual physical cost of information storage open.

Each trained state is copied into two continuations with matched future random streams by route. Each continuation uses one action for twelve more offers. The selected policy sees only its training record. Results for the other action are for evaluation. The benchmark labelled privileged uses B's actual acceptance during training. It has no special access during testing. The same training history serves all policies within a setting.

- return uses local eighths on the return route. first uses the first arrival on either route, even when it is unrelated, with the actual return still required before another offer. This diagnostic retains the side path.
- threshold counts delays reaching eight eighths. turns sums the integer number of completed eight-eighth intervals. In mode 1 this counts whole local renewals after launch.
- random chooses once by coin. early and late are fixed continuations after identical training. shuffle reassigns learned decisions across the pooled histories by a random cycle with no self-assignment.
- Position −1 pools equal numbers of histories per position within the setting. The comparison to fair uses each run's selected result minus the average of both continuations. The paired standard error uses these history-level differences. Twelve offers in a history are dependent. The estimate includes variation across sampled positions.
- The log includes accepted fraction, mean accepted offers per model time after training, mean residence at B and round trip per offer, C's mean debit count per test offer, practice acceptance by action and C's accumulated debit count through practice. The lifetime log also tests always early and always late from the very first offer (0 and 1), the learner (2) and alternating practice followed by a coin (3). It includes preparation time. All rate and efficiency columns average individual history ratios.

The illustrated primary settings are selected examples after an exploratory scan. In mode 1 at d = 0.80 and p = 0.125, 0.5 and 0.875 the first sample has 1,600 histories per position. The advantage over fair was 4.96 percentage points with a 0.20 point standard error. The independent repeat gave 4.54 points. Across seven equally spaced interior positions, the learned advantages after 1, 4, 8 and 16 examples per action were 0.81, 1.96, 2.84 and 2.28 points. Longer practice also changes depletion and the history under test. Doubling jitter to ±40% gave only 0.97 points at eight examples each. Repeated seeds within comparisons intentionally match draws. These results establish no general optimum.

### Working reserve

[Feed and budget checks](limits.cpp) · [Log](limits.txt) · [Short lesson](short.cpp) · [Log](short.txt)

The engine stops before a debit would consume part of a whole required by the protocol. This is a reserve limit, even if some free stock remains. A run also stops at the first absence of all moving main units. The long comparisons require that neither stop occurred. Their debit is 2/1024. With three units and the physical stop, between 562 and 942 of 1,000 runs per position and test action lost movement before 28 offers. With four units and the same debit all completed. At 4/1024, 28 of 1,000 four-unit trials at p = 0.875 with the late continuation ran short. At 32/1024, all four-unit trials stopped before 16 offers. The two test actions share their initial training histories.

For the high cost, try one offer per action and then one test. Unfinished histories score zero. The count both_tests_returned requires both alternative test continuations to finish. In the first 12,000 starts per position only 4,946, 2,347 and 707 respectively could complete both alternatives. Learned versus fair scores near B were 24.83% and 23.21%, halfway 10.38% and 10.46%, near A 2.42% and 2.27%. The second seed also showed small differences. This includes the opportunity cost of starting C's clock at time zero.

## Six-site timing and replacement

[Ring engine and comparisons](neighbours.cpp) · [Log](neighbours.txt) · [Stricter checks](cohort.cpp) · [Log](cohort.txt)

Each link starts with three interchangeable units. A place can keep at most one from each neighbour. At least one unit therefore remains moving on each active link after event processing. Each renewal pays one debit regardless of how many visiting units it returns. A two-unit release uses the existing second whole. The same directional trip streams serve each condition.

| slots | Rule |
| ---: | --- |
| 1 | One waiting place shared between both neighbours. |
| 2 | One per neighbour. Both count toward speed and all leave on renewal. |
| 3 | As 2, with at most one visiting whole counted toward speed. |
| 4 | As 3, returning only the oldest at renewal. The other may stay. |

The 3 versus 4 comparison keeps the speed rule fixed. It changes both release timing and future availability of vacant spaces. The 2 versus 3 comparison changes only how speed depends on the second whole. The ring's debit is 32/1024 except for designated lower-cost checks.

For each renewal of i in a five-unit window, find the bracketing renewals of j. Write f for its fractional position in that interval. Require at least three measurements, all with f below 0.25 or above 0.75. The range of the upper bracket index plus f minus the index of i's renewal must be at most half a cycle. This prevents large relative drift. Missing brackets fail the comparison. Early brackets must end before intervention. A close ring passes all six clockwise comparisons. A close five-site chain passes the four clockwise comparisons from 1 through 5. The stricter all and five columns require all 30 or 20 ordered comparisons. Requiring both windows allows recovery between them.

The first window starts at 1, the intervention is at 7.5 and the second window starts at 9. The run continues to 15 for bracketing. Change 0 keeps the ring unchanged. Change 1 replaces the speed and progress at site zero with independent draws while the stock, unpaid visits, cumulative count and routes stay in place. Change 2 isolates site zero and withdraws all six units of its two links to an inactive balance, including any parked units. Missing ring metrics use −1. Shuffled rings rotate site histories among six independent runs. At d = 0.30 with slots 2, only 38 of 6,000 shuffled rings passed the late neighbour test. The comparison uses new partners with the same individual histories.

Primary pooled counts combine seeds 732810 and 882914. A third seed 318455 checks all ordered pairs and verifies that the same groups qualified before each intervention. The longer check uses debit 2/1024, windows starting at 15 and 37, and intervention at 22. In this longer setting 1,109 of 1,221 initially close rings passed again without a change, versus 1,067 after replacement. Disconnecting site zero left 15 of 1,298 initially close five-site chains close again. Both duration and debit changed.

The sites and routes are assumed. No test creates a bound state or establishes an empirical prediction about particles.
