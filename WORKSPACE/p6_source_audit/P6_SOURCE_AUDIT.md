# P6 source audit: reversible stress, irreversible retention and what survives

20 December 2026. Pinned base `c33ea68616b10793e7f038db7ce646bbb80bee25`. Follow-up to [P6 record tests](../p6_record/P6_RECORD.md), [relational stress](../relational_stress/RELATIONAL_STRESS.md) and [commitment instrument](../commitment_instrument/COMMITMENT_INSTRUMENT.md). **No new rule, regrade or registered falsifier; no change to the core.** Desk consistency checks, not a physical field simulation or cosmological fit.

## 1. The question is already recorded in CO

[CO paper §10](../../CO_PAPER.md) and [philosophy §6](../../CO_PHILOSOPHY_PAPER.md) explicitly flag the local sign problem and a temporary signed hold with record only at renewals. The [gravity record](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_record.md), 8–10 Nov (pressure and where the draws go), 1 Dec ("Light's pull as a hold with no record"), tested this distinction already: stationary nongravitational wholes can match the total trace draw to their energy, yet local interior balance and gravity-bound bodies are unsolved. The updated P7e and P7f also distinguish a field's dynamics from P1's static stock balance. The present audit takes these actual results and their grades seriously; the idea of a signed hold is not new here.

Separate three roles that are presently tied in P6:
- **D**, actual rate of conversion of possibility into nondecreasing R (units action/time/volume);
- **A**, the lapse/acceleration source projection of stress-energy (energy/volume);
- **T**, the full local tensor coupled to geometry, including momentum and spatial stress.

Reading A (literal): in the specified local static frame/light transit reading, D=δ(ρ+S), with S the trace of stress, using one lapse N for coordinate-time conversion; every draw becomes retained R at the places, P6/P9. Source and stock withdrawal are the same draw. C3 fixes δħ per repeat; P7e does not derive the irreversible destination of the other draws.

