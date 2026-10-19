# A quantitative unrestricted lower bound: 50/33

Research date:2026-10-19. The strongest independently checked result in this
track is the **uniform lower bound**

\[
                   c(5,7)\ge\frac{50}{33}
                   =\frac 32+\frac 1{66}.
\]

This is an unrestricted entropy bound, applying to nonlinear as well as
linear perfect schemes. Combined with the verified construction, the interval
is now [50/33,8/5]. The exact unrestricted optimum is still unresolved.

The new ingredient is a spectator-preserving almost-entropic extension from
Csirmaz, *Revisiting the Stability of the Ingleton Inequality: A
Tropicalization-Free Approach*, arXiv:2607.16773, Construction 2 and Lemma 7
(2026), https://arxiv.org/pdf/2607.16773 . The conditional initialization and
sharper averaging below were checked independently by the root/literature
tracks; see `notes/robust_literature_round4.md`. This corrects the earlier
assumption that exact Double Markov supplied only finite nonattainment.

## The finite conditional time chain

Normalize H(S)=1. Write A=X 86, B=X 23, C=X 54, E=X 22, using participant masks.
Thus E is a common subtuple of A,B,C. Define

\[
 d=I(A;B\mid C)+I(A;C\mid B),\qquad J_0=I(B;C\mid E).
\]

The source construction can start at U 0=E and preserve the entire original
eight-variable entropy vector, with all remaining variables as spectators.
For every finite time horizon it gives jointly almost-entropic auxiliaries
U_i such that

\[
 H(U_i\mid BC)=0,\qquad H(E\mid U_i)=0,
\]

\[
 e_i:=H(U_i\mid B)+H(U_i\mid C)\le i\,d,
\]

\[
 J_{i+1}:=I(B;C\mid U_{i+1})=I(B;C\mid A,U_i).
\]

The two individual leakages also obey
H(U_i|B)<=i I(C;A|B) and H(U_i|C)<=i I(B;A|C).
No exact common-function assumption H(U_i|B)=H(U_i|C)=0 is made when d>0.
The construction does not require the U_i to be nested or mutually
independent.

Put r_i=I(A;BC|U_i). A Shannon identity gives

\[
 r_i=I(A;B\mid C,U_i)+I(A;C\mid B,U_i)
                  +J_i-J_{i+1}\le d+J_i-J_{i+1}.
\]

For example, because U_i is determined by BC,

\[
 I(A;B\mid C,U_i)=I(A;B\mid C)-I(A;U_i\mid C)
                      \le I(A;B\mid C).
\]

Average r_i+lambda e_i over i=0,...,k-1. The J terms telescope, with
J_k>=0, so **one** index i satisfies

\[
 r_i+\lambda e_i\le
 \left(1+\lambda\frac{k-1}{2}\right)d+\frac{J_0}{k}.
\]

For lambda=1,k=4, a single U therefore satisfies

\[
 H(U\mid BC)=H(E\mid U)=0,\qquad
 r+e\le\frac 52 d+\frac 14 J_0.                 \tag{R}
\]

The selected U may depend on the weighting and the time horizon. We never
assume simultaneous satisfaction of separately optimized selection bounds.
This inequality is valid in an almost-entropic extension; Shannon
inequalities, perfectness equations, and rational weighted sums remain valid
there. It consequently supplies a uniform lower bound for every actual
finite perfect scheme and for their limits.

## The exact certificate for 50/33

`robust_round4/entropy/sharpened_k_4.json` stores a feasible rational primal
point and 24 nonnegative rational dual weights for the model consisting of:

* the full nine-variable elemental Shannon inequalities on the original
  secret/seven shares plus U;
* original perfectness and the two exact dependencies in(R);
* the valid approximate-extension inequality(R);
* dihedrally symmetric original participant entropies, leaving 17 orbit
  coordinates, with no endpoint values fixed.

The objective is the singleton share entropy, with no assumed upper cap.
The rational optimum is 50/33. The independently implemented standard-library
checker reconstructs every original access constraint, functional-dependency
substitution, elemental Shannon row and extension row, checks the primal
against every elemental inequality, and verifies the exact dual coefficient
sum. It imports no LP solver or builder.

