# Timing the release, competition without a preset winner and two energy checks

[Plain-language findings](RETURN_MEMORY.md) · [Earlier test](../return_test/METHODS.md) · [CO appendix](../../TECHNICAL_APPENDIX.md)

The stock ledger and inference tests concern alternative preparations. No early observation of an unresolved quantum outcome, interpretation of progress as C5 phase, or microscopic implementation of a gate is assumed. The lattice calculation and the last Hamiltonian comparison are separate models.

## 1. What can survive in a delayed return?

[Timing rules](gate.py) · [Results](gate.txt) · [Physical readout](read.py) · [Results](read.txt)

We use the [previous feedback ledger](../return_test/feedback.py). A and C share 1.75. A payment takes one and releases half the old unit locally, leaving half in record. Each has a donor initially at 0.75. The first draw by a neighbour raises its donor to 1.25, sending a unit to B. The second draw by that same neighbour raises it only from 0.25 to 0.75. It cannot ship again. There is no permanent charge for operating a gate or holding a local return in this model.

Initially B has 0.75 free and progress 2. It needs 108. In the prepared test one neighbour draws at time zero. The first and second transit delays are 33 plus the corresponding port index (A zero, C one) plus a separate stall of zero or one. Compare all eight equally weighted combinations of winner and stalls. On each beat B below threshold gains four times its input in whole units. A whole delivery raises the gain from 3 to 7. At threshold it pays if it can and subtracts 108, otherwise it freezes. At the first payment B releases 0.5 into a local holding pool. Opening access to the common pool raises 0.75 to 1.25, so the other neighbour can pay if ready and uncontested. This is a timing rule for local access to already released stock. No extra half-unit is sent across a whole-cargo link.

The first remainder $y$ is 4, 0 or 3 for total excess transit delays of 0, 1 or 2 above 33. Until another delivery, B gains 3 per beat. For a threshold $g$ on access, the delay is $\max(0,\lceil(g-y)/3\rceil)$. A direct implementation needs only the current progress, availability of released stock and a threshold test. In the cyclic version the gate opens when the current progress modulo 7 lies in a fixed set. The implementation and the score assigned later by the investigator are separate. The finite model does not pay for constructing the gate or reading a result.

For a low interval of $l$ beats and an initial integer remainder $y$ below 7, the progress before arrival is

$$
p=y+3\min\{l,\lceil(108-y)/3\rceil\}.
$$

If $p\ge108$, the whole unit unlocks a frozen clock leaving $p-108$. Otherwise add 7 until the threshold is met, then subtract 108. In the two-draw preparation $l=32+i_2+s_2+d$ with second port $i_2$, stall $s_2$ and return lag $d$. This formula assumes the other neighbour actually drew. Gate sweeps in gate.py that ignore competition test this conditional channel only. We checked the progress-4 gate against the full ledger in all eight instances.

### Separating source identification from exact retention

The first test uses the original A and C threshold 112. Opening at B progress 4 gives delays 0, 2 and 1 for $y=4,0,3$. Guess C for a final 1 or 4 and A otherwise. This is correct in seven cases. The test for whether $y=3$ itself cannot exceed six correct from that final remainder. In fact, guessing no on every case already gives six. Permuting the delays independently of B's history with the same marginal weights gives 18 correct of 32 for source identification at the optimal final-reading decision.

Under the previous update order, with first winner reset to zero, a return credited at the start of beat $t$ gives that winner $3(t-1)+5$ before checking eligibility. It reaches 113 on beat 37. To guarantee sole eligibility of the waiting neighbour at threshold 112, B must make the return available by beat 36. The first payments are at 34, 34, 35. That leaves $3\times3\times2=18$ possible delay maps from the three remainders. No map reproduces the predicate $y=3$ from final progress in every case. The best score is seven. This bound applies to this observation, this timing convention and these deterministic maps.

