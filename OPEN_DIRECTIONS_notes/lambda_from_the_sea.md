# Λ from the sea: does a birth cost the colour field a fixed amount?

Open. A shape taken from outside and read in CO's terms; nothing here is shown. Source: Lee, van de Bruck, Di Valentino, Van Waerbeke and Zhitnitsky, "Evolving Dark Energy Is Vacuum Energy After All", arXiv:2606.20036, building on Zhitnitsky's earlier papers and Van Waerbeke and Zhitnitsky, arXiv:2506.14182. Numbers: the short script at the end.

## In plain words

- **The paper's idea.** Dark energy is the difference between the vacuum's energy in an expanding universe and in a still one. It comes from the strong force's vacuum, with no new field, and it rises and falls with the expansion rate.
- **Why CO should look.** CO now takes Λ from data, as a constant birth chance. The sea's energy on a growing web against a still one is what runs D11 measured on a line, with no forces: it fell as about the cube of the expansion rate. The paper claims a piece that falls only as the rate itself, from the strong force.
- **What it would give.** Λ would stop being an input: the birth chance in empty space would come from the nucleus's energy scale and G.
- **What it would cost.** A birth would have to cost the colour field something, which needs loops of relations and is not shown. And the birth chance would no longer be constant on the way to its final value.

## The paper's shape

The dark energy density is the vacuum's energy in the expanding universe less its value in flat space, and it is taken linear in the expansion rate,

$$\rho_{DE}=\beta\,c_H\,\Lambda_{QCD}^3\,H ,\qquad H^2=\frac{8\pi G}{3}\rho+\bar H\,\beta\,H ,\qquad \bar H=c_H\,\frac{8\pi G}{3}\Lambda_{QCD}^3$$

