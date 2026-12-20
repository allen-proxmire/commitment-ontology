# Reversible relational current and stress versus permanent record

19 December 2026. Pinned base `042d986d82477e89e20160db0e4fa0f808a14e86`. Follow-on to [P6 record](../p6_record/P6_RECORD.md), [organized source](../organized_source/ORGANIZED_SOURCE.md), [closed transfer](../closed_transfer/CLOSED_TRANSFER.md), and [transfer algebra](../transfer_algebra/TRANSFER_ALGEBRA.md). Exact scoped desk comparisons; no new rule, no grade or falsifier change.

## 1. What should be tested

P1 compares free stocks by ratio and counts an action quantum per hop. P6 counts positive draws to retained R and sets a field; P7a feeds a relation with free possibility, P7b assigns its directional part, P7c assigns shear to squares, P7e couples a walk's symmetric conserved stress to geometry. P2 does not count retained R as rest energy. P8 permits coherent amplitudes. P9 light draws without engaging. See the [Technical Appendix](../../TECHNICAL_APPENDIX.md). The previous tests showed P+R stock balance is not stress-energy conservation, which-way positive records reduce visibility, and the signed renormalized quantum source cannot universally equal positive R.

The test is whether a single reversible relational mechanism supplies both directional current and signed response, and can be coupled to actual monotonic retention without an invented compensating tensor. Here we use a deliberately chosen ordinary quantum comparator for that question. Organization of possibility need not be a third primitive; its physical amplitude algebra and dynamics must still be obtained. The following is not a derivation of that algebra from possibility.

## 2. One coherent link, two different outputs

Use hbar=1, a single pattern in two orthogonal place states A,B. X,Y,Z are Pauli matrices on this sector, P_A=(I+Z)/2, P_B=(I-Z)/2. At the chosen reference link, H_p=epsilon I-J X with J>0. Introduce a relative phase phi for the hopping matrix element H_AB=-J exp(i phi), H_BA=its conjugate. At phi=0,

    dP_B/dt = i[H_p,P_B] = J Y = partial_phi H_p,
    H_bond = -J X.

For a specified bond-length dependence J(d)=J exp[-alpha(d-1)], d the dimensionless relative length and reference d=1, the generalized force conjugate to d is

    F_d = -partial_d H_p |_(d=1,phi=0) = -alpha J X = alpha H_bond.

This is a strain response (work conjugate to relative length), **not** the full spacetime stress tensor or P7c off-diagonal shear. The phase derivative gives a directed probability current, not directly P7b's shift or physical momentum. Absolute phase on one isolated edge is gauge; these expectation values transform consistently with the state. The interesting complementarity is that both come from the real and imaginary parts of the same coherent hopping expectation. With J=.7, alpha=1:

| Pattern (equal populations) | Directed probability current A->B | Bond energy | Generalized force |
|---|---:|---:|---:|
| (A+B)/sqrt(2) | 0 | -.7 | -.7 |
| (A-B)/sqrt(2) | 0 | +.7 | +.7 |
| (A+iB)/sqrt(2) | +.7 | 0 | 0 |
| (A-iB)/sqrt(2) | -.7 | 0 | 0 |

There is initially the same free stock at each place in all cases. P1's log-ratio current is zero at equal stock; neither the sign of directed pattern current nor the stress follows from equal scalar stocks. An identification of both currents as the same net flow without organization-dependent structure cannot work in this example. This does not disprove P1's separately specified stock current. P7b/c still need a physical coupling translating the observables into spacetime carriers.

An independent ambiguity: taking alpha=0,1,2 gives *identical* H_p and transfer operations at reference length but different mechanical forces (0,-.7,-1.4 for the bonding state). The dependence on strain and the conversion of d to physical length do not follow from the reference amplitude or stock alone. The reference transfer algebra can supply a conditional operational metric (prior note), not the unique metric **response**. The same problem would affect pressure from a volume derivative, and shear from changes to multiple links. Inferring the derivative by simply naming the link a distance would be circular. No actual geometric dynamics or Lorentz invariance is demonstrated.

## 3. Put the receipt stock in the same autonomous Hamiltonian

