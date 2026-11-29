# Entropy-bound investigation (2026-10-19)

The unrestricted Shannon entropy relaxation of the **original** access structure
has optimum exactly **3/2**. This is a proved statement about the relaxation,
not a construction and not an improved bound on arbitrary perfect schemes.

`entropy/shannon.py` reduces the participant entropy function by the dihedral
group of the 7-cycle to 17 nonempty-set orbit coordinates. With secret entropy
normalized to 1, perfectness eliminates all secret-containing coordinates:

\[
 H(X_A,S)=H(X_A)+\mathbf1\{A\text{ unauthorized}\}.
\]

All elemental Shannon inequalities on eight variables reduce to 74 distinct
nontrivial inequalities. A small NumPy simplex searches; **exact rational
primal and dual arithmetic** certifies the optimum. The dual has 12 positive
weights. `entropy/check_certificate.py` is a separate standard-library
checker: it independently reconstructs source inequalities from their labels,
checks their weighted sum, and checks monotonicity and submodularity on **all
256 entropy coordinates**, as well as perfectness for all 128 coalitions.

## Reproduction

From the `cyclic-secret-sharing` directory, using a Python with NumPy:

```
python entropy/shannon.py
python entropy/check_certificate.py
python entropy/optimal_face.py
python entropy/check_extensions.py
python entropy/grouped_inequalities.py --kind zy
python entropy/grouped_inequalities.py --kind ingleton
python entropy/overlap_scan.py --kind zy
python entropy/overlap_scan.py --kind ingleton
python entropy/conditioned_overlap_scan.py
python entropy/common_information.py
python entropy/check_extensions.py --ci entropy/graph_ci_certificate.json
```

The certificate checker itself needs no third-party packages.

## Explicit feasible polymatroid

For a participant set with canonical dihedral bitmask in the first row, assign
the entropy in the second row. All rotated/reflected copies have the same
value; participant 0 is the least significant bit. Empty-set entropy is 0.

| representative |1|3|5|7|9|11|15|19|21|23|27|31|43|47|55|63|127|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| entropy |3/2|3|3|9/2|3|9/2|6|9/2|9/2|6|6|15/2|23/4|7|7|8|8|

This supplies a concrete obstruction to *every* Shannon-only improvement, not
just failure of a particular solver to find one. No entropic distribution or
linear representation for this polymatroid is claimed.

## Optimal-face exploration

Minimizing and maximizing each orbit coordinate subject to singleton entropy
3/2 proves all coordinates fixed except representative 43, whose allowed range
is [23/4,6]. All 34 bounds have exact rational primal/dual certificates in
`entropy/optimal_face_certificates.json`, verified independently by
`entropy/check_extensions.py`. Thus the entire dihedrally symmetric
Shannon-optimal face is **one line segment**. Every triple of shares is
mutually independent at exact 3/2, and all four-set orbits except 43 are
independent. These independence claims extend from the averaged entropy
function to any attained endpoint scheme: each share entropy is at most 3/2,
each relevant joint entropy is at most the sum of its share entropies, and a
dihedral average attaining that upper bound forces every term to attain it.
This is a condition on an *attained* endpoint and does not establish an
improved infimum.

## Non-Shannon and linear-rank experiments

The inequality tested is the Zhang--Yeung inequality in the form

\[
 I(A;B)\le 2I(A;B\mid C)+I(A;C\mid B)+I(B;C\mid A)
             +I(A;B\mid D)+I(C;D).
\]

Source: Dougherty, Freiling, Zeger, *Non-Shannon Information Inequalities in
Four Random Variables*, arXiv:1104.3602, Theorem 3 (2011),
https://arxiv.org/abs/1104.3602 . The original inequality is due to Zhang and
Yeung (1998). Common conditioning is valid by applying the inequality to each
conditional distribution and averaging.

Exhaustive **integer-arithmetic** scans of the displayed feasible polymatroid:

* 242,172 nonempty disjoint group substitutions A,B,C,D, optional disjoint
  common conditioner E, unused variables permitted: all Zhang--Yeung
  inequalities pass.
* The same grouped substitutions of Ingleton pass. Ingleton is used solely as
  a restriction for linear schemes; it is not valid for arbitrary schemes.
* Allowing arbitrary overlaps and all 256 subsets for each of A,B,C,D: after
  A/B and dihedral symmetry, 2,638 A/B representatives times 65,536 C/D pairs
  are scanned. Both Zhang--Yeung and Ingleton pass with minimum slack 0.

The last scan includes the secret in any group and permits empty groups.
Results are saved in the matching `*_scan.json` files.

An additional scan, `entropy/conditioned_overlap_scan.py`, checks **arbitrary
overlapping A,B,C,D and arbitrary common conditioner E**. Removing E from each
group preserves the conditional expression. The program enumerates all 36
dihedral orbits of E, then all A/B orbits under the stabilizer of E, and all
C/D pairs. The 15,255 A/B cases require 276,376,329 exact integer C/D checks.
Every conditioned Ingleton expression is nonnegative (minimum 0).

### Universal obstruction to four-variable information inequalities

This implies more than failure of one inequality catalogue. Fix any four
grouped subsets A,B,C,D and common conditioner E. Define the four-variable
vector by

\[
 g(T)=h\bigl(E\cup\bigcup_{i\in T}A_i\bigr)-h(E).
\]

