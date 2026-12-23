# Handover, memory, competition and transfer checks

[Plain report](OPEN_LANE.md) · [Previous setup](../paid_switch/METHODS.md) · [Shared simulation](network.hpp)

These are tests of discrete renewal and transfer models. A correct reading identifies one of two classical preparations. There is no calculation of a future outcome before C8 engagement. No rates in these examples have been calibrated against measurements of particles.

## 1. Continuing B through competing relationships

[Contests](meetings.cpp) · [Log](meetings.txt) · [Internal pauses](lull.cpp) · [Log](lull.txt) · [Earlier model check](regression.cpp) · [Log](regression.txt)

Use the [previous fuel-only mechanism](../paid_switch/model.hpp). The regression test compares all arrivals, readiness, route and fuel bits, payments, source identities, source dates and stopping times in 3,072 histories. A and C initially have progress in 0–113. They draw at 114 from a common pool initially 1.25 or 1.75. Their donors independently start at 0.25 or 0.75. Each renewal spends a unit, recording half and returning half. A source's return goes to its donor. B's becomes available to the common pool upon the next visit of its three-position carrier to the collection point. The carrier advances on low-stock beats. Local clock progress gains four times the relevant balance per beat until ready. B starts with 0.75 and threshold 108. Retain excess progress on payment.

One rotating lane serves A and C cargo, common replenishment, two donor refills and B's service fuel. Cargo takes 33 or 34 beats and a refill takes eight. Reserve stock starts at 128 unless specified. Count pending returns before ordering common stock. A fuel refill adds eight portions. Each B payment spends one portion into record and a delivery requires fuel available for it. Prefetch with one portion left while stock, current cargo or pending orders make the port active. Dispatch removes stock immediately. In eighths, every step checks the sum of free stock, buffer, reserve, shipment, fuel, record, idle expenses and retry charges. The fixed circuit stock cancels. At exhaustion, unfunded orders are stranded and any residual balances of a departing pair stay with that pair. Each incoming pair has its own stock. This is an open sequence of finite budgets.

### How an interval is generated

Use 64 independent worlds for each setting. Keep B through 36 relationships per world, discarding four warm-up relationships. Transfer B's clock progress, fuel, carrier position and rotating dispatch pointer. Keep one, two, four or eight contender pairs. Each can build progress when B is available. The first ready source admits its pair. A tie between pairs goes to the earlier entrant. Losing pairs retain progress, including the admission beat, and then freeze during service. Add a new competitor to replace the winner after its run. In the advance-queue control both source clocks have at least threshold when the next contest opens.

For pair i with common stock in quarters $Q_i$ and maximum source progress $x_i$, the number of complete free beats before a draw is

$$
g_i=\max(0,\lfloor (113-x_i)/Q_i\rfloor),\qquad g=\min_i g_i .
$$

Advance B's progress and carrier through g free beats. The next opening draw is the first source update of the new run at relative time zero. This convention permits immediate admission after the preceding settlement. End a relationship when the bank cannot fund a whole shipment, the lane and return buffer are empty, neither B nor common has a whole unit and no eligible order can ship. The assumption that a pair retains the lane to exhaustion is substantial. Endings through loss of priority while still funded are open.

The raw score compares readiness just before the delivery-beat update with the oddness of the current tank, guessing high if they agree. The primary window is deliveries 33–80, weighted equally. Adjacent readings and handovers in one world are correlated. Balanced score averages the high and low conditional scores. First C tests the same guess against C winning first. If $F_0$ is the inherited number of portions, R refills, P payments and D portions spent on idle work, then $F=F_0+8R-P-D$. Without idle charges during a run, the adjusted score uses the otherwise hidden initial parity to correct the guess. For runs with internal idle work it only corrects the initial balance.

