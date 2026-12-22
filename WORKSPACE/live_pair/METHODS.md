# Live pair calculation

[Findings](LIVE_PAIR.md) · [Plan](DESIGN.md) · [Technical appendix](../../TECHNICAL_APPENDIX.md) · [Matter](../../PHYSICS/MATTER.md)

## Scope and conventions

This is a closed funding and timing test for two existing chains on two sites. C1, C3, C4, C10, P1 and P3 motivate parts of it. It omits births, other draws, a spatial walk, changes to amplitudes, and C8 interaction dynamics. In particular a local funding failure is a proposed response of an ordinary second chain. The calculation does not derive an instrument that reads such a failure while leaving an unresolved state alone. Any actual shared-stock coupling might itself be an engagement. The input preparation label is unavailable and the rest of the system starts independently of it.

Use $\hbar$ as accounting unit and arbitrary common time units. $F_i$ is immediately free. The fixed background held amount is one per site. Each renewing chain has a separate mobile unit outside these local pools. The latter do not also enter the chosen local availability. The two alternatives stay separated with fixed left weight $p$. Between events use

$$
f_i=\frac{F_i}{1+F_i},\qquad
\dot a=\frac{11}{7}[p f_L+(1-p)f_R],\qquad
\dot b=\frac{11}{17} f_L,\qquad
\dot c=k\ln(F_L/F_R).
$$

$a,b$ count progress toward requests. They are distinct from relative quantum phase. The rates are selected to put two A renewals near the first B request. With equal fixed background holdings, higher free balance means lower held share. The signed link credit $c$ turns an average flow into whole shipments. It is an extra state variable, one possible realization of P1. It is neither a store of spendable action nor C3 record.

- Start at $F_L=F_R=1.75$, $a=b=c=0$. At $c=+1$ send a unit left to right, at $-1$ right to left. Subtract the signed unit of credit and deliver after 0.15. If a full unit is unavailable, cap further progress in that direction. The benchmark does not need that cap through the first B request.
- At progress one, A samples L with probability $p$, B always requests L. A waiting request keeps the same target and pauses its own clock. All other processes continue. This waiting convention and acquisition at completion are choices. The alternative rate-weighted draw uses $p f_L/[p f_L+(1-p) f_R]$ at request time. It checks how C10's rate weighting might extend to an unequal supply.
- Require a full unit before releasing the old one. Return $1-\delta$ and record $\delta=1/2$ at the acquisition site. In the old-site control both go to the previous site, beginning on R for A. After payment the requesting clock restarts. In the split comparator each site supplies its weighted fraction of one and receives its weighted return. This relaxes whole local acquisition.
- Deliver arrivals first. Process A, B and dispatch in that order, reevaluating after each action, including at the cutoff. All six priorities among the three give the same principal benchmark results. The clock and credit rates are constant between events. The program advances to the earliest threshold, arrival or cutoff with tolerance $10^{-10}$. It branches at requests and sums every history with its probability. There is no sampling error. State checks include funds in flight, both fixed mobile holdings implicitly canceled, and the extra unit temporarily acquired before release.

The ledger identity after an action, canceling constant holdings, is

$$
F_L+F_R+N_{\rm flight}+S+R_L+R_R=2 F_{\rm initial}.
$$

$S$ is unused reserve, normally zero. Records are past expenditures, excluded from available possibility. Each alternative has its own identity when stock is conditional. Counting all alternatives together as several simultaneously spendable funds would duplicate the budget.

## Benchmark and sensitivity

The [survey](survey.py) varies $k$ over 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6. Other axes are delay (0.05, 0.15, 0.25), free per side (1.625, 1.75, 1.875), initial A progress (0, 0.125, 0.25) and B progress (0, 0.05, 0.10). Across all 810 cases, fixed-weight fresh draws give 737 first-attempt differences, 405 by time 2.95 and 108 by 3.5. The common clock replaces A's weighted share by the two-site average, and the bare control fixes it at initial availability. They give 733 and 718 first-attempt differences respectively. No condition loses probability by dropping unpaid or stalled histories.

The independent [fixed-step implementation](steps.py) agrees on all six funding indicators at $k=3$, with maximum first-request timing deviation below 0.000111 at step 0.0001. It has separate controls for instant continuous flow and discrete nominal beats that add the free share and carry surplus progress. The second B beat occurs at $34/11$, after 2.95, hence the additional comparison at 3.25. These are alternative update laws. They are not convergence checks for the whole-packet dynamics.

## What the probabilities require

Use $|\pm\rangle=(|L\rangle\pm|R\rangle)/\sqrt2$. A half mixture of either orthogonal pair gives $I/2$. For any fixed experiment with independent initial apparatus, the probability of an accessible event is linear in the input density matrix, $\Pr(E)=\mathrm{Tr}(E\rho)$, with the dynamics absorbed into the measurement effect. See [IBM Quantum Learning, Formulations of measurements](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/general-measurements/formulations-of-measurements). The equality applies to entire observable histories including times or jointly observed answers. It imposes no equality on inaccessible bookkeeping. The simulation does not include a remote preparation protocol.