(natural units), with c_H a pure number and β a switch that runs from 0 at early times, where the expansion rate changes too fast for the vacuum to follow (the paper's condition is |Ḣ|/H ≪ H̄), to 1 in the far future. The linear term is argued from tunnelling between the strong force's vacuum sectors, a property of the whole field; it is computed on a hyperbolic space and in a weakly coupled model, and its extension to the expanding universe is a conjecture. The switch's form is chosen, not computed. No field is added, so only the background expansion changes. Fitted to the microwave background, DESI's distances and supernovae, the model gives H̄ = 58.8 (+3.5, −4.3) km/s/Mpc and a switch near z = 0.68; against ΛCDM it is favoured on the combined data by the Bayesian evidence (ln B = 2.0 or 1.7, by supernova set), on the microwave background alone it is not told apart from ΛCDM (ln B = −0.7), and the usual two-parameter evolving model fits a little better by χ². A modest case.

## In CO's constants

With G = δc³ℓ²/(4πħ) and L = ħc/Λ_QCD the strong force's length (2.0 fm at 100 MeV), the final rate is

$$\bar H\tau=\tfrac{2}{3}\,c_H\,\delta\left(\frac{\ell}{L}\right)^3 ,\qquad \bar\lambda=3\bar H\tau=2\,c_H\,\delta\left(\frac{\ell}{L}\right)^3 \ \text{births per place per tick},$$

or 8π c_H ℓ_P² c/L³ = 2.6 × 10⁻¹⁶ c_H per place per second, whatever ℓ is. Read by volume: in empty space there are 2c_Hδ births a tick in each volume L³. CO's present birth chance, λ_b = τc√(3Λ) = 5.5 × 10⁻¹⁸ per place per second, would be met with c_H = 0.021 at Λ_QCD = 100 MeV; the paper's fitted H̄ corresponds to c_H = 0.022, and its rough estimate of 26 to 53 km/s/Mpc to 0.010 to 0.020 (the paper's own rough value for c_H, a quark mass over Λ_QCD, is 0.01 to 0.02). The strong scale enters as its cube, so c_H moves by a factor of eight for a factor of two in Λ_QCD.

In births per place per tick, b = 3Hτ, CO's constraint now reads b² = b_m² + λ_b², with b_m the part set by what is there. The paper's reads

$$b^2=b_m^2+\bar\lambda\,\beta\,b .$$

In empty space both end at a constant chance (b = λ_b, or b = λ̄). They differ on the way: the paper's Λ part is the fixed chance times the births' own rate.

Per place, the density above is an energy of (c_H/3)(ℓ/L)³ ħc/ℓ for each birth per place per tick: the sea would hold energy in proportion to how fast places are being born around it.

## What CO would have to show

1. *A cost that follows the birth rate.* On a line, with no forces, the sea's energy left by births falls as about H³ when the joining time follows the expansion (run D11), and the bath a place sees carries energy as H² in one dimension. A piece linear in H is neither. The paper's comes from tunnelling between vacuum sectors, a property of the whole field that a line with no forces does not have. In CO the colour field is a matching on the relations (C9), and a new place changes the loops that pass through it. Whether a join then costs the colour field an amount that does not shrink as the join slows is the question. Not shown; no run. The smallest test is a web with loops and a matching on its relations (a phase as the simplest stand-in), one place joining.
2. *That it stays.* A fixed amount per birth that then thins like light gives a constant density, not one that follows H. The energy must sit in the sea as long as the births go on at that rate and no longer: a response to the rate, as the paper's is, not a deposit.
3. *That it pulls as Λ does.* Its pressure must be the negative of its density in the limit. The paper takes this from the vacuum's form; in CO it would have to come out of the constraint (expansion as births at the river's rate).
4. *The switch.* The paper turns the effect off where the expansion rate changes too fast. CO has a split of the same kind: in the first epoch places are made at once by commitments, and since then they are born of the expansion and join over c/H (chosen, candidate). Whether that split gives the switch, and at what epoch, is not worked.

## What it would change if it held

- λ_b would no longer be a constant of CO's own from data: it would be 2c_Hδ(ℓ/L)³ per tick, with L from the nucleus's scale (itself an input) and c_H to be computed.
- "Λ's constant birth chance" would become constant only in empty space at late times. Dark energy would evolve, as DESI's distances hint (not settled). CO as it stands gives a density that never changes; if the hint firms up, the constant chance needs a part that changes with time whether or not this shape is the reason.
- It would tie the quark work to the expansion: one scale for the nucleus and for Λ.

## Set against the data (run D13)

The three forms were fitted to DESI's DR2 distances, the compressed CMB prior and Pantheon+ (`WORKSPACE/D13_expansion_fit/`, registered).

- The constant chance, b² = b_m² + λ_b²: χ² = 1420.8 for 1,605 points (15.1 for the 16 distance and CMB points). A good fit; it is the standard flat fit.
- The chance following the birth rate at all times, b² = b_m² + λ̄b: worse by 264. Excluded.
- With the paper's switch, b² = b_m² + λ̄βb: better than the constant chance by 9.4 for two parameters, on the registered line (ΔAIC = −5.4 against −4); the usual two-parameter model is better by 7.5. The fit gives H̄ = 57.1 ± 4.5 km/s/Mpc and a switch at z = 0.82 ± 0.22, the paper's own within its errors.

The chance in empty space agrees within the fit's error, 5.54 × 10⁻¹⁸ per place per second against (5.5 ± 0.4) × 10⁻¹⁸, the second an extrapolation of the switch's form. So the data do not ask CO to change its final birth chance; they lean weakly toward a chance that was different on the way, and the simplest form of that is excluded: if the chance follows the birth rate at all, it cannot at all times. The paper's switch is one form that fits, CO has no reason for it, and item 4 above is then the heart of it.

## Cautions

- The paper's linear term is computed in simpler settings and carried to the expanding universe by conjecture, and its switch is put in by hand; the fit's support is modest and depends on the data set.
- c_H = 0.02 is read off from Λ and an assumed 100 MeV, not predicted; the paper's introduction uses 170 MeV, which would divide c_H by five.
- CO has no web with loops and a colour matching on which a join has been run, so item 1 is untested in any form.
- An aside, numerology until shown otherwise: the a₀ route's cH/2π with H = H̄ = 58.8 km/s/Mpc is 0.9 × 10⁻¹⁰ m/s², against the 1.2 × 10⁻¹⁰ measured.

Grade: shape, from outside; items 1 to 4 open.

```python
import numpy as np
hbar, c, lP, MeV, Mpc = 1.0546e-34, 2.998e8, 1.616e-35, 1.602e-13, 3.086e22
L = hbar*c/(100*MeV)                      # 1.97e-15 m
k = 8*np.pi*lP**2*c/L**3                  # births per place per second, per unit c_H: 2.56e-16
print(5.5e-18/k, 3*58.8e3/Mpc/k)          # c_H for CO's birth chance, and for the paper's fitted rate
```