For the cyclic gate, open at positions 0, 2 or 5 modulo 7. Among the prepared first remainders, 4 advances to 7, 0 releases immediately and 3 advances through 6 to 9. The longest wait now reaches beat 37. With the two source thresholds raised to 114, only the waiting neighbour is eligible, even on that beat. All cases below were checked against the stock ledger.

| First and stalls | First progress | Lag | Final progress, gate 4 and threshold 112 | Final progress, cyclic and threshold 114 |
| --- | ---: | ---: | ---: | ---: |
| A00 | 4 | 1 | 2 | 5 |
| A01 | 4 | 1 | 5 | 1 |
| A10 | 0 | 0 | 4 | 5 |
| A11 | 0 | 0 | 0 | 1 |
| C00 | 0 | 0 | 1 | 2 |
| C01 | 0 | 0 | 4 | 5 |
| C10 | 3 | 2 | 1 | 4 |
| C11 | 3 | 2 | 4 | 0 |

The lag column is for the cyclic gate. In the last column $y=3$ iff the final value is 0 or 4. Guess A at 1 or 5 and C otherwise. A10 and C01 are indistinguishable in both columns. Their route delays match at both encounters. The seven-of-eight ceiling for source identification follows without assuming an extra local reader.

### Can the distinction affect an ordinary renewal?

After the second payment, isolate B and bring prepared whole units with low intervals counted from each preceding payment. No special test of the remainder enters the clock. For gate 4 the sequence (34,36,33) produces an immediate third payment for starting residuals 1 and 4 among those reachable. This reads the source classifier. For the cyclic prepared case, (33,36,33) gives an immediate third payment exactly at starting values 0 and 4 among all seven, reading the original predicate. For the broad autonomous classification below, (33,35,35,33) gives a delayed fourth payment exactly at 2 and 4.

The code exhausts low intervals 32 through 36 looking for the shortest separating sequence, allowing a reversal of the two response labels. All longer low intervals have the same effect as 36 in this test. Each payment uses a prepared unit, restores the 0.75 input and leaves a half-unit return and a half-unit deposit. Three extra deliveries therefore cost 1.5 in new record and four cost 2. No claim is made that this follow-up schedule appears spontaneously.

## 2. Endogenous first and second draws

[Event simulation](race.cpp) · [Results](race.txt) · [Optimization](bound.cpp) · [Results](bound.txt) · [Plot](figure.py)

Use source thresholds 112 and receiver threshold 108. The shared pool, B's input, two donors, released halves, in-flight stock and record sum to 4 whole units. Three held and two circulating units bring the complete budget to 9. A and C have beat offsets strictly between consecutive integer B beats. They sample when their own beats occur. The earlier one can change common stock before the later one acts. Integrate equally over both offset orders. A shipment launched at $n+\alpha$ with $0<\alpha<1$ travels $32+i+s$ units and can be used at B beat $n+33+i+s$. Thus the two offset orders exhaust the possible within-beat effects here. Exact simultaneous starts would require another rule.

Each source starts at any integer progress 0 through 111. B starts at any integer 0 through 107. Include both offset orders and two independent binary initial travel delays, one per port. There are $112^2\cdot108\cdot2\cdot4=10,838,016$ equally weighted starts. The clocks and initial port conditions determine the draws after setup. A repeated winner cannot launch another cargo. The common stock is then 0.25, each donor 0.75, B has 0.75 and no cargo or delayed return remains. This is terminal for the test. We stop successful runs at B's second renewal. This is a finite encounter, not a steady state.

For any observed key, classify by the more common first winner. Count ties half right. For absent second readings give half credit regardless of the first winner. This avoids treating silence as a message and avoids dropping failed runs. The logs also give results conditional on completion and the score if permanent stoppage can be identified. For example the progress-4 gate stops 2,521,310 times, the cyclic gate 1,593,938. The fixed one-beat gate stops 1,864,916 times. At gate 4 only 59.29% is obtained with neutral stops. The 62.10% completed-only score has a shifted prior, with 56.14% already available by always guessing the more common completed class.