For a phase-insensitive report, compare a localized mixture with left weight $p$ to a balanced mixture of $\sqrt p|L\rangle\pm\sqrt{1-p}|R\rangle$. In the benchmark at 2.95 the localized inputs pay with probabilities 0 and 1, giving the target $1-p$. The fresh model pays unless both draws are L. This truth table was checked at 101 evenly spaced weights. For independent draws the response is $1-p^2$ wherever the table holds.

Allow any correlation with the same two single-draw marginals $p$. With $s=\Pr(LR)=\Pr(RL)$, the four weights in order LL, LR, RL, RR must be

$$
(p-s,\ s,\ s,\ 1-p-s).
$$

The payment probability is $1-p+s$. Its excess is $s=\Pr(\mathrm{switch})/2$. This is an exact conditional result. Changing the table, allowing the marginals to change or making the response inaccessible changes the problem. At $p=1/2$ the rate-weighted version retains equal marginals by symmetry and has $s=27/124$. The zero-switch control uses the LL and RR trajectories with weights $p,1-p$ while keeping the global clock. At 3.15 the localized LL trajectory already paid at 3.135914. The equal-superposition LL trajectory waits until 3.171170.

For the joint test we assign equal probability to picking either previous draw as a sharp location. The left-and-paid probability is then half the LR plus RL probability. This tests one specific reconstruction. It makes no universal claim about C8.

## Conditional costs and interference

[The configuration calculation](config.py) runs each position history with its own clock and stock dynamics. Represent B's report at the deadline by a normalized state $|u_i\rangle$ for each alternative. The two columns $|i\rangle|u_i\rangle$ are orthonormal by the position factor. Their linear extension is an isometry. It maps identical input ensembles to identical joint density matrices. In the example B's unpaid and paid reports are orthogonal. This is an output representation of the two funding histories. It does not construct reversible microscopic dynamics for every intermediate event.

For a balanced input the remaining single-particle interference contrast in this representation is $|\langle u_L|u_R\rangle|$. Additional independent distinguishing information can lower it further. For symmetric binary reports with yes probabilities $q,1-q$, the largest possible overlap is $2\sqrt{q(1-q)}=\sqrt{1-D^2}$ with $D=|2q-1|$. Project the two states onto yes and no, apply Cauchy–Schwarz separately and add. Aligned real amplitudes attain the bound. A fully distinguishing flag gives zero contrast for A alone. Identical flags with no other memory give one. A late match of the paid flags would leave any previously stored timing information to be accounted for.

## Reserve and witness controls

[The reserve](reserve.py) uses a one-unit advance, then alternating whole top-ups whenever A is due and the reserve is below one. Each sponsor's share of the current reserve sets its fraction of the cost. A spends $\delta+u$, with trial upkeep $u$ of 0, 1/8 or 1/4 per completed renewal. B still spends $\delta$. Top-ups and final refunds are internal account transfers, with no extra signal delay modeled. They are not additional P1 shipments. This tests accounting only. It leaves open the physical location of a reserve, its own maintenance dynamics and the cost of any communication.

With $k=3$, 1.75 initially per side, $u=1/8$ and L sponsoring first, the common clock ends at time 7 with 1.5 free, 0.75 reserved and 1.25 recorded. With the original weighted clock only localized L has funded B by then. The common clock removes all dependence on $p$ before settlement. The 108 checks span six conductances, three charges, two initial sponsors and three starting amounts, comparing five input weights each. Settlement returns the unused balance to sponsors, then tests one new local renewal at the specified outcome. It does not rewrite previous records or simulate a physical collapse.

If a fixed endpoint record vector $r\ge0$ must be able to end as either $(C,0)$ or $(0,C)$ with componentwise nondecrease, both $r_R$ and $r_L$ must already be zero. This needs local permanence, stronger than monotonicity of the total alone. It allows a third account or permanent sponsor entries if the endpoint requirement is relaxed.

[The witness calculation](witness.py) first compares B's payment with the third dispatch. It then leaves B's existing holding passive and sets its rate to zero. In LR and RL the signed credits at A's second payment are opposite. They persist at equal balances. After the identical third left payment, free amounts are 0.75 and 1.25. Time to the next right-to-left dispatch is

$$
\Delta t=\frac{1+c}{3\ln(1.25/0.75)}.
$$

The two credits are $\pm 0.15\cdot3\ln(1.25/0.75)$, so the time difference is twice the delivery delay. Clearing credit only at A's second payment tests that dependence. Clearing is an intervention in the model, with no claim that nature supplies a free reset.

## Reproduction

Run in this directory with Python 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8. Keep assertions enabled.

```bash
set -eo pipefail
for s in pair survey steps config reserve witness
do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
```
