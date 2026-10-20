# Sprint 13: a concrete nonlinear decoder seed and an associative-action barrier

20 October 2026. No nonlinear scheme or main bound improvement is obtained.
The interval remains `50/33 <= c(5,7) <= 8/5`. This piece constructed and
critically tested an actual candidate decoder, then replaced its numerical
rejection by a self-contained proof covering a much broader mechanism.
The manuscript and stable branch are unchanged.

## 1. The actual seed, rather than another general reformulation

Use the nine nonidentity involutions of S4 as the participant alphabet:
the six transpositions and the three double transpositions. Regard each
letter as a permutation of {0,1,2,3}. For a seven-letter word define the
five-consecutive decoder at position i by

    d_i(g) = (g_i g_(i+1) g_(i+2) g_(i+3) g_(i+4))(0).

Composition acts on the rightmost permutation first. Let C_s consist of
words for which all seven decoder outputs equal s. The four secret
values would be 0,1,2,3. If suitable conditional laws on the C_s existed,
each authorized coalition would decode its secret, and nine symbols per
participant would give log(9)/log(4)<8/5.

This specifies all seven decoders and all four candidate supports.
Noncommuting products and arbitrary nonuniform laws were allowed; no
uniform affine support or group-coset distribution was imposed. The
motivation was to create genuinely coupled decoder fibers without the
conditional-entropy grid that excluded the previous affine target.

The bounded discovery program enumerates precisely 9^7=4,782,969 words
using small integer permutation tables. Candidate support sizes are

    |C_0|=2187=3^7, |C_1|=|C_2|=|C_3|=408.

For a private projection, equal conditional marginal laws require every
positive-probability projection value to occur in every secret color.
Removing rows whose projection value is absent from another color is a
sound necessary-support operation. The first maximal private projection
tested already removes all 3,411 candidate rows. Thus there is no need to
solve for rational weights. The operation is not generally a sufficient
weight-feasibility test; in this instance its complete elimination is an
infeasibility certificate for this support seed.

More usefully, the following proof shows why the entire underlying
decoder mechanism fails, independently of the enumeration.

## 2. General monodromy lemma for cyclic permutation products

**Lemma.** Let g_0,...,g_(n-1) be permutations of an r-element set, and
extend the letters periodically. Fix an anchor a. Suppose every product
of k consecutive letters fixes a. If

    gcd(n,k)=1 and gcd(k,lcm(1,...,r))=1,

then every individual letter fixes a.

**Proof.** For i>=0 set

    H_i = g_0 ... g_(i-1), H_0=identity,
    v_i=H_i(a), G=H_n.

The window assumption and H_(i+k)=H_i(g_i...g_(i+k-1)) give
v_(i+k)=v_i. Periodicity of the letters gives H_(i+n)=G H_i, hence
v_(i+n)=G(v_i). Iterating the latter identity k times and using period k
gives G^k(v_i)=v_i. The G-orbit of v_i has a length at most r, dividing
k. The second coprimality condition forces this orbit length to be one.
Thus v also has period n. Its periods n and k are coprime, so v_i is the
constant a. Finally

    H_i(g_i(a))=H_(i+1)(a)=a=H_i(a),

and injectivity of H_i gives g_i(a)=a. QED.

For n=7, k=5, r=4 the conditions hold: a four-point permutation has no
nontrivial orbit whose length divides five. Notice that involutivity,
the number nine, and any choice of probability weights played no role.

## 3. Consequence: no four-state anchored product construction

Consider arbitrary participant alphabets and arbitrary functions mapping
participant i's share to a permutation g_i on four states. Suppose the
seven decoders are the five-consecutive products applied to a common
fixed anchor a, and the four secret values are the four output states.
Every secret is required to have positive probability.

Conditional on secret a, every supported word has all decoder outputs a.
The lemma forces each individual g_i to fix a. Perfect privacy of even
the SINGLETON participant i means the distribution of its share, and
therefore of g_i, is the same for every secret. Consequently g_i fixes a
almost surely for every secret. All seven decoders then output a almost
surely, contradicting recovery of any other secret.

This excludes arbitrary nonuniform laws, rational or irrational weights,
arbitrary correlations, arbitrary alphabet sizes, and arbitrary
participant-dependent maps into the four-state permutation group. It
is not merely an exclusion of the nine-involution seed. The same argument
works for general n,k,r under the lemma's coprimality conditions when the
anchor output and another secret both have positive probability.

