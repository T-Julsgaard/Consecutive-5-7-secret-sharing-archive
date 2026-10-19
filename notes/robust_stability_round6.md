# Recursive common parts on the nontrivial first-stage profile

Research date: 19 October 2026. The unrestricted frontier remains
50/33 <= c(5,7) <= 8/5. This track found a precise further limitation of a
specified relaxation witness, rather than a stronger secret-sharing bound.

## An exact saturation theorem for aggregate Double Markov extensions

Use the nine-variable marginal of the first auxiliary W1 from
`robust_round5/entropy/exact_all_8.json`. Its auxiliary entropy is 53/11,
so W1 is not the degenerate selected auxiliary E22 of round 4.
There are 235 distinct functional closures of aggregate subsets of these
nine labels. The closure of T consists of every label i satisfying
H(T,i)=H(T). The checker verifies closure idempotence and all 4,617
nine-variable elemental Shannon inequalities by exact integer arithmetic.

**Fixed-profile theorem.** For every three aggregate tuples a,x,y from this
profile, put E=cl(x) intersect cl(y). If

    I(a;x|y) + I(a;y|x) = 0,

then

    I(a;x,y|E) = 0.

E is itself a literal aggregate of the nine old labels, and is determined by
both x and y. Consequently every exact aggregate Double Markov extension
demand on this profile can be realized just by duplicating E. All these
choices can coexist jointly. Repeating the procedure with aggregates that
include the new labels adds no information beyond old aggregate tuples.
Thus an arbitrary finite number of recursive *exact aggregate Double Markov*
extensions alone cannot exclude this particular profile from its Shannon
relaxation.

The proof here is finite exact exhaustion of all possible aggregate tuples,
not a floating-point assertion. Closed aggregates exhaust arbitrary old
tuples because replacing a tuple by its functional closure preserves every
joint entropy. The independently implemented standard-library checker tests
all 6,461,325 cases with unordered distinct x,y and arbitrary a. Equal x,y
are immediate by taking E=cl(x). There are 179,977 zero-defect cases in the
enumeration, including 27,226 cases whose aggregate closures involve W1;
none has positive residual I(a;xy|E).

For completeness, deterministic duplication of an aggregate preserves the
polymatroid axioms. One way to see this is to replace any set containing the
new label by its union with that aggregate in the original polymatroid.
Jointly duplicating several aggregates works by the same substitution.
The required common-function and screening equations therefore hold
simultaneously, not merely in separate numerical extensions.

Artifacts:

* `robust_round6/stability/check_recursive_dm.py`: standalone exact source
  reconstruction, elemental checks, and complete enumeration;
* `robust_round6/stability/check_recursive_dm.json`: counts and source record;
* `recursive_dm.py`: a separate discovery implementation, which independently
  found no nontrivial zero-defect candidates.

This is a theorem about one explicit rational *polymatroid*. It does not
assert that the profile is almost entropic or realizable by a secret-sharing
scheme. It does not exclude more general extension constructions, non-Shannon
inequalities, joint auxiliary profiles from the original time chain, or
approximate conditional-independence arguments with positive defects.

## Recursive robust extensions with positive defects

The next experiment applies the proved conditional robust extension lemma
from `notes/universal_gap.md` to this genuinely nontrivial nine-variable
profile, retaining all nine source labels as spectators. Thus the new
auxiliary V is a tenth label. For arbitrary source aggregates a,x,y, let
E=cl(x) intersect cl(y), D=I(a;x|y)+I(a;y|x), J=I(x;y|E). At k=4,
lambda=1, the tested source requirement is

    H(V|x,y)=0, H(E|V)=0,
    I(a;x,y|V)+H(V|x)+H(V|y) <= (5/2)D + J/4.

All original nine-variable functional relations are retained. The complete
recorded candidate class consists of unordered distinct closed x,y and a
closed aggregate a such that J>0, I(a;xy|E)>0,

    0 < D <= 16/33,       D/J <= 1/3,

and at least one of the three aggregate closures contains W1. This produces
2,903 cases on 398 different pairs (x,y). Every case has an explicitly saved
rational ten-variable Shannon extension satisfying the source requirement.
The discovery batch took approximately 71 seconds on local CPU. No paid or
remote computation was used.

`check_recursive_robust.py` independently reconstructs every extension and
checks all ten-variable elemental inequalities, every deterministic
substitution, the robust inequality, and coverage of this stated class.
It imports no numerical solver or generator module. Its source reconstruction
is delegated to the separately written standard-library source checker above.
The saved rational witnesses are `recursive_robust_broad.json`.

Passing these models is a reproducible stopping condition for the stated
recursive one-auxiliary class. It does not prove that different positive-
defect auxiliaries can coexist, that every parameter choice passes, or that
the fixed source profile is almost entropic. No manuscript update is proposed
from these method-limitation findings alone.

## Separate adversarial audit of the S4-product obstruction