At each place introduce a two-state stock comparator |f>,|r> with one action quantum q allocated to free or receipt. The receipt occupation r_i=|r><r|, f_i=I-r_i. Initially both stocks are free. The occupation is a *candidate* quantum receipt, not an already retained classical C3 record. Each site retains its own f_i+r_i=1. The pattern population and the stock are distinguishable degrees of freedom, not a proof they are separate physical primitives; no inter-site free-stock hopping or P1 ratio law is implemented. This is a finite, deliberately restrictive test of a joint Hamiltonian. In units q=1,

    H = epsilon I - J X_p + g(P_A X_A + P_B X_B)
    h_A = epsilon P_A - J X_p/2 + g P_A X_A
    h_B = epsilon P_B - J X_p/2 + g P_B X_B.

Here X_p flips pattern location; X_A,X_B flip the corresponding stock allocation. Tensor identities omitted. This same operator couples the coherent pattern to local available stock; it also contains the complete interaction energy instead of adding an external compensation after a measurement. A filled receipt bit can flip back, which is exactly what is being tested (not permitted for actual R). epsilon=4,J=.7,g=.6, so H is strictly positive in this single-pattern sector (verified spectrum [2.7,5.3]); epsilon sets an arbitrary positive pattern excitation offset. Without pattern the chosen coupling vanishes. There is no independent heat bath or gravitational compensator in this test.

Total action amount f_A+f_B+r_A+r_B=2 I is exact at all times, but is in an eight-dimensional stock/pattern system, not an autonomous CO birth or depletion calculation. The explicit Hamiltonian energy current is

    J_E(A->B) = i[h_A,h_B],
    dh_A/dt = -J_E, dh_B/dt = +J_E.

Thus the coupled system has exact local *operator* energy balance in this two-site energy partition, even during receipt interactions. This is the same general commutator identity used for C6 in the organized-source note, now with an explicit joint stock coupling. Time-independence fixes total energy. epsilon I is not a gravitational ground state assumption. The code tracks three initial phase states and integrates the current independently over t=0..10. Global drift < 1e-14 and integrated site residual < 1.1e-12. Free+receipt amount error < 2.5e-15. No conditional-projection source or stress-tensor law is implicated by these identities.

The signed bond force is already independent of positive receipt content. A chosen local energy partition h_A even has minimum eigenvalue -.0356555 while total H on that eigenstate is +4.10468. This latter fact is not an assertion of physical negative-energy density in a quantum field (local partition is nonunique); it illustrates why the positivity of global H and of receipt count cannot fix a local stress sign. The actual continuum signed QFT example remains §5 of the P6 record note. This coupled model does not reproduce the full renormalized stress tensor.

The price: the expectation of receipt occupancy rises AND falls in each of the three trajectories. These are reversible correlations, not true monotonic records. There is no emergent C8 selection.

### Separated-rail control with exactly the same local receipt coupling

Set J=0 (permanently, not switched in time) and prepare (A+B)/sqrt(2) and two free stocks. After factoring out the epsilon phase the marker on branch A is cos(gt)|ff>-i sin(gt)|rf>; on B it is cos(gt)|ff>-i sin(gt)|fr>. The overlap is cos²(gt). Total expected receipt occupation r_A+r_B=sin²(gt), so V=1-mean receipt in this comparison. At gt=pi/2 there is a complete which-way mark; gt=pi restores the initial free stocks and full coherence. Total energy was epsilon throughout. No energy dissipation or commitment occurs merely by entangling the two systems. There is no path-independent positive receipt in this model.

## 4. A structural limit: autonomous finite reversible recording

