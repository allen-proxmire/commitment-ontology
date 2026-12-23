# Measuring what a neighbour's state reveals

[Plain report](SUPPLY.md) · [Earlier shared route](../local_timing/METHODS.md) · [CO appendix](../../TECHNICAL_APPENDIX.md)

Run `sh verify.sh` in this folder with Python 3, NumPy, and g++ supporting C++17. This regenerates the temporary instrumentation, measurements, checks and [figure](reading.svg), and compares each log and figure by bytes. See [figure.py](figure.py). The temporary C++ to Python data streams use native 32-bit signed integers. Minor platform differences can affect the last digits of floating-point results.

## Accounting and route changes

[Instrumentation](extend.py) · [Travel schedules](travel.hpp) · [Reference comparison](clockcheck.py) · [Audit](audit.cpp) · [Audit log](audit.txt)

We instrument [the previous engine](../local_timing/route.hpp) in a temporary directory. Its fixed midpoint histories reproduced clock progress, stocks, counts, offers accepted, time and stopping status in 9,000 comparisons. A separate stop at each available snapshot verified the sampling logic. The group comparison uses [the earlier six-site timing test](../learning_returns/neighbours.cpp) and the same [clock definitions](../equal_feeds/units.hpp).

Each site has one continuing whole engaged, a fractional reserve of 776 parts per 1,024, initial progress x uniform on [0,1), and speed factor s uniform on [0.97,1.03]. Free F is measured in wholes. Progress advances continuously at (7/3)s F/(1+F) to a ceiling of one. A ready site needs a whole free unit to renew. The released amount is one unit less a permanent debit of 32 parts. All primary comparisons retain that cost. The code checks balance in integer parts. These are exploratory rules inspired by C1–C3 and a moving supply condition. They do not implement the full P1 current or the P6 travel expenditure.

Four wholes circulate between A and B. Each can retain a single arrival until renewal. Excess arrivals reverse immediately. Every B departure goes toward C, with the remainder of its trip continuing to A if forwarded. C begins with two extra free wholes, pays for its own renewals from time zero and starts participating at a uniform time from 4 to 10. With one whole, C keeps the next arrival as a refill. With two, C chooses on receiving a third whether to dispatch now or on renewal. Dispatch forwards one to A and sends one toward B. With three, C passes any surplus through. C pays an additional 32 parts on each dispatch and each refill. There is no identified return path. An offer succeeds if there is room at B when it arrives. Each run stops five time units after activation or before a charge would invade the whole units required by the protocol. Accepted counts include all starts. Reading tests require the relevant event to be observed.

Full A–B trips have mean duration d = 0.8, normally with independent uniform ±20% spread. Let p be the fraction between B and C. On B's departure the B–C portion takes p times the full duration and the remaining portion takes 1−p times the same duration. An offer sent by C uses p at its own launch and a fresh transit draw. In-flight schedules are never revised. These changes model variations of effective route length. They do not simulate particle motion along trajectories.

| Layout | Schedule for new departures |
| --- | --- |
| 0 | Fixed p = 0.5 |
| 1 | Uniform draw among 0.125, 0.5 and 0.875, fixed for a run |
| 2 | Same three choices. Start at a random one, change to either other value at activation and every 1.25 time units thereafter |
| 3 | As 2 with a 0.5 interval |
| 4 | Redraw from 0.25, 0.375, 0.625 and 0.75 every 1.25 units, allowing repeats |
| 5 | Cycle in reverse order through the three main values from a random start |

## 1. Predictive information

[Sampler](sample.cpp) · [Reader](information.py) · [Full results](information.txt) · [Distance sampler](distance.cpp) · [Distance checks](distance.py) · [Results](distance.txt)

Default policy 252 sends immediately in the first quarter of C's cycle and waits otherwise. The main observations are 1.25 time units after activation and at the second decision, just after the third whole arrives and before C acts. The first snapshot coincides with a route schedule boundary for layout 2. We also checked a uniform random observation time from 0.25 to 2.0 after activation. Results vary with observation time. At these random times joint supply and progress scored 58.0% for B's current opening in the first midpoint test and 53.5% on the changing route.