In meetings, zero wear preserves old fuel. Positive periods spend one portion per complete interval of that many free beats until empty. Negative codes also spend a single odd remainder if there is a free beat. Code −1 uses only handover gaps, −2 also uses apparent pauses while the relationship is active and −3 further requires an empty shipment lane for those internal pauses. B is locally quiet here when no delivery is owed or unloading, no return is held and no service or cargo is travelling to B. Testing obligations requires access to scheduling information. Complete lane vacancy needs still more. At terminal settlement the new admission contest decides whether there is a free beat.

The lull test separately counts resumptions after at least three payments with at least one reserve unit still available. In the main unchanged run, 30.9% of histories had a local pause by this criterion and none had a complete lane pause. Fees apply even to earlier pauses in the spending variants. Scores use deliveries 17–48 conditional on reaching 48, with coverage supplied. Only the extreme slow-source tests lose coverage. In the 114-threshold runs all reach 48.

### Identifying the beginning from observations at B

[Reader](local.cpp) · [Feature tests](local.txt) · [Remembered reference](remember.txt)

A fresh seed provides 64 training worlds and 64 disjoint test worlds. All readings are taken after arrival and before B updates its progress. Feature 0 uses readiness and fuel parity. Feature 1 uses readiness, fuel count and circuit position. Feature 2 is the exact number of beats since the last B payment. Feature 3 combines 1 and 2. Exact timing is an extra measurement, since B can stop accumulating when ready. The interval includes the preceding end-of-run tail and intervening free beats. The scorekeeper labels only the first delivery as an opening. The test reader receives no such label.

The local log classifies a feature value by training frequency conditional on each class, with equal class weights. The remembered-reference log uses raw counts of openings and continuations at feature 3. Rule 0 calls an opening if 110 times the first count exceeds the second. Rule 1 calls it if openings outnumber continuations. Rule 2 requires at least five openings and zero continuations. Unseen values produce no call. Each call overwrites one bit with the observed fuel parity. Until another call, invert the ordinary guess if this bit is one. The bit begins at zero and persists across all scored relationships. For the known-onset control only, store parity on the actual first delivery. The rules are diagnostic readers with no modelled implementation cost. The main runs use no idle charge. Setting 0 uses 128 reserve units, 1 samples 104–152, and 2 includes paid retries with a fresh training sample for that protocol. Each test has 2,048 true openings. Scores use all test arrivals 33–80. High precision can coexist with low recall because real openings are rare.

## 2. History and winner identity

[Paired histories](carry.cpp) · [Log](carry.txt) · [Gate reversal](choice.cpp) · [Log](choice.txt)

Run 1,024 paired pasts with equal common-plus-donor stock. Low starts at 1.25 with two 0.75 donors. High starts at 1.75 with one 0.25 donor, alternating which donor is smaller. Hold other starting variables fixed. Past traffic uses fixed priority with no gate. The subsequent source pair is identical in the two copies. Advance B through the free beats as above, optionally spending one portion per beat. In the new relationship gate 1 withholds payment on the arrival beat for odd fuel. Gate 0 is disconnected. In both cases progress continues, so the delay may be immaterial.

Compare three interventions. Carry the whole state, replace only the fuel in a common background alternating which background is used, or clear both tanks while keeping the other states. The latter two are diagnostic comparisons, with the fuel difference accounted as externally set initial stock. They need not add to the total effect. A winner change anywhere in a window compares ordered identities draw by draw. Count change asks whether the number of C wins differs. Membership asks whether either participant is absent in just one version. Both participated in every eight-draw comparison.

Priority sets the order of source updates on each beat. The earlier source may spend stock before the later one advances. Code 0 is fixed. Code 1 alternates with beat parity. Code 2 swaps order when B's carrier is at the collection position. Code 3 uses a deterministic hash of the beat and seed shared between paired runs. Code 4 alternates in three-beat blocks. These chosen policies affect dynamics even outside exact ties.

In choice, after B pays for the 64th time, invert only the connection from the tank bit to the delay gate. This changes no fuel. Verify the same pre-intervention payments and next arrival and readiness. Compare the first source draw on or after that arrival and windows of eight and 32. At threshold 114 the eight-draw sequence changed in 0%, 100%, 0%, 88.5% and 97.0% respectively for priority codes 0–4. Gate-off controls stayed identical. The sharp dependence on the priority mechanism limits interpretation. The threshold scan rescales initial source progress, keeping B fixed.

