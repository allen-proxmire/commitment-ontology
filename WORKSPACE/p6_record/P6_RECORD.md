# P6: positive retention, interference and the active source

Desk investigation, 19 December 2026. Base: `8576c32cb3c90079720fd35cfe3e56141ed1e0e7`. No new rule, no change of grade, no new falsifier of CO as a whole. The calculations are exact for the stated comparison models, not a C6 lattice simulation or a C8 derivation.

## 1. What the present rules actually require

[Technical Appendix](../../TECHNICAL_APPENDIX.md), P6: the draw of light is 2δE, in units of action per time; every draw becomes record and sets field. P1's stock ledger conserves P+R between births with nondecreasing R held at places. P9: light in transit is a pattern with no own clock or commitment/engagement; it draws nonetheless. C3 specifies δħ for a renewal, **not a universal increment for light's draw**. C8 excludes a new gravitational engagement; P7b/c carry momentum and stresses, P7e needs a conserved stress tensor in the continuum. [Classical source](../../PHYSICS/SPACE_AND_GRAVITY.md) already leaves the split source and per-history conservation open. Local action retention is not itself energy conservation.

The [closed-transfer comparison](../closed_transfer/CLOSED_TRANSFER.md) showed that the same local mean retention can carry very different which-way information. Here we test a specific positive stochastic instrument, its source interpretation, and a separate issue even at the level of mean retention.

Use a fixed reference time merely for a flat-space comparator: t is the interval between preparation and recombination measured by the apparatus. It is not an additional clock postulate. A delay or exposure can equivalently be specified by its optical phase advance in this free example.

## 2. A local positive Poisson record

Let A,B be two nonoverlapping one-photon rails (equal energy E=ħω). Choose a positive action increment a; a click on a rail creates an actual permanent distinguishable local record, without absorption or other dynamics. Use diagonal jump operators

```
L_A = sqrt(gamma) P_A,   L_B = sqrt(gamma) P_B,
gamma = 2 delta E/a.
```

For duration t, the complete local mark history has a Poisson count on an occupied rail, mean m = gamma t. The first-mark/no-mark instrument has Kraus operators

```
K_0 = sqrt(exp(-m)) I,
K_A = sqrt(1-exp(-m)) P_A,
K_B = sqrt(1-exp(-m)) P_B.
```

The summed effects are I. (The first-mark instrument aggregates subsequent marks, which are irrelevant to the off-diagonal.) In an equal coherent superposition the reduced off-diagonal is multiplied by exp(-m); the visibility is V=exp(-m). Its two rail record distributions overlap only when neither records a mark. Equivalently the diagonal Lindblad jumps give d(rho_AB)/dt = -gamma rho_AB.

For positive diagonal jump amplitudes of more general types r, with definite-rail rates lambda_{rA}, lambda_{rB}, the same calculation gives

```
Gamma = (1/2) sum_r (sqrt(lambda_{rA}) - sqrt(lambda_{rB}))^2,
V = exp(-Gamma t).
```

The equation assumes no further coherent phase differences, Hamiltonian mixing or recombination of the record. A common jump (identical rate and amplitude for both rails) adds no dephasing. Its record does not localize the occupied rail. For independent classical Poisson outcome streams the exponential is also their Bhattacharyya overlap; taking a record printout away cannot undo earlier physical distinguishability. This generalization is a restricted Markov model, not an instrument-independent bound on CO.

### 2a. An empirical scale check

