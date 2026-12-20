# Energy-resolved commitment instrument: what an irreversible local transition would require

20 December 2026. Pinned base `94504faa76c7646231d48881f4360247b1bd4002`. Follow-up to [relational stress](../relational_stress/RELATIONAL_STRESS.md), [P6 retention](../p6_record/P6_RECORD.md), [C8 forward](../c8_forward/C8_FORWARD.md), and [engagement residual](../engagement_residual/ENGAGEMENT_RESIDUAL.md). Conditional desk comparison, not a new CO instrument, rule, grade or falsifier.

## 1. The target and the scope

The last investigation found that the same scalar record probabilities can accompany opposite changes in the energy of a coherent hopping pattern. Its closed reversible Hamiltonian conserves energy including interactions, but cannot generate permanent monotonic records. A local scalar conversion from R to energy cannot supply the missing phase-dependent exchange.

Use the primitive commitment as the stipulated irreversible operation this time. Ask whether an explicit quantum instrument can (i) conserve the action ledger and the joint physical energy, (ii) select an actual local terminal record, (iii) retain position information, (iv) work on entangled inputs without signalling, and (v) give the required gravitational source. Do not add a fictitious tensor solely to cancel a residual.

[Technical Appendix](../../TECHNICAL_APPENDIX.md): C1 engages a quantum of available possibility and releases what remains after C3, C3 retains δħ per repeat, C8 restricts engagement to a sufficiently broad eligible contact whose own electromagnetic hand-ons reach N and assigns its final update, C10 distinguishes unresolved renewals from which-way engagement. P6 and P9 also require light's *ongoing* draw without engagement. The following finite model applies to one externally supplied eligible completion in a compact interaction region, not every renewal, free photon passage, C8 first-passage process, or physical place at arbitrary separation. Taking δħ as one completed event's debit is a C3-sized comparison, not a newly asserted engagement debit rule. The detector's internal energy carrier is deliberately supplied, not derived from possibility.

## 2. Explicit resonant transfer instead of an assigned compensating energy

Set hbar=1. A two-place pattern in one small interaction region has ready Hamiltonian H_p=epsilon I-J X, J>0. Its bonding and antibonding states |s>, X|s>=s|s> (s=+1,-1), have energies epsilon-sJ. A spent/terminal capture sector has two local, energetically degenerate configurations |A>,|B>, with energy epsilon. A physical energy reservoir has ladder levels |n>, energy nJ, n=0,...,L+1. The choice of equally spaced resonant levels and degenerate terminal states is explicit; it is not a consequence of C1, C3 or the gravitational carrier rules.

For every eligible pair (s,n) with 0<=n-s<=L+1, define the coherent transfer

    W |ready;s,n> = |terminal;s,n-s>.

The terminal |s> is the same +/- linear combination of A,B, now in the degenerate sector. Each pair has exactly the same energy before and after:

    epsilon-s J+n J = epsilon+(n-s)J.

This supplies the energy exchange without assigning it to the retained amount: the pattern gains sJ, reservoir loses sJ. W is a partial isometry on the full ready space with W†W=Q, the projection onto eligible pairs. On the ready-plus-terminal direct sum, the block operator swapping each eligible pair and acting as identity on its orthogonal complement is a unitary commuting with the bare joint Hamiltonian. A Hermitian sum of resonant pair flip terms could realize the swaps with suitable interaction/exposure. This is a comparison of energy-preserving operation matrices: a continuous-time spatial scattering, recoil, switching controller, trigger/lapse and stress tensor have not been modeled. The finite reversible swap alone does not create a permanent record.

Let Pi_A,Pi_B project onto the terminal A,B sectors (identity on reservoir), and use the three Kraus operators from the ready sector:

    M_A = Pi_A W
    M_B = Pi_B W
    M_0 = I-Q       (returns to ready, no positive completion).

The final step is stipulated commitment, not a reversible occupation: an actual success outcome r=A or B writes an irreversible classical record and removes the ready configuration from availability. One may represent the classical outcome as an orthogonal terminal flag with degenerate energy. In this comparator the flag energy is already included in the prescribed terminal energy; no energetic cost is assigned to R. The separate action ledger, if an eligible renewal-sized commitment starts with free stock P>=hbar, holds hbar, releases (1-δ)hbar and retains δhbar, increments n once, and makes P+R unchanged. The null outcome leaves the amount and count unchanged. One-use terminal flag prevents a reverse transition *by stipulation of the irreversible instrument*. No resource for subsequent renewals, shared stock arbitration, P2 capacity test or physical origin of this irreversibility is derived. This is exactly the missing primitive operation being tested mathematically.

