# Unrestricted/nonlinear investigation, round three

**Subsequent stronger theorem:** notes/endpoint_nonattainment.md excludes
finite attainment at 3/2 for all schemes, without a quasi-uniformity hypothesis.
The narrower results and local reductions below remain independently valid.

This work concerns the original cyclic five-consecutive-of-seven access
structure directly. No unrestricted duality is used. It does not improve the
unrestricted interval [3/2,8/5]. It supplies an exact refinement of the
attained-endpoint entropy face and an obstruction to small quasi-uniform or
group-coset endpoint constructions.

**Final integration status.** A separate, stronger Double Markov argument now
excludes finite attainment of 3/2 for **all** perfect schemes; its independently
audited identity is recorded in Section 5 below. Consequently the endpoint
construction reductions here are hypothetical necessary conditions, and the
prime-base quasi-uniform obstruction is superseded as a nonattainment result.
They remain useful records of intermediate arguments and their exact scope.
The infimum still lies in [3/2,8/5]; no positive uniform gap is established.

## 1. Exact symmetric endpoint interval after every grouped conditioned ZY row

Normalize H(S)=1. The already independently certified Shannon endpoint face
has all coordinates fixed except seven exceptional four-participant sets

    E=(43,45,53,85,86,90,106),

where masks use participant 0 as the least significant bit. Without symmetry,
write h(E_i)=6-z_i. The face is

    z_i>=0,  z_i+z_(i+1)<=1/2,  i modulo seven.

See `endpoint_round3/check_face.py` for the independent exact certificate of
this assertion; the present track does not rerun that LP. Under dihedral
symmetry, write the common exceptional entropy as t. The Shannon interval is
[23/4,6]. Adding **all** Zhang--Yeung substitutions with arbitrary overlapping
groups and arbitrary common conditioning gives exactly

    23/4 <= t <= 47/8.

The inequality used is

    I(A;B) <= 2I(A;B|C)+I(A;C|B)+I(B;C|A)+I(A;B|D)+I(C;D).