Even without the example above, let R be any fixed Hermitian putative actual retained-amount operator in a finite-dimensional Hilbert space with autonomous Hamiltonian H. If its expectation must never decrease for *all* initial states, then i[H,R] must be positive semidefinite. But its trace is zero, so i[H,R]=0 and R cannot increase either. More narrowly even if one restricts to record-ready initial states, finite isolated unitary dynamics is recurrent: the state comes arbitrarily close to its initial value at arbitrarily late times (simultaneous approximation of finitely many energy phases). Its bounded continuous expectation cannot have increased monotonically and permanently. A classical cumulative measurement log outside this closed model is not an exception; it adds an irreversible or external store. See [Bocchieri and Loinger, Quantum Recurrence Theorem](https://doi.org/10.1103/PhysRev.107.337) for recurrence prior art.

Scope is essential. This does **not** forbid irreversible CO commitments, infinite reservoirs, place creation, nonunitary instruments, or effective macroscopic irreversibility. It rules out deriving exact irreversible retention solely from a finite closed coherent autonomous Hamiltonian. Commitment is precisely the proposed non-reversible part of CO. Any use of that part must specify which operation occurs, what physical stock it consumes and which energy exchanges it makes. Do not quietly read r occupancy as R, or attach a projection and assume the same conservation theorem still holds on the conditional history.

## 5. A stronger instrument obstruction in the connected graph

Let a site-diagonal readout on an arbitrary finite connected hopping graph have Kraus operators K_r=sum_i k_ri |i><i|, and sum_r |k_ri|²=1. Write v_i=(k_ri)_r, a unit pointer-amplitude vector. Its nonselective adjoint on the fixed pattern Hamiltonian has matrix elements

    (E^dagger(H_p))_ij = (v_i^dagger v_j) (H_p)_ij.

If this instrument is to conserve the *pattern energy expectation for every initial state* (no compensating change in a reservoir or interacting source), E^dagger(H_p)=H_p. Every nonzero hopping element therefore requires v_i^dagger v_j=1, hence v_i=v_j by the equality case of Cauchy-Schwarz. Connectedness forces all pointer amplitudes identical. There is then no which-site information and no dephasing. This is stronger than a Poisson-rate example, but only for the stated site-diagonal readouts and fixed pattern H. For disconnected arms the energy constraint cannot compare the pointers across a gap; the visibility constraint still can. This is related to conservation-law limits on measurement (cf. [Araki and Yanase](https://doi.org/10.1103/PhysRev.120.622)); the short elementwise argument here does not require or assert the full WAY theorem.

Concrete version: for two sites use K_0=sqrt(1-p)I, K_A=sqrt(p)P_A, K_B=sqrt(p)P_B. In both the bonding (+) and antibonding (-) states, the record outcome probabilities at p=.4 are exactly (.6,.2,.2), including the null outcome. Yet the pattern energy changes by +pJ for +, -pJ for -. Visibility after tracing the marker is 1-p. Numerically energy changes are +.28 and -.28. Conditioning or counting a fixed energy per retained mark cannot compensate both opposite changes: the complete local scalar outcome distributions are identical. Any compensating physical sector would need phase-sensitive energy exchange or a different, non-diagonal instrument; it may not merely multiply the actual positive record amount by a constant. The test permits the full coupled Hamiltonian of §3 to conserve energy *prior* to selecting a record. It does not claim that the pattern energy alone must always be conserved when field/stock interactions carry energy. The missing obligation is a physical conserved source that includes those interactions.

Complete positivity and trace preservation were checked, including a Bell-reference marginal. This establishes the ordinary no-signalling property of the specified nonselective local instrument, not of a nonlinear gravitational feedback or a continuum causal cone.

## 6. Can pre-existing correlated stock make the record common to both arms?

Consider two spacelike separated arms, a fixed ready environment possibly entangled across arms, and one conditional operation in the occupied arm only. On branch A the environment operation is a trace-preserving local channel on A and identity elsewhere; branch B is vice versa. Since a remote trace-preserving channel leaves the local marginal unchanged,

    <R_A>_B = <R_A>_ready.

Thus a positive mean local debit on branch A, <R_A>_A - <R_A>_ready > 0, implies distinguishable physical marker states even when they start entangled. This uses no independence assumption between local stocks. If the record states are identical, the increase is zero. If the initial actual stocks already have a fixed retained amount, the conclusion is the same.

Quantitatively in the bounded, pure full-marker, controlled-unitary comparator, let the spectrum of R_A lie within an interval of width C (e.g. the finite eligible action stock per region; not an asserted universal CO bound). For branch marker states |e_A>,|e_B>,

    |Delta <R_A>| <= C D,
    D = sqrt(1-|<e_A|e_B>|²),  visibility V = |<e_A|e_B>|,
    V <= sqrt(1-(Delta <R_A>/C)²).

The first inequality follows by shifting R_A by its minimum and rescaling to an effect between 0 and I, whose expectation difference is bounded by trace distance. With mixed marker states one can purify the initial environment and include all unitary ancillas, but do not identify reduced-marker fidelity with actual visibility without specifying the dilations. No bound using C follows for unbounded R_A.

Check initially correlated stocks sqrt(1-w)|ff>+sqrt(w)|rr>, branch-local flips X_A vs X_B. Visibility =2 sqrt(w(1-w)); the local mean receipt increase on the acting branch is 1-2w, while remote change is zero. At w=.1 visibility=.6, increase=.8, bound saturated; at w=.5 visibility=1 and increase=0. These are reversible controls, not monotonic conversions on already-recorded configurations. Actual local irreversible positive debit does not improve this distinguishability result under the stated assumptions.

This rules out the tempting immediate repair: a shared initial entangled environment alone cannot turn a strictly local occupied-arm positive debit into a perfectly common record. It does not rule out payments triggered by common causal preparation/recombination, interactions extending to both arms, sufficiently small distinguishability, or a coherent mode/relational response which does not already leave an actual local record. Such alternatives would require a specified account of where and when stock actually converts and how P6's local draw relates to the source. It does not prescribe a physical smearing length or change the existing C8 light-only count criterion.

## 7. Cascade and geometry assessment

| Constraint | Finding in the one comparator family |
|---|---|
| Coherent directed current and signed bond response | Both from one coherent transfer, with distinct real/imaginary phase quadratures; not uniquely derived from P1 |
| Same coupling exchanges local stock and carries conserved full Hamiltonian energy | Yes (reversible occupation, exact operator continuity) |
| Real monotonic retained action | Fails for finite autonomous reversible model |
| Site-sensitive energy-neutral irreversible record on connected pattern | Cannot be diagonal and leave H_p invariant for all states; signs of needed exchange differ even for identical record distributions |
| Common positive local receipt and full interference | Incompatible for strictly branch-local occupied-arm operations, even with shared initial stock correlations |
| No-signalling | Nonselective local instrument passes; coupled classical source not proved |
| Full renormalized stress, pathwise conservation through selection | Not obtained; signed generalized forces and local mean energy operators are not full spacetime tensors |
| Emergent geometry | Reference link and arbitrary response J(d) supplied; same transfer can have different strain response, graph/clock/invariant volume unresolved |

There is a genuine partial cascade *within an independently imported Hamiltonian comparator*: one link yields directional and mechanical response and a stock coupling retains total energy during coherent exchange. It is not evidence that this particular Hamiltonian is forced or real in CO. It does not implement P1's independent ratio-flow law or P6's actual 2δE rate; it cannot satisfy exact retention without further physics. No new rule passes the admission gate.

**Recommendation:** stop trying to manufacture permanent records out of reversible motion alone. To use the primitive commitment as the irreversible operation, specify the smallest local commitment instrument that can change both stock allocation and phase-sensitive interacting energy, including its own incoming/outgoing physical carriers and actual outcome. Derive, rather than assign, its conditional source and the required signed energy exchange for the bonding/antibonding case in §5. Test the same operation in separated rails (§6), including an explicit record-free reversible transit comparator and an actual causal site of debit. A common-mode debit must not be called an occupied-arm-local receipt without passing the local marginal test. Continue the geometry route only if the same operational coupling also fixes how a physical relation responds to deformation; the arbitrary J(d) derivative demonstrates the missing information. Compare with the current C3/C8/C10 constraints before proposing any change to P6; if the exact local permanent draw is untenable, record that as a possible revision of a candidate rule, not a new primitive, and keep its existing light-gravity motivation and tests explicit.

Reproduce: `OPENBLAS_NUM_THREADS=1 python stress_checks.py` (Python 3, NumPy, SciPy). [Output](results.txt). All assertions passed; analytic claims concern the explicitly specified models, not empirical verification or a microscopic CO simulation. No full source tensor or spacetime reconstruction is claimed.
