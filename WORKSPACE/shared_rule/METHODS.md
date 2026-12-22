# Shared service rule — derivations and checks

[Research report](SHARED_RULE.md) · [Previous experiment](../competing_claims/METHODS.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md)

## 1. Fixed service at a single refill

Retain the previous 12 beats, pulse exchange gates, two-site motion, exact fractional carries, half-unit retained per renewal and one-unit left refill at 7.7. Times and amounts are model units. The governing question is stronger than ordinary quantum consistency. Can the grant outcomes be made independent of even *different* inputs? Ordinary quantum statistics require equality for the same density operator with the same apparatus. See [Watrous, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) for effects and measurement probabilities.

[stages.py](stages.py) builds the earlier [walk](../before_engagement/carry.py) as a list of transitions once and propagates both input columns for all settings. The same row indices refer to the same requests, payments and exact progress, even for rows with zero amplitude. The site and three work levels form six components in each row. The columns of the complete map remain orthonormal. [Cross-checks](stages.txt) compare the full amplitudes for five settings with the earlier implementation. A single exchange pulse is −iS, its opposite is +iS. No-pulse and all 66 ordered-in-time pairs of distinct dates form the original test family. The controls are prescribed.

### What is a fixed operation?

For each setting s let Bₛ be the two-by-two input effect of the already banked sector, where there is room for just one newcomer. Let Wₛ stack the six-by-two amplitude matrices of the 165 rows with A waiting. These are the only rows where A might take a slot. In all other rows D and P both win. The payment threshold, bank priority outside the intervention and number of slots are unchanged. The ledger is checked in [the previous code](../competing_claims/claims.py). No access to the pure preparation label or schedule is supplied at service.

Use one Hermitian operator E, with eigenvalues in [0,1], on the pending space. Its positive square root and that of its complement give a valid two-outcome operation. The effect that exactly one newcomer wins is

    Jₛ = Bₛ + Wₛ† E Wₛ.

The three newcomer effects are I − Jₛ, Jₛ/2 and Jₛ/2 after a symmetric split. The probabilities are independent of the input at fixed s precisely when Jₛ is scalar. Fixed odds also require the scalar to be independent of s. This model allows coherent operations within the pending sector, preserves the forced outcomes in the other sectors and never skips a fundable slot. Even a general binary effect that is deterministically one on the banked space and zero on the forced-both space cannot couple those spaces to the pending one. Positivity of E and I − E forces the corresponding cross terms to vanish.

The common rule is designed on the family and reused without adjustment. This removes schedule selection at service. It does not explain a naturally occurring implementation. The joint solution at 0.45 was targeted using the earlier comparison. The smaller constructions permit schedule-dependent scalars. Any interpretation as control of already irreversible records would exceed the assumptions.

### Linear constraints and checks for infeasibility

[allocation.py](allocation.py) writes E = I/2 + X with −I/2 ≤ X ≤ I/2. To make Jₛ scalar, set its traces against the three traceless Pauli matrices to zero. To impose a specified scalar include the identity trace. To impose a common unknown scalar, subtract the mean from the identity equations. Each condition is a real equation on Hermitian blocks,

    Σ_b tr(Hᵢᵦ Xᵦ) = tᵢ.

A protected label gives separate blocks. Memory-only service uses one matrix identically on all six components. Level-aware service permits different matrices for each work level but leaves the site untouched. Store service permits coherent mixing of the level and memory indices and uses identity on the site. Site-conditioned service is block diagonal in site. Joint service can mix every component and history. For the latter, span reduction by singular value decomposition is exact on all occupied columns. The unused subspace may take E = I/2.

The solver orthonormalizes the real constraint rows by the Gram matrix, projects onto the affine equations, and clips eigenvalues towards the admissible interval until it finds a feasible point or a separating inequality. It checks candidate answers on the original input maps. Every numerical exclusion has a separate test. For any real weights y define Zᵦ = Σᵢ yᵢ Hᵢᵦ. Every feasible rule must satisfy

    y · t ≤ ½ Σ_b Σ_j |eigenvalue_j(Zᵦ)|.

Diagonalize each Zᵦ to see this. The diagonal entries of Xᵦ in that basis are between −½ and ½. The code transforms the weights back, recomputes the inequality from the unwhitened blocks and reports positive gaps normalized by the sum of absolute weights. A positive gap is a numerical witness of inconsistency, not a failure to converge. We did not perform formal interval arithmetic. The code raises if it reaches the iteration limit without a decision.

[test_rule.py](test_rule.py) checks all seven reported feasibility tests. Two important distinctions emerge.

- Memory alone can suppress input dependence when it may mix payment histories. Protecting those histories excludes both memory-only and level-aware service. Mixing levels while protecting payment dates succeeds. Energy for those rotations is outside the trial. The two site-conditioned blocks can preserve even the request dates, assuming memory accompanies the site and results can be brought to service in time.
- Full joint service achieves Jₛ = 0.45 I for the 67 settings. The numerical input errors are below 10⁻⁹. This does not imply that conditional statistics given earlier information are equal.

