# Two papers and two different uses for CO

[Relay experiment](SAME_RULE.md) · [CO's earlier chiral lattice note](../chiral_lattice.md) · [Mirror contact](../mirror_contact.md) · [Trading](../the_trading.md)

## Craig gives us an interaction to test

Nathaniel Craig, [Hamiltonian Formulation of Chiral Lattice Gauge Theories](https://cdn.openai.com/pdf/e30847dd-30ae-4b10-94c2-d0797c97be47/hamiltonian-formulation-of-chiral-lattice-gauge-theories.pdf), especially Eq. (2), supplement S2, S7A and S8. This is distinct from the earlier overlap work in the CO notes.

CO's proposed inner ring produces a second set of particles with the opposite handedness. Why would those companions be absent from familiar low-energy observations? Craig gives an explicit Hamiltonian in three spatial dimensions plus time. A fluctuating field pairs unwanted modes and raises the energy required to excite them while retaining gauge symmetry. One construction gives a controlled finite-lattice result at weak coupling. A second is aimed at feasible simulation. The paper does not put these interactions on CO's two walls or supply a reason for one wall to be selected.

**The closest contact with CO is the count.** A finite filled sea with strictly conserved fermion number leaves holes when fermions are raised. Craig's pairing allows different numbers in the vacuum. In the studied gauge cycle the light sector gains three quarks and one lepton per generation. That is exactly the change in the earlier CO discussion of trading. It keeps the difference $B-L$ on that cycle while changing $3B+L$ by four per generation. CO's proposed transfer between walls keeps a larger count across the ring. Those are different microscopic mechanisms.

### Our checks

[Local matrix and charge check](pairing.py) · [Output](pairing.txt)

We reconstructed the symmetric flavor matrix in Eq. (2), omitting the common antisymmetric spin factor. Choose the five coordinate directions and 256 seeded complex unit vectors for the pairing field $X$. All 16 singular values are one to numerical tolerance in every direction. Deleting the paired singlet leaves rank 14 on the 15 remaining components. Taking the field to zero removes this coupling. This checks the local algebra for fixed orientations. It says nothing by itself about a gap for a fluctuating field on a whole lattice. The proof of that stronger result in Craig's setup requires substantially more work.

For the Standard Model subgroup use the conventional assignment $\chi=5(B-L)-4Y$. In the order $10,\overline5,1$ the charges under $\chi$ are $1,-3,5$ and $X$ carries $-2$. The corresponding $B-L$ charges of the three color and two weak components of $X$ are $(-2/3,-2/3,-2/3,0,0)$. Our exact arithmetic gives zero total $Y$, $\chi$ and $B-L$ in all 40 component terms of the three pairings, counting the field and its conjugate correctly.

| Part of the construction | Result under this assignment |
|---|---|
| Pairing the sixteen $R'$ components with $X$ | Neutral |
| Majorana pair of the separate $L'$ singlet | Carries $\chi=10$ and $B-L=2$ for pair creation |
| Light fifteen alone | Linear and cubic $\chi$ sums are $-5$ and $-125$ |
| Adding a charge-five singlet to that count | Both sums vanish |

Craig explicitly discusses this obstruction in S7A (PDF page 118). Conservation of $B-L$ in the demonstrated process does **not** establish an exact continuous microscopic symmetry. The auxiliary singlet is distinct from the light right-handed neutrino in [CO's working proposal](../weak_mirrors.md). The tested cycle also gives no rate for proton decay or vacuum tunneling. See S8, PDF pages 127–128.

**Recommendation.** Keep the local pairing as a candidate for a separate mirror experiment. Test a light singlet plus a count-preserving partner for the auxiliary singlet before adopting any change. Require a light handed spectrum, a heavy unwanted sector, a consistent charge budget and a reason for selecting one wall. Adding up charges passes only the first algebraic hurdle. Nothing here establishes a new CO rule or a mechanism for feeding a relation.

## De Luca, Silverstein and Torroba give us a useful way to test stability

G. Bruno De Luca, Eva Silverstein and Gonzalo Torroba, [A Frontier de Sitter model in M theory](https://arxiv.org/pdf/2612.30255), especially §§1.1, 4, 5.1–5.6 and 6.

In their model large contributions nearly cancel. Smaller effects then determine whether the internal geometry can settle into a state with positive four-dimensional vacuum energy. A minimum in an averaged description could disappear once other fields are allowed to adjust. The authors examine coupled variations, impose the warp constraint, estimate relaxation and test corrections to the energy barrier. Their conclusion depends on assumptions about local sources and the effective theory. Section 6 discusses the additional difficulty of including realistic particle physics.

There is no derivation here of CO's local rules, release times or end of a relation. The useful idea is to let hidden degrees of freedom move **together** before calling a state stable. In the relay test, a slow first flight and a fast second one can use every bit of timing slack. An otherwise harmless difference in clock rates then breaks continuity. Checking only averages or varying one input at a time misses it. The relay calculation is our own and uses no M-theory dynamics.

These are targeted comparisons. We have not independently verified the papers' full proofs, simulations or supporting software.
