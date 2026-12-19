# C5 normalization and the engagement residual

19 December 2026. Desk check, **not a new rule**. Existing grades retained. C5's normalization is corrected in the current rules; the source question remains open.

## 1. One radian per repeat, not one turn

C4 posits a repeat rate ω₀ = mc²/ħ. For a stationary resolved particle, the continuum phase is θ = −mc²t/ħ (convention exp(iθ)). Hence the magnitude of phase advance per nominal repeat interval is one radian, not 2π radians. A complete turn takes 2πħ/(mc²) = h_P/(mc²), where h_P = 2πħ is Planck's constant, not the held share h.

For a free resolved moving particle, θ = (p·x − Et)/ħ. Along the wave-packet trajectory, dx/dt = pc²/E,

    dθ/dt = (p·v − E)/ħ = −m²c⁴/(ħE) = −mc²/(ħγ).

The magnitude is C10's rate in the relativistic continuum. The phase rate at fixed x is not the rate along that trajectory. This is the usual relativistic action phase, θ = S/ħ with S = −mc² ∫dτ. It establishes consistency of the normalization, not a derivation of the renewal count or proof that every individual completion advances phase discontinuously. C6 carries the amplitude between commitments; exact agreement away from the continuum is not established. An unresolved superposition carries one count and a phase for each branch, not one radian for every branch per common completion. C10's weighted count rate remains a choice.

C4, C10, the free-share rule and G = δc³ℓ²/(4πħ) are unchanged. The gravity formula uses the existing ħ-per-renewal normalization; the sink is not rescaled to one full phase turn. The 2π in unrelated horizon or cosmology calculations is not touched. Earlier method records retain their historical wording; any claim there of one complete phase cycle per renewal is superseded.

