# Physical record, actual transport, and the gravitational source

Desk investigation, 19 December 2026. Follow-on to
[the engagement residual](../engagement_residual/),
[relational flow](../relational_flow/), [organized source](../organized_source/)
and [C8 chain](../c8_chain/). **No new CO rule; no change of grade.**
The comparisons below separate a possible physical role for record from a
replacement for the unresolved source law.

## 1. What is already in CO

P2 excludes retained record from the energy account. C3 keeps the action
drawn into a record (monotonic retention); it does not restore it to
possibility. P6 sources the field by ongoing draws, with the density/stress
weight and lapse specified there, not by the accumulated action. C10's
repeated renewal dents do not, by themselves, settle which way. C8's
engagement is a different operation from renewal.

The previous tests found that conservation of an unconditioned local
Hamiltonian energy current does not imply conservation of its state
conditioned on a single realized marker. In the separated, equal-total-energy
case the conditional mean can change the energy assigned to each arm with
no corresponding boundary flux. An independently conserved linear stock
of P1 possibility or C3 record does not supply that missing flux.

Question here: can a physically created record, rather than global
conditional knowledge, control a locally conserved source?

## 2. Record stock, rate, and content are different

Write R for retained action in a region, integrated over its volume, and
U for a fixed rest energy there. In the stationary comparison with a
constant dimensionless retained fraction delta, dot R = delta U (the
action/time units are energy). Thus R(t) = delta U t, for zero initial
record. If a linear mass source is calibrated against R at a fixed age t0,
the resulting mass at age t is U t/t0 in c=1 units. This gives age-dependent
mass. A moving source leaving retained action at successive places also
leaves a source trail in that interpretation. The script uses U=100,
delta=0.01, and t0=1 in arbitrary units. These are illustrations of a
proportional stock reading, not a theorem against all nonlinear or
history-dependent functions, and **not the source CO currently states**.

The rate dot R/delta instead gives U in this special stationary example;
it does not count an old trail as a continuing draw. This is in the spirit
of P6 but is not its full density/stress/lapse rule. A local scalar rate
alone specifies neither the flux T^(0i) nor the spatial stress T^(ij).
In discrete draw histories it matters whether a field is sourced by an
individual draw or by a statistical average. Choosing independently
sampled renewal dents is not in itself a continuous transport law. Using
an ensemble rate that follows the conditioned density brings back the
prior conditional residual.

A separate obstacle is **content**. Suppose two degenerate marker values
have identical scalar R(x) histories, including the past needed by a
causal functional. Any deterministic function of those histories and
their derivatives returns the same result for both. It cannot recover
a branch-specific source from the scalar retained amount alone. This is
conditional on identical input histories; it does not rule out distinct
physical configurations carrying distinct records, richer labelled
records, or additional local observables. In particular, C3 does not yet
define how the organization of an outcome is represented by its scalar
action account. Do not identify the amount retained with the information
or physical arrangement it might encode.

Another constraint: let X be an independently conserved, localized
symmetric tensor in flat spacetime. Integrating its energy continuity
equation with vanishing boundary flux fixes its total energy. If it
begins at zero it cannot later provide extra positive total rest energy.
There can be signed redistribution or exchange with other sectors, but
neither amounts to creating a positive energy reservoir by naming it a
record. P2 already excludes such double counting. For example, with
signature (-,+,+,+),

    X^(mu nu) = (partial^mu partial^nu - eta^(mu nu) Box) F(R)

is identically divergence-free for sufficiently smooth F. Its energy
density is Laplacian F, whose integral vanishes for localized F with
vanishing boundary gradient. For static F the linearized active scalar
X00 + sum_i Xii (lower indices) is -Laplacian F, also with zero monopole;
for compact F the corresponding decaying Poisson potential vanishes
outside its support. A formal conserved improvement is therefore not
automatically a physical positive-mass source. This is a comparison,
not an adopted tensor.

## 3. Stable local recording does not require a fresh energy reservoir

An autonomous, effective one-dimensional chiral gate is an explicit
example of correlation written locally without changing total energy.
Use c=hbar=1, a right-moving trigger, its degenerate marker b=0 or 1,
and a degenerate, stationary pointer initially in |0>. Set

    H = -i partial_x + g(x) P_1 tensor sigma_x
    g(x) = pi sin^2(pi x), 0 <= x <= 1, zero otherwise,