[Full sweep and frozen-rule tests](test_rule.txt)

### Continuous strength and an independent contradiction

For a common angle α the first pulse is cos α I − i sin α S and the second has the opposite sign. For each pair i < j, write c = cos α, d = sin α. Linearity of the propagation on the common label space gives an amplitude map

    c² F₀ + cd (Fᵢ − Fⱼ) + d² Fᵢⱼ.

Here F₀ has no pulses, Fᵢ uses just −iS at i, and Fᵢⱼ uses both full pulses. This holds separately on banked and pending rows. Quadratic effects therefore use just five monomials c⁴, c³d, c²d², cd³, d⁴. The common no-pulse term needs only one constraint per Pauli trace. For c³d the 11 differences from the first single-pulse date span every single-pulse difference. The other three terms use 66 pairs each, giving 210 coefficient rows per trace.

[varied.py](varied.py) finds one joint effect on a 158-dimensional occupied span for the traceless constraints. Its shifts from I/2 lie between −0.164987 and +0.222746. We rebuilt the original walk at 0°, 22.5°, 45°, 67.5° and 90° and inverted the five-monomial evaluation matrix. The recovered traceless coefficients are zero to within 10⁻⁹. A bound on the coefficients applies to every matched angle, including angles between the checks. The new effect is different from the full-strength 0.45 design.

Adding any common scalar requirement gives a contradiction. The code converts the separating coefficients into a combination of direct measurements at those same five angles and all dates. The weight on the common unknown scalar sums to zero. The left side of the inequality is 0.0028080316, while the spectral bound on the right is 0.0027851041. The margin is about 0.00002293, far above the numerical checks. This is a constraint-space margin, not a probability of learning the setting. Repeating the direct walk to check the witness does not require assuming that interpolated effects are physical. The five sets of actual angles alone suffice for exclusion.

The conclusion is specific to those two opposite pulses, this walk and the fixed service conditions. Adaptive rules supplied with the setting, withholding a usable slot, changing the preceding motion, or bringing independent side information would be different tests.

[Continuous-strength checks](varied.txt)

### What is available to a single newcomer?

[contact.py](contact.py) constructs an explicit tentative register. Before a permanent decision, let the basis states stand for both winning and one winning. Take the two amplitudes on the full input label space to be √(I − E) and √E on the pending subspace, with the forced assignments elsewhere. The operation keeps the original input label coherently. The reduced proposal has diagonal entries 1 − tr(Jρ), tr(Jρ) and real off-diagonal entry tr(Cρ), where

    C = W† √(E(I − E)) W.

A measurement in the plus basis has probability ½ + tr(Cρ). Its span across all inputs is the largest eigenvalue of C minus the smallest. Map the two tentative states to |11⟩ and (|10⟩ + |01⟩)/√2 in D,P order. Discard D. The probability of a plus reading on P alone is ½ + tr(Cρ)/√2. The code also calculates it directly by projecting P and ignoring D.

| Rule | Largest joint plus span | Largest P-only plus span | Pulse dates |
|---|---:|---:|---|
| Store and memory, payments protected | 0.1072864 | 0.0758629 | 10 and 12 |
| Full joint, J = 0.45 I | 0.2649736 | 0.1873646 | 11 and 12 |

These are properties of the chosen square-root implementation and phase convention. Other implementations can have identical grant probabilities and different off-diagonal entries. A separate marker of both versus one multiplies the off-diagonal by its overlap. Orthogonal marks erase it on tracing the marker. Assuming no other mark of A's grant is especially strong. In a physical allocation A’s own changed state may already distinguish the outcomes. The two proposal states are abstract alternatives of a register, with no actual difference in delivered charges or energy assumed before the allocation. A phase-sensitive test requires compatible modes, a phase reference and a coupling. Reading it may itself cause engagement.

## 2. One travelling feed

[relay.py](relay.py) separates one circulating maintenance unit from any additional cargo. Both ends accumulate κ times the integral of ln(F/F₀) over the same complete unit interval. The common reference cancels. The left end hands its mark to the traveller at the boundary, and the right stores its own total until the traveller arrives half a lap later. Subtracting gives the exact integrated P1 demand for that interval under exact integration. A reverse instruction may need another half trip. The calculation stops at authorization, before any cargo changes supply.

The finite samples use equal-duration bins and the inherited proxy g = F/(1+F). Per-sample conversion ln(g/(1−g)) gives ln F for positive stocks. The earlier steady and equal-oscillation examples give 1 and 0 across two intervals. At the right end the report of the second full interval comes at 2.5. No comparison can include new information from left after the traveller leaves before that information reaches right. With a three-unit change in log contrast for 0.4 of a lap, the unreported integrated difference can already reach 1.2.