For the cyclic gate, matching the full population's best final-reading decision requires guessing C at 2 or 4 and A otherwise. The direct program checks that this decision gives 72.624713% including neutral stops. With a different starting distribution the rule need not be optimal. In the calibrated subset A and C start at 105 and B at 2. At source threshold 112 the cyclic rule stops twice in eight and gives 75% with neutral stops. This explains why the threshold change in section 1 must be reported. Equal ports in the autonomous experiment remove the discrimination by exchange symmetry.

### Exact search over timing choices

Let $D_{xdy}$ count A-first minus C-first starts with first remainder $x$, imposed lag $d$ and final remainder $y$. Stops contribute zero to this difference. The first reading precedes the lag choice, so a rule $d(x)$ picks one complete row per $x$. For a decision $s_y=+1$ for A or $-1$ for C, the exact best accuracy over deterministic lags between zero and five and arbitrary final-reading decisions is

$$
\frac12+\frac{1}{2N}\max_{s\in\{-1,1\}^7}
\sum_{x=0}^6\max_{d=0,\ldots,5}\sum_{y=0}^6s_y D_{xdy}.
$$

This covers all $6^7=279,936$ rules by checking 128 decisions and optimizing each row separately. Mixed choices cannot improve a linear objective for fixed decision. The search includes repeats, waiting for readiness and neutral stops. For observation of both readings replace the joint maximum by $\sum_x\max_d\sum_y|D_{xdy}|$. The latter gives 74.930845% under its own optimal lag rule. Under the cyclic gate alone, both readings give 72.727868%.

The maximizing lag vector for the final reading is $(0,2,0,2,1,0,1)$ in order of first progress 0 to 6. Progress increases by 3 each low beat. Testing its current residue modulo seven against $\{0,2,5\}$ produces those exact lags, as checked by direct simulation with no countdown for that gate. Best fixed lag is 3 at 63.472106%. Best threshold among 0 through 15 is 8 at 65.277427%. These are exact comparisons inside a chosen finite distribution, optimized on the entire population. There is no claim of generalization or derivation of preferred openings from C1. The full cyclic implementation uses the existing release pool and a new local access rule, not a new stored copy of B's previous state.

## 3. One network and five continuously progressing clocks

[Forward simulation](lattice.cpp) · [Values](lattice.txt) · [Previous fast-clock result](../return_test/METHODS.md)

Use the [original random matching sampler](../whole_supply/simulate.cpp) on the infinite cubic lattice, initially full. Every transport round assigns fresh edge priorities. Mutually lowest incident edges match. Opposite stocks 1.5 and 0.5 exchange a whole unit. Moving holes rather than simulating full space is exact over the finite horizon because matched swaps form a permutation. Coordinates use pitch $2T+9$ through $T=128$ rounds. The same seeded priorities are used for every speed, with and without an adjacent saturated consuming site. The adjacent site makes two payments whenever full.

At B integrate $\dot x=vF/1.5$ continuously, saturating at 1 while unfunded. Whenever $x$ reaches 1 and $F\ge1$, subtract one progress and 0.5 net stock. Continue with the remaining fraction of the round at the new rate. If exactly on the boundary, pay before transport. The program uses long double with a boundary tolerance of $10^{-15}$. A round can now end with stock 1. We suppress a matched transfer touching B for that round in this case, with no rematching. A unit sent from 1 would leave zero. One sent from 1.5 to 1 would reverse the imbalance and leave 2. The closed port is a chosen extension of the earlier binary model. It does not implement arbitrary P1 mean currents on a three-level network.

If $H$ counts holes, $I$ indicates intermediate B stock, $a$ counts saturated productive rounds and $b$ counts B payments, the code checks $2H+I=2a+b$. At $v=3$ it checks that B never ends intermediate. The mean isolated rate at that speed is 0.79834 over 128 rounds, consistent with the earlier binary result. At $v=0.25$ intermediate stock occurs in 48.10% of paired rounds.

