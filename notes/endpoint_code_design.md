# A finite code and coloring formulation of attained 3/2

**Subsequent result:** notes/endpoint_nonattainment.md rules out all such
finite endpoint objects. This reduction is preserved for its structural
content and is no longer an active construction target.

This note reformulates a finite scheme that **attains** alphabet ratio 3/2.
It does not apply to an approaching family with ratios greater than 3/2.
The support uniformity needed below is proved separately in
`notes/higher_entropy_round3.md`; the full unsymmetrized endpoint entropy
face is certified in `notes/endpoint_face_round3.md`.

Write |S|=q^2 and |X_i|=q^3 for the integer q>=2 forced at an attained
endpoint. Relabel every share alphabet by a set Q of size q^3. The full
share support is a set C subset Q^7 of cardinality q^16, used uniformly.
Its projections have the following precise properties:

1. Every six-coordinate projection is injective.
2. For each cyclically consecutive five-set A, projection onto A is all
   Q^5 and each projection fiber has size q.
3. For every other five-set U, its projection has cardinality q^14 and
   every projection fiber has size q^2.

These are necessary support conditions. A secret coloring is a map
f:C->{1,...,q^2} satisfying two further conditions:

4. Each fiber in item 2 is monochromatic.
5. Each fiber in item 3 contains each color exactly once.

Conversely, **any** finite code and coloring satisfying items 1--5 gives
a perfect scheme of ratio exactly 3/2. Choose a uniform codeword and let
its color be the secret. In every maximal unauthorized five-set fiber the
secret is uniform, so privacy holds for that coalition and all its subsets.
The monochromatic fibers of every authorized five-set give reconstruction.
Every coalition either contains such a five-set or is contained in a
maximal unauthorized five-set. The secret has q^2 values, and every share
uses its full q^3 alphabet because an authorized five-projection is full.
Equivalently a dealer can choose a uniform secret first and then a uniform
word in its color class. Each color class has q^14 words, by summing item 5
over any one maximal unauthorized projection.

## Eliminate the secret variable by an exact graph criterion

For any candidate C satisfying items 1--3, form an equality graph on its
words. Join two words if they agree on a cyclically consecutive five-set.
All words in a connected component must receive the same secret color.
Collapse these components. Make a conflict graph on the components by
joining two components whenever they contain distinct words agreeing on
some other five-set. If both words are in the same component, retain a loop.

There exists a secret coloring precisely when this conflict graph admits
a proper coloring with q^2 colors, with a loop making this impossible.
Indeed, the equality graph enforces item 4. Each unauthorized fiber of size
q^2 becomes a clique of that size, unless it produces a loop. Proper coloring
therefore gives every color exactly once on each such fiber, which is item
5. The converse follows directly from items 4--5. This criterion is exact;
it does not assume the equality graph has exactly q^2 components.

This supplies a concrete nonlinear search target: a code with two specified
five-projection fiber sizes, followed by a finite coloring problem. It makes
no claim that such a code exists, or that arbitrary codes can be searched
efficiently. Already q=2 requires 65,536 words over an alphabet of size eight,
so unrestricted enumeration is inappropriate for the current CPU budget.

General correspondences between secret sharing, arrays and colored supports
are standard. The specialized cardinalities, uniformity and equality-graph
criterion above are derived here for this endpoint; no historical novelty
claim is made.
