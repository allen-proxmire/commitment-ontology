# Paid memory, feedback, clock duration and travel

[Plain report](PAID_SWITCH.md) · [Previous methods](../start_trace/METHODS.md) · [Simulation](model.hpp)

The following models probe proposed mechanisms. The stock in the renewal simulation has no established conversion to the kinetic energy in the travel calculation. No selected outcome or engagement in CO's C8 sense is simulated.

## 1. Local memory and cost

[Construction](build.cpp) · [Results](build.txt) · [Fuel service](fuel.cpp) · [Results](fuel.txt)

Retain the [earlier lane](../start_trace/lane.cpp). A and C draw from one pool, starting at 1.25 or 1.75. Each source clock gains four times the available stock per beat until ready at 114. A payment subtracts the threshold, spends one, places half in record and adds half to that source's donor. The order obliges its donor to ship one whole unit to B, requesting a refill if necessary. B starts at 0.75, threshold 108. Progress freezes at readiness until payment. At B's payment a half enters record and a half normally enters a buffer. A carrier advances on beats with less than one unit at B and releases buffered stock into common when at position zero on its three-step circuit.

Within a beat, take deliveries and observations, advance B and settle any handover, advance the two sources in their sampled order, then arbitrate dispatch. Sampled clock progress starts uniformly in the integer ranges below the respective thresholds. B-bound travel is 33 or 34 beats, other shipments eight unless varied. A single lane serves six ports in rotating order, the previous five plus installation or operating supply. The initial pointer samples the five original ports for comparability. The reserve holds 128 whole units. All refills are debited at dispatch. The main rule requests common replenishment if current stock plus buffered and expected returns falls below one. Expected returns account for diversions to the switch. This decision assumes access to obligations at the scheduler. Nothing may be spent until it arrives.

Run both initial common levels, reflect each sampled source-clock pair and order, and cross donor states. Preparation 2 takes all four pairs of 0.25 and 0.75. Preparation 1 fixes common plus donors at 2.75, repeating low with both donors high to match high with the two mixed orientations. The n column counts runs including the paired variants. The 2,048-run tests use 128 sampled base settings. Scores are descriptive, with equal weights over included histories and observations. The 48 readings from arrivals 33–80 in one run are correlated. We shortened the previous 33–96 window so all expense settings can reach it. Last eight means the last eight completed deliveries, selected retrospectively. Turn-taking compares successive source draws from draw two onward.

The fixed guess is high when readiness before B's arrival-beat progress update equals the switch bit. For the first-winner control the same guess is compared with C winning the initial draw. Scores near 50% concern that rule, without bounding other readers. Neither arrival number nor initial supply enters the guess. Events emitted by neighbours have already reached B.

- Build 0 supplies one extra unit on the left, as before. Build 1 begins vacant and keeps B's first two returned halves. Filling the switch puts that unit on the left, then every successful move changes sides. This uses the fullness of the device. Which side fills is a chosen property of its geometry. Build 2 requests one reserve shipment after B first pays. Its arrival fills the right side, even if B has paid again in the meantime.
- Work zero is free motion. Negative work diverts that many quarters in magnitude from each subsequent B return into record. Positive work m uses one whole reserve shipment for m moves. A funded move spends one portion. In the basic version an unfunded renewal still takes place and the switch stays put. Service 0 requests at empty, 1 with one or fewer portions left, 2 blocks further B shipments without fuel, 3 combines both changes. The last two account for a portion promised to any pending B payment. The comparison in the report uses service 0 and 1 in the fuel scan with m equal to eight.
- The code checks both stock identities each beat. In whole units, common plus donors plus B plus buffer plus switch plus bank plus shipment plus ordinary and diverted record plus total fuel delivered equals the initial sum excluding any old fuel. In portions, fuel remaining plus fuel spent equals initial fuel plus m times fuel shipments received. Combining them replaces delivered fuel with its live and recorded pieces and includes the old balance on the initial side. The three-position circuit's own constant stock cancels. The simulation terminates with empty reserve and lane, insufficient common and B stock, and no releasable buffer. There can be stranded obligations or leftover fuel.

### Removing the separate switch

[Balance](balance.cpp) · [Scores](balance.txt) · [Inherited supply](inherited.cpp) · [Scores](inherited.txt) · [Idle cycles](idle.cpp) · [Scores](idle.txt)

Build 3 spends one service portion at every B renewal, keeps the usual half return and has no switch. No B shipment can depart without sufficient fuel, accounting for any unpaid unit already at B. For prior 0 the scheduler requests fuel at or below the selected threshold when there is some fuel, an unpaid delivery at B or an outstanding order. Prior 1 uses an outstanding order or a flag that B has paid at least once. Both variants are retained. The main balance test uses prior 0, prefetch 1, gate 0 and eight portions.

Let $F_0$ denote old service portions, R completed service refills and P completed B renewals. The local tank holds

$$
F=F_0+mR-P.
$$

For even m an empty tank at formation gives $F\bmod2=P\bmod2$. This parity identity is exact. The correlation of readiness with starting supply conditional on that parity is empirical. For odd m each refill also changes parity. This is why changing the expense from one eighth to one seventh is a meaningful stress test. The code checks the identity, while deriving the bit used by the gate solely from the current tank. Resolving individual portions and responding to even versus odd are assumptions. With two portions and no prefetch, the available amounts at arrival simplify to half and whole. There, readiness alone and the combined rule both score 75%.