Each reported slowdown is $1-\bar Y/\bar X$ using the paired and isolated B counts over 2,048 matched trials. The paired standard error uses the sample deviation of $Y-(\bar Y/\bar X)X$ divided by $\bar X\sqrt{2048}$. At 128 rounds it ranges from 0.106 to 0.118 percentage points. Sampling error is distinct from finite-time bias. Results shift from 64 to 128 rounds, for example 20.36% to 21.72% at speed 3. We do not extrapolate to a weak field or a steady limit.

## 4. Closed exchange with the charged link

[Joint Hamiltonian](exchange.py) · [Values](exchange.txt) · [Previous cavity](../return_test/cavity.py)

Replace the imposed time-dependent pulse with one supply degree of freedom occupying either a near or far location. In each sector use the same two-site three-fermion Hamiltonian and resonant oscillator as in the previous test. The left rate is 1 when near and $3/7$ when far. The right rate remains $3/7$. The link phase amplitude is 0.01. The mapping from stock to the charged Hamiltonian is still assumed. The supply does not contain a simulated C1 renewal chain.

Let $H_f,H_n$ be those two coupled charge and field Hamiltonians and $E_f,E_n$ their ground energies. For location mixing $t$ and effective near energy $\Delta$ the joint Hamiltonian is

$$
\mathcal H=
\begin{pmatrix}
H_f-E_f I & t I\\
t I & H_n-E_n I+\Delta I
\end{pmatrix}.
$$

The two ground subtractions change the relative physical energy when the locations mix. They are a real preparation choice. Equivalently the bare near position receives a shift $E_f-E_n+\Delta$, about 0.82047 for the tuned example. Leaving both raw ground energies unchanged corresponds to $\Delta=E_n-E_f\approx-0.72863$, which is explicitly tested. No externally varied Hamiltonian is used after preparation.

Initialize near with its interacting ground state. For the matched example set $\Delta=0.091836735$, the original far charged transition gap. Take $g=0.01|J_{34}|$, and choose $t=g/|\langle e_f|g_n\rangle|$ using the unilluminated charge eigenstates and overlap 0.549996. This balances the nominal two successive transfers. Use the comparison time $\pi/(\sqrt2 g)$ motivated by a resonant three-state chain. Exact evolution uses all configurations of the four vacancy states, both positions and eight oscillator levels. No three-state truncation is used in that calculation.

At every sampled time the supply share is $\Delta P_n+2t\,\mathrm{Re}\langle\psi_f|\psi_n\rangle$. The other share is the summed expectation of the two ground-subtracted blocks. They add to $\Delta$ within $10^{-10}$. The light increment is the oscillator gap times the change in bare mean occupancy. Subtracting it from the second share defines the remaining charge and interaction increment, with the ground conventions included. The supply energy at the comparison time is 0.000001871, the light increment 0.091819867 and the remainder 0.000014997. At twice that time the added occupancy has fallen to 0.000310. The state is also checked by applying the inverse evolution.

Across 401 sampled times, five, six and ten oscillator levels agree with eight to within $10^{-8}$ in all recorded quantities. Removing travel, the local rate difference or the electromagnetic coupling removes the light response. Without the local rate difference the near probability at comparison is 0.999926 instead of 0.000131. The charged degrees of freedom affect the return motion as well. The unshifted raw-energy control adds at most $3.17\times10^{-7}$ in sampled mean occupation. These are reversible mode occupations. The calculation establishes neither a source of the required bare energy difference in the supply ledger nor emission of a free photon, a C8 count or a measurement outcome.

## Reproduction

Run **sh verify.sh** in this directory with the sibling return_test folder present. The reference environment uses Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and g++ 14.2 with C++17. The runner compares six calculation logs and a regenerated [diagram](timing.svg). Compiler, floating-point library or SVG serialization differences can affect last digits or file comparisons. All test binaries are built in a temporary folder.
