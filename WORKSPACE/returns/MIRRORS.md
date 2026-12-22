# Can we change the singlet without losing the desired count?

[Main results](RETURNS.md) · [Earlier reading and local matrix](../same_rule/PAPERS.md) · [Calculation](singlets.py) · [Output](singlets.txt)

**The count works in a simplified model. The separation in energy can fail even when every local pairing is equally strong.** The relative orientation of the field and its connections matters.

## The change

Nathaniel Craig's [Hamiltonian Formulation of Chiral Lattice Gauge Theories](https://cdn.openai.com/pdf/e30847dd-30ae-4b10-94c2-d0797c97be47/hamiltonian-formulation-of-chiral-lattice-gauge-theories.pdf) gives the starting interaction in Eq. (2). See S2 and S7A, particularly PDF pages 19 and 118. In his setup the 15 light fields in one generation lack a singlet. The auxiliary sector has 16. His auxiliary singlet on the left has a Majorana term that pairs it with itself. Under the usual assignment that term changes the count $B-L$ by two. A demonstrated gauge cycle that keeps $B-L$ and an exact symmetry of every microscopic interaction are different requirements.

Here we try CO's [working choice of a light singlet](../weak_mirrors.md). Give both the original left and right sets $L,R$ a sixteenth component. Couple the new right singlet to the auxiliary left singlet $L'$ by an ordinary Dirac mixing, the same way we couple the other 15. Keep the new left singlet in the light sector. Remove the auxiliary Majorana term. Keep the pairing field $X$ on $R'$.

In the Standard Model subgroup use $\chi=5(B-L)-4Y$. The new mixing contains one conjugate field, giving $-1+1=0$ for $B-L$. The light $\chi$ and $\chi^3$ sums change from $-5,-125$ to $0,0$. All 40 component terms of the retained pairing are neutral with the assigned charges of $X$ included. These checks concern the proposed total charge including the field. They do not imply that a fixed external background can never exchange charge with the particles. The stronger particle count $3B+L$ is not secured.

This is our own four-block test on one lattice with static fields. Craig's multiple scales, gauge dynamics, rotor fluctuations and bounds on the interacting spectrum are absent. The question here is whether the changed algebra survives even simple tests before attempting a full construction.

## Uniform field

Use a unit lattice spacing, $v=|\sin k|$ (Euclidean norm over three components), $w=r\sum_j(1-\cos k_j)$ and real mixing $b$. At one helicity, order the blocks as $L,R,L',R'$. The normal Hamiltonian is

$$
h=\begin{pmatrix}
-v&w&0&0\\
w&v&b&0\\
0&b&-v&w\\
0&0&w&v
\end{pmatrix}.
$$

Pair the last block with strength $\Delta$ using the earlier symmetric unitary flavor matrix $N(X)$ and the spin singlet. In the time-reversed hole basis the diagonal blocks are $h,-h$. For a uniform field the flavor dependence factors out because the other terms act identically on all flavors and $NN^\dagger=I$. Write $M$ for the off-diagonal part of $h$ and $P=\mathrm{diag}(0,0,0,1)$.

Squaring gives $v^2$ plus the squared singular values of $M+i\Delta P$. The kinetic signs alternate across neighboring blocks, and the kinetic term commutes with $P$. Expanding the determinant of $M+i\Delta P$ along its first row gives $w^4$. Hence a zero requires both $v=0$ and $w=0$. For $r>0$ only the origin qualifies. At the origin the four singular values are $0,|b|,|b|,|\Delta|$. The only unpaired block there is the desired $L$, including the extra singlet.

The code checks this identity against direct diagonalization at 1,331 momenta for each of five parameter sets. At $b=r=0.5,\Delta=1$ the second branch has a sampled minimum of 0.5. This number is a grid result. Removing $b$ or $\Delta$ creates unwanted zeros at the origin. Removing $r$ restores unwanted corners.

## Change the relationship between adjacent sites

Use even and odd planes perpendicular to the first axis. Keep a unit vector on each plane. Rotate the odd one within the weak doublet by an angle from zero to 180 degrees. Keep the hopping links fixed at identity. This period-two background couples momenta zero and $(\pi,0,0)$. We diagonalize that complete folded block with all 16 flavors, both momenta and particle and hole coordinates, for one spin block.

| Angle | Zero eigenvalues | Magnitude of eigenvalue 33 in order of absolute value |
|---:|---:|---:|
| 0° | 32 | 0.50000 |
| 90° | 32 | 0.33028 |
| 162° | 32 | 0.06968 |
| 178.2° | 32 | 0.00698 |
| 180° | 64 | 0 |

The counts include particle and hole doubling. They are **not** counts of distinct particles. The first 32 represent the intended light block. At opposite orientations a second set reaches zero. This holds at both endpoints of the test for all 27 positive parameter triples chosen from 0.25, 0.5 and 1.

Why? At exactly opposite orientations the average pairing vanishes. The pairing couples $R'$ at zero only to its hole partner at the other momentum. The normal block at that other corner is invertible and purely off-diagonal between the two sublattices of the four-block chain. Its inverse therefore has zero diagonal element on $R'$. Eliminating the corner cannot generate a nonzero mass for $R'$ at zero. Our direct numerical check reproduces the extra zeros.

**Coordinate control.** Flip the weak doublet on odd planes and transform the hopping links consistently. That is a change of basis. The entire tested spectrum returns to the uniform result, with 32 zeros and the next magnitude 0.5. The failure requires a relative change with respect to transport between planes.

This is an extreme, short-wavelength texture. It may be expensive or excluded in a dynamical model. We have shown where a proof based solely on local pairing strength would fail in this toy. We have not shown a failure of Craig's result, a gap for CO's actual wall construction, or a new physical particle. The next useful check is a bound on variations measured after transporting the field across a link, followed by a test with dynamical fields.
