# Nonlinear and algebraic constructions, round four

This track concerns the original access structure Γ on P=Z/7, with minimal
authorized sets P\{i,i+1}. It does not use unrestricted duality. Files owned
by this track are in `robust_round4/nonlinear/`. No finite group enumeration
or search for already excluded exact 3/2 endpoint codes is proposed.

## 1. The abelian optimum is also exactly 8/5

**Corollary of prior general results and the verified construction.** The
infimum maximum alphabet-log ratio of finite abelian secret-sharing schemes
for Γ is exactly 8/5. This includes schemes over finite abelian groups of
mixed characteristics and finite modules over rings. It is not a new general
duality theorem.

Here an abelian scheme means that, for a uniform element g of a finite abelian
group G, the secret and all shares are homomorphic images of g, used with
their actual image alphabets. Equivalently, their joint uniform support is a
subgroup C of a product A_D × product_i A_i of finite abelian groups. Arbitrary
functions defined on a set that happens to have an abelian group structure
are not included.

The two prior ingredients are as follows.

* Jafari and Khazaei, *On Abelian and Homomorphic Secret Sharing Schemes*,
  Journal of Cryptology 34, article 43 (2021), DOI
  [10.1007/s00145-021-09410-2](https://doi.org/10.1007/s00145-021-09410-2),
  [primary ePrint](https://eprint.iacr.org/2019/575), Section 8, extend
  ratio-preserving access-function duality to abelian schemes using Pontryagin
  duality. The author-uploaded journal manuscript was also consulted.
* The existing 8/5 graph lower bound in `entropy/graph_ci_certificate.json`
  needs one common-information variable. Abelian coset variables have that
  property. For subgroups H,K of G, the coset g(H+K) is a function of gH and
  gK and its entropy is exactly I(gH;gK), by the subgroup product formula.

For completeness, the precise dual construction can be stated without a field.
For a finite abelian block group A=A_D × product_i A_i, let Â denote its
character group. Define the annihilator

    C^perp = {χ in Â : χ(c)=1 for every c in C}.

For any collection T of blocks, character restriction and finite duality give

    H_(C^perp)(T) = log|A_T| - log|C| + H_C(T^c).

All laws in this display are uniform on the indicated subgroup or projection.
Reconstruction by all original participants implies that C contains no
nonzero dealer-only word. Thus the dealer projection of C^perp is all Â_D.
Taking the difference of projection entropies yields

    I_(C^perp)(D;X_A) = H_C(D|X_(P\A)).

The dual therefore realizes the dual access structure, with the same secret
alphabet size and share alphabets no larger than |A_i|. Applying the operation
twice proves equality of the infima. Finite cyclic groups and non-elementary
primary factors cause no problem; no identification of a group with its
character group is needed.

Our graph's 8/5 common-information lower bound applies to an abelian dual.
Its symmetric entropy averaging is legitimate: independently concatenate all
rotations and reflections, staying in the abelian class and not increasing
the maximum ratio. Hence every abelian Γ scheme has ratio at least 8/5.
The F17 construction is abelian and attains it. This is a specialized
corollary, rather than a claim that abelian schemes always have linear optima.

For general nonabelian normal-subgroup/homomorphic schemes, no corresponding
duality is assumed here. Section 5 below instead gives a newly extracted
certificate directly for Γ, proving their same 8/5 optimum.

## 2. A candidate direct obstacle for binary-secret group schemes

The following proof is submitted for independent adversarial review. It is a
global finite-alphabet statement, not a failure of a bounded group search.

**Candidate theorem.** No group-characterizable perfect scheme for Γ has
secret alphabet size two and all share alphabet sizes at most three.
In particular, a group-coset construction cannot attain the potentially useful
ratio log_2(3)<8/5 with a binary secret.

A group-characterizable scheme here is S=gK, X_i=gH_i for uniform g in an
arbitrary finite group G. The subgroups H_i need not be normal. The secret
subgroup K has index two and is therefore normal. All participants of Γ are
essential, so each actual share has index two or three; a constant share is
impossible.

### 2.1 Reduce the effective group to a split 3-by-2 group

Let G act on the two- or three-element coset sets of the participant subgroups,
and quotient by the intersection of the action kernels. This kernel is inside
every H_i, hence inside K because all shares reconstruct the secret. Thus the
quotient still carries the secret character λ:G→C2, and embeds in

    C2^a × S3^b.

An index-three coordinate has a transitive action, whose image is C3 or S3.
Let V be the kernel of all sign maps and all binary-coordinate maps. It is a
normal elementary abelian 3-subgroup, identifiable with a T-invariant subspace
of F3^b. The quotient G/V is an elementary abelian 2-group. A Sylow 2-subgroup
T has the quotient's full order and intersects V trivially, so

    G = V ⋊ T,  with T an elementary abelian 2-group.

Each coordinate projection of T into S3 is either trivial or generated by one
transposition. Label its fixed point by 0 and its other points by ±1. In those
labels the i-th ternary observation is

    X_i = v_i + α_i(t) p_i,    α_i:T→{+1,-1}, p_i in F3,

where v is uniform in V and t is independently uniform in T. Binary
observations are character values β_i(t). The secret is a nontrivial binary
character λ(t), because every homomorphism from V to C2 is trivial.

### 2.2 Each character block exposes at most one parity

Partition ternary coordinates by the character α_i, placing any binary
coordinate with character β_i in the corresponding block. Since |T| is
coprime to three, averaging the diagonal action against its characters splits
V as a direct sum across these blocks. Concretely, V is invariant under each
diagonal sign map, and the character projector

    (1/|T|) sum_(t in T) α(t) t

selects precisely the coordinates of weight α. Thus noises in different
blocks are independent.

Fix one block α and a coalition's coordinates J in it. Write V_(α,J) for
the projection of that block's noise subspace. Its ternary observations,
conditional on t, are uniform on the coset

    α(t) p_J + V_(α,J).

The two possible cosets are identical if p_J belongs to V_(α,J), and disjoint
otherwise, because 2 is invertible in F3. The block therefore reveals either
nothing about t or exactly the one bit α(t). A present binary coordinate in
that block reveals the same bit directly. The trivial-character block reveals
no secret information and, by independence of its noise, cannot help any
other block.

Accordingly, there is a monotone local predicate f_α(J): the character α is
available precisely when f_α(J)=1. Across blocks, uniform t is constrained
only by the available character values. The secret λ is reconstructible
exactly when λ lies in their F2-linear span, and is independent otherwise.
The access rule is therefore a Boolean composition of disjoint local blocks
with an outer binary linear access rule.

### 2.3 Γ admits no proper nontrivial block

For any D subset P with 2<=|D|<=6 there exist two minimal authorized
coalitions A,A' whose intersections with D are both nonempty and strictly
nested. To see this, if P\D contains an adjacent pair, use its omitted edge
and any boundary edge of D: their intersections with D are D and D\{u}.
Otherwise P\D is independent. There is a run of at least two vertices of D;
use its boundary vertex u, an interior neighbor w in D, and the outside
neighbor v. Omitting {u,v} and {u,w} gives D\{u} and D\{u,w}. Here |D|>=4,
so both are nonempty.

In any composition through a block D, the nonempty intersection of a globally
minimal authorized coalition with D must be locally minimal authorized.
Otherwise deleting an unnecessary member would leave the same block bit and
the same global authorization. Strictly nested nonempty intersections are
therefore impossible. Thus every character block is a singleton or all P.
The script `robust_round4/nonlinear/check_prime_access.py` independently
checks all 119 proper nontrivial D and records an explicit witness pair.

A singleton ternary block has full noise projection F3, since its coset action
is transitive; its observation is independent of every character and hence
inessential. If all blocks are singletons, all essential shares are binary
characters and the access rule is ideal binary-linear, contrary to the known
3/2 lower bound.

If all seven participants form one nontrivial character block α, then λ must
equal α. Any binary coordinate would reconstruct the secret alone and violate
privacy, so all shares are ternary. Their access rule is exactly that of the
scalar F3-linear scheme

    secret τ in F3, noise v uniform in V, shares τ p_i+v_i.

For each coalition J, p_J is either in the projected noise space (privacy) or
not (reconstruction), the same predicate as above. This would be an ideal
linear scheme for Γ, again contradicting its prior 3/2 lower bound. This
completes the candidate proof.

No claim is made for larger secret alphabets, shares with four or more values,
arbitrary nonlinear schemes, or nonuniform distributions that are not
group-characterizable. The theorem, if confirmed, excludes a natural first
nonabelian alphabet case, not all group constructions below 8/5.

## 3. Relevant prior-art audit and next scope

The normal-subgroup characterization of homomorphic schemes is established
by Kaboli, Khazaei and Parviz, *On group-characterizability of homomorphic
secret sharing schemes*, TCS 891 (2021), DOI
[10.1016/j.tcs.2021.08.032](https://doi.org/10.1016/j.tcs.2021.08.032).

The new primary preprint Khazaei, *Recursive Common Information for
Group-Characterizable Random Variables*,
[ePrint 2026/1644](https://eprint.iacr.org/2026/1644), Theorems 1--2 and
Corollary 3, characterizes CI by subgroup permutability and recursive CI by
permutability throughout the generated subgroup lattice. It applies the
method to disjoint Fano/non-Fano ports, not this seven-person Γ. These results
are relevant prior structure; they do not themselves supply nonabelian
duality or a construction for Γ.

Searches also checked the terms abelian/homomorphic duality, group-coset
schemes with binary secrets, and the original exact titles. No prior statement
of the specialized binary/ternary obstacle was located in this bounded search.
That is not an exhaustive novelty claim. The next useful step is independent
review of the candidate proof; no expensive group search is needed for it.

## 4. Third adversarial review of the uniform lower bound 50/33

The group track was paused to independently audit the stronger main-track
result. The review read Csirmaz's primary
[arXiv:2607.16773v1](https://arxiv.org/html/2607.16773v1), Construction 1,
Construction 2, and Lemma 6, together with the derived theorem in
`notes/robust_literature_round4.md`. No flaw was found.

The important checks were the following.

1. Overlapping participant groups are made distinct aggregate labels while
   retaining every original variable as a spectator. The source's partition
   requirement is therefore met.
2. Starting the copy sequence with a parallel copy of E preserves the base
   induction because E is determined by M=(B,C). Its initial entropy given B
   or C is zero. Reduction over the full original tuple retains spectators
   and the relation H(E|w_i)=0.
3. The strengthened identities use only H(w_i|B,C)=0. With stage defect D_i
   and drop d_i, r_i=D_i+d_i and D_i<=delta. Averaging gives one auxiliary
   satisfying r+e<=(5/2)delta+I(B;C|E)/4 when k=4. No common minimizer of
   separately selected errors is required.
4. Symmetry is imposed on original coordinates only, by averaging original
   profiles in the convex almost-entropic cone before applying the extension.
   All U-containing coordinates remain unrestricted apart from the declared
   functional dependencies. This does not presume that a chosen U has any
   cyclic or reflection symmetry.

The mathematical extension premise is stronger than the elementary rational
audit: it is what makes the bound valid for arbitrary schemes. The separate
standard-library `check_lower_bound_review.py` imports neither project
entropy builders nor the other checkers. It expands the 24 certificate source
rows into raw entropy symbols, then uses only perfectness, original dihedral
symmetry, H(E|U)=0, and H(U|B,C)=0. Their weighted sum is **exactly**

    H(X_0)/H(S) - 50/33.

Every other original and auxiliary coefficient is zero. Since each weighted
source row is nonnegative, this proves the normalized symmetric singleton
bound; original averaging then proves maximum share entropy at least 50/33.
Choosing a uniform secret transfers it to the alphabet objective. The older
finite-nonattainment conclusion is therefore superseded by a uniform gap.

Both this third arithmetic checker and
`robust_round4/entropy/check_finite_k.py` pass the k=4 certificate. No manuscript
or shared report was edited here. Reproduction from the package root:

    python robust_round4/nonlinear/check_lower_bound_review.py

## 5. Exact 8/5 optimum for all finite homomorphic schemes

**Verified class theorem.** The optimal maximum alphabet-log ratio for Γ among
finite homomorphic schemes is exactly 8/5. The same applies to abelian and
mixed-linear schemes. This does not improve the unrestricted lower bound.

The class is defined by the established group-characterization theorem:
S=gK and X_i=gH_i, for uniform g in a finite group G, with **all** K,H_i normal
in G. Equivalent homomorphic scheme definitions have the same joint laws up
to deterministic relabeling. Merely using a group to index a secret alphabet
does not make an arbitrary scheme homomorphic.

Every two joint subcollections have subgroup labels L and M that are
intersections of normal subgroups. Their product LM is a normal subgroup.
The variable g(LM) is determined by both gL and gM, and the order formula

    |LM|=|L||M|/|L intersect M|

shows H(g(LM))=I(gL;gM). Thus these are genuine common informations for actual
finite schemes. No linearity or nonabelian duality is being invoked.

Independently concatenate all fourteen rotated/reflected versions of a
homomorphic Γ scheme. Direct-product groups and normal-subgroup labels keep
it in the same class. Its original entropy profile is dihedrally symmetric,
and its normalized singleton entropy is the original average share entropy,
at most the original maximum. It admits a common information for

    X_(0124) and X_(1245), masks 23 and 54.

The exact rational certificate `robust_round4/nonlinear/original_ci_8_5.json`
uses only perfectness, Shannon inequalities on the original eight variables
and that one common-information auxiliary. It has 248 variables, 2,785
distinct inequalities, and 163 nonzero dual multipliers. Its exact optimum
is 8/5. The separate standard-library checker reconstructs every labelled
inequality, verifies the rational primal and dual data, and explicitly checks
the auxiliary's three common-information equalities. It passes:

    python entropy/check_extensions.py --ci robust_round4/nonlinear/original_ci_8_5.json

Consequently the original average share entropy is at least (8/5)H(S), and
so is the maximum. Uniformity of all group-coset images identifies entropies
with logarithms of actual alphabet sizes. The existing F17 linear scheme is
homomorphic and attains 8/5, completing the class optimum. In fact the same
argument proves that **any** perfect Γ scheme whose original tuple is 1-CI
has average entropy ratio at least 8/5. Here 1-CI means common information
exists for every pair of original subcollections. Independent concatenation
preserves this property by concatenating the component common informations.

For a more narrowly stated group obstruction, it suffices that the subgroup
labels for every dihedral image of the displayed pair permute. One cannot
drop that orbit qualification while using this symmetric certificate: a
single common part in just one unsymmetrized orientation need not survive
symmetry concatenation.

Regeneration uses `robust_round4/nonlinear/make_original_ci.py` and the
already-installed NumPy/SciPy dependencies. This bounded final extraction
took seconds; there are no outstanding LP runs. Six preliminary single-pair
LPs had these exploratory optima for the original access structure:

    (8,160):3/2; (86,55):8/5; (23,54):8/5;
    (1,254):3/2; (86,170):8/5; (86,57):3/2.

Only the (23,54) result was extracted and accepted by exact independent
checking. The others are recorded merely as the explicit exploratory scope.
The certificate discovery and regeneration model originally labels its class
as linear; the applicability to homomorphic tuples follows from the direct
normal-subgroup proof above, not from treating linear rank axioms as general
entropy inequalities. The primary general normal-subgroup and CI results
are attributed in Section 3. No specialized historical novelty claim is made
before a broader literature review.