The obstruction concerns this particular associative action decoder. It
does not exclude arbitrary nonlinear secret sharing or improve c(5,7).
No novelty claim is made for this elementary word/monodromy argument.

## 4. Independent finite audit and assumption controls

The discovery scan imports NumPy. The independent automaton audit imports
only the standard library and no discovery module. First, comparing two
adjacent anchor-return windows shows

    g_i fixes 0 iff g_(i+5) fixes 0.

With seven positions, either all letters fix 0 or all move 0. Restricting
to the six moving involutions gives a return-to-zero de Bruijn automaton
with 1,296 vertices and 1,920 edges. Its only two cyclic strongly connected
components have 480 vertices each and period five. Independent sparse
integer path counting gives exactly zero closed walks of length seven.
Therefore C_0 consists precisely of the 3^7 fixer-only words, consistent
with the broader analytic lemma. This finite automaton evidence is not
needed by the proof in Section 2.

A separate standard-library checker audits all 96 choices of a
four-point permutation G and point x for the implication
G^5(x)=x => G(x)=x. It also verifies two negative controls:

* With FIVE action states, use the same five-cycle at all seven
  positions. Every fivefold product is identity while every letter moves
  the anchor. Thus the four-state orbit condition cannot be omitted.
* With FIVE positions and two action states, use the word
  [swap,swap,identity,identity,identity]. Every length-five window is
  identity although two letters move the anchor. Thus coprimality of n
  and k cannot be omitted.

The root independently reviewed the monodromy proof. These are
independently implemented AI-assisted checks, not human peer review.

## 5. A second proposed symmetry seed has a parity obstruction

The root proposed, and this agent independently audited, a different
four-color decoder that colors the fivefold product using only its S4
conjugacy class. S4 has five conjugacy classes: three even and two odd.
A partition into four nonempty colors merges exactly two classes,
leaving at least one purely even color and at least one purely odd color.

For a secret with pure parity epsilon, let b_i be the parity of g_i. All
seven decoder conditions imply

    b_i+...+b_(i+4)=epsilon (mod 2).

Subtracting adjacent equations gives b_i=b_(i+5). Since gcd(5,7)=1, all
b_i are equal, and an odd-length window has that same parity epsilon.
The pure-even secret therefore forces every individual share permutation
to be even, whereas the pure-odd secret forces every one to be odd.
Singleton privacy is impossible. This excludes every common four-color
map depending only on the S4 product's conjugacy class, with arbitrary
weights and any chosen permutation alphabet. It does not cover
position-dependent class maps or general decoder rules.

The independent checker verifies all ten ways to choose the merged pair
of classes, and all 128 seven-letter parity words. No additional group
seed scan was run.

## 6. What this teaches and the next construction requirement

The original idea did create seven compatible reconstruction rules and
nonempty supports for all four secrets. The failure is PRIVACY, already
at singleton level. Nonuniform weighting cannot repair a secret that
forces every participant into a secret-specific stabilizer or parity
class. This diagnosis is much sharper than reporting a failed LP.

The larger lesson is to avoid a distinguished anchor and an associative
product action on just four states, or a decoder whose secret colors
force distinct visible homomorphism classes. Merely changing the nine
selected permutations or their probabilities does not escape the
monodromy theorem. Enlarging to another small group is not a
justified next search by itself.

A genuinely different seed would need contextual or nonassociative local
decoders with no secret-specific singleton invariant, followed by actual
compatibility of all fourteen private marginals. The root's parallel
weighted completion/rectangle characterization addresses that latter
actual-law requirement. This note does not invent a successful such seed
or claim that one exists. Having proved a mechanism-level obstruction,
this bounded construction piece stops instead of enumerating more group
variants.

## Reproduction

From the repository root:

```
python research_sprint13/nonlinear/involution_seed.py
python research_sprint13/nonlinear/audit_involution_automaton.py
python research_sprint13/nonlinear/check_decoder_obstructions.py
```

The first enumerates one seed; the latter two independently audit finite
ingredients using the standard library. JSON results and a compact
7,264-byte candidate-row archive preserve the discovery evidence. The
general proof is Section 2 and does not depend on a numerical optimizer
or the archived candidate list.