All maps satisfy completeness:

    M_0†M_0+M_A†M_A+M_B†M_B=I.

Since Pi_A and Pi_B commute with the terminal H_out, for each success H_out M_r=M_r H_in; H_in M_0=M_0 H_in. Every sharp total-energy input therefore stays in that same energy eigenspace even in a selected nonzero-probability outcome. Every total-energy spectral weight is preserved nonselectively for arbitrary inputs. Energy conservation here is stronger than keeping only the mean, but confined to the complete prepared interaction region and its energy ledger. It says nothing about spatial energy flux inside the region at a local point, momentum/recoil or the stress tensor of a propagating carrier.

At epsilon=4, J=.7 and reservoir n=4 (energy 2.8), both sharp input energies yield equal A/B probabilities .5. The low-energy bonding pattern gains .7, the reservoir loses .7 and total remains 6.1. The high-energy antibonding pattern loses .7, reservoir gains .7 and total remains 7.5. Action debit identical. These are chosen normalized model parameters, not predicted particle energies. [Code](instrument_checks.py) verifies the swap, Kraus completeness and energy-intertwining matrices exactly up to roundoff.

## 3. The cascade is limited by the energy reference

The resonant shifts retain a physical distinction between the two input energies. To quantify its impact on site resolution, prepare the reservoir in a normalized state |b>=sum_n b_n|n>, supported on n=1,...,L (all input pairs eligible). Write |b_down> and |b_up> for its translations by -1 and +1 respectively. For input c_+|+>+c_-|-> the coherent transferred state is

    c_+|+>_out |b_down> + c_-|->_out |b_up>.

The overlap eta=<b_down|b_up> (real in the examples) multiplies the off-diagonal in the input energy basis. Equivalently, for real eta, the two effects on the input site qubit are

    E_A=(I+eta Z)/2, E_B=(I-eta Z)/2.

The probability of correctly labeling a prepared site A or B is (1+eta)/2. Hence an exact resonant reservoir in one energy eigenstate gives eta=0: no information whatever about the original site, despite fully conserving energy and producing a definite terminal A/B record. This is a change from the ideal site Lüders instrument, not simply additional energetic bookkeeping. Coherence in the **energy reference**, with relative phases aligned to the interaction, restores some of that site information. A diagonal mixture with exactly the same energy probabilities does not. For L=8 the uniform coherent reference gives 87.5% correct, and its dephased counterpart 50%; the energy populations in the complete incoming state are identical.

For b real uniform over L levels, eta=max(0,1-2/L). Optimize |eta| over all vectors with that finite support: eta is the quadratic form of the step-two shift; after choosing phases to make the overlap real, its Hermitian part is half the adjacency of two disconnected parity chains. The longest parity chain has m=ceil(L/2) sites. Its maximal eigenvalue is cos(pi/(m+1)), with normalized sine components along that chain. Thus the maximal correct-site probability within this precisely specified shift family is

    [1+cos(pi/(ceil(L/2)+1))]/2.

| L (available interior levels) | uniform coherent reference | optimized coherent reference |
|---:|---:|---:|
| 1 | .500000 | .500000 |
| 3 | .666667 | .750000 |
| 8 | .875000 | .904508 |
| 31 | .967742 | .991487 |
| 101 | .990099 | .999088 |

Exact site readout does not result at finite L. These numerical accuracies are not bounds on *all* CO detectors, estimates of C8's N, or measured reference capacities. They are exact consequences of the supplied ladder mechanism; a more general measurement can have different accuracy/resource costs. Repeated uses additionally change the reservoir; sustained one-sign transfers reach its boundary, so a freely reusable reference with a fixed coherent state has not been shown.

### 3a. General stationary-apparatus constraint