I independently audited `notes/robust_nonlinear_round6.md`, including its
claim for every nonnormal index-four secret subgroup, rather than only a
point secret. I found no mathematical flaw in the stated theorem. The
scope restrictions to a uniform-coset scheme on the *entire* S4^m and a
nonnormal index-four secret are essential and should remain explicit.

The key checks were:

* Goursat's formula follows directly from |H|=|N||M| and
  |L/N|=|L|/|N|: the full index is [S4:L][R:M]|L/N|.
  It permits arbitrary correlations with the remaining factors.
  Privacy for the point secret means exactly that L is transitive.
* The normal kernels for S4 and A4 either contain the normal Klein four V
  or cost index at least 24. Every Sylow D8 contains V, since V is a normal
  2-subgroup of S4. Its only low-index kernels not containing V have order
  four, meet V in order two, and give total share index six. The same
  index-six conclusion holds for the regular cyclic C4 projection. No
  presumption that a transitive projection already contains V in its
  kernel has slipped back into the argument.
* With share indices below twelve, all are at most nine. At least three
  must be exceptional: every authorized coalition needs two, since even
  one exceptional leaves a nontrivial double transposition in its subgroup
  intersection. An adjacent omitted pair can remove any nominated
  exceptional participant from a minimal authorized set. Hence at most
  two total exceptional participants cannot suffice.
* Since exceptional shares have index exactly six, three or more imply
  total share entropy at most log(6^3 9^4). The comparison with
  (21/2)log(4) is exact. The average 3/2 lower bound follows from the prior
  maximum bound by taking independent cyclically rotated products, which
  preserve finite perfectness and give each participant the same sum of
  original entropies. There is no unsupported conversion from maximum to
  average in the contradiction.
* For a general index-four K, the transitive coset-action image has commuting
  factor images, each a quotient of S4. A factor with image S4 forces all
  other images trivial by the trivial center. A factor with image S3 fixes
  a point and has trivial centralizer, so cannot yield a transitive total
  image. Otherwise every factor image is trivial or C2 and the total image
  is abelian; faithful transitivity forces regularity, making K normal.
  Thus the nonnormal case comes from a single S4 factor. Its preimage of a
  point stabilizer is an order-six subgroup, which indeed fixes a point,
  so the reduction to the point secret is valid without assuming anything
  about automorphisms of S4.

As a separate third implementation,
`robust_round6/stability/audit_s4_obstruction.py` enumerates the subgroup
lattice by joining cyclic subgroups, uses explicit permutation products,
and independently checks all normal-kernel index cases. It passes: thirty
subgroups, nine transitive subgroups, nine exceptional cases, precisely
the C4 direct-product and D8/order-four-kernel types. It deliberately keeps
the impossible full-rest C3 quotient as an overapproximation, producing 41
local cases instead of the original checker's 40. That extra case contains V
and does not affect the exceptional lemma or theorem. Thus the theorem
does not actually need the no-C3-quotient assertion, although that assertion
is correct.

The checker also verifies every critical set of size at most two and both
integer logarithmic comparisons. The proof for unbounded m remains the
Goursat/coset-action argument, not extrapolation from finite computations.
This audit does not establish historical priority. Describing the result
as a restricted application of standard group facts and the established
entropy bound, with novelty explicitly qualified, is appropriate. It gives
no stronger unrestricted c(5,7) bound and excludes neither proper ambient
subgroups of S4^m nor normal index-four secrets.

## Short independent audit of the A5-product candidate

The parent's proposed obstruction for uniform-coset schemes on the entire
A5^m with an index-five secret also passes a proof audit: some share index
must be at least fifteen. I reran the separate weighted-entropy certificate
checker, which verifies all seven rotated identities. Its corollary
q_i*q_max>=125 makes the small-index reduction valid: if q_max<15,
all subgroup indices are at most twelve; hence q_i>=11, and divisibility
by 60^m forces every share index to be twelve.

For index twelve, Goursat's formula forces the first projection index to
divide twelve. Proper projection indices two, three and four are impossible
by simplicity of A5 and the coset action into S_d, whose order is less than
60. Thus only order-ten and order-five projections remain. An order-ten
projection has the low-cost possibilities of trivial quotient with a
rest subgroup of index two, or quotient C2 with the full rest group. Both
are impossible because a direct power of A5 is perfect. A full A5
projection either splits off or costs quotient order sixty, beyond the
index cap. Peeling split full factors therefore leaves precisely one C5
factor and full remaining factors for each share subgroup.

The secret's action on five cosets has commuting factor images, each
trivial or A5 by simplicity. The centralizer of A5 in S5 is trivial, so
there is exactly one active factor and the secret subgroup has order
twelve there. Active-factor shares are C5 subgroups. Two distinct such
subgroups intersect trivially and would let an unauthorized pair recover.
If all are equal, the full share intersection retains that C5 outside the
order-twelve secret subgroup, so even the full coalition cannot recover.
No existence or historical-novelty assertion follows from this proof audit;
the separate A5 local verifier remains part of the parent's verification
workflow. The ambient full direct-power hypothesis remains essential.