If one tries a=δħ (a hypothesis motivated only by C3's renewal quantum), then gamma=2ω and m per optical period is 4π. V=3.48734e-6. Decreasing δ changes the amount of each draw but does not change the count or restore interference. If a=ħ instead, vacuum propagation over distance L gives V=exp(-4πδ L/lambda), with lambda the vacuum wavelength.

Xavier and von der Weid, Opt. Lett. 36, 1764–1766 (2011), [paper](https://arxiv.org/abs/1104.2866), report net visibility 0.97 for a two-arm fibre Mach–Zehnder with 1 km fibres, at 1546.12 nm, using an attenuated CW laser (0.1 photons/window at input; not a heralded single-photon source). If the proposed P6 rate applies to the propagating optical quantum in that medium, the effective marks distinguish the two rails in the same cable, and marks do not remove photons from detection, t>=L/c gives the conservative requirement δ/(a/ħ) <= 3.748e-12 for this model. That numerical bound is conditional: no microscopic fibre P6 coupling or spatial resolution for record tags has been derived. The one-period calculation already shows the difficulty with frequent orthogonal path receipts.

### 2b. A noise–visibility trade-off

For a definite occupied rail, the draw D=a n has mean M=a m and variance W=a^2 m. Hold M=2δEt fixed. Then

```
V = exp(-M^2/W).
SD(D)/M = 1/sqrt(-ln V).
```

For V>=0.97 the relative standard deviation must be at least 5.7298. The rare-record limit preserves coherence by making single-run records a very poor local mean-draw estimate. Averaging many independent trials is not the same as a precise physical source in an individual history.

A background b marks per unit time on both rails with an extra signal s on the occupied one gives Gamma=(sqrt(b+s)-sqrt(b))^2 in the equal exposures model. Large b can suppress visibility loss while making the local excess increasingly noisy. This is an alternative comparator only: an **actual positive** background debit consumes stock even in vacuum, not just readout noise; no such background or subtraction law is given here. Readout noise added after orthogonal physical marking does not preserve coherence.

## 3. No-signalling is a separate requirement

All Kraus maps above are linear completely positive instruments; the nonselective map is trace preserving. For a Bell pair, remote nonselective measurement in Z or X leaves the reduced rail state I/2. The local mark probabilities are therefore exactly (exp(-m), (1-exp(-m))/2, (1-exp(-m))/2) for both remote choices. The code explicitly checks this at m=0.4, giving (0.67032005, 0.16483998, 0.16483998).

Conditional states after an actual record may differ; using remote conditioned states without an actual causally available record is not this instrument. The test does not prove a coupled gravity law no-signalling: a nonlinear gravitational feedback, remote conditioning or other readable classical output must be tested separately. Nor does it derive a C8 engagement; the test is precisely why a P6 mark cannot be assumed automatically innocuous simply because it is not called an engagement.

## 4. Local source conservation: an independent failure of a naive identification

Take a narrow free null pulse of fixed energy E crossing successive equal duration intervals Δt. Test the additional identification of each bin's actual scalar debit with the full null stress amplitude, E_j = a n_j/(2δ Δt) = E n_j/m. This would reproduce P6's mean. Use c=1 and null tangent l=(1,0,0,1); a fixed transported pulse profile moving at c has l·∂f=0. A trial source T^{mu nu}=E_j f l^mu l^nu then has divergence at the boundary of two intervals proportional to (E_{j+1}-E_j)f l^nu. Its sign can go either way, regardless of the nonnegative amount of action retained. The source is locally conserved only if the energy flux matches or another tensor carries the compensating flux.

For independent Poisson bins of mean m,

```
P(no jump) = exp(-2m) I_0(2m),
Var[(E_{j+1}-E_j)/E] = 2/m.
```

At m=1 the residual is nonzero with probability 0.69149; the RMS relative jump is sqrt(2). Mean residual zero is not per-history conservation. In the relative-noise regime m<=0.030459 of §2b, rare marks have especially large RMS energy jumps if interpreted this way.

Correlating all bins perfectly removes this particular discontinuity but makes E_j a random common energy, not the prepared fixed E (unless a compensating source or new constraint is supplied). Other correlations and actual exchanges with additional stress carriers might work. The calculation does not prove every stochastic source impossible. Also, scalar ρ+S alone cannot determine the tensor: counterpropagating beams have the same active scalar and opposite momentum. CO already includes separate carriers; nothing here disproves them, but their coupled conservation is necessary. A record laid down at a place is not assumed to become a static gravitating mass.

## 5. A second obstruction: positivity even at the level of the mean

This does not depend on a Poisson process or which-way tags. Consider the ordinary free continuum quantized electromagnetic field in a periodic box of volume Vbox, one travelling transverse mode of frequency ω, other modes in vacuum. Vacuum-subtract the standard energy density (normal ordering). Write the electric field as proportional to i(b exp(iθ) - b† exp(-iθ)), with θ=kz-ωt; for a travelling wave B=E/c in magnitude. Then

```
:u:(θ) / (ħω/Vbox) =
  b†b - (b² exp(2iθ) + b†² exp(-2iθ))/2.
```

In the state (|0> + η |2>)/sqrt(1+η²) for real positive η,

```
<u>(θ) / (ħω/Vbox) =
  (2η² - sqrt(2)η cos(2θ))/(1+η²).
```

The expectation is negative over part of a cycle when 0<η<1/sqrt(2); its spatial mean (and total energy in ħω units) is 2η²/(1+η²)>0. At η=1/4, the minimum is -0.215109 and the mean +0.117647. The EM stress tensor is traceless (flat space), so S=ρ and the active scalar ρ+S=2ρ has the same negative regions. Negative local vacuum-subtracted electromagnetic observables are standard QFT, not a novel CO prediction; see e.g. Ford et al., [Subvacuum effects on light propagation](https://arxiv.org/abs/1804.10132), for the quantum-optical setting. This explicit two-number-state calculation follows directly from the free-field operator above.

Any local, positive, actual retained increment D has nonnegative expectation. For a quantum instrument with Kraus operators M_r and nonnegative amounts d_r, the expected-increment operator sum_r d_r M_r† M_r is positive semidefinite. Thus it cannot equal an operator permitting a negative expectation, here 2δ:u: times a positive local exposure/volume (δ>0). Small smooth spacetime windows inside the negative lobe retain the sign. This is an exact conditional incompatibility even without a source readout or a selected history.

Qualification: P6's quantum vacuum subtraction, resolution, and relation to the renormalized full EM tensor are open; P6 could instead mean a positive pattern-energy functional, smeared quantity, or net source relative to an actual reservoir baseline. This example does not establish that CO already equates P6 with the local normal-ordered tensor; it establishes that such an identification at all scales cannot be immediate. A positive baseline consumes actual stock unless the retention rule is changed; a net deviation can be signed, but then its response and conservation must be derived separately from positive R. Coarse smearing could change positivity, but the smearing needs motivation and compatibility with locality and source tests. No claim of a direct negative-energy gravitational measurement is made.

## 6. Cascade assessment and next gate

| Candidate reading | Interference | No-signalling | Pathwise source conservation |
|---|---|---|---|
| Frequent distinguishable positive local records | fails for long coherent transit | instrument passes | naive independent-count source fails |
| Rare distinguishable records | can pass within exposure | instrument passes | noisy local source; same residual |
| Common coherent-mode debit with no physical way tag | can pass | a chosen common instrument can pass | not established; localization of field response open |
| Positive actual retention identified with full vacuum-subtracted local mean tensor | not tested by positivity example | not tested | fails identification already at signed expectation |

No new rule qualifies by the cascade criterion. In particular, no license to change C3 or P6, neutralize a negative local source by an unexplained background, introduce a new gravitational collapse, or call stock balance stress-energy conservation.

The next gate should be **whether possibility has two distinguishable physical roles already latent in P1/P6/P7: actual nonnegative retained amount and reversible, signed relational traffic/stress response**. Test a single minimal candidate closed transfer with explicit flow of action and a separately calculated local Hamiltonian energy/stress current, common-versus-distinguishing record instrument, signed response to the vacuum, and an actual conserved source including all carriers (not a freely added tensor chosen after the fact). Check whether any same coupling yields these independent outputs. If the extra degrees of freedom or arbitrary subtraction are doing all the work, record it as failure to derive, not a new primitive or grade upgrade. A common scalar debit alone is not a local spatial source model. The prior lattice background, time and C8 ancestry/count issues remain; success here would narrow, not automatically solve, them.

Reproduce with `python p6_checks.py` (NumPy, SciPy); [saved output](RESULTS.txt). No fitted experimental data, independent simulations or new measurements. All assertions passed.