For the clock counterexample, L is 7/3 and the reference R is 7/3 throughout. The varied R history uses eight equal bins per window with stocks 1, 1, 1, 7/3, 7/3, 9, 9, 9. The gain totals per interval are equal, since the six nonconstant bins average (0.5 + 0.9)/2 = 0.7. The traveller visits R halfway through the window when both give 7/3. Relative log flow gains ¾ ln(9/7) per interval, or 1.130914927 after six. The threshold is first reported at 6.5. This counterexample concerns a clock retaining only the sum, not a complete record of when it crossed each internal threshold.

A paired point-sample comparison with offset ε on ln F = ln 2 + ¼ cos(2πt) can accumulate false demand ¼(1 − cos(2πε)) per lap. Full-window integration cancels this particular periodic effect. On a common log ramp of slope 0.2, offset windows differ by 0.2ε per lap. Synchronization, integrated marks, storage precision and any cost of updating them remain extra assumptions. The simple budget of 3.5 total with one protected free unit allows one whole cargo with one dedicated feed and none with two. No general minimum in P7a follows from that illustrative budget.

[Timing and stock tests](relay.txt)

## 3. Reversible interaction at the proposal

Use the store-and-memory solution and a single protected payment block. On an eigenmode of E with eigenvalue e, define a two-state Hamiltonian in units with ħ and interaction strength set to one,

    H(e) = [[√(1−e), √e], [√e, −√(1−e)]].

As H² = I, the propagator is cos(t) I − i sin(t) H. At t = π/2 an initial zero gives the two square-root amplitudes up to a common phase. At π every state returns up to a common sign. The same construction via functions of E acts identically on both sites and does not mix payment blocks. It assumes the relevant memory and store are colocated, that the free motion is factored out or compensated, and that the needed Hamiltonian and duration are available. The calculation describes an engineered time-independent interaction. It gives no microscopic origin for that interaction or its energy supply.

Take an equal superposition of the two extreme eigenmodes in the payment block with the widest range, e = 0.068516 and 0.849069. Contrast is the magnitude of the overlap of their respective auxiliary states. At the midpoint this is √(e₁e₂) + √((1−e₁)(1−e₂)) ≈ 0.61615. At the end it is one. Copying the midpoint basis value into an untouched auxiliary register and continuing the same evolution gives the square of that midpoint contrast, 0.37964. These are two selected control modes, not the original site contrast averaged over the twelve-beat walk. Only an uncommitted proposal is withdrawn. An actual payment or permanent C3 record is never erased.

[Local exchange results](contact.txt)

## 4. What changes during an unfunded interval?

[wait_motion.py](wait_motion.py) uses pulses on beats 1 and 4 and the inherited matter Hamiltonian from [device.py](../paid_echo/device.py). At time 7.7 each pending row has made its fifth request on beat 10, 11 or 12. The original walk skips later unfunded samples and continues free evolution. Since there are no later pulses and no new label on those idle beats, the script removes the subsequent free evolution and verifies the recovered amplitudes against separate walks stopped at each actual request.

Reapply a fraction f of that evolution for the interval from request to 7.7, including the fraction after beat 12. This changes no row norm or input effect. The standard fair grant effect I − B/2 − A/3 stays fixed, where A = W†W. This statement concerns the fair, row-diagonal allocation. A later coherent operation can be sensitive to relative motion. The alternatives compare separate meter and grant experiments. No assumption of simultaneous undisturbed readouts is needed.

Use the [earlier charge meter](../competing_claims/charge.py) with angle π/8. Its positive effect on the left-right basis is (I + sin(π/4) Z)/2 tensored with store identity. Pull it back on pending rows to get M. The conditional probability is tr(Mρ)/tr(Aρ). For any input with nonzero pending probability, the difference between two such conditional readings has extrema given by eigenvalues of A^(−½) ΔM A^(−½). Continuing versus stopping yields 0.113692 to 0.150524. A common phase within each row leaves this meter unchanged. The last output column additionally weights the difference by the pending probability and the earlier illustrative C8 completion factor at 5100. It assumes the same other outcomes in both cases.

C1 speaks of halting with no adjacent possibility. This experiment has positive subunit balances, below the selected one-end threshold. C5 does not impose a discrete phase jump at renewal. C10 includes motion between commitments and P6 charges travel. The inherited calculation has a renewal ledger and a matter propagator, without a self-consistent travel debit during shortage. Continued motion is the baseline implementation. Neither a complete halt nor the feasibility of continued motion at depleted stock has been established from these rules.

[Electrical comparison](wait_motion.txt)

## Reproduce

Use Python 3 with NumPy, SciPy and Matplotlib from this folder in the repository. The surrounding sibling experiments are dependencies. Run with assertions enabled.

```bash
bash verify.sh
python figure.py
```

[verify.sh](verify.sh) reruns the six calculations and compares their text outputs. [figure.py](figure.py) renders [proposal.svg](proposal.svg) and [motion.svg](motion.svg). Basis choices and the last digits of numerical outputs can vary by linear algebra library. The code checks the original matrix constraints, probability bounds and separating inequalities rather than inferring feasibility from an optimizer status. The largest coefficient calculation uses several hundred MB of working memory.