## 3. Clock capacity

[Combined simulation](port.cpp) · [Log](port.txt) · [Separate replay](separate.cpp) · [Checks](separate.txt)

Retain the [earlier cubic matching calculation](../paid_switch/longer.cpp), with 72 paired seeds per separation, four speeds and horizons 2,048, 4,096 and 8,192. Code 0 closes at one remaining unit. Code 1 permits intake of one more whole unit there and allows the extra unit to move back out. Stock can now be 0.5, 1, 1.5 or 2. Progress remains proportional to stock divided by 1.5, so at 2 it exceeds the nominal full-supply rate. This changes both capacity and access. Code 2 is a passive exposure reading. Zeroes for passive cycle statistics are placeholders.

The compact simulation uses one bit per copy at each vacant site. Check stock conservation every 256 rounds. In half units, twice the vacancy count plus one for a closed intermediate port, or minus one for an open copy after an odd payment, equals twice the source consumption count plus test payments. A separate run for one seed at one and eight steps moves each copy independently and verifies progress and blocked time at all three horizons.

For isolated and exposed earned progress X and Y, loss is $1-\sum Y/\sum X$. Waiting loss counts excess blocked progress relative to total isolated progress. The last two columns compare to 1/128 speed within the same port design, using paired residuals. Complete-cycle loss compares summed rates from the first even payment to the last even payment in each copy, using integer payment rounds. These endpoints omit incomplete cycles and can move the result. At eight steps the closed-port complete-cycle losses range from 0.80% to 0.86% and the larger-capacity losses from 1.77% to 1.86%. No limiting equality follows.

## 4. Repeated checks and late arrivals

[Transfer law](checks.py) · [Summary](checks.txt) · [Survival table](law.txt) · [Lane with retries](retries.cpp) · [Log](retries.txt)

Use the same [two-site Hamiltonian](../paid_switch/travel.py) with hopping $j=\pi/(2T)$ for T of 33 or 34. Each new shipment starts on the left in the far ground state. At each multiple of T project onto position. If the outgoing vector is $(f,b)$, the unnormalized failed component f becomes the next left input. The success probability at that attempt, including survival to it, is $\|b\|^2$. The tail after the attempt is $\|f\|^2$. Sum pre-attempt tail probabilities through 512 for the capped mean. Check against the earlier first-shot probability, repeat with 12 instead of eight oscillator levels and verify probability and energy balances.

Eliminating cross-site coherence changes expected energy by $2j\,\mathrm{Re}(f^\dagger b)$ at each check. This expression already includes the surviving probability weight. Active internal energy at the receiving site includes the interaction there. The summed checking work equals cumulative successful internal gain plus remaining internal energy on the failed branch, since localized input and output have the same mean hopping energy j per unit mass. At 33 beats the net check contribution is 0.0234394 model energy units and at 34 beats it is 0.0251621. No physical detector, energy supply for its operation or C8 engagement criterion is derived.

In the lane, protocol 0 is punctual. Protocol 1 samples from the survival curve using a single uniform variate per shipment. Protocol 2 replaces the failed internal state by the initial state each attempt. This comparison omits the work of that replacement. The shipment occupies the same lane across retries. Refill trips remain punctual. Before retrying, charge the bank 0, 1, 2 or 4 eighths as an illustrative fee. If the reserve cannot pay or the attempt cap is reached, restore the undelivered unit to its donor and end the run. Stopped includes these terminal failures. All main fresh runs reach the 17–48 score window. The separate continuing-reader test uses 33–80. The energy calculation does not determine the fee.

## Replay

Run **sh verify.sh** with the paid_switch, start_trace, circulation and return_test siblings present. It uses C++17 with OpenMP, Python, NumPy and SciPy, compares twelve text files and regenerates [the diagram](handover.svg) from [the plotting script](figure.py). Floating-point digits can vary between environments.