Reading B (comparison only): reversible organization supplies a *signed* source proportional to ρ+S as a projection of a conserved full tensor, while actual nonnegative retention is associated with specified commitments (keep C3 and C7's first/forced records; no extra positive passing debit in the ideal light transit case). Do not call this existing P6. A source-to-hold law, its relation to actual stocks, field carriers, and classical source in a single quantum history remain required. Neither reading permits dropping light's gravity. The audit asks which existing agreements survive and at what cost, not whether a second independent coefficient or extra primitive should be adopted.

## 2. What the pressure factor actually is (existing match)

With signature (-,+,+,+), energy density ρ in an observer's orthonormal frame, spatial stress trace S, and invariant trace T^μ_μ=-ρ+S, the active projection is ρ+S. For on-shell free particles of E=γmc², a particle's volume-integrated stress trace p·v=E v²/c². The trace magnitude equals mc²/γ=E-S. Therefore

    turning = ρ-S, travel = S,
    ρ+S = turning+2 travel.

The renewal-sized C3 debit times the C10 count rate supplies δ mc²/γ per free particle per coordinate time in flat space; it does not supply δ(ρ+S) for a moving particle. At v=.6c, normalized mc²=1, E=1.25, S=.45, trace=.8, active=1.7. Null radiation has trace zero and active 2E. This is an identity about an ordinary kinetic stress tensor, and the factor two in P6 was chosen to match the active projection (gravity record, 8–10 Nov). It does not derive physical irreversible loss of substrate or a full tensor from hops. Field stresses are not all positive momentum fluxes; interacting dressed constituents cannot be counted twice.

The static relativistic lapse equation for a static solution with zero shift/extrinsic curvature is, in energy-density units,

    D_i D^i N = N [4πG(ρ+S)/c^4 - Λ] .

The local proper-time/volume rate becomes N times that rate per coordinate time and proper spatial volume (multiply by sqrt(gamma) for coordinate volume). It must not be counted twice. This projection is not the Hamiltonian constraint's ρ term. P7e's full-tensor variation under the chosen continuum assumptions would reproduce both projections from one tensor. It does not decide how much actual R is written. In a genuinely closed generally covariant matter action, varying the metric supplies a stress tensor and its divergence vanishes on the field equations; this is a conditional continuum route already invoked by P7e, not a derivation of the action, of gravity's classical outcome-conditioned source or of microscopic transport.

## 3. A classical local sign test stronger than a negative vacuum subtraction

The prior record describes a box of light with heavy walls. Check a thin spherical membrane of radius R0, supporting isotropic radiation of total energy E, negligible gravitational self-binding (leading order in G). Volume V=4πR0³/3, surface area A_s=4πR0². Interior pressure p=E/(3V). Static membrane requires tangential surface pressure p_s=-p R0/2, hence

    integral S_rad dV = E,
    integral S_wall dV = 2 p_s A_s = -E.

This is a complete flat static mechanical stress comparison, not just a chosen negative correction: the spatial tensor can be written

    T_ij = p δ_ij Θ(R0-r) + p_s (δ_ij-n_i n_j) δ(r-R0).

Its divergence at the surface is (-p-2p_s/R0)n_j δ(r-R0)=0. The shell's proper surface energy σ=W/A_s is positive. Requiring σ>=|p_s| (dominant energy condition for the shell) only requires W>=E/2. Thus W=.75E is allowed by that condition, and gives negative surface active density (W-E)/A_s=-.25E/A_s despite all energy densities positive. This is an ideal static thin shell, not a demonstrated stable material construction; weak self-gravity corrections can be small relative to the chosen finite sign margin. Negative local active projection is not negative total mass or a violation of the dominant energy condition. Prior art on the compensation of radiation by container tension: [Misner and Putnam, Active Gravitational Mass](https://doi.org/10.1103/PhysRev.116.1045); cf. [Giulini, Laue's theorem revisited](https://arxiv.org/abs/1808.09320). The specific DEC margin, radial profile and clip test are calculations here.

| W/E | wall active/E | whole active/E | excess if local negative active is clipped to zero |
|---:|---:|---:|---:|
| .50 | -.50 | 1.50 | 33.33% |
| .75 | -.25 | 1.75 | 14.29% |
| 1.00 | 0 | 2.00 | 0 |
| 2.00 | 1.00 | 3.00 | 0 |

The literal equality of a local nonnegative R-rate to δ(ρ+S) fails here even absent vacuum subtraction, interferometry or collapse. It is a conditional inconsistency of the pointwise active-draw reading made explicit in P6; coarse graining an entire closed body could preserve positivity and total energy but not its interior stress source. The older box statement that wall tension only lowers a positive draw assumes W>=E; this is not forced by pressure balance or the dominant energy condition. The model does not claim real containers typically have W<E. No added physical background or arbitrary source clipping is justified.

### 3a. Best-case renewal-only external agreement does not imply local balance

For a conserved, stationary localized flat-space tensor, integrating ∂_i(x^k T^{ij}) over space gives integral T^{kj}=0 with no boundary flux. Thus integral (ρ+S)=integral (ρ-S)=E_total. **If** massive constituents' C3 renewals account for the full trace, and other fields are traceless, the integrated static renewal-only rate equals the active source monopole: the 1 Dec record's positive result. The trace of a realistic membrane is a property of all its stress carriers; there is no proof C3 counts it in general, especially for massive binding fields and nuclear stress.

In the best-case ideal trace reading of the shell, radiation has no debit, wall trace = W+E. Both source and debit total 1.75E for W=.75E. Yet they are distributed completely differently. The leading static inward acceleration from the signed metric source, normalized by GE/(c²R0²), has magnitude 2r/R0 inside, because the radiation sources and the shell gives no field inside. The ideal trace sink shell produces zero inside. Outside both have magnitude (1+W/E)(R0/r)². At r=.5R0: -1 versus 0; at r=2R0 both -.4375. No multipole/field prescription has been chosen to make the local mismatch disappear.

P1 static balance from Appendix §2 uses

    κ L ln P_free = D_i                 (per-site actual retained amount rate).

With other stocks static and no other net boundary currents, conservation fixes this equation, not merely its integral. If P_free is also identified with the same local lapse/stretch profile that obeys the active source equation, reading B requires κ L ln P_free=δ A_i in the same normalization. For both equations to hold locally, D_i=δ A_i. Matching a total monopole is insufficient. If a separate reversible exchange makes up the difference, its additional **net inflow** must be D_i-δ A_i (outward divergence has the opposite sign), with explicitly accounted stocks/flux and boundary behavior. A reversible local hold that is time-independent cannot itself constitute a continuing net withdrawal. Another possibility is that the geometric hold accessible to a commitment does not equal the stock gradient driving P1, a material untying of P3/P4/clock/route calibration, not just a renamed source. No such law is derived here.

The code independently verifies this on a twelve-node ring: mean-subtracted active and trace distributions with the same total 1.75 give different log-stock profiles (max difference 1.222222 in arbitrary units; local residual norm 1.632993). Mean subtraction is just the static contrast comparator (the existing dark_matter finite-web note): neither positive total sink is sustainable as an exact closed-graph steady solution. The ring is not a spherical gravity simulation. This makes clear why B cannot preserve the entire current Appendix §2 derivation by substituting a signed hold.

## 4. Gravity-bound bodies, moving matter and Newton/G normalization

For static weakly self-gravitating pressure-supported matter, the existing 1 Dec record's first-binding-order result can be recovered cleanly. Let M0 denote rest energy (in this paragraph), K Newtonian kinetic energy, W<0 gravitational potential energy, 2K+W=0, and N≈1+Φ/c². The leading lapse-weighting integral of rest density times Φ/c² is 2W. Ignore higher binding order. The active lapse integral is

    M0+3K+2W = M0+K+W,
    renewal-only weighted trace = M0-K+2W,
    renewal deficit = 2W.

Thus even the exterior monopole no longer matches if only C3 trace retention drives the static inflow. Numerical control M0=100,W=-.1,K=.05: active 99.95, weighted trace 99.75. Omitting the lapse from the trace count happens to restore the first binding-order number, but would make counting against the remote time contradict C3/C2/C10's fixed per-local-repeat record. Higher-order, relativistically compact stars/nuclear stress are outside this weak virial test. The record already flagged this shortfall, not a new experimental discrepancy claimed here.

For cold weak dust at rest, δ(ρ+S)=δρ, exactly the C3 draw to leading order. Thus the measured static G matching in Appendix §2,

    G=δ c^4 ℓ/(4πκ)=δ c^3 ℓ²/(4π hbar),   κ=hbar/τ,

can be retained as a *shared cold static calibration* if the same chosen stiffness/coupling continues to give the same lapse response. It is not forced once the metric response is distinct from actual loss; if the coupling is independently normalized, data now identify its relative strength, not δ automatically. No new coupling is proposed. Even fixing the cold calibration cannot restore local equality in §3 or the virial flux in this section. Treat the formula's footing as conditional, not a standalone derivation from the primitives.

The lattice tests in the prediction map depend directly on ℓ and the assumed rest-frame step; the conversion of those bounds into δ, the δ<=1 lower limit on ℓ and thus the photon ceiling upper bound/neutrino floor use the G calibration. If split sourcing loses that relation, those δ-bound/floor conclusions must be rederived; the pure dispersion/threshold calculation at specified ℓ need not change. Do not silently maintain the same numerical tests under a revised interpretation. The black-hole ledger δMc²/hbar and 2π r_s/ℓ per tick likewise uses the same normalization and continued static sink. Horizon temperature/propagation tests at a given GR field do not derive continued renewal inside a hole, the entropy/count calibration, or river motion as actual stock flow. The existing hole note already marks those open.

## 5. Radiation and cosmology: two different equations must stay separate

Use ρ as **energy** density here (the core's Friedmann display uses mass-density units or c=1). In a flat homogeneous fluid comparison with p=wρ and no energy exchange, the usual fluid continuity gives ρ proportional to a^[-3(1+w)]. A shell acceleration law

    a_ddot/a = -(4πG/3c²) b ρ + Λc²/3

integrates using continuity to

    H² = (8πG/3c²) [b/(1+3w)] ρ + Λc²/3 - k/a²

for constant w not equal to -1/3. These follow by integrating 2 a_dot a_ddot and differentiating ρa²; the curvature integration constant is independent. The Hamiltonian constraint of GR has ρ, not ρ+3p; the latter belongs in the acceleration equation. Standard background context: [Carroll, Lecture Notes on GR, §8](https://ned.ipac.caltech.edu/level5/March01/Carroll3/Carroll8.html). This derivation assumes conventional FLRW fluid continuity and an acceleration source, not an independently derived dynamical CO shell.

| fluid | full active b=1+3w | energy-only b=1 | trace-only b=1-3w |
|---|---:|---:|---:|
| dust | Friedmann coefficient 1 | 1 | 1 |
| radiation | 1 | 1/2 | 0 |

The missing half for the energy-only source was already registered 4 Nov and fixed by the chosen pressure weight. Removing light's gravitational pull (trace-only case for radiation) yields no radiation acceleration source and no radiation term from this integration; it is NOT reading B, which retains the full tensor. Nor should one put the factor 2 directly into the Hamiltonian constraint. B can preserve the background, radiation redshift, pressure and perturbation source *conditional on* the same conserved T, P7e metric dynamics, and normalization. It has not obtained them from an irreversible stock ledger. The 1 Dec F16 result in the gravity record is an important independent check: suppressing free light from H after last scattering changes the background significantly and the early ISW setting. That desk comparison used approximate background/ISW reasoning, not a full CMB Boltzmann fit. B must keep the photon tensor in the metric evolution regardless of its actual positive R-rate. There is no new fitted cosmological parameter or CMB prediction here.

### 5a. New global stock budget check with the chosen birth law

The finite-web zero-mode obstruction is already in dark_matter.md. Extend that bookkeeping to the post-epoch expanding web (not the first epoch's forced commitments). Consider a finite homogeneous whole web or comoving periodic region with no net exchange of action over its boundary, fixed volume ℓ³ per place, birth share P_b and N_place proportional to a³; the chosen rule gives N_place_dot=3HN_place. Let Q=sum of total remaining possibility at its places (including held/transit under the prescribed global count, not accumulated R), and let R_tot be total retained record. Exact current conservation row:

    Q_dot=P_b N_place_dot - R_tot_dot.

For initial mean Q/N_place=P_b, define dimensionless mean stock deficit d=(P_b-Q/N_place)/hbar. Then

    d_dot+3Hd = R_tot_dot/(hbar N_place),
    N_place hbar d=R_tot-R_tot,initial.

The births add exactly P_b per place: they dilute a cumulative deficit but do not cancel the net conversion into record. An exact mean Q/N_place=P_b maintained at all times would imply R_tot_dot=0. This is NOT a claim the local far vacuum P_infty cannot approximately equal P_b; a deficit can concentrate near sinks, and the mean can be near P_b thanks to dilution. It is a condition on the exact global homogeneous ledger. In particular a global static contrast P_infty boundary should not be mistaken for a global unlimited free-stock reservoir.

Assume for a quantitative comparison only the current static G formula and flat single-fluid Friedmann relation, and a homogeneous literal debit D=δ b ρ, b=1+3w (trace-only ideal count b=1-3w for dust or free radiation in the alternate reading; no forced births). Then

    d_dot + 3Hd = δ b ρ ℓ³/hbar = (3/2) b τ H².

Define x=ln(a/a0), H0τ=h0, m=3(1+w)/2. With d(0)=0, the exact solution is

    d(x) = [3 b h0 / (2(3-m))] (exp(-m x)-exp(-3x)),

or its continuous limit when m=3. For dust b=1, its peak is .25 H0τ; for literal radiation b=2, peak (4/9)H0τ; for record-free radiation, zero. The analytic and independent integrated solutions agree, and the code verifies the **total** accumulated record (not just average) against the birth/debit ledger. At a controlled illustrative start H0τ=.01, P_b=5hbar:

| case | peak mean deficit per place / hbar | peak fraction of P_b |
|---|---:|---:|
| dust (both readings) | .002500 | .000500 |
| literal radiation | .004444 | .000889 |
| radiation without transit retention | 0 | 0 |

These are small in this regime; no catastrophic present-day exhaustion is implied. In the formal light-only end-of-epoch estimate kT=hbar c/ℓ, the thermal continuum energy density would give H0τ=sqrt(2π² δ/45), and the formal literal radiation peak d/hbar goes from .294 at δ=1 to .00161 at δ=3e-5. Near the cutoff and Hτ not small, continuum thermality, join dynamics and the initial mean stock assumption are not controlled; these are sensitivity calculations, not a new early-universe prediction. The actual initial mean, redistribution, local deficits and their geometry remain open.

P2 capacity is currently an invariant least-local-energy convention, NOT accumulated R or free stock. The first-epoch place-count estimate N_exit=N0+E0/(P_max-P_b), matter/photon ratio and inside-hole capacity estimates are conditional on its energy identification and subsequent evolution. They cannot automatically be reinterpreted as a budget for action converted to record; C7 forced events still produce R in B. In an early epoch with no added P_b from outside, if an excess stock is exhausted by new feed *and* positive retained conversion, a simple division of all excess among new places also needs an independent equation for those losses and for the energy conversion. No corrected epoch count is derivable without it. Preserve the existing grade, which is a capacity/energy shape, not a claim it is numerically wrong. Post-epoch births still bring their share; the very tight sea-excitation bound in births_and_the_sea.md depends on actual excitation energy and ℓ, not on whether it writes R. Excluding such excitations from gravity would need a separate rule (P9 leaves filled states' draw open). The Lambda birth-rate fit and its caveats do not establish the origin of birth stock; neither reading explains why births add possibility.

## 6. Covariance test: the same source does not mean the same actual record in every frame

An actual record amount in a specified physical four-volume, if an observer-independent scalar, must have the same expected production per invariant four-volume. For a chosen unit timelike observer u, the projection is

    A(u)=2 T_(mu nu) u^mu u^nu + T^mu_mu     (c=1).

This is a valid frame-dependent component of a tensor, not an invariant. For a lab-frame null beam of energy density ρ=1 along +x, another observer boosted with velocity beta along +x measures A'=2(1-beta)/(1+beta). At beta=0,.6,-.6 the active scalars are 2,.5,8. For dust at rest in the lab, A'=2 gamma²-1; at beta=.6 it is 2.125 instead of 1. Proper 4-volume and lapse-coordinate-volume conversion cannot turn this observer projection into a scalar for the same region. A null beam has no preferred energy rest frame. An actual record density might be defined relative to physical web worldlines or another local material frame, with that frame part of its specification; then we are not comparing the same law with arbitrary u. P6 as written uses the static/common-tick readings, so this is a conditional obstruction to its universal observer-independent local-record interpretation, not evidence new against an explicitly preferred physical frame. P7e's no-backdrop aim and the existing common-tick/frame issue would have to explain such a choice or its removal. B allows tensor projections to be frame dependent while genuine irreversible event retention is separately scalar; it does not yet derive covariance or a local event law. This also helps explain why P2's least-energy criterion cannot be used as A: a null beam's least is zero although it gravitates.

## 7. Dependency register: what changes if actual transit retention is removed?

| Existing claim / pinned location | What depends on literal positive R? | B: what survives or must be supplied |
|---|---|---|
| C1–C4 renewal/count/irreversibility, C7 forced commitment; core/appendix | Actual event R is essential; δ per repeat candidate | Can retain without change; do not make C3 actual retention only at C8 engagements or discard forced records. Unresolved physical renewal dents and C8 ancestry are still open. |
| P1/P3/P4 static flow; Appendix §2 steps 1–2, gravity static | Actual depletion gives the local sink; source and stock profile identified | Cold calibration possible; exact general local identity fails (§3) and gravity-bound monopole fails (§4). Need one independently justified reversible transfer/hold law, not a second ad hoc transport. |
| C2 clock, P7a route, PPN γ,β, Newton/weak deflection/Shapiro/perihelion; Appendix §2 steps 3–6 | Depend on lapse/route profile, not a photon leaving R in flight in the specified field | Matched metric and coupling preserve the calculations conditionally; profile from actual stock is no longer ensured. Existing fits/choices not upgraded. Light bending as test ray is separate from light as active source. |
| G1/G3/G4; P7e gauge and matter response; P7f F runs | Gauge/tensor cost and free Hamiltonian tests assume given carriers, not irreversible depletion | Conditional continuum and lattice response results stand on their inputs. Dynamic physical tensor, interactions, no-backdrop and geometry sourcing still owed. |
| Pressure, bound wholes, active/passive mass; space and gravity record 8–10 Nov, 1 Dec | Literal local positivity fails; dressed self-energy cannot be counted twice | Signed sourcing can use conserved stress, Laue and virial identities, but trace-to-renewal equality not generic, nuclear stress/field trace and local balance remain owed. |
| P7e self-coupling/field energy | Gravity's nonlinear cost conditionally generates its own field coupling, but its local field energy is gauge-dependent; converting it to R is separate (record, 2026-11-11 nonlinear-rule entry) | Keep conditional nonlinear GR match without claiming gauge-dependent pseudo-energy is an invariant actual sink or that lattice nonlinear cost exists. |
| Radiation factor 2, FLRW/ISW, dark matter; SPACE_AND_GRAVITY expansion and dark_matter | Need the tensor to pull, not by itself a permanent record | B must retain all free stress/energy (including radiation), and same background/perturbation coupling. Dust and Λ constraints unchanged only conditional on same G, birth rule and stress. |
| Births, sea, first epoch; conservation row, the_beginning, births_and_the_sea | First/forced records remain; post-epoch positive R depletes global mean; births add P_b but not extra compensation | Global debit differs (§5a); distinguish actual record accounting from P2 energy/exit and cooling. Sea-heating bound and chosen gradual joins still owed; no new estimate for entropy/primordial ripples. |
| Horizon and Λ common tick; black_holes, lambda_from_the_sea | Continued sink / flux and δ–ℓ match conditional; river not same net stock flow | Given-field fall, horizon-wave results remain, not proof of physical sourcing, inside renewals or field accounting during births. Λ birth fit remains a chosen calibration. |
| δ window, ℓ conversions, photon ceiling and neutrino floor; prediction_map, Appendix constants | Static identification of δ with G fixes ℓ for δ and δ<=1 sets floor | Raw dispersion results at given ℓ untouched; retain numerical δ/ℓ window only if cold shared normalization independently preserved. No falsifier change here. |
| Classical gravity, C8 and tested engagement source; SPACE_AND_GRAVITY classical source, gravity_no_entanglement | Record-conditioned field is distinct from unconditional stress, local divergence residual already open | Signed reversible operator stress may explain free patterns but not actual classical conditioned tensor; do not silently make gravity quantum or switch to unconditional mean sourcing. No signalling, interference, pathwise source and original falsifiers remain obligations. |
| Philosophy §§2,5.1,6 | Three kinds of making including pattern traces; R and passage arrow distinct | B would narrow actual retention to commitments, closer to stated two-primitive split, but changes explicit philosophy §5.1. Births still one-way and adding stock. No proof of necessity/sufficiency. |

This register covers the principal active derivations and their dependencies, not a rerun of every historical simulation or empirical fit. Some entries (pressure, sign, separate hold, virial mismatch, finite static zero mode) explicitly revisit existing findings; the DEC-compatible shell with equal exterior but unequal interior, quantitative birth/stock budget and invariant-rate projection checks are independently worked comparisons here.

## 8. Decision against the cascade criterion

There is a strong case **against identifying the entire local active source with a positive actual irreversible debit**, even classically, and a reason to distinguish reversible signed stress response from irreversible commitment. But the signed-hold reading does not earn a rule change merely by importing the already required continuum stress tensor. It loses the simple identification of P1 actual steady inflow with the metric source, including classical interior, self-gravitating exterior, and normalizing G. Same total trace and active mass for nongravitational closed bodies is a genuine but restricted identity; it cannot be generalized to local equality. P7e's existing conditional source prescription still has no per-history locally conserved tensor through selection. Thus there is no single derived mechanism yet satisfying the independent constraints; preserve all grades. Do not edit P6/P9/C3 philosophy or prediction map as if the decision were settled.

**The next gate (specific, not another detector):** work from the one existing P7e/G4 metric response and P1 ratio stock continuity side by side. Ask if a common *physical relational response* fixes their different local source profiles from the same organization (not a retarded projector chosen after a residual). At minimum it must supply the compensating exchange/current or an independently sourced geometric hold without equating it with the stock that P1 counts; recover cold static G with the original δ and stiffness or honestly price losing that identification; use both the radiation shell's zero integrated trace/active mismatch and the gravity-bound 2W mismatch to test it; preserve tensor conservation and covariance, including the local-observer projection test. Re-examine the actual G4 matter/stress coupling and G3 carriers to identify what can and cannot be obtained from existing link operators. If the necessary relationship is not specified, isolate the missing equation and stop rather than invent new coefficients or rename GR as a derivation. Keep the P6 signed source as a prospective revision for discussion, not an adopted change. Only if this gate is met, reconsider actual transit retention, cosmological stock and geometric reconstruction; C8 outcome-conditioned stress, ancestry, no-signalling, the rest frame and time still need independent resolutions.

Reproduce with `OPENBLAS_NUM_THREADS=1 python source_audit.py` (Python 3, NumPy/SciPy); [output](results.txt). All assertions passed. Numerical controls and analytic identities here are finite graph, leading weak field and imposed-fluid comparisons, not a nonlinear lattice-gravity model, material/quantum simulation, CMB fit, or evidence of a new physical source.