Submodularity and monotonicity of h imply all basic inequalities for g. The
exhaustive scan proves all six Ingleton permutations for g. By Theorem 5 of
Hammer, Romashchenko, Shen, Vereshchagin, *Inequalities for Shannon Entropy and
Kolmogorov Complexity*, JCSS 60 (2000), 442–464, p.457, every valid four-variable
linear rank inequality follows from these inequalities. By their Theorem 2
(p.451), every homogeneous linear entropy inequality is a linear rank
inequality. Therefore g satisfies **every homogeneous four-variable entropy
inequality**, including any Zhang--Yeung, Matúš, or DFZ four-variable family.

Author-hosted primary source, inspected 2026-10-19:
https://www.lirmm.fr/~ashen/mathtext/inequal/final.pdf
(DOI 10.1006/jcss.1999.1677).

Consequently the displayed polymatroid remains feasible after adding *all*
common-conditioned, grouped, four-variable information inequalities. Such
inequalities cannot improve the 3/2 lower bound for this original access
structure. This conclusion concerns homogeneous inequalities valid for all
distributions; it does not cover essentially conditional implications or
five-or-more-variable inequalities. No entropic distribution or linear
representation of the full eight-variable polymatroid is asserted.

## Common-information linear bound

`entropy/common_information.py` uses the dual graph access structure and
adjoins U common to X3 and (S,X5): H(U|X3)=H(U|S,X5)=0 and
H(U)=I(X3;S,X5). This exists for every linear representation, as intersection
of the corresponding subspaces. The 112-variable, 1,428-inequality LP gives
**8/5**, with exact rational primal and 57-term dual certificates in
`entropy/graph_ci_certificate.json`. The separately implemented standard
library checker `entropy/check_extensions.py --ci ...` reconstructs the
common-information substitutions and all labeled Shannon inequalities and
verifies the exact weighted lower bound. A distance-3 pair also gives 8/5.
This reproduces the known induced-six-vertex linear obstruction, not a new
unrestricted bound. Transfer to the original structure requires the justified
linear duality from the literature audit.

Joint extensions with two, three, and four common-information auxiliaries of
the form U_i common to X_i and (S,X_{i+2}), for initial intervals of i starting
at 0, also give the exploratory value 8/5.
Exact rational primal/dual arithmetic is checked by the generating script;
these larger exploratory results do not yet have a separately implemented
checker. Counts: two auxiliaries 247 variables/3,731 inequalities; three
auxiliaries 450 variables/7,830 inequalities; four auxiliaries 743
variables/14,766 inequalities. They provide no improvement.

## Ahlswede–Körner extensions (arbitrary schemes)

The stronger pair version of the AK extension requires

\[
 g(Z\mid X)=0,\qquad g(X'\mid Z)=h(X'\mid Y)\quad(X'\subseteq X).
\]

Every almost-entropic polymatroid admits such extensions. Primary source:
Bamiloshin and Farràs, *Optimizing extension techniques for discovering
non-algebraic matroids*, J. Algebraic Combinatorics (2025), Definition 3.7,
Section 3.2 and the opening of Section 6,
https://doi.org/10.1007/s10801-025-01462-y . The paper attributes the strengthened
pair formulation to the earlier LP work (its reference 19, Proposition 3.14).
This condition is valid for arbitrary entropy lower bounds; unlike CI, it
does not assume linearity.

`entropy/ak_extension.py` adjoins one AK auxiliary and uses **all** subsets
X' of X. The bounded disjoint-pair scope has 435 dihedral orbits of ordered
nonempty disjoint X,Y with |X|>=2, including the secret in either group.
`entropy/check_ak.py` is an independent standard-library exact checker of
the extension's full elemental Shannon inequalities, every AK subset
equality, and the enumerated orbit coverage. **All 435 cases pass exactly at
3/2.** Moreover, after repairing witnesses whose initial base point differed,
all 435 independently checked extensions share the **same displayed t=23/4
base polymatroid**. The exact rational witnesses are preserved in
`entropy/ak_disjoint_uniform.json`. Thus, within the disjoint-pair scope,
one AK step cannot improve 3/2 even if all such single-step constraints are
imposed together on a common base entropy function. This does not assert
that the auxiliary variables can coexist in one jointly consistent
polymatroid.

Useful reproduction commands (SciPy needed for search, not checking):

```
python entropy/ak_extension.py --scan-seconds 400 --output entropy/ak_disjoint_scan.json
python entropy/ak_extension.py --unify entropy/ak_disjoint_scan.json --output entropy/ak_disjoint_uniform.json
python entropy/check_ak.py entropy/ak_disjoint_uniform.json
```

The search checkpoints completed pairs and resumes from an existing output.
This scope excludes overlapping X,Y, common conditioning of the AK step,
and iterated or joint AK auxiliaries. Passing one AK step does not prove
almost-entropic representability.

## Next research step

For arbitrary schemes, use inequalities that involve at least five grouped
variables, or copy/AK extensions whose elimination genuinely depends on the
full eight-variable structure. The four-variable route is exhausted for the
displayed relaxation witness, even with arbitrary common conditioning.
For linear schemes, joint and iterated common-information extensions can
still distinguish ranks from this polymatroid; initial two/three auxiliary
tests stall at the established 8/5 linear lower bound.