Suppose a local quantum instrument has an energy-conserving dilation, a ready apparatus state commuting with its Hamiltonian, and record projectors commuting with the outgoing apparatus/total Hamiltonian (stationary readout). Then the joint effect for each record commutes with the total incoming Hamiltonian. Taking its partial expectation in a stationary ready apparatus yields a system effect commuting with the incoming system Hamiltonian. Proof: conjugate by the product energy translations; the joint effect and apparatus state are invariant, and use cyclicity of the apparatus partial trace. This holds for a specified energy-preserving isometry between sectors as well as a unitary within one sector. In the link example a site projector does not commute with H_p for J nonzero; the stationarity assumptions cannot give an exact site measurement. The result is a restricted conservation-law measurement constraint, related to the Wigner-Araki-Yanase setting; see [Ozawa, Conservation laws, uncertainty relations, and quantum limits of measurements](https://doi.org/10.1103/PhysRevLett.88.050402).

A coherent reference relaxes the stationarity premise; it is a physical resource, not extra free scalar probability. A nonstationary/interacting pointer or end-state energy law could also relax a premise, but must enter the complete ledger. No absolute clock is implied by a relative phase reference; supplying the latter does not derive CO's count-based time. No new universal coherence postulate is admitted. Crucially, C8's broad line and threshold N do not specify the reference state or determine the effects computed here.

## 4. Actual source versus selected expected energy: a precise remaining failure

Even a sector-exact energy-preserving instrument does not conserve the *conditional expectation* of energy for arbitrary input states. For any of our r,

    M_r† H_after M_r = H_in E_r^joint,
    <H_after>_r = Tr(H_in E_r^joint rho)/Tr(E_r^joint rho),

with E_r^joint=M_r†M_r commuting with H_in. The selection can reweight energy sectors without creating energy eigenvalues. It is the classical conditioning of a conserved energy distribution, not an exchange across the boundary. If this conditional expected value were the actual physical source and changed during an isolated operation with no flux, even the integrated continuity equation would fail.

Example: input site A, ladder ready state with weights (.1,.4,.5) at n=(1,3,5) (real coherent amplitudes), epsilon=4,J=.7. Initial joint energy expectation 6.66.

| terminal record | probability | conditional total energy | change from incoming expectation |
|---|---:|---:|---:|
| A | .823606798 | 6.545023960 | -.114976040 |
| B | .176393202 | 7.196840689 | +.536840689 |

Nonselective total energy expectation remains 6.66 and every spectral weight is preserved. For initial sharp total energy the conditional shift is exactly zero, as in §2. There is no contradiction with ordinary quantum conservation. Neither this result nor an energy eigenstate restriction supplies a classical pathwise gravitational source on arbitrary incoming states. If CO uses a field conditioned on actual engagements, deciding which physical degrees of freedom determine the source *before* the engagement remains necessary. No hidden conserved energy value across superposed sectors is inferred here.

The energy-dependent probability of an outcome cannot generally be removed while retaining all informative outcomes. For mixtures of two total-energy eigenspaces of different energy and outcome probability, conditional reweighting changes their mean even when both components separately conserve sharp energy. A universal conditional-mean conservation requirement is strictly stronger than the operator intertwiners. Additional physics, not a scalar receipt payment, would have to justify such a source.

### Null completion

At n=0 a bonding state cannot supply the one-step downward reservoir transition. Input A at n=0 has equal bonding and antibonding components. The eligible operation gives null with probability .5, A and B success each .25. The conditional total energy is 3.3 for null and 4.7 for either success, whereas incoming mean is 4.0. The null branch writes no positive action receipt by construction. Hence even a null eligibility decision can change the inferred energy of the remaining pattern. Treating an observed absence as physical source selection versus actual unobserved noncompletion must be distinguished (the earlier C8 forward result). An observer who learns a null may require a physical record, which this ideal null flag and action ledger do not model microscopically. Adding ordinary CP outcome selection does not derive C8 or solve the previous separated-source residual.

The full nonselective operation is linear and trace-preserving, and the code checks an entangled Bell reference's unchanged remote marginal. This is the usual no-signalling property of the given local quantum operation on the compact region, not a proof that a readable classical feedback field respecting C8/P7e is causal or conserved.

## 5. Separated rails, free transit and the price of postponing the draw

The above site qubit is a compact interacting link in an apparatus. Applying W to macroscopically separated rail states would not be the same local interaction. A record-free reversible transit comparator leaves identical records during separated propagation and can have unit visibility (the actual record is produced at a common causal recombination/capture site). But this **violates literal positive local P6/P9 retention in transit**: free light must draw and leave R at the places it passes, with no engagement. It cannot simply be declared a valid P6 implementation because the terminal record conserves energy. If each separated rail locally retained an additional actual record, the local-marginal/visibility obstruction from the preceding note still applies, even for initially correlated stock.

One exact cost calculation for a proposed deferred payment: a photon of E=hbar*omega travelling in the specified flat comparator for t draws 2δEt. Advancing by m full optical periods leaves the same endpoint phase and energy, but gives additional draw

    Delta R = 4 pi m δ hbar.

For durations one, two or ten cycles the integral in units δhbar is 12.5664, 25.1327, 125.664 respectively. A single C3-sized debit δhbar at absorption cannot match all histories; even an arbitrary function of *only identical final local input states* cannot distinguish them. A supplied causal time-of-flight or physical history memory could distinguish the events; nothing proves all detectors have identical full input states. The comparison assumes events with identical full accessible input and no residual history rather than assuming the actual universe is reset. If an elapsed count or other physical accumulation is needed, its effect on coherence and actual local stock/field must be tested. The phase alone is insufficient. Even an event-weighted history ledger would not supply the local gravitational source during propagation or distribution of R along the path. The choice to replace local positive retention by a distinct ongoing reversible draw/source and terminal retention would therefore be a material *candidate rule revision*, not a re-description of the current wording. Do not make this edit by implication.

## 6. Geometry constraint, not a reconstruction

The resonant relation is sensitive to deformation of the energy gap. Write reservoir spacing Omega(d) and pattern half splitting J(d), equal at reference d0. In the same single-step transfer the exact energy intertwiner defect is |Omega-J| for eligible normalized energy basis states. For J=.7 and Omega=.72 or .8 the defects are .02 or .1. The same transfer is resonant under physical deformation only if both spacing functions match (or new channels/controller account for the difference). If they match for all d, their derivatives match too. This supplies a constraint between responses in the chosen model, but does not determine J(d), the emergent length d, momentum stress, or an invariant geometry. It reinforces the missing response law found in the relational-stress note. No broadening or compensator is fitted to restore resonance.

## 7. Cascade assessment and decision

| Requirement | Finding |
|---|---|
| Phase-dependent energy exchange and C3-sized positive debit | Compatible in supplied resonant terminal instrument; action and energy are distinct ledgers |
| Actual absorbing outcome | Stipulated operation; no derivation of unique outcomes, readiness or terminal irreversibility |
| Energy conservation | Exact sharp joint-energy sector and nonselective spectral weights; local spatial flux and per-history conditional source not established |
| Site Lüders probabilities | Not automatic: stationary reservoir blind in comparator, coherent gap reference needed; finite-resource error quantified |
| C1/C3/C8/C10 | Debit and eligibility comparison only; C8 breadth, electromagnetic distinct hand-ons, N and timing missing, renewals not identified with which-way reads |
| Free pattern interference | Record-free transit passes; strict local positive P6 transit record unchanged and not satisfied by terminal operation |
| Causal source/no signalling | Nonselective ordinary local CP passes, conditional source and actual gravitational feedback open |
| Emergent geometry | Resonance imposes consistency between gap responses, no geometric dynamics derived |

This is a limited constructive step (energy compensation can be real and phase-sensitive, not assigned from a receipt number) and several independent restrictions. No new rule qualifies under the cascade criterion. Nothing here derives the coherent reservoir or the instrument from CO's two primitives.

**Recommendation and stop on proxy instruments:** The repeated tests of local actual retention now isolate the highest-value rule-level decision rather than justify another unmotivated detector. Audit P6/P9 and the P7 sourcing derivation under two explicitly separated readings: (A) the literal positive local irreversible draw in transit; (B) a reversible, signed organization-dependent stress response in transit, with actual monotonic retention only at specified commitments. B is a prospective comparison, not current CO. Work through which of the existing P6-based results really depend on actual retained stock (P1 static influx, Newton/G normalization, turning/travel factor, light's active scalar, pressure/radiation, CMB ISW and gravitational feedback), and whether replacing a rate ledger by an independently derived signed reversible response changes their predictions or breaks the stock/cosmology calculation. Do not keep agreements by relabeling P6's draw or inserting the GR tensor gratuitously. If no physical relationship earns multiple independent constraints, register the precise failed/underdetermined link while preserving the grading. Keep C8's actual distinct-quantum count gate and local conserved conditional source open. Only after identifying the physical transfer/source coupling return to geometric reconstruction; the reference energy and gap-response ambiguity are not a solution to the lattice rest frame or time.

Reproduction: `OPENBLAS_NUM_THREADS=1 python instrument_checks.py` (NumPy, SciPy); [saved output](results.txt). All assertions passed. Finite nonrelativistic algebraic model, no empirical data, QED scattering simulation, broad-opening count, metric or physical gravitational source calculation.