The usual reader divides progress into eighths. Stock records all whole units and the remaining reserve in 32-part steps. Every possible reserve in this study has the same remainder modulo 32, so this subdivision preserves the available amounts. The coarse reader uses the whole count and phase. At the second decision the whole count is always three. With a fixed initial reserve the remaining fraction is equivalent to a count of local debits. In a sensitivity check C's starting balance changed by an independent uniform integer multiple of 32 from −96 to +96. Varying this amount gave 61.3% and 51.7% joint scores in layouts 0 and 2. The clock control uses the activation time in quarter-unit bins, unavailable to C.

At each measured feature value the reader estimates the probabilities of each outcome using training frequencies, adding eight pseudo-observations distributed according to the training prior. The prior uses half a count per class. For each new observation the gain in bits is log₂ of the probability assigned to its true outcome divided by the prior probability assigned to that outcome. Baseline bits are the mean negative log₂ prior on the test labels. Mean gain measures how much this particular reader reduced uncertainty on unseen histories. It can be negative. It is neither an exact mutual information calculation nor an upper bound. The extra columns compare the joint reader with a simpler one on identical histories.

Balanced accuracy averages the fractions correctly classified within each outcome class. Each prediction selects the class with the highest estimated probability relative to its prior. Ties split credit equally. Random guessing scores 50% for a binary target, 25% for B's cycle quarter and one third for the three route classes. Balanced accuracy need not be the raw success fraction if class counts differ.

Training used 80,000 histories and two separate tests of 40,000 for the primary comparison. Pairs shared an activation time and schedule with independent local starts and traffic draws. Reported standard errors cluster the two rows of each pair. The swap comparison uses the partner's target for training and testing. That preserves shared schedule and preparation while disrupting the individual coupling. At the midpoint the joint reader's 0.0506 and 0.0546 bits for B's current opening fell to 0.00028 and 0.00003 on swapped targets. On changing routes the joint readings were only 0.00159 and 0.00244 bits, compared with 0.00079 and −0.00007 swapped. The two test sets share a fitted reader. Seed replication checks sampling variation inside this model.

The other targets are A's current vacancy, B's cycle quarter, B's vacancy on the first or second offer's landing and the current distance class. A first landing can come after a second decision. At a fixed midpoint, joint readings at decision time predicted B's quarter with about 40% balanced accuracy, the first landing with 65.6% and the second with 57.7%. These are predictions of different quantities. A shared history can support prediction without a new signal.

The distance diagnostics use 100,000 training runs and two 40,000-run samples per layout. The reader has either C's phase in eighths or thirty-seconds, stock, a local interval, or privileged travel information. The distance on the flight that triggered the decision is hidden from C. In changing layout 2 the phase and that incoming distance scored 59.9% and 60.3%. Phase with the current distance gave 53.4% and 53.7%. Finer phase with stock alone gave 52.3% and 51.7%. This identifies a context dependence. It does not imply that C knows the incoming distance.

## 2. Local timing and the price of retaining an interval

[Interval samples](interval.cpp) · [Readers](interval.py) · [Results](interval.txt) · [Rule search](tune.cpp) · [Screen](tune.txt) · [Policy tests](test.cpp) · [Results](test.txt)

Measure elapsed local eighths by differences of floor(8(n+x)) where n is C's renewal count. The first interval runs from C's dispatch to the next ordinary replenishment. The second runs from that replenishment to the next decision. Either interval needs a retained earlier reading. The interval diagnostic uses 70,000 training runs and two 30,000-run tests per condition. For the always-wait policy the dispatch follows a reset. The code verifies that elapsed eighths modulo eight equal current phase at the next decision. For immediate sending the initial phase may be anywhere. Comparing policies also changes the traffic. The difference cannot be attributed entirely to the reset.

In the main report and chart, the first three rows come from information.txt. The fourth uses the first interval with phase, labelled refill_phase in interval.txt. Scores are means of the two tests. For changing routes this last reader gained 0.03795 and 0.03540 bits for B's current opening. The advantage shrank to 0.00916 and 0.00819 bits at the second offer's actual landing. The reader never supplies C with its guesses.

The screen used the same 1,200 starts for each of 256 phase masks and 216 rules splitting the fractional reserve at 160, 320 or 480 parts and assigning different phase thresholds above and below the split. A mask's bits from least significant to most significant indicate waiting in the corresponding eighth. The leading split rule, code 259, waits from 7/8 onward if below 160 parts or 5/8 otherwise. Code 258 replays choices from an independent history with the same activation and route schedule, sending immediately if that history has no further choices. Code 256 is a fair coin. The screen and tests keep every start in the denominator and compare accepted counts within matched histories.