where P_1 projects onto b=1. Let G be an antiderivative of g. The exact
solution is propagation of the incident spinor by x-t and rotation

    U(x,t) = exp[-i P_1 tensor sigma_x (G(x)-G(x-t))].

The integral of g over its support is pi/2. If the trigger starts with
support [-2,-1], after t=3 it has wholly crossed the gate. b=0 leaves
the pointer ready; b=1 rotates it to -i|1>. The final pointer is stable
after the interaction ceases. During crossing the free and interaction
energy terms can vary while total energy remains fixed since H is
time-independent. In the independent check with b=1 and pointer
initially the +1 eigenstate of sigma_x, the pointwise free energy density
(real part of psi* H_free psi) is (k0-g(x))w(x-t), and interaction
density g(x)w(x-t), for a real envelope and carrier k0. They sum to
k0 w. At k0=20 the numerical integrals remain 20.

There are serious limits. This is an effective linear chiral generator
(unbounded below on the full model space); compact support is not an
exact positive-band projection. A fixed gate and degenerate pointer are
idealizations, not a full recoil or momentum-conserving QED instrument.
The correlation is reversible: inverse coherent passage can erase it.
An incident superposition becomes entangled, not uniquely realized.
This is not an implementation of monotonic C3 action conversion, C8's
selection, or its microscopic first-passage threshold. It is solely an
existence comparison for a stable pointer correlation and an
autonomous energy ledger.

## 4. A conserved record-actuated physical source

There is a stronger, fully local comparison for a record that is
**already physically realized**. Work in flat 3+1 dimensions at leading
order in weak gravity with c=1; worldlines lie along x. Suppose a local
readout b=+1 or -1 chooses the direction of an actual photon emission.
An emitter initially at rest at x=0 has rest mass M and stored internal
energy. Targets of mass m start at rest at x=+L and -L. At t=0, the
emitter releases a photon of energy e in direction b. At t=L, the photon
is absorbed by the selected target (the final target has increased
internal energy). Assign four-momenta (E,p_x), the omitted components
being zero:

    emission: (M,0) -> (M-e,-b e) + (e,b e)
    absorption: (m,0) + (e,b e) -> (m+e,b e)

The final rest masses are sqrt(M^2-2Me) and sqrt(m^2+2me) respectively;
choose 0<e<M/2. The final bodies recoil. In between vertices, material
and radiation follow inertial worldlines with v=p_x/E. One exact
distributional source on Minkowski space is

    T^(mu nu)(t,x_vec) =
       sum_i [p_i^mu p_i^nu / E_i] delta^3(x_vec-x_vec_i(t)).

Taking its divergence on each free segment gives zero since
dx_i/dt=p_i/E_i. At a junction the distributional boundary terms are
the incoming and outgoing momenta with opposite signs, hence vanish
by the vertex balances. Thus partial_mu T^(mu nu)=0 as a distribution,
including both vertices. This construction uses no global state
conditioning, no new energy in the record and no fictitious negative
pulse. The record's influence is transported by the physical photon.

The executable example uses M=1000, m=500, e=20, L=10. Both histories
have total E=2000, P_x=0, and center-of-energy numerator
D=sum_i E_i x_i=0. Exact rational arithmetic tests eight times
(including both vertices) for both outcomes. The selected remote
material energy stays 500 until the arrival, when it becomes 520;
the other material body's energy stays 500. The source is
conserved even during the photon passage. For a comparison with
linearized Einstein gravity, a retarded solution of the linearized
field equation with suitable common conserved initial data is
causal; the branch-specific source difference is initiated at the
local emission. The script's final instantaneous density-only
potential estimates are just illustrative slow-motion proxies, not
a numerical retarded metric solution. Radiation must be included in
the source, and its stress cannot generally be dropped.

This is a kinematic existence proof using ideal point sources and
ignored gravitational backreaction, not a microscopic derivation of a
record-controlled emission rule. The controller, emitter's internal
transition and readout are represented by the assumed local vertex and
its allowed momenta; physical record production is not modeled within
this vertex. That is what makes the result narrower than a solution of
measurement. Both histories are individually consistent *given* the
record. The origin of one actual outcome is still open.

## 5. A stable source after local matter motion

A second comparison makes the final matter arrangement stable. Two
masses M1 and M2 have initial relative separation r0. After a local
record b, let an internally powered actuator set the spring's preferred
separation to r0+b a, with k the stiffness, a the shift and reduced
mass mu=M1 M2/(M1+M2). The relative mode is critically damped with
omega=sqrt(k/mu), initial relative velocity zero:

    r(t) = r0+b a [1-(1+omega t) exp(-omega t)]
    dr/dt = b a omega^2 t exp(-omega t).

