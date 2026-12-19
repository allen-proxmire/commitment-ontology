# The Commitment Ontology, in plain language

## The idea

Time is a count of things that have happened. Something happens, and it cannot be undone. That is one tick. Matter is something that keeps happening. Where nothing happens, there is no time. Start from this and ask what physics has to look like.

CO starts from two things. Picture a network of places, like the points of a grid (the *lattice*). The grid is a stand-in: what CO has is a web of relations, and a regular grid is the simplest one to compute on. **Possibility** is what could happen: it sits at places and moves between places that are related. A **commitment** is something actually happening: an event that takes in some possibility and cannot be undone. Everything else is built from these two.

Two things move on the network, and they are different. A **pattern** is possibility organised in a shape that moves and has not committed: it takes in nothing for itself, renews nothing and has no clock. A **particle** has committed and keeps recommitting: each commitment happens at a place, the particle moves between its commitments, and each recommitment takes in a little possibility and leaves a little record. Travelling is part of committing, so a moving particle's clock runs slow. Light is a pattern; an electron is a particle; a quark is a pattern whose whole (a proton, a neutron, a meson) commits, and that whole is the particle.

In this view the known theories are not wrong. They are summaries. Two things go on. Possibility passes from place to place, by a step that runs as well backwards as forwards: that is the smooth, reversible side of physics. And things get made: each commitment leaves a little record, light leaves record where it passes, and new places are born. What is made stays. Passing runs either way; making runs one way. Relativity and quantum mechanics describe the passing and keep, of the making, a smooth time. A count turned into a smooth time keeps how many and forgets which came first and what each left behind. The count says how much time has gone by; the record says which way it goes. That is why nothing in those theories' time says which way it runs, and why relativity's world can be drawn as a finished block. Newton's absolute time gave way to Einstein's; Einstein's, CO says, is a summary of the count.

Relativity has no single "now" for the whole universe, and quantum mechanics has no event, only chances. CO takes events as basic and adds no universal now: an event's now is everything that could have reached it.

## The rules, in brief

