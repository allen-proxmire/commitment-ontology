# Continuing partners, access, local information and stored energy

[Plain report](REJOINING.md) · [Simulation](model.hpp) · [Earlier handover study](../open_lane/METHODS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

These experiments distinguish a place being occupied, a source actually supplying a payment and the existence of a physical route. Only the first two can change in the competition simulation. All route identities are retained for routing and scoring. Readers are specifically denied those labels. Each logged frequency describes the indicated ensemble. Payments in one trajectory are correlated and the parameter scans are exploratory.

## 1. A continuing contest while supply remains

[Initial scan](access.cpp) · [Log](access.txt) · [Strict count](audit.cpp) · [Log](audit.txt) · [Re-entry](return.cpp) · [Log](return.txt)

The earlier competition experiment used successive fixed pairs, one lane and exhaustion to end access. Here the same two or three sources persist. Give each an independent supply pool, donor and bidirectional route. Give B one or two receiving places, with at most one occupied place per source. Independent routes allow simultaneous shipments. A source can also have one outstanding request or delivery. A unit that arrives early waits until eligible. This is a new choice of architecture, not an implication of the existing postulates.

Initial source progress is uniform in 0–113, pool 1.25 or 1.75, donor 0.25 or 0.75. Assign route delays by permuting 33, 34 and 35 among sources, using the first two assigned values for the two-source test. Refills take eight beats. Variants change the common delay, the spacing of the three delays, or add a one-beat stall with 10% probability using a fixed per-delivery ticket. The same ticket orders simultaneous arrivals. Strict results exclude equal arrival times. B starts with a 0.75 background, random clock phase scaled from 0–107 and random three-position carrier phase. Only when no place is occupied does that phase advance. The phase is a possible reading, with no influence on dispatch or return.

1. Deliver due operating fuel, returning halves, rejected units and reserve shipments. Each source advances by four times its pool if below 114 and freezes on readiness. If ready, funded and free to send again, subtract 114, draw one from the pool, record half and transfer half to the donor. A funded donor dispatches a whole unit. Otherwise it requests a refill. Extra mode orders donor fuel as soon as it is below one. Count a promised half per pending, dispatched, waiting, active or returning delivery before ordering pool replenishment below one.
2. Fill any open positions from the earliest eligible deliveries. B gains three plus four per occupied place if below its threshold q. At or above q and with service fuel and an active unit, it pays the oldest active unit. Subtract q, spend one operating portion, record half of the unit and send half back on its own route. The normal one-eighth service portion becomes record separately. Service fuel refills by eight portions when at most one remains. The optional delay holds a ready payment for one beat when the fuel count is odd.
3. Immediately admit the earliest eligible unit, including the old source's next delivery if present. Policy 1 gives first refusal to an incumbent with a unit present. Policy 2 awards an exact tie against the incumbent. The main policy uses the arrival times and tickets. Rejection mode 0 keeps losing bids waiting. Mode 1 returns a rejected whole unit along its route, restoring half to the pool and half to the donor. Mode 2 records the second half. Before bidding again this source has to receive the rejected unit and make a fresh draw.
4. The simulation debits reserve stock at dispatch. Every beat checks the sum of 768 initial reserve units plus live source stock, all flights and queues, active units, fuel and irreversible expenses against the starting total. B's constant background cancels. No run may exhaust the bank. Progress overshoot is retained. These rules use the previous illustrative half-unit debit and one-eighth operating cost.

The main counts use payments 17 through 96, with 32 subsequent payments available to check return. An immediate replacement means another source took the vacated place in that beat. A strict displacement additionally requires the outgoing source's next unit to be there and the rival to have arrived earlier. Access reports the weaker test using combined local balances and including simultaneous arrivals. Audit and return check whether a single pool or donor still has a whole unit independently. The arrival already waiting at B is a separate whole unit. In the standard 432 audit the latter was present in every strict displacement but none had an additional full unit at either home store. The extra-supply control addresses this distinction directly.

Audit uses 320 starts with seeds 70000–70319. At q of 432 the 11,800 replacements comprise 3,545 strictly earlier rivals, 52 ties with ready incumbents and 8,203 replacements without a waiting incumbent. The 3,545 count becomes 3,911 on equal-length routes, 3,465 with stalls and zero with first refusal. The new rejection runs use 384 starts with seeds 87000–87383. Physical absence in beats uses the first reappearance after settlement. The payment count uses first observed inclusion immediately before or after a later payment. The queue and fresh-bid experiments can have different numbers of contests because rejection feeds back on later traffic.

## 2. Anonymous readings and changes to membership

[Readers](blind.cpp) · [Log](blind.txt) · [Matched histories](twins.cpp) · [Witness](twins.txt) · [Diagram](handover.svg)

The target is continuation versus replacement at immediately refilled positions. A second evaluation restricts the sample to openings with both the old source and a rival waiting. Readers use the clock progress before B's update, fuel, carrier phase, anonymous queue counts, and arrival pulses. At each incoming pulse they can sample B's own progress, even if no payment occurs. They are never given outside beat numbers, remaining travel times, sender identities or addresses. An arrival sample is capped at the eighth bin of local progress, with a separate value for no arrival. The history reader remembers three successive summaries of the number of arrivals since the preceding payment and the latest arrival's coarse progress, plus the present queue size. These tests do not posit free physical memory in B.

For each feature class, choose the more frequent outcome after normalizing the training counts separately by true class size. Score unseen or tied classes at half credit. Balanced accuracy averages the two test-class success rates. Seeds 111000–111511 train, the following 512 test, using payments 17–112. A value of −1 flags fewer than 50 observations in a needed class. At 432 the test has 17,737 retentions and 22,547 changes, with 2,032 and 6,859 respectively in the restricted contest. The three-summary reader scores 96.15% overall and 66.36% on contested openings. With 10% travel stalls those figures are 95.68% and 64.61%. These are scores for particular readers, not optimality bounds.

The exact witness fixes the routes at 33, 34, 35, starts B at zero progress and keeps all pool amounts and the sum of donor stocks fixed. C and D start at different progress values and exchange donor levels. The search requires distinct arrival times, identical anonymous arrivals and payments, equal occupied counts on every beat, equal local snapshots at every payment, the same prior handovers and the same pre-decision membership. The matching histories disagree about the incumbent winning at beat 110. Any deterministic reader of just those inputs must return the same answer in both histories. This does not bound the performance of a reader with a route-specific observation.

[Paired interventions](pairs.cpp) · [Log](pairs.txt) · [Same-time comparison](same_time.cpp) · [Log](same_time.txt) · [40-beat example](witness.txt)

Use 512 starting draws, seeds 25000–25511. Difference 0 moves half a unit from A's donor to its pool at the start. Difference 1 flips the polarity of the gate after payment 64 with no balance change. Difference 2 spends an extra eighth of fuel into record after that payment. Gate 0 ignores parity and gate 1 uses the delay. The two post-payment interventions verify equal prior payment times and active sets. In the same-time log fee 0 is the altered starting allocation and fee 1 the extra expense. The perturbed copies use the same per-source travel rules and tie tickets.

Compare full two-source membership after corresponding payments 65–72 and separately on every shared beat after both 64th payments through the earlier 72nd payment. For the extra expense at q of 432 with the delay enabled, full pairs differ at some common beat in 455 of 512 runs, continuously for at least eight beats in 41, and on 2.04% of the pooled beats on which both copies are full. This last fraction guards against treating a momentary shift as a long-lived change. At corresponding payment indices 48 of 512 runs have a full-pair difference. Thirteen runs differ in the count supplied by each neighbour. None differ in the set of sources supplying at least one payment in that window. At q of 108 no common-beat difference lasted eight beats in the extra-expense test. The 40-beat example is a selected witness, not a typical duration.

## 3. Local stock constraints and capacity

[Direction check](capacity.cpp) · [Log](capacity.txt) · [Earlier clock port](../open_lane/port.cpp)

Let one hop move a whole unit. With live stocks x and y, minima m and maxima M, an isolated hop from i to j is admissible exactly when

$$
x-1\ge m_i,\qquad y+1\le M_j .
$$

For a port with background 0.75, p held units need a capacity of at least $0.75+p$ if all held units count there. Thus two places would need 2.75 in that representation. This accounting differs from the separate binary clock experiment with a minimum of 0.5. A local stock bound for the latter is not a bound on the total feed of all physical relations.

P1 specifies a candidate whole hop and a logarithmic net flow. P2 bounds energy above the vacuum and P3 distinguishes engaged and free balances. C1 requires a whole quantum for renewal. P7a describes a moving stock per relation, leaving its division between endpoints open. These conditions alone do not supply numerical values of the free-stock minimum and maximum for this port or a mapping from the energy bound to them.

With positive conductance and an instantaneous conditional current proportional to $\log(x/y)$, any $x>y$ requires a nonzero probability of a forward transfer. In a single isolated hop model with a hard floor and cap, $x=1,y=0.5,m_i=0.5$ forbids that transfer for every receiving capacity. At $x=1.5,y=1$ intake requires $M_j\ge2$. Even at 2 the pair 2 and 1.5 cannot send toward the ordinary neighbour capped at 1.5. These are obstructions to that specific instantaneous reading. They leave open time averages, state-dependent conductance, simultaneous compensating flows and different stock spaces.

Replaying 48 paired seeds for 2,048 rounds in the earlier cubic matching counts encounters at the test port. At speed 1/16 and old cap 1.5, the test site held one against a neighbour's half on 8,366 matched occasions and against 1.5 on 19,820. Both transfers were blocked. With extra capacity the latter direction became possible. Differences in visit counts reflect the changed dynamics. This tests direction only and supplies no fitted conductance.

## 4. A receiver with an energy cost

[Calculation](receiver.py) · [Results](receiver.txt) · [Earlier scattering channels](../circulation/motion.py)

This is a separate stationary scattering construction. Negative sites describe the incoming or reflected unit with the receiver empty. At positive sites the receiver holds the unit and an excitation moves away along an auxiliary chain. The two sectors are orthogonal. The contact at zero couples to the previous charged system and light mode through the unshifted potential V. Use nearest-neighbour hopping $-J$ and diagonal $2J$, with $J=\pi/66$. Raising every positive-site channel by a cost d implements paid storage. This is an assumed receiver Hamiltonian. There are no projectors applied during travel.

For incident momentum k and channel energies $\epsilon_j$ relative to the far ground, set $E=2J(1-\cos k)$ and $e_j=E-\epsilon_j$. For each side choose the outgoing or decaying root of $2J-J(z+z^{-1})=e$, using $e_j$ at left and $e_j-d$ at right. Write the roots L and R and speeds $v=2J\,\mathrm{Im}\,L$ and $u=2J\,\mathrm{Im}\,R$. With incident vector g in the ground channel, match the origin,

$$
[\mathrm{diag}(e-2J+J(L+R))-V]a=i v_0g.
$$

Reflected weights are $v_j|a_j-g_j|^2/v_0$ and transmitted weights $u_j|a_j|^2/v_0$. Evanescent channels enter the solve. At each momentum verify unit total probability and the budget

$$
E=d\,P_{\rm stored}+\langle \epsilon\rangle+\langle E_{\rm outgoing\ motion}\rangle .
$$

Use a normalized incoming packet centered 60 links left of the contact. Its momentum probability is Gaussian with standard deviation 0.12 around $\pi/2$, truncated at five standard deviations. Sum the outgoing amplitudes coherently at positions 16 and 17 with phase $\exp(i60k-iEt)$. Integrate the current $2J\,\mathrm{Im}(\psi_{16}^\dagger\psi_{17})$ every two time units through 2,400. Half time is the first sample at half the asymptotic transmitted weight. It includes propagation in the outlet and is not a first-arrival measurement. The largest missing integrated tail is below 0.004. Doubling momentum resolution and enlarging the oscillator from eight to twelve levels check stability. At zero cost check the older scattered internal energy. With the contact removed and no cost, transmission is unity.

At d of 0.02, mean incident energy 0.09519978 divides into 0.01178533 stored, 0.01316713 internal and 0.07024732 outgoing motion. The positive-site excitation can in principle return. This is paid capture into a distinguishable sector with an outgoing mode. It does not demonstrate a permanent classical record, a source of irreversible entropy, C8 engagement or conversion of ledger portions into these energy units. There is no numerical comparison to the old scheduled-inspection probability because the preparations and geometry differ.

## Replay

Run **sh verify.sh** here with the open_lane, circulation and return_test sibling directories available. Requires C++17, OpenMP, Python, NumPy and SciPy. The runner checks ten text logs and regenerates [the figure](figure.py). Last digits may vary across numerical libraries.
