# A meson's fence spinning: mass against spin (desk)

**Asked.** A quark and an antiquark with a fence between them make a straight line. Spun end over end, does the fence give heavier mesons more spin, with the right slope, from σ alone?

Numbers: [`regge.py`](regge.py), output [`regge_out.txt`](regge_out.txt).

## The fence spinning

Take the fence as a straight line of length 2R with energy σ per length in its own frame (one whole quantum per grain, the fence), spinning about its middle with its ends at light's speed (quarks of little mass). A piece at radius r moves at v = c r/R, so its energy is raised by 1/√(1 − r²/R²). In units with ħ = c = 1:

E = 2∫₀ᴿ σ dr / √(1 − r²/R²) = πσR,

J = 2∫₀ᴿ σ (r²/R) dr / √(1 − r²/R²) = ½πσR²,

so

**J = α′E², α′ = 1 / (2πσ).**

Heavier means more spin, with mass squared rising in step with spin. The slope is set by the fence's strength alone.

## Against the mesons

With σ ≈ 0.18 to 0.19 GeV² (the value taken from the force between heavy quarks and from the lattice):

α′ ≈ 0.84 to 0.88 GeV⁻².

Measured:

| Family | Spins | Slope (GeV⁻²) |
|---|---|---|
| ρ(775) → ρ₃(1689) | 1 → 3 | 0.89 |
| a₂(1318) → a₄(1967) | 2 → 4 | 0.94 |
| ρ(775) → a₂(1318), one trajectory the two families share (exchange degeneracy) | 1 → 2 | 0.88 |

The fence's slope sits within about 10% of the measured ones (0.5 to 11%), with no number fitted to them: σ was taken from elsewhere.

## What is CO's and what is not

- **Not new.** The spinning string and α′ = 1/(2πσ) are Nambu's (1970; also Nielsen, Susskind and Goto) and the old string picture of the hadrons; that the force's strength and the slope agree is known.
- **CO's part.** The fence gives a reason the line has a fixed energy per length and does not thin as it spins: whole quanta on every grain. In CO that is what makes the line a string. That the energy per length is the same in the fence's own frame at every speed assumes the step's long-wavelength behaviour is Lorentz-invariant, as CO already takes it, with the frame caveats (MATTER).
- **Not given.** Where each family starts (the intercept: the ρ at spin 1 rather than at zero mass), which needs the quarks' masses, the ends' own motion and quantum corrections; the spacing between families; the pion, which lies off the line for its own reason (the background's ripple, triangles_and_gears.md).

## Grade

Reading: with the fence (chosen, candidate) and σ as an input, the slope of mass squared against spin follows, and it matches the mesons to about 5 to 10%. A consistency check of the fence across two different measurements (the force between heavy quarks, and the spins of light mesons), whose agreement was already known.