Reference: [D. Tong, General Relativity, §1](https://davidtong.org/teaching/general-relativity/grhtml/S1).

## 2. What is being tested

C8 and [the classical source](../../PHYSICS/SPACE_AND_GRAVITY.md) tie the source to a body's state conditioned on its engagements, allowing a new engagement into the source at a point no sooner than its light could reach it. What an unresolved split state sources, and what carries the news, are explicitly open. This check tests the natural **conditional-mean stress-energy** completion of that prescription, not all possible CO sources.

P7e's continuum Einstein equation requires local conservation for each realized source history: ∇_μ T^{μν} = 0, by the contracted Bianchi identity. Make the test in a nearly flat, weak-field, long-wavelength region, so ordinary divergences suffice at leading order. Global energy conservation and conservation only on average do not imply this condition. This difficulty is not unique to CO: [Maudlin, Okon and Sudarsky (2020)](https://doi.org/10.1016/j.shpsb.2019.10.004); [Tong, §4](https://davidtong.org/teaching/general-relativity/grhtml/S4).

### Closed measurement bookkeeping, at leading order

Take a stationary mass of energy U = Mc² in two spatially disjoint, equal-energy alternatives A and B with probabilities p and 1−p (0 < p < 1). An already scattered photon carries orthogonal path markers of the same energy; a detector D absorbs it and records the marker, the hand-ons required for a C8-like engagement being taken as part of D. Idealize the apparatus (including supports and equal-energy record states) so its local energy profile and ordinary exchange through the boundaries of A and B during resolution are independent of the marker. The apparatus can be idealized as a degenerate path-label measurement; neglect branch-dependent gravitational binding and small recoil, or include equal stationary support energies in U. This is a limiting bookkeeping example of an energy-preserving measurement, not a microscopic model of the C8 stopping chain, nor a claim that every real apparatus has this property.

The local source before resolution, **if it is the conditional mean**, is (pU, (1−p)U). On outcome A it is (U, 0); on B it is (0, U). Ordinary energy flow through the boundaries of A and B during the update is zero by the example's assumptions. The integrated local continuity residuals are therefore

    outcome A: ( (1−p)U, −(1−p)U )
    outcome B: ( −pU, pU )

For a quantum state |ψ> and projectors Π_o commuting with each distant local energy operator H_i, the conditional jump is ΔE_i(o) = <H_i Π_o>/p_o − <H_i>. It can be nonzero even with [Π_o, H_total] = 0 and both alternatives eigenstates of the same total energy. It is a change of conditional expectation, not an ordinary transport current.

Absorption at D removes the photon's energy and adds it to the detector in the same region; it cannot by itself cancel these opposite changes at A and B. The mean of the two residual vectors is zero, and the sum of each vector is zero. Neither makes each local entry zero. The companion [script](engagement_residual.py) checks this with exact rational arithmetic for three probabilities; [output](results.txt).

Delaying the news avoids immediate remote updating, but delay alone is not a local energy balance. Simultaneous changes at equally delayed A and B have opposite local residuals; with A updated first, the earliest-arrival example with p=1/2 has a temporary excess U/2 in the source total. This is an illustrative schedule under a minimum-delay clause, not a mandated timing or CO prediction. Even smoothing the changes over time, with no accompanying ordinary flux or conversion, leaves the integrated local residual.

The necessary compensating term, if the Einstein equation and conditional mean are both retained, is additional stress-energy X satisfying

    ∇_μ X^{μν} = −∇_μ T_cond^{μν}

in each history, not just on average. Cancellation of the energy component is only a necessary first test; momentum, stresses and propagation must also work.

## 3. Can existing possibility supply X?

Possibility is already what CO has to work with, not an extra substance. Its conservation may be the right starting point, but is not the same statement as local stress-energy conservation. Between births (fixed places), let P denote all possibility stock (free plus held/engaged), R record and D_draw ≥ 0 the draw converted to retained record. The local balance implied by hops and draws is

    dot P + div J_P = −D_draw
    dot R           =  D_draw
    dot(P+R) + div J_P = 0.

Here J_P denotes total net stock flow across relations, with P1 giving its ratio-hopping part; it is not yet an energy current. P and R have units of action, their quanta being ħ. P9 already permits organized possibility (patterns) to carry ordinary energy; the test concerns an **additional**, not double-counted, source in unresolved stock or record. P2's capacity identification uses the scale c/ℓ to convert an action gap to an energy bound, explicitly counting T rather than the substrate, engaged quanta or record themselves.

Test the simplest reading: assign extra energy density e_X = αP + βR per fixed place/volume, and energy flux j_X = αJ_P, with constant conversion factors (including c/ℓ as a possible choice). R has no flow. Then the actual balance is

    dot e_X + div j_X = (β−α) D_draw.

If α = β, the stock-energy is separately conserved and contributes no compensating divergence. If unequal, its balance has one fixed sign wherever there is a draw, and cannot cancel opposite local residuals at A and B. Integrated over the fixed regions, the conclusion is the same even with concentrated draws. In particular merely counting positive record as energy, or assigning the same energy per quantum to P and R, does not do it. In a no-engagement interval with nonzero draw and already conserved matter, unequal weights would themselves spoil total conservation unless another sector compensated. The sign argument is not a proof against nonlinear, state-dependent energy of possibility, or additional energy flux on relations.

P1's hop equation transports possibility; it does not specify a signed exchange of stress-energy with the conditional source. P6's draw is a sink of possibility into record, setting the field; P9's ordinary pattern energy has already been counted, and P6's field energy is not an extra independent source in its current reading. Treating the response to a nonconserved source as the missing stress tensor is circular: the Einstein equation already requires conservation of its source. Nor does ordinary gravitational binding energy generically cancel a leading-order change of the rest-energy source in the weak-field limit.

### What remains possible

A physically derived energy and momentum current of possibility on the relations, or state-dependent energy in the store/record, could in principle exchange with the conditional source. It must have its own local rule (including what the light hand-on changes), yield the required opposite residuals, and respect the available stock, causal propagation, momentum and the field equation. It cannot simply be defined as minus the observed residual and called a derivation. If compensation proceeds from B to A after B learns the outcome, it takes at least their separation divided by c unless local reservoirs compensate before the transfer. With lightlike transport, momentum and recoil must also be included. The minimum-delay clause alone is not such a rule.

There is a second avenue: a conditional probability update may change knowledge of possibility without changing locally existing source energy. That would avoid equating a jump of a conditional expectation with actual transported energy, but requires defining the unresolved source and how it approaches the engaged one. Choosing this would change the source prescription, not just explain its delay.

**Verdict (conditional, open):** the fixed linear conversion of stock to energy fails; the existing equations do not derive a compensating stress tensor. A new derivation from the existing primitives may still succeed, and the unresolved source is explicitly open. We have neither a proof that CO is impossible nor a conservation solution. Preserve the classical-source grade (chosen, candidate), and do not upgrade it on the strength of conservation of P+R.

## 4. Next desk work

1. Seek a stress-energy/current of possibility from the passing patterns, local hop/hold/release dynamics and relations' cost, independent of the conditional jump; keep the known static normalization and avoid counting the same pattern energy twice.
2. Test it first for an energy-preserving engagement with both outcomes and arbitrary branch weights, then for a moving mass, including the entire light chain, detector, fluxes and momentum. Test no signalling as well as continuity in individual histories.
3. If this does not work, construct a precise local unresolved-source law (the second avenue), testing its engaged/static limit and interference; an averaged or modified gravity equation is a separate, explicitly graded option, not an implicit patch.
4. Keep the common tick issue from [no_tick.md](../no_tick/no_tick.md) open. Count ratios clarify clocks; they do not yet replace the step's time parameter.