Possibility (the P rules):
- It has no size scale of its own, so places compare their neighbours by ratio. Each hop carries one quantum, ħ (Planck's constant, the smallest unit of action).
- A place can hold only so much energy above what empty space holds. Overfilled, it commits on its own.
- What an event takes in is given back when it finishes, except a small share kept as record.
- Possibility flows toward wherever more is being taken in.
- Possibility on the move keeps its direction until an event turns it.
- Possibility on the move is not free; what it uses becomes record.
- Space is just who passes possibility to whom. Sliding places around, relabelling them, or resetting a place's clock costs nothing: there is no backdrop.
- When two routes bring possibility to one place, they combine the way waves do.

Commitment (the C rules):
- Matter is an event that, on finishing, takes in the free possibility next to it for its next round. It stops when none is near.
- Each round takes in one quantum, ħ. How often the rounds come due is the mass.
- Each round keeps a small share of its quantum, δħ (δ is a small number of CO's own), as record. The record only grows: that is the arrow of time.
- At the beginning, every place was overfilled and everything committed at once.
- A measurement is an event taking in a passing quantum through a matching channel; once the chain of contacts reaches N quanta, it cannot be undone.

The full list, with equations and grades, is in [`TECHNICAL_APPENDIX.md`](../TECHNICAL_APPENDIX.md).

## What follows

**Time** is matter's count. There is no clock of the world, only counts, compared:

$$\frac{\text{time at } A}{\text{time at } B}=\frac{N_A}{N_B}.$$

**Mass** is how often the rounds come due. Each round takes one quantum, so a thing of mass m ticks at

$$\omega=\frac{mc^2}{\hbar},$$

the frequency physics already gives every particle.

**The vacuum** is possibility with nothing happening: no count, so no time.

## Gravity

**Why clocks run slow near matter.** A clock resting near matter finds less of the possibility around it free (call the fraction not free h), so it has less to tick on:

$$\text{rate}=\frac{mc^2}{\hbar}\,(1-h).$$

Every kind of clock slows by the same factor. That is gravitational redshift.

**Why there is a pull.** Each tick keeps a crumb as record, so matter is a steady drain, and possibility flows in from around it. In the static case

$$\nabla^2\ln P_{\text{free}}=\sigma\,\delta(\mathbf r)\quad\Rightarrow\quad \frac{P_{\text{free}}}{P_\infty}=e^{-U},\qquad U=\frac{GM}{c^2r}.$$

The first part is Newton's 1/r. The next part bears on Mercury's orbit, and Mercury's measured orbit picks one of two ways to write the rule (a number fixed by data, β = 1). The inflow alone is far too slow to carry a changing pull; the network's places and links carry it.

**Why things fall.** Ticks are slower where h is higher, so a moving wave of matter turns toward matter, as light turns toward the thick side of a lens:

$$\mathbf g=c^2\nabla h,$$

the same for every mass. Falling is just moving straight in a medium that slows clocks.

**Light.** The same h lengthens routes, so light passing the Sun bends by

$$\delta\varphi=\frac{4GM}{c^2b},$$

Einstein's value, twice Newton's. This needs one number fixed by measurement: γ = 1, from the delay of radio signals from the Cassini spacecraft passing the Sun.

**Waves and the full theory.** Because moving places and resetting clocks cost nothing, the only allowed cost for the network being out of step is Einstein's, at least for small ripples. Assuming the same holds for large ones, plus a few standard assumptions (the cost is local, smooth, and treats all motions alike), Einstein's full equations are the only consistent choice (a known theorem does this step). So gravity has waves that stretch space in two ways (two polarizations), and black holes look as Einstein said from outside. This holds in the smooth, long-wavelength picture; on CO's own lattice, beyond small ripples, it is still open.

**On CO's own lattice.** How gravity enters matter's step is a choice (through the clock, the stretch of the hop, and a drift), still a candidate. With it, simulations in one and two dimensions show free fall at Einstein's rate, light bending twice the simple value, two bodies attracting only after each one's pull has crossed to the other, the sideways push of moving and rotating space, a fall through a black hole's edge along Einstein's path with light escaping from just outside it and swept in from inside, and a ball of matter collapsing into a black hole on time (in a simplified radial version). A spinning ring of matter drags the space inside it around with it. In three dimensions, in a weak, even field, falling is the same along the directions tried (an edge of the cube and its long diagonal), and light bends twice the simple value, also when passing a single mass. A spinning body in three dimensions and stronger fields are still open.

**Where CO differs.** CO takes gravity's source to be what a body actually engages, not its undecided quantum state (a choice, still a candidate). So gravity cannot entangle two masses. If experiment shows that it can, CO's gravity is wrong.

**Three dimensions.** In one or two dimensions there are no gravity waves; in four or more there are no stable orbits; in even dimensions signals leave echoes forever. Three is the only dimension consistent with what is observed. That is a consistency check, not yet a reason.

## The universe

**The beginning.** The first possibility is in no place at all. It cannot stay uncommitted, so it commits, all at once: each first commitment makes a place. The first places are overfilled, so they go on committing, and possibility moving between them makes the links between them. Those events spread possibility into new places until every place is below the limit and the rush stops. That rapid making of places looks like inflation, with its own end, but short: about 6 e-folds, a growth of a few hundred times in length, against inflation's 60 e-folds. This is a shape only: no numbers yet for the ripples it left.

**Expansion.** New places appear in empty regions at a steady chance per place. That steady chance is the cosmological constant, Λ, which drives the accelerating expansion. Its value comes from data. Newton's law on a growing shell gives the expansion rate H of the matter and radiation eras (Friedmann's equation):

$$H^2=\frac{8\pi G}{3}\rho-\frac{k}{a^2}+\frac{\Lambda c^2}{3}.$$

## Quantum mechanics

**Waves.** Matter has a phase: where it is in its cycle. For a particle on a resolved path at one rate, a nominal tick corresponds to one radian of phase, not a whole turn. When two routes meet, the only consistent way to combine them is quantum mechanics' rule:

$$p=\left|\sqrt{p_1}\,e^{i\theta_1}+\sqrt{p_2}\,e^{i\theta_2}\right|^2 .$$

**Chances.** The chance of an event somewhere is the possibility there. That is the Born rule, taken as a definition, not derived.

**The electron.** A particle moving on a network with no backdrop needs four components, not one number per place. Matter steps on the lattice by a short flow that treats every direction of the cube alike (α and β are Dirac's matrices, k the wavenumber in each direction, τ_f the step's length in ticks, a convention, m the mass):

$$U=e^{-i\tau_f H},\quad H=\sum_j \alpha_j\sin k_j+\beta\Big(m+r\sum_j(1-\cos k_j)\Big),\quad r=\tfrac12 .$$

At long wavelengths this is Dirac's equation: the electron, with spin ½. A lattice also carries extra copies: patterns that never commit. The small extra term (the r term) gives them enormous rest energy, at the hop scale. They must not be particles: as particles they would fall at about 0.6 of matter's rate. Treating their weight as not-matter is a choice.

**The moving clock.** A particle's commitments are shared between ticking and travelling: travelling is committing too, so a moving clock ticks slower: time dilation.

**Charge and light.** A relation also carries which way possibility passed. Its field equations are Maxwell's. Charge is a sign a particle carries; the antiparticle is the same particle with the sign reversed. The strength of the force, 1/137, comes from data.

**Atoms.** With two particles, the standard two-body constructions give helium, positronium and hydrogen's 21 cm line.

**Why electrons don't share.** In three dimensions, swapping two identical particles twice is a loop that shrinks to nothing, so one swap can only keep the sign (+1) or flip it (−1). Which: one swap can be turned into one particle making a full turn around the other (an assumption, still a candidate). An electron's state flips sign under a full turn, so two electrons cancel and cannot share a state. Light doesn't flip, so photons pile in.

**No collapse.** A particle left alone is never resolved in position, however big: its renewals leave no which-way record. Resolution needs an engagement: a contact whose chain reaches N quanta. N is a constant of CO's own, set only by experiment; present data say N is at least about 50.

**The nucleus.** "Colour" is the name physics gives the strong force's charge. In CO there are two kinds of matter as far as colour goes: the electron, a particle, and the quark, a pattern whose colour-neutral whole commits. A quark comes in three states, the three colours, which are like three directions an arrow can point in a small inner space that has nothing to do with ordinary space. Only colour-neutral combinations are seen: a quark with an antiquark, or three quarks together. The three is chosen to match measurement. With that, and the colour field's strength put in by hand as in standard physics, confinement's strength and the proton's mass follow by matching to lattice QCD (the standard computer simulations of the strong force). The quark masses go in as measured, as in the standard theories; the quark charges are not supplied.

**The fence.** A proton is three quarks that share one commitment and one clock. Its commitment lands at a place drawn from where the three are spread, so the beats fall to the quarks by turns, with nothing recording which; no quark has a clock of its own. Each quark sends out one whole unit of the colour field, and that unit begins and ends on the proton's own quarks; it cannot be split or dropped. What the proton holds pushes empty space's own colour background out of the way, and empty space pushes back. So a proton at rest is a bag: inside it the colour field spreads out and its pull falls off with distance. Pull two quarks apart and the push from outside squeezes the field between them into a narrow tube, the fence. The tube keeps its width however long it gets, because the same unit is squeezed by the same push, so every extra stretch costs the same again and the cost grows in step with length, E = σL. That is the fence's picture of why a quark cannot be pulled out alone. Three quarks far enough apart are joined by three legs meeting at one point, a Y, and a stretched fence that holds enough to make two new wholes snaps into two. Light's field also comes in whole units, but nothing pushes on it, so it spreads at every distance. These are the shapes the strong force is seen to have. A closed unit of the colour field with no quarks in it would be a whole of its own, and it commits as one; none has been found by experiment, though computer simulations of the strong force have them. What makes a set of quarks one thing with one clock is that its colour field closes on its own quarks, not spread into a crowd, and stays that way for long enough to tick about once (chosen, candidate). In the hot early universe every quark's field is lost in the crowd, so no set of light quarks ticks; a tightly bound heavy pair, such as the Υ (two bottom quarks), holds together inside that heat and keeps ticking while it lasts. A struck proton keeps one clock until its fence snaps, and then there are two wholes, each with its own clock. The fence's strength σ is put in as measured. Since in CO mass is how fast a thing renews, the fence and the confined motion count toward a proton's weight, which fits the quark masses supplying only about a tenth of it (chosen, candidate; shapes, not new numbers).

**Decay, and the weak force.** A free neutron turns into a proton, an electron and an antineutrino in about fifteen minutes on average. In CO that change is a passing, not a making: it belongs to how patterns move between commitments, and a commitment records only what is the same either way. So an undisturbed neutron is "neutron" and "proton with an electron and an antineutrino" at once, and nothing settles which until something engages it (interacts with it and leaves a record). The same holds for particles that flip between kinds as they fly (neutral kaons, neutrinos): they could not do it if their beats recorded their kind. Through the change the heavy particle's chain of commitments runs on unbroken, neutron or proton; the electron's and the antineutrino's chains begin at the engagement (chosen, candidate). Why a neutron is so nearly a proton: almost all of either one's rhythm is the bag, and the bag cannot tell an up quark from a down. Only two small things can: how strongly each quark is tied to the background in empty space that gives it its own small mass (next paragraph; the down about twice as strongly as the up, both tiny beside the bag), and electric charge (which weighs on the proton). The first wins, so the neutron is heavier, by about one part in 700, and that sliver is the downhill its decay runs (a reading; why the down is tied more is not known). A neutron inside a stable nucleus does not decay because the change must run downhill in energy, and there the binding takes the downhill away (standard).

**Three forces, one form.** Light, the strong force and the weak force each belong to a label that matter carries (charge; colour; and kind: up or down for quarks, electron or neutrino for the light particles), and each label sends out a field along the connections between places. What differs is what empty space does to that field. Nothing presses on light's, so it spreads and reaches across any distance. Empty space pushes back on colour's, squeezing it into the fence, so quarks are confined. And empty space soaks up the weak one, so it dies out within about 2.5 × 10⁻¹⁸ metres, hundreds of times smaller than a proton: that is why it is short-ranged, and so feeble at everyday energies. The last two are two ends of one thing. Not supplied: why the weak force acts on only one of the electron's two hands (its left- and right-handed forms, which its mass joins), the size of whatever soaks its field up, and its coupling. With one hand labelled, an electron's flip between its hands has to pass the label to that background and back, so the electron's mass, its rhythm, rides on it; a proton's rhythm is mostly its bag and does not (the whole paragraph a reading: standard physics in CO's words).

## Where it stands

**What it does.** From two starting things and a short list of rules, it reaches the classic tests of gravity (two numbers fixed by data), gravity waves, an inflation-like start, the expansion eras, three dimensions, the electron with its charge and spin, and, by matching to standard constructions, atoms and the nucleus. It has no tested prediction that differs from established physics, and no number matched where the standard theories are silent.

**What it borrows.** Many results come through known theorems and constructions; where a rule was a choice, the result is a reconstruction, not a derivation. The quark and lepton masses and 1/137 go in as measured, as they do in the standard theories; the weak force is described, not built: its hand, scale and coupling go in as measured.

**Its weakest point.** The lattice picks a rest frame (this comes with the grid, the stand-in; whether a web without such a frame is free of what follows is open). Once quantum corrections come in, different species could get slightly different top speeds unless those speeds are set equal by hand. The tuning is kept in the stand-in on purpose: the same frame is what makes the photon and neutrino tests possible, and the only known way out would remove the photon test (and, in one form, the neutrino test). So it stands at tree level: the simplest level, before those quantum corrections.

**How it could be tested.** Four ways, each in [`ONE_PAGE.md`](../ONE_PAGE.md) and [`TESTS_FOR_EXPERIMENTERS/`](../TESTS_FOR_EXPERIMENTERS/):
- Gravity should never entangle two masses.
- The number N should be the same in every system.
- Very high-energy photons should split into electron pairs above a ceiling (a test of the grid, not of CO's core: it needs the web to have a rest frame of its own, as the grid has): roughly 9–16 PeV (peta-electronvolts) at the present candidate bound, higher if the hop is smaller, and the same for every source in a given direction. The highest seen so far is 3.7 PeV.
- Very high-energy neutrinos crossing the Earth should change kind slightly more than standard physics says, more so at higher energy (candidate; on the same condition as the photon test). IceCube sees none yet, which bounds the hop at about 10⁻³² m.

**Relatives.** Causal sets; energetic causal sets (Cortês and Smolin); lattice fermions and quantum walks; event-based quantum theory (Haag, Blanchard–Jadczyk); quantum graphity; loop quantum gravity.

Independent, speculative, not peer-reviewed.
