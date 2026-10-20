# Piece 14: the smallest proposed W fibers have two distinct forms

20 October 2026. This is a bounded actual-labeling calculation. It does not
prove Q or L3, construct a cyclic scheme, or improve the unrestricted bounds.
It supports the concurrent test of the new three-secret, six-symbol core.

## What completion and privacy force inside a W fiber

Assume the uniform version of the weighted rectangle model from
`sprint13_rectangle_normal_form.md`: S has m equally likely values, and
U,V,T each have q equally likely values. Every positive core row then has
the same probability. Fix a positive W label w. For each secret s,
completion from S,U,W, from S,V,W and from S,T,W makes the selected rows
injective under each of the U,V,T projections. Privacy makes the three
palettes independent of s. Therefore they all have the same size n, and
the selected rows for each s form a perfect three-way matching of those
three palettes. The whole W fiber has exactly mn rows.

Every projected UT pair occurs at most once in the fiber: it determines S
by the original decoder, after which completion makes the entire row unique.
The same holds for VT. A projected UV pair also occurs at most once because
UVW determines S. Thus the m matchings are pairwise edge-disjoint under
each of their three pair projections. In particular n>=m.

Equivalently, conditional on W=w this is a perfect 2-of-3 sharing of S by
U,V,T, with completion from S and any individual remaining share. This
necessary fiber condition alone is not the missing rectangle compatibility
argument: all its matchings must also fit the original decoder cells and
the same UV support across different W labels.

For the proposed uniform m=3,q=6 core, six W labels with palette size n=4
would give 72 core rows partitioned into six twelve-row fibers. Each such
fiber must be one of the following two types, up to coordinate relabeling.

## Exact classification for three secrets and four-symbol palettes

Use T as the column index t. For each s, its matching gives permutations
P_s(t)=U and Q_s(t)=V. Independent U and V relabelings normalize the first
secret's two permutations to identity. The other two rows on either side
must be pointwise-disjoint derangements, and the twelve pairs
(P_s(t),Q_s(t)) must be distinct.

There are nine derangements of four symbols and exactly twenty-four
ordered pairs of pointwise-disjoint derangements. Checking all 24*24
possibilities gives exactly 48 valid normalized fibers. Under secret
permutations and independent U,V,T relabelings these form exactly two
orbits, of sizes 12 and 36. No probability approximation or optimization
is used. The complete enumeration is small enough to check directly.

The first orbit extends to a four-secret orthogonal array, the familiar
four-element-field 2-of-3 source restricted to three secrets. One explicit
representative, with columns numbered 0,1,2,3, is

    U:  0 1 2 3       V:  0 1 2 3
        1 0 3 2           2 3 0 1
        2 3 0 1           3 2 1 0.

The missing fourth U and V rows are forced by the requirement that each
column contain all four symbols. In this orbit they supply four previously
unused UV pairs, completing the orthogonal array.

The second orbit does NOT extend to a fourth secret. It has the particularly
simple representative over Z4

    U_s(t) = (t, t+2, t+1),
    V_s(t) = (t, t+1, t+2),  for s=0,1,2.

Each row is a permutation; each column has three distinct entries on either
side; and its UV differences are 0,1,-1 for the three secrets, so all twelve
UV pairs are distinct. Hence this is a valid conditional fiber. But its
forced fourth U and V rows are both t+3. They repeat the UV diagonal already
used by the first secret, proving nonextendability.

All valid normalized palette permutations commute on either side. In fact
the two nonidentity rows on a given side belong either to a regular Klein
four group or to a regular cyclic four group. This is a fact about these
four-symbol conditional fibers, not about arbitrary palette sizes. In
particular the idea of using noncommuting permutations cannot distinguish
a third fiber type for this particular m=3,n=4 target.

## Consequence for the concurrent actual-source test

A search restricted to four-field fibers with one secret removed would
omit 36 of the 48 normalized possibilities. Both orbits must be permitted
when testing whether the new rectangle core has W labels. The second orbit
is a concrete alternative, not an abstract entropy table.

Conversely neither conditional fiber supplies a full W assignment by itself.
Different fibers must satisfy the same decoder rectangles, cover every core
row once, and share the actual U,V,T symbols with all required privacy
balances. The classification neither establishes nor rules out that joint
assignment. Its use is to make the tiny proposed construction test complete
at the fiber level and prevent an unjustified restriction to an affine form.

## Reproduction and scope

`research_sprint14/labels/classify_three_four_trades.py` uses only the Python
standard library. It checks all 576 normalized permutation-pair candidates,
all projected-pair conditions, every forced fourth-row completion, and the
144 normalized coordinate/secret relabelings per valid fiber. The JSON
records the two canonical orbit representatives, counts and exceptional
fibers. These are independently implemented AI-assisted exact calculations,
not human peer review. No larger core enumeration was performed here.

The stable manuscript is unchanged. A local labeling counterexample to Q
would still require a full actual-law verification; even a genuine local
counterexample would not automatically produce a seven-participant scheme
or disprove the unrestricted upper bound 8/5.