At fixed center of mass, assign x1=M2 r/(M1+M2),
x2=-M1 r/(M1+M2). Equal/opposite internal forces conserve momentum.
The initial stored actuator energy k a^2/2 is included in the
available ledger; the two outcomes cost equally. With
E_mech=mu (dr/dt)^2/2 + k(r-r0-b a)^2/2 and internal heat
Q=k a^2/2-E_mech, the sum E_mech+Q is constant and Q is nondecreasing
because the relative damping removes mechanical energy at the rate
2 mu omega (dr/dt)^2. In the script M1=100, M2=50, k=1, r0=2,
a=0.5. The motion tends to 1.5 or 2.5; the mass-density Newtonian
potentials at x=4 tend to different values. The initial COM and
momentum agree. This is an effective slow-motion actuator with a
phenomenological internal heat bath and globally accounted energy;
it is not a relativistic local stress-tensor calculation. The
illustrative density-only potential ignores the comparatively small
internal energy corrections. The energy supply for the switch is
assumed, not derived from the record.

Why this case matters: Page and Geilker's experiment used a quantum
outcome from radioactive decay to determine the position of
macroscopic source masses, and measured the resulting gravitational
effect with a torsion balance. The source masses were physically
positioned using the readout, rather than prepared and measured as
coherent spatially separated macroscopic masses. The local actuation
examples show how an assumed one-outcome physical record followed by
energy-conserving material motion is compatible in principle with
outcome-specific gravitational fields in that class of arrangement.
They do not reproduce the full apparatus, predict its quantitative
results, derive unique outcomes, or count as evidence for CO over
other models.

Reference: D. N. Page and C. D. Geilker, “Indirect Evidence for Quantum
Gravity,” Phys. Rev. Lett. 47, 979–982 (1981),
https://doi.org/10.1103/PhysRevLett.47.979.

## 6. The remaining test is sharply separated

Call the result **record-actuated source**: a local physical record
controls actual interactions that change the conserved distribution of
matter, radiation, and stress. This is possible without including
retained action as an energy stock. It is not a derivation of P6 from
C3 or C8.

Contrast a **record-conditioned source**: a readout in D updates a
conditional state with separated, initially stationary energy
components in A and B. If the source before the readout is their
unconditioned mean and after it is a one-branch density, and there
is no incoming/outgoing boundary flux or compensating sector, then

    Delta E_A = - integral dt integral_(boundary A) j . n dS

rules out a change of E_A during that interval. A record in D can
be physically real without thereby supplying the required flux
through the boundary of A. It cannot do so by changing a label in
the calculation. The statement applies within the specified source
and isolation assumptions; it is not a general proof against CO,
collapse models, or nonlocal correlations. A different actual source,
physical exchange, causal transport, or a different metric/source
description might evade the premises. Each needs its own explicit
mechanism and tests, including what sources gravity *before* the
readout in a spatial superposition. A purely formal retarded
compensator is not yet that mechanism.

The distinction between the two cases prevents using an
ordinary, record-controlled rearrangement to claim that a
discontinuous source change caused by selection is solved.

## 7. Handoff

- Retain P2/P6's distinction of energy from accumulated record;
  do not make an auxiliary record energy reservoir.
- A positive result: a selected physical record can be used in
  locally conserving feedback (proved by the comparison vertices),
  while writing stable correlations is compatible with energy
  conservation in the effective gate. Neither proves objective
  irreversible selection. Both are comparisons, not extra CO axioms.
- The gravitational source of an existing spatial superposition and
  the source response to a realized engagement are still open. A
  scalar action account is not a specified physical record
  organization or conserved stress tensor.
- Next, audit C6's exact microscopic propagation against a strict
  causal-cone condition (rather than adding another source
  compensator). Keep separate the issue already marked in no_tick:
  whether matter's common step can be replaced by relational counts.
  Only revise the main rules and grades when a physical mechanism
  actually follows from the primitives or an explicitly stated
  additional assumption.

Reproduce from this directory with Python 3 and NumPy (2.x):
`python record_source.py`. See [results.txt](results.txt).
The script verifies the illustrative numerical and exact rational
balances; the conservation argument above, not a finite sample of
times, establishes the point-worldline statement.