For inherited conditions 0, 1, 2 and 3, take an empty tank, even, odd, or all initial balances among zero through seven respectively. Old fuel is additional stock. The corrected column uses its known parity as an observer control. The idle test spends one portion per disconnected cycle down to zero, separately conserving the original balance as leftover plus record. Idle time varies independently of the next preparation. The fraction with empty tanks grows by one eighth per step until all are empty. The surviving odd/even mixture explains the plateaus in the [figure](fuel.svg). There is no model here of the disconnection itself, autonomous onset of idling or a physical mechanism that reads fine fuel parity.

## 2. Causal test

[Feedback](act.cpp) · [Results](act.txt) · [Other intervention dates](perturb.cpp) · [Results](perturb.txt)

Gate 0 lets the current beat proceed. Gate 1 stops payment on the arrival beat if the switch is on the right or the fuel count is odd. Gate 2 swaps sides. Gate 3 stops payment on every arrival beat once installed. Accumulation and later payments proceed as usual. An imposed delay can disappear if the clock needed another beat anyway. The delay is a modelling choice. It requires no historical label at the port.

Use build 1, eight moves per refill and early ordering of fuel. In paired runs flip the installed unit after payment 64 in just one copy. This is an external diagnostic swap conserving switch stock, with no claim that a free swap is physically available. Verify identical next arrival time and readiness, opposite sides, and identical earlier source draws. Compare the next payment and the eight source draws beginning on or after that arrival beat in event order. Repeat on a separate seed for five dates. When the gate ignores the switch, all timing effects of flipping it disappear. On the right-delay rule the high and low starts have mean B waits of 0.872 and 0.500 beats. On the opposite rule those means are 0.500 and 0.888. Thus the direction of the effect comes from the added interaction. These tests establish a route for timing influence within the model. They leave open whether winning order can change under other dynamics.

## 3. Duration and clock feedback

[Long runs](longer.cpp) · [Results](longer.txt) · [Independent checks](check.cpp) · [Results](check.txt)

Use the earlier cubic random mutual matching with a closed intermediate port. Full, intermediate and low stocks are 1.5, 1 and 0.5. Accumulate continuously at $vF/1.5$ until ready. Pay one and recover half whenever funded. At low stock, readiness stops progress. A saturated neighbour empties its slot whenever full. Compare to an isolated copy. Keep 128 independent transport seeds and stratified initial progress. Within each seed, all speeds and a passive copy share the same edge priorities. Use 64-bit site indices for the expanded horizon. A bit mask stores which copies have a hole at a given site. Mutual choice is a permutation before the port exclusions. Blocked incoming holes stay in their old positions in the affected copies only.

At each horizon, use earned progress X for isolated and Y for exposed, including unfinished fractions. Loss is $1-\sum Y/\sum X$. The waiting term is excess blocked progress divided by isolated progress. The rest is the change in progress made available by local supply. Standard errors use paired residuals across histories. The final columns use differences with the 1/128-speed residual on the same seed. The denominator-zero row is a passive observation of stock with no test-site payments or blocking, normalized by full exposure.

At 4,096 rounds, the loss difference for 1/16 versus 1/128 is 0.300 percentage points beside the source and 0.411 points at four steps. Respective paired standard errors are 0.083 and 0.055 points. At four steps the waiting difference is only 0.024 points. The passive loss is 21.92% and 4.33% respectively. It measures a different experiment. These finite horizons provide no asymptotic proof. The independent check reproduces 256 previous lane starts, then transports each clock copy separately for two seeds at both distances, comparing progress and excess waiting at all three horizons.

## 4. Timing and kinetic energy from one parameter

[Calculation](travel.py) · [Results](travel.txt) · [Earlier channel construction](../circulation/motion.py)

Set $\hbar=1$ in model units. For two sites use $H_m=j(I-X)$ with X swapping the sites. An isolated unit initially at the first site transfers with probability $\sin^2(jt)$. Choose the smallest positive $j=\pi/(2T)$ for complete transfer by T. At the destination apply the unshifted local change V from the previous charge and oscillator test. In the eigenbasis of the far system relative to its ground, write D for the diagonal excitation energies. The full Hamiltonian is

$$
H=\begin{pmatrix}D+jI&-jI\\-jI&D+jI+V\end{pmatrix}.
$$

Start with the far ground state on the first site. At T the two site vectors a and b give destination probability $\|b\|^2$. Check norm and the energy sum $j\|a-b\|^2+a^\dagger Da+b^\dagger Db+b^\dagger Vb=j$. At T of 33, motion, internal and interaction terms are 0.02600, 0.04066 and −0.01905. Interaction energy matters while contact persists. Compare 8 and 12 oscillator levels and remove V as a control.

As a separate geometry, extend the same hopping magnitude to a uniform infinite line with kinetic energy $2j(1-\cos k)$. Demand group speed $1/T$ in lattice units. The two wave numbers are $\arcsin(1/\pi)$ and its supplement. At T of 33 their energies are 0.004952 and 0.185448, straddling the gap 0.091397. The previous flux-normalized contact calculation gives excitation probabilities 0 and 0.182742. This uses a shared parameter across geometries at each T, recalibrated for different T. A group velocity is not a punctual delivery. No direct conversion of the fuel expense to this kinetic band is implied.

## Replay

With the sibling start_trace, circulation and return_test directories present, run **sh verify.sh**. The runner uses g++ with C++17 and OpenMP, Python, NumPy and SciPy. It compares ten text logs, including the independent checks, and redraws [the figure](figure.py). Last numerical digits can vary by environment.
