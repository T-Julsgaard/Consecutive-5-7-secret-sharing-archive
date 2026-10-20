# Piece 14: independent audits of the ternary core and conditional trades

Both finite claims pass independent exact verification. Neither supplies
a new cyclic construction or changes the bounds 50/33 and 8/5.

## The actual 72-row three-share law

The saved decoder tables reconstruct exactly 72 distinct rows (S,U,V,T),
each of probability 1/72. S is uniform on three values, and U,V,T are each
uniform on six values. An implementation independent of every discovery
and probability-checking module verifies:

* U independent of T and V independent of T;
* U independent of V given S,T, including zero joint cells;
* S independent of UV;
* UT and VT decode S;
* SUV determines the entire three-share source.

The UV support is exactly the 24 edges of K6,6 after deleting the cycle
given by v=u or v=u+1 modulo six. It contains no K3,3. These are statements
about an actual finite probability law, not only an entropy vector.

## No admissible W exists for this fixed law

Any W satisfying the full private-pair completion and privacy conditions
must be a deterministic label of the old source, because SUV already
determines it. Within any positive label class, each secret has exactly
one row at every U, V and T palette value. Therefore all three palettes
have a common size n<=6. Each secret's rows are the graph of two
bijections from the T palette to the U and V palettes. These bijections
must be compatible with the two decoder tables. Finally, UVW recovery
requires 3n distinct UV edges across the three secrets.

This yields an independently implemented exhaustive algorithm different
from choosing n-row subsets of each secret's support. Enumerate partial
permutations T->U and T->V, retain decoder-compatible perfect matchings,
intersect their palette keys across the three secrets, and test distinct
UV edges for the resulting matching triples. For n=1,...,6 the exact
results are:

| n | Common palette triples | Matching triples tested | Largest distinct UV count | Required |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 3 |
| 2 | 0 | 0 | 0 | 6 |
| 3 | 8 | 8 | 3 | 9 |
| 4 | 9 | 9 | 8 | 12 |
| 5 | 216 | 216 | 13 | 15 |
| 6 | 1 | 64 | 15 | 18 |

There is no admissible W fiber of ANY size, so an exact-cover assembly
cannot even start. The n=3 exclusion also follows independently from the
absence of K3,3, since every included U would require all three included
V neighbors. The result does not rely on assuming four W values, uniform
W, or factorized labels.

Arbitrary W labels and probabilities cannot repair THIS FIXED support:
completion leaves no freedom for a stochastic new label. The palette
support equalities and uniqueness do not use the values of the positive
row probabilities. Thus even a strictly positive reweighting of these
same 72 rows cannot repair it. The audit does not exclude dropping rows,
changing the decoder tables or support, or products of this core with jointly
coupled encodings. In particular it is not a universal nonlinear impossibility
theorem and does not claim that a four-share scheme or a seven-share
scheme was constructed.

    python research_sprint14/review/check_rectangle_completion_review.py

The code has a 20-second guard; the completed exact check takes less than
one second. Its JSON records the displayed counts.

## The 48 normalized conditional trades

The second independent checker uses a complete Latin-square route,
rather than the discovery implementation's ordered derangement pairs.
There are exactly 24 order-four Latin squares with first row identity.
Their first three rows are all 24 possible such three-row Latin
rectangles: any three-row rectangle has a uniquely determined fourth row
by taking the missing symbol in each column, and the missing symbols
form a permutation because every symbol has appeared three times.

Pair these normalized U and V rectangles and require all twelve UV pairs
to be distinct. Exactly 48 pairs survive. Exactly twelve extend, by their
unique missing rows, to four-secret orthogonal arrays. The other 36 do not.
Every survivor has commuting normalized nonidentity rows in U and in V.
Explicit separate U,V symbol relabelings, secret relabelings and T
relabelings give two orbits of sizes twelve and 36, agreeing with the
original classification. Normalizing the first secret to identity is
legitimate because its U and V rows are separately bijective.

This classifies an individual conditional fiber, not its simultaneous
compatibility with every other fiber or a global rectangle decomposition.
No unrestricted bound can be inferred from the count of its orbits.

    python research_sprint14/review/check_trade_classification_review.py

Both independent checks use the standard library and exact integer
arithmetic. They constitute independent AI-assisted implementations, not
human peer review or a claim of historical novelty for small Latin trades.

## Final bounded audit: the specified W-first cyclic development

The final construction test starts from each of the 48 conditional trades,
injects its four symbols independently into Z6 on the U and V sides, embeds
its four T values as an increasing four-subset of Z6, and develops six W
colors by shifting U,V,T by w modulo six and S by w modulo three. This is
one specified joint-design mechanism, not all W-first constructions.

An independent checker reconstructs the 48 patterns via complete Latin
squares, then enumerates actual developed UT decoder cells. This avoids
the discovery implementation's difference-multiset side filter. It exactly
reproduces 720 pattern/T pairs, 864 candidate injections on each side and
3,888 joined candidates. None has Cartesian independent U,V conditional
on S,T.

The precise probability obstruction can be quantified. Every candidate
has eighteen equally likely S,T cells, each containing four source rows
and two equally likely U values and V values. A good cell contains all four
UV pairs once, giving zero conditional mutual information. A bad cell
contains exactly two pairs twice each, a perfect binary matching giving
one bit. The complete classification is:

* 2,592 candidates have all eighteen cells bad, so I(U;V|S,T)=1 bit;
* 1,296 candidates have six bad and twelve good cells, so
  I(U;V|S,T)=1/3 bit.

Thus this entire enumerated mechanism has an exact defect of at least
1/3 bit in a necessary Markov condition. The failure is not numerical
weight reconstruction or a near-zero rounding issue. This finite table
does not establish a general analytic obstruction beyond the explicitly
enumerated cyclic development; alternative developments or decoder laws
remain outside its scope.

    python research_sprint14/review/check_W_first_review.py

The independent check takes about two seconds with a 25-second guard.
It produces no full scheme and does not improve the unrestricted bounds.

The root additionally observed a support-level consequence, now explicitly
checked on every candidate: all 72 full five-variable rows are distinct,
yet some identical S,U,V observations have different W labels. In each
bad ST cell the repeated UV pair must occur under different W values,
because a fixed W, secret and T determine a unique row. Thus completion
from SUV also fails in all 3,888 candidates. Strictly positive reweighting
of any of these same supports cannot remove that deterministic conflict.
The 1/3-bit numerical defect above applies to their specified uniform laws;
dropping rows or constructing different supports is outside this result.