It is valid for arbitrary finite random variables, including overlapping grouped
variables. Common conditioning is valid by applying it to each conditional
distribution and averaging. Primary source: Dougherty, Freiling and Zeger,
*Non-Shannon Information Inequalities in Four Random Variables*,
[arXiv:1104.3602](https://arxiv.org/abs/1104.3602), Theorem 3; the inequality
originates with Zhang and Yeung.

### Readable upper witness

Take A=43={0,1,3,5}, B=45={0,2,3,5}, C=57={0,3,4,5}, D=64={6} and no common
conditioner. The fixed endpoint coordinates give

| Term | Value |
|---|---|
| I(A;B) | h(43)+h(45)-7 |
| I(A;B given C) | 0 |
| I(A;C given B) | 6-h(45) |
| I(B;C given A) | 6-h(43) |
| I(A;B given D) | 9/2 |
| I(C;D) | 0 |

Thus the ZY slack is

    47/2-2h(43)-2h(45) = -1/2+2z_0+2z_1.

Under symmetry this is 47/2-4t, proving t<=47/8. Rotating the participant
indices gives all seven edges of the displayed exceptional-set cycle, hence

    z_i+z_(i+1)>=1/4.

This does **not** force every z_i=1/4 or t=23/4. An initial unchecked guess of
that stronger conclusion was corrected before being used. The exact ZY bound
is 47/8. The upper endpoint violates some Ingleton inequalities, which is
permitted for general random variables; Ingleton is not an unrestricted axiom.

### Exhaustive scope and independent verification

`nonlinear_round3/zy_endpoint_interval.py` performs exact integer scans. At
t=6 its minimum slack is -1/2, attained by the witness above; at t=47/8 every
substitution passes. For each point, coverage is 36 conditioner orbits,
15,255 A/B orbits, and 276,376,329 C/D tests. This covers all 17^8 normalized
assignments: each original variable is either in the common conditioner or has
one of sixteen membership patterns among A,B,C,D. The discovery artifact is
`nonlinear_round3/zy_endpoint_interval.json`.

The separate checker `nonlinear_round3/check_zy_endpoint.py`:

* checks the expanded vector formula against direct canonical ZY entropy terms
  on all 17^3=4,913 normalized three-variable assignments, using arbitrary test
  entropy values, plus 20,000 seeded arbitrary full-variable group assignments;
* enumerates all 198,593 normalized unordered (E,A,B) triples first, then
  canonicalizes entire triples under cycle symmetry, independently recovering
  15,255 orbits and complete C/D coverage;
* uses generic conditional-mutual-information arrays rather than the discovery
  scanner's expanded formula, and checks all 276,376,329 tests at **both**
  t=23/4 and t=47/8;
* checks monotonicity and submodularity on all 256 entropy sets at both points,
  independently reconstructing perfectness from five-consecutive authorization;
* reduces all seven rotated ZY rows on the full unsymmetrized face exactly.

All checks pass. Since inequalities are linear, feasibility of both endpoints
implies feasibility of every intervening point. The known Shannon lower
endpoint and explicit ZY upper witness prove the interval is exact for this
relaxation. Neither endpoint is claimed to be an actual distribution. The
independent artifact is `nonlinear_round3/zy_endpoint_independent_check.json`.

## 2. Prime-base quasi-uniform endpoint obstruction

**Theorem.** There is no perfect quasi-uniform scheme for the original access
structure attaining ratio 3/2 with secret alphabet p^2 and share alphabets p^3,
for any prime p. This includes every group-coset scheme of those alphabet sizes,
with arbitrary finite nonabelian main group and arbitrary, possibly nonnormal,
subgroups.

Here quasi-uniform means that every coalition's share vector is uniform on its
support. This extra hypothesis is essential; arbitrary schemes need not have
that property.

Proof. The attained-endpoint entropy face forces H(all seven shares)=8H(S).
For a uniform secret of size p^2 this is 16 log p. Quasi-uniformity makes the
joint support size p^16. Every marginal that is uniform on its support has an
integer constant fiber size in the full uniform joint support. Its support
size therefore divides p^16 and is a power of p.

For an exceptional four-set E_i, write H(X_(E_i))=k_i log p with integer k_i.
Because H(S)=2 log p, its normalized entropy is k_i/2, so z_i=6-k_i/2 is a
half-integer. The independently certified Shannon face restricts z_i to
[0,1/2], hence z_i is either 0 or 1/2. The Shannon and rotated-ZY edge bounds
then require

    1/4 <= z_i+z_(i+1) <= 1/2.

Every such edge sum is a half-integer, so it must equal 1/2. Along the odd
cycle this forces all seven z_i=1/4, contradicting half-integrality. Equivalently,
each edge would have to join a zero and a one-half, which cannot two-color C7.
The independent checker additionally enumerates all 128 binary choices and
finds no feasible assignment. QED.

At an attained alphabet ratio 3/2, the Shannon endpoint equalities force every
share to have full uniform alphabet of size |S|^(3/2). Integer cardinalities
therefore have the form |S|=q^2 and |X_i|=q^3 with integer q>=2. The theorem
excludes q=2 and q=3 for quasi-uniform schemes. Consequently the smallest
not-excluded quasi-uniform endpoint has |S|>=16, |X_i|>=64 and full joint support
at least 4^16=2^32. This is an arithmetic obstruction, not a proof of existence
at q=4 and not an improved lower bound on the infimum. It does not establish
that q must be a perfect square; prime powers p^e with e>=2 are not excluded
by this argument.

## 3. Exact nonabelian group-coset construction reduction

A concrete nonlinear construction route is to choose a finite group G, a
secret subgroup K and seven participant subgroups H_i. For uniform g in G,
let S=gK and X_i=gH_i. Equivalently, given a secret coset, the dealer samples
g uniformly from that coset. Put H_A=intersection_(i in A) H_i, with H_empty=G.
Then every joint coset variable is uniform on its support and

    H(X_A)=log [G:H_A].

For the original access structure, all reconstruction and privacy conditions
are equivalent to the following **twenty-one finite subgroup conditions**:

    H_(P minus {i,i+1}) <= K,                  i in Z/7;
    K * H_(P minus {i,j}) = G,                cyclic distance(i,j)=2 or 3.

The first seven assert reconstruction by all minimal authorized sets; the
other fourteen assert independence for every maximal unauthorized set. Smaller
unauthorized sets inherit privacy, and authorized supersets inherit recovery.
No commutativity, normality, or duality is required.

To verify the second condition without enumerating pairs of cosets, use

    |K H_B|=|K| |H_B| / |K intersect H_B|.

Its equality to |G| is exactly independence of gK and the coalition coset gH_B.
The construction's alphabet ratio is

    max_i log [G:H_i] / log [G:K].

This reduces the search to explicit subgroup intersections and exact product
orders rather than an opaque nonlinear randomness search. However, the theorem
above excludes all its prime-base attained 3/2 cases. No exhaustive finite-group
search has been run here, and no nonlinear scheme below 8/5 has been found.

A useful caution is that H_P need not be normal. One cannot silently quotient
the main group by H_P or infer |G|=q^16 from the joint support size. What is
forced at a group-coset endpoint is [G:H_P]=q^16; subgroup indices of smaller
coalitions divide this index, which is sufficient for the prime-base proof.

Primary source for group-coset variables and their entropy/independence formulas:
Kaboli, Khazaei and Parviz, *On group-characterizability of homomorphic secret
sharing schemes*, Theoretical Computer Science 891 (2021),
[DOI 10.1016/j.tcs.2021.08.032](https://doi.org/10.1016/j.tcs.2021.08.032),
Definition 2.3 and Section 6.1. The author-uploaded full text was read on
2026-10-19 at
[ResearchGate](https://www.researchgate.net/publication/354304492_On_group-characterizability_of_homomorphic_secret_sharing_schemes).
Its normal-subgroup/common-information conclusions are not assumed for
arbitrary group-coset schemes.

## 4. Direct quasigroup conditions worth preserving

Every five-consecutive authorized window is uniform on all (q^3)^5 tuples at
an attained endpoint. Its reconstruction map

    F_i:(q^3)^5 -> q^2

is balanced q-to-one on **every coordinate line**: after fixing any other four
coordinates, varying the remaining share must give every secret equally often,
by privacy of that four-set. This is a precise multiary Latin-hypercuboid
condition, weaker than a quasigroup because the output alphabet is smaller.

The stronger support theorem in `notes/higher_entropy_round3.md` now proves
that every unauthorized five-projection is uniform on q^14 values. In
particular, for every fixed consecutive prefix X0,...,X3=a, the conditional
variable Z=X5 is uniform on a set Q_a of exactly q^2 symbols: the prefix is
uniform on all q^12 values, so every occurring conditional symbol has
probability q^(-14)/q^(-12)=q^(-2). This supplies a uniformity step that was
previously left open in this note. It does not prove uniformity of an
exceptional four-projection or quasi-uniformity of the scheme.

### A keyed-permutation local normal form

Fix that prefix a and put Y=X4 and W=X6. Both (a,Y) and (a,W) are authorized
five-consecutive windows, hence Y and W each range uniformly over their full
q^3-symbol alphabets. Their secret reconstruction maps are balanced q-to-one.
Choose arbitrary bijective fiber labels

    Y <-> (S,U),  W <-> (S,V),  |U|=|V|=q.

The six shares (a,Y,W) determine the entire full word. There are exactly q^4
equally likely full words conditional on a, since the full support is uniform
of size q^16 and the prefix is uniform on q^12 values. The pair (Y,W) can
have at most q^2*q*q=q^4 values, because both endpoints reconstruct the same
secret. Injectivity and this exact count force every possible (S,U,V) to
occur, uniformly. Thus these three local labels are mutually independent.

The maximal unauthorized tuple (a,Z) is independent of S and, together with
S, determines the full word. It follows that for every fixed a and s there
is a bijection

    phi_(a,s): {1,...,q} x {1,...,q} -> Q_a,
    Z = phi_(a,S)(U,V).

Equivalently, after choosing one reference labeling of Q_a, the q^2 secrets
index q^2 permutations of q^2 symbols; repetitions are allowed. The
q-partition induced by U for a fixed secret has exactly q cells, each with
exactly q symbols. The partition induced by V has the same property, and
the two partitions have singleton intersections. This is stronger than
balancing cells by probability alone.

There is such a description for every cyclically consecutive four-prefix.
These seven descriptions must use compatible global share functions. No
sufficiency claim is made for an arbitrary collection of local permutations.
In particular, these local conditions do not extend the prime-base
quasi-uniform obstruction to arbitrary endpoint schemes.

For the smallest base q=2, each phi_(a,s) is a permutation of four symbols.
After labeling Q_a by F_2^2, **every** such permutation has a unique affine
form

    phi_(a,s)(u,v) = M_(a,s) (u,v)^T + b_(a,s),
    M_(a,s) in GL(2,2), b_(a,s) in F_2^2.

There are six invertible matrices and four translations, giving all
24 permutations. Their matrices, translations, and output permutations are
checked exhaustively by `nonlinear_round3/local_permutation_normalform.py`.
The coefficients may depend nonlinearly on the fixed prefix and secret;
this is conditional local affinity, not global linearity. The script also
checks all local support and privacy counts for one keyed example. That
16-word example is only a conditional (S,Y,Z,W) fiber and is not a seven-share
construction.

One global compatibility consequence is especially concrete when q=2. Each
authorized five-fiber has two codewords, so define tau_i to swap the two words
agreeing outside {i,i+1}. This is a fixed-point-free involution, changing both
missing coordinates by six-projection injectivity. The two involutions tau_i
and tau_(i+1) fix the same four consecutive coordinates and the secret. In the
local normal form they flip U and V respectively. Hence

    tau_i^2=id,  tau_i tau_(i+1)=tau_(i+1) tau_i,

and each adjacent pair acts freely on four-word squares. The script checks
these squares for all 24 possible local middle-symbol permutations. No
commutation is asserted for other pairs, no transitivity is asserted, and
these relations alone do not construct a code. Following the general
nonattainment result, they are hypothetical structural consequences rather
than a remaining endpoint construction target.

The independent support/code-color review found no missing uniformity or
quasi-uniformity hypothesis in `notes/endpoint_code_design.md`: collapse
authorized-fiber equality components, then require a proper q^2-coloring of
the conflict graph, retaining loops from unauthorized pairs within one
component. Each unauthorized fiber already has q^2 words, so it becomes a
q^2-clique and automatically uses every color once. The argument does not
require exactly q^2 equality components. The remaining problem is global
compatibility of these support and coloring conditions.

## 5. Independent manual audit of the general endpoint contradiction

This audit checks the argument discovered on the higher-entropy track and
certified by `endpoint_round3/check_dm.py`. It uses no support uniformity or
quasi-uniformity. Write E=X_(124), B=X_(0124), C=X_(1245), A=X_(1246), where
concatenated digits denote sets of participants. The endpoint entropies give

    I(A;C|B)=I(A;B|C)=0.

For completeness, the finite Double Markov construction needs no assumption
that arbitrary pairs have a common part of mutual-information size. Build the
bipartite support graph of B and C. The two zero conditional informations say
that the conditional law of A on an edge equals its law at either endpoint.
That law is constant on each connected component. The component label U is
therefore a deterministic function of B and of C, contains E, and satisfies

    I(A;B,C|U)=0.

Normalize H(S)=1, put h90=H(X_(1346)), h86=H(A), and abbreviate

    L=H(U,X3),  K=H(U,S,X3),
    J=H(U,X3,X6),  D=H(U,A).

Direct expansion gives the following six rows. The first five are
nonnegative; the final row is zero by the constructed Double Markov property.

| Entropy expression | Expanded value |
|---|---|
| 4 I(X0;X3 given U) | 4L-4H(U)-6 |
| 4 I(X0;X5 given U,S,X3) | 28-4K |
| 2 I(X3;U given X1,X4,X6) | 2h90+2D-9-2J |
| 2 I(X3;U given A) | 14+2D-2h86-2J |
| 4 I(X6;S given U,X3) | 4J+4K-4L-32 |
| -4 I(A;B,C given U) | -4D+4H(U)+4 |

For example, H(U,X0)=H(B)=6 because U contains E and is determined by B;
H(U,X0,X3)=15/2 because these variables are equivalent to the authorized
window X_(01234). Also H(U,S,X3,X6)=8 because S plus the unauthorized five-set
X_(12346) determines every share and hence U. These functional reductions
are valid for arbitrary original share distributions.

All auxiliary entropies cancel from the table, leaving the necessary
inequality

    0 <= -1+2(h90-h86).

Rotating seven times gives seven valid inequalities with separately
constructed auxiliaries. Both exceptional-set masks 90 and 86 have the same
seven-element rotation orbit, so their entropy sums cancel. The resulting
inequality is 0<=-7, a contradiction. No symmetry of the original scheme or
joint consistency assumption on auxiliaries is needed.

The parent track's independent checker was run successfully on
`higher_entropy_round3/dm_single_farkas.json`: it verifies the six terms,
both zero premises, every unrotated reduction, and all seven rotated sums
with rational arithmetic. This establishes finite nonattainment at 3/2. The
zero-premise common-part argument is conditional and supplies no uniform
continuity estimate near the endpoint, so it does not prove c(5,7)>3/2.

## Reproduction

The independent checker requires NumPy; exact arithmetic uses only integers
and fractions:

    python nonlinear_round3/zy_endpoint_interval.py
    python nonlinear_round3/check_zy_endpoint.py
    python nonlinear_round3/local_permutation_normalform.py

No large nonlinear code or group enumeration was launched. The scans take
seconds on the ordinary workstation, and the prime-base obstruction has the
short odd-cycle proof above.