On 12,000 new starts in each test of layout 2, the differences between the selected rule and immediate sending were −0.0080 and −0.0073 accepted offers per start, each with a paired standard error near 0.0058. At unknown fixed distances in layout 1 the gain over immediate sending was 0.0826. In the primary changing schedule the highest acceptance fraction between the two constant choices was obtained by waiting. Immediate sending yielded more total accepted offers.

[Gap policy](gaps.cpp) · [Second interval results](gaps.txt) · [First interval adaptation](refill.py) · [First interval results](first.txt)

For each choice reached under immediate sending, replay that history with just that choice changed to waiting. Group the change in the total number accepted by phase eighth and by elapsed local quarter cycles, capped at seven. The first offer has a separate group. Wait when the mean gain exceeds 0.02 accepted offers in that cell and at least two debits remain. Use identical logic with the gap omitted as a comparison. Selection used 16,000 runs of layout 2. The first interval version uses different training and test seeds from the second. Rule 0 always sends, 1 uses the phase screen alone and 2 uses the interval. The extra charge variant spends a second debit at every refill. This is a cost sensitivity check. A physical mechanism and its price have yet to be derived.

Using the first interval, the advantage in the two changing-route tests was 0.0255 and 0.0243 accepted offers with standard errors 0.0039 and 0.0040. The second interval yielded −0.0010 and 0.0024 with errors 0.0022 and 0.0021. The first interval rule gained on the fixed mixture but lost in both layout 4 tests. Training a rule outside the system and supplying it to C establishes neither autonomous learning nor a distance-independent optimum.

## 3. Working replacements and release by change of stock

[Group code](group.cpp) · [Log](group.txt) · [Earlier passive loops](../local_timing/cut.txt)

The initial six-site ring reproduces the earlier study. An independent two-site pair also exchanges three units on a separate link. All eight sites pay for renewals, including the extra pair before connection. Each active link has three units with at most one held per end. The total includes retired supply. We cross-check the first 30 histories per intact and disconnected setting against the earlier six-site implementation to 1e−9 time units.

Five sites qualify as a close chain when all four forward neighbour comparisons pass in [1,6). Each comparison requires at least three renewals in the first or last quarter of the partner's bracketing interval and no more than half a turn of unwrapped relative drift. Early brackets must end before intervention at 7.5. Recheck in [9,14), with histories through 15. Two passing windows allow loss and recovery between them. The 883 eligible chains are the same histories as the earlier experiment, with seeds 732810 and 882914, 3,000 starts each at d = 0.30.

Change 0 keeps the ring. Change 1 withdraws the six units linking site 0 to sites 1 and 5. Changes 2 and 3 use those six units to start fresh links from the two ends to sites 6 and 7, respectively. Change 2 retires the pair's old three units, while 3 leaves its link active. Change 4 restarts the original two links with randomized transit phases and retains 737 of the 883 chains. No new stock enters at intervention. The extra sites have their own original reserves, and change 3 has more active supply than change 2. At d = 0.40 the smaller comparison starts with 111 eligible chains out of 2,000.

Trigger 0 releases held visits on renewal. The alternative rules see the local balance before and after a renewal debit or a bounced excess arrival. Dispatch caused by the trigger cannot trigger further dispatch. Structural withdrawals are excluded. Trigger 1 reacts to any fall smaller than a unit. Trigger 5 reacts to a decrease in the fractional remainder. In these runs excess bounces cost exactly one whole from the momentary balance, and renewals deduct 32 parts without crossing a whole boundary. The two selective tests are therefore equivalent to detecting renewal. We verify identical payment histories for all eight sites in the intact comparisons. Trigger 2 reacts to every fall, including excess bounces. Trigger 3 reacts only to whole returns. Trigger 4 responds to the small fall with probability 0.8 independently per held visit.

The ring_count comparison in the report uses all six clockwise tests in the late window, with the full 6,000-start denominator. The log names this column ring. The generic triggers changed the trajectories before qualification and produced no eligible early chains. The selective rule still assumes the ability to detect a change and respond together. None of these studies derives that mechanism from the foundational postulates.
