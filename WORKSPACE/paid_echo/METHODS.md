# Controller, memory and readout calculations

[Results](PAID_ECHO.md) · [Previous methods](../phase_memory/METHODS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

We inherit the [two-place solver](../generated_visits/supply.py), [wave](../generated_visits/motion.py) and [sample adapter](../phase_memory/echo.py) at 80ee9d2. The bookkeeping takes C1, C3 and the previous advance policy as given. A receives $p_L f(F_L)+(1-p_L)f(F_R)$ each nominal beat, with $f(F)=F/(1+F)$. This choice for a spatial superposition does not follow from C10's unresolved branches alone. The clock reads unperturbed probabilities in the deterministic simulation. A linear apparatus doing this for one unknown input is precisely what we test. No detector chain reaching the C8 engagement condition is assumed to have been constructed.

## 1. What the switch can do

**Trigger.** Start with free, reserved and record amounts $(1,1,0)$ and carry $x$ or $x+1/2$ where $0\le x<1/3$. Use A's interval $T=7/11$. The first gain is $1/2$ per beat. On paying, add half back to free, retain half as record and immediately reserve another unit. The carry in either case is now $x$. Free is $1/2$, so three more beats at $1/3$ complete the second payment. Retire the device at two payments. Both end at $(1,0,1)$ with carry $x$. The principal example takes $x=0$. This is a finite, separately funded controller with a prepared initial offset. Preparation, shutdown, gate duration and the decision to couple a renewal to a switch are assumptions. Only aggregate records enter these equations.

**A limit on strictly local switches.** Restrict the inherited periodic two-site Hamiltonian to one positive beta component. In site coordinates $H=(m+r)I-rX$ with $r=1/2$, $m=1/T$. The sign $Z$ has $\|[H,Z]\|=2r=1$. For any instantaneous site-preserving operation $V=\operatorname{diag}(V_L,V_R)$ on system plus store, the off-diagonal block of $[H\otimes I+I\otimes H_D,V]$ is $-r(V_R-V_L)$. Strict commutation forces $V_L=V_R$. This rules out a nontrivial site-dependent gate of this form with hopping present and that additive energy. It says nothing about switching off the hopping, implementing an operation over finite time with additional Hamiltonians or changing the conserved quantity. The test with ideal signs and a paid trigger retains the earlier dates but leaves the energy issue open.

**A different exchange.** Label the low and high eigenstates of $H$ by $+$ and $-$, with energies $m,m+2r$. Let the store have energies $2rn$ at $n=0,1,2$, initially $n=1$. The permutation $S$ exchanges $|+,n\rangle$ with $|-,n-1\rangle$ for $n=1,2$ and fixes both unpaired endpoints. Each swapped pair has exactly the same total energy. Use $V=\cos\alpha I-i\sin\alpha S$ and then $V^\dagger$ on the two firings, after free evolution and before sampling. Because $[V,H_{\rm total}]=0$, the two operations cancel in the joint propagator after the second firing at any separation. The result equals free evolution, including the store phase, for every initial vector. There is no dissipation in this subsystem. The irreversible trigger pays separately. A full swap uses $\alpha=\pi/2$.

For input $(\cos\theta,i\sin\theta)$ the mode coefficients are $e^{\pm i\theta}/\sqrt2$. Between full switches, orthogonal store levels 0 and 2 carry the two modes. Each has equal site weights, so $p_L=1/2$. Outside that interval $p_L=\cos^2(\theta+rtT)$ at beat $t$. The reduced site state loses coherence in the energy basis temporarily. The store tags modes, not a measured itinerary. No durable observation of the store intervenes.

The two programs differ in samples 1 and 4 alone. Write $d_t=f(F_L(t))-f(F_R(t))$ and $p_t$ for the unswitched weights. Then the early minus late carry at six is

$$
d_1(1/2-p_1)+d_4(p_4-1/2)=0.025334931\quad(\theta=52.5^\circ).
$$

[device.py](device.py) checks the six-component joint dynamics against this sampling law, the conserved energy, paid schedule and common event log through beat seven apart from A's carry. The [sweep](audit.py) compares the analytic weights in the event solver against a separate operator calculation. The 81.5° example was selected after scanning. Holding that input fixed and changing the trigger gives fourth payments on 9 and 10, then B counts 2 and 1 with the refill. At 52.5° both dates fall after B's fourth sample and the final B counts agree.

**A return channel.** In a sensitivity test, route the controller's last free unit to L or R with delay 0.15 after firing twice. This is an imposed one-way release with no continuing logarithmic link to an empty controller. At the sixth pre-payment sample both main balances are $(1.65,0.85)$. When sent to R, the L–R transfer credits are 0.643872 and 0.074237. Returning to L gives 0.818170 and 0.104879. Thus a different dynamical variable can distinguish the histories in this variant. With the final unit retained instead, the pair's four units plus the controller's two balance at all times, counting advances, flights and records. The store Hamiltonian is a separate energy account. No identification of stock with energy is used.

## 2. The readout test

[readout.py](readout.py) holds the trigger fixed for the discrimination test. The only input supplied to a hypothetical quantum device is a single unknown wave, with identical ancillary systems. B samples L at $4T_B=68/11$ between A beats nine and ten. Fourth payment returns half to L, changing B's gain by $13/33-3/23$. B cannot fund a second payment in the closed pair. At time 7.7 add two whole units to L. A has priority and can pay a waiting request. At $5T_B=85/11$ B's progress for the two inputs 81° and 82° is 0.865521 or 1.129025. The inputs that separate these outcomes for the early program can be made arbitrarily close by continuity near the simple root of the ninth-beat score at about 81.138671°. The solver has finite tolerance. The limiting statement concerns the exact sharp rule.

The two inputs have inner product $\cos(\theta-\phi)$. For any ordinary binary readout $0\le E\le I$, the difference in outcome probabilities is at most the positive eigenvalue of $\rho_\theta-\rho_\phi$, namely $|\sin(\theta-\phi)|$. This follows by diagonalizing the difference. With equal priors the maximum success is $(1+|\sin(\theta-\phi)|)/2$ ([Watrous, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5)). The bound already includes fixed ancillas, processing and later access to B. It does not include information from the preparation device.

Each pair $\theta,\theta+90^\circ$ averages to $I/2$. Every fixed quantum effect has the same probability on both mixtures by linearity. Running the nonlinear rule on each pure preparation before averaging instead gives 1/2 or 1 for the event that B pays twice. Feeding $I/2$ itself to the model gives two B payments for either decomposition. These are different prescriptions. Any repair using a preparation label must specify how it gets there. Remote steering, causal access and the physical status of an unobserved renewal require separate treatment.

## 3. A history observable and a probabilistic alternative

Let $V_t$ be the isometry taking the site input, with store initially in level 1, to the joint state just before sampling. Define

$$
G_t=\sum_{j=1}^t V_j^\dagger
\left[\operatorname{diag}(f_L(j),f_R(j))\otimes I_D\right]V_j.
$$

The sum uses the common schedule through six, then $F_L=0.15$, $F_R=0.85$ **conditional on no fourth payment yet**. The spectrum through seven fixes the first three payment dates for both programs. The largest eigenvalue at seven is below four and the smallest at eleven exceeds four. Beyond a fourth payment the old sum no longer gives the actual trajectory. With known controls the expectation of $G_t$ supplies the weighted total before that payment. If the program is unavailable, the two possible operators need not agree. In this pair a single program bit suffices with the full wave description. Without it the matching endpoints and different dates prove that at least two labels are needed for the known input at 52.5°. This is a classical prediction statement.

**Probe.** On one arm of a coherent comparison apply $\exp(i\lambda F_j)$ at each sample through six, where $F_j$ is the diagonal matrix of free shares above. For overlap $z$ of the free-reference arm including the same switches with the probed arm, the product rule gives $z(0)=1$ and $z'(0)=i\langle G_6\rangle$. Thus $\arg z/\lambda$ tends to the desired mean. At strength 0.001 the estimates differ from their targets by less than $10^{-8}$. This is a numerical evaluation of the overlap. A laboratory estimate needs repeated preparations. The phase signal tends to zero with the disturbance. The probe adds a coupling whose cost is not included.

**Payment effects.** Replace the hard date by a cumulative probability operator $C_t$. Set $C_7=0$, $C_{11}=I$, and $C_t=I/2+s(G_t-4I)$ on beats 8, 9 and 10. For $0\le s\le1/2$ the endpoint eigenvalues in [meter.txt](meter.txt) keep this between zero and one. The increments of $G$ are positive, so $E_t=C_t-C_{t-1}$ are positive and sum to the identity. These are valid measurement outcomes on the initial state. Their probabilities are $\operatorname{Tr}(\rho E_t)$. This family was selected for a consistency test. It can pay early or late and does not derive C1's threshold.

[meter.py](meter.py) checks a sequential realization in the input frame. Given invertible surviving amplitude map $K$, test $(K^{-1})^\dagger E_t K^{-1}$, then multiply $K$ on the left by the square root of the complementary effect on survival. At the final date pay with certainty. Separately, for the single measurement with operators $\sqrt{E_t}$, ignore the date and compute $2|\rho'_{LR}|$ on the 45° input in that frame. This gives the reported contrast. Other instruments can have different disturbance. We have not implemented a local energy-conserving circuit for these effects.

To isolate transmission to B, suspend A after its fourth payment but keep its standing advance. Before the refill L has 0.65 after payment. The refill and reservation give 1.65. B's progress on its fifth beat is $2(23/43)-1+3/23$ plus either $13/33$ or $3/23$ and then $33/53$. The first alternative pays. The second falls short. No dispatch is possible before refill after beat seven. The saturated negative transfer credit cannot reach positive dispatch before B samples. The resulting B effect is precisely $C_9$. This stopped-clock variant is separate from the uninterrupted deterministic run. Both include the same refill.

## 4. Service and the cycle boundary

[source.py](source.py) uses the [earlier unequal clocks](../phase_memory/active.py) with $T_A=1,T_B=3$, delay 0.15 on internal shipments, half-unit record cost and alternating advances. It generates commands from a reduced model and checks the actual pre-service stocks, payments, flights and balance against a full event replay. The controller acts 0.2 after each needed payment group.

| Post-payment balances | Operation | Internal shipment |
|---|---|---|
| (2, 2) | Idle | None |
| (1, 2.5) | Auxiliary release at R | R to L |
| (2.5, 1) | Auxiliary release at L | L to R |
| (2, 1) | Whole unit to R | None |

The auxiliary receives a whole unit, retains half as a separate record and releases half at that port. Thus the pair still sees fractional input. This does not evade the previous obstruction using whole inputs alone. We assume ready auxiliaries, supply at the ports and sufficiently fast information about the two balances. The rule needs no future payment list on the cycle. It has no specified recovery action away from these four states. The sensitivity tests replay old commands.

For conductance $k=1.5,2,3$ write $c=0.15k\log 2$. Just after a shipment arrives the credit is $\pm c$. A nonshipping payment at the end of a triple follows a right-to-left shipment and adds $0.2k\log 2$ to $-c$, leaving $0.05k\log 2$. Idle intervals at equal balance preserve the credit. Therefore all service intervals start within $[-c,c]$. No dispatch precedes service since $c+0.2k\log 2.5<1$. Where a shipment is needed the pre-service drive has the correct sign and the post-service ratio is three. Arrival takes at most

$$
0.2+\frac{1+c-0.2k\log 2.5}{k\log 3}+0.15 < 1.
$$

This restores equal stocks before the next A sample, independently of the visit. Each 21 beats give 14 A and five B payments. Nine of those A payments occur without B in the interval. To restore equal half-grid balances with integer transfers, each such interval needs an odd number of additional half-unit changes. Within the stipulated one-unit auxiliary design at least nine auxiliary records are necessary. Hence 9.5 main plus 4.5 auxiliary units makes 14, attained here. This is a lower bound for this schedule and service design only. In general, with no inflow, initial spendable amount $P$ and positive fixed cost $\delta$, at most $\lfloor P/\delta\rfloor$ renewals can occur. Accessibility can lower that number.

**Correction.** The previous methods used $-c$ for the cycle end after the 0.1 refill. That is the credit at beat 21 *before* refill. The final unequal balances (2, 1) drive another $0.1k\log 2$, so after refill the credit is $-0.05k\log 2$. [audit.py](audit.py) replays both endpoints with the original solver. The payment totals and bounds are unchanged. The 0.2 service here instead gives positive $0.05k\log 2$ after refill.

## Reproduction

Run in this directory with the preceding workspace folders present, Python 3.12, NumPy, SciPy and Matplotlib. Leave assertions enabled. The text logs record this environment. Last digits can vary across builds.

~~~bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in device readout meter source audit
do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~