Symmetrizing the original entropy vector is valid: direct sums of dihedral
relabelings preserve finite perfectness and cannot increase the maximum
share ratio. The almost-entropic construction is then applied to that
symmetrized original tuple. No symmetry of U itself is imposed.

The independent audit command is

```
python robust_round4/entropy/check_finite_k.py robust_round4/entropy/sharpened_k_4.json
```

Output includes: exact lower bound 50/33,24 rational source terms, and all
nine-variable elemental inequalities checked. The source-extension premise is
a mathematical lemma, separately derived from the cited construction; the
arithmetic checker does not purport to prove a distributional extension
theorem by testing a feasible polymatroid.

## A readable, weaker quantitative chain

The near-endpoint LPs independently prove, when every share has normalized
entropy at most 3/2+epsilon,

\[
 d\le 4\epsilon,\qquad J_0\le\frac 12+\epsilon,
\]

and for every U determined by BC and containing E,

\[
 r+e\ge\frac 14-\frac 32\epsilon.
\]

Their exact affine rational certificates are in
`near_endpoint_certificates.json` and `approx_common_certificates.json`.
`check_near.py` independently verifies every coefficient, including the cap
multiplier that becomes the epsilon coefficient. Combining these simple
inequalities with(R) yields

\[
 \frac 14-\frac 32\epsilon
 \le 10\epsilon+\frac 18+\frac 14\epsilon,
 \qquad \epsilon\ge\frac 1{94}.
\]

Thus the readable separate estimates give the weaker bound 71/47; the full
joint entropy LP improves it to 50/33 by retaining correlations among the
original coordinates. Neither route assumes an exact common part for nearly
independent triples.

## Exploration history and stronger tests that did not improve 50/33

The initial literal Lemma 7 bounds used unconditional I(B;C) and gave the
independently checked 4759/3171 at k=40. Starting the source construction at E
replaces the large common entropy by J 0, yielding 86/57 with a first,
less sharp combined estimate. The r_i identity above then gives 50/33 at k=4.
The preserved intermediate certificates show this progression and are not
alternative claims about the final frontier. Integer k values around the
maximum were tested; the best recorded sharpened combined value is k=4.

The root suggested retaining the source recurrence itself. Two model families
were tested, all exact rational and independently checked:

* Shared original coordinates, separate full nine-variable Shannon cones for
  each U_i, individual leakage bounds, and exact recurrences. Two stages give
  56/37;3,4,6,8,12,16 stages all give 50/33. Cross-time joint entropies are
  deliberately omitted in this local relaxation.
* Full joint Shannon cones on the original eight variables and all U_i,
  including cross-time entropies. Two auxiliaries give 56/37; three and four
  give 50/33. The largest tested model has 317 entropy variables and 5622
  distinct rows after exact dependency reduction.
* Joint approximate-common-part auxiliaries for two rotated triples at
  offsets 1,2,3, each obeying(R). All three full ten-variable models give 50/33.
  Their existence is justified by applying the spectator-preserving source
  construction sequentially, retaining previous auxiliaries as spectators.

These failures establish only the stated relaxation optima; they do not rule
out stronger entropy inequalities or a future improved lower bound.

Independent check commands include

```
python robust_round4/entropy/check_chain.py robust_round4/entropy/local_chain_3.json
python robust_round4/entropy/check_joint_models.py robust_round4/entropy/joint_chain_4.json
python robust_round4/entropy/check_joint_models.py robust_round4/entropy/rotated_0_3.json
python robust_round4/entropy/check_near.py robust_round4/entropy/near_endpoint_certificates.json
python robust_round4/entropy/check_near.py robust_round4/entropy/approx_common_certificates.json
```

All these checkers need only the Python standard library. Search regeneration
requires the existing local NumPy/SciPy installation. Runs were bounded to at
most two minutes per LP and ten minutes per requested batch; in fact the
recorded models generally solved in seconds. No paid or remote compute was
used. Root manages commits, manuscript changes and publication.
