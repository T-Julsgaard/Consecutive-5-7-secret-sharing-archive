# Focused piece 14: actual nonlinear labels and a joint compatibility failure

20 October 2026, Europe/Copenhagen. **This piece did not improve the main
bounds, prove or refute Q/L3, or construct a new full local or cyclic scheme.**

    50/33 <= c(5,7) <= 8/5.

The user authorized using the weighted decoder description to investigate
actual nonlinear labelings. We constructed a new exact three-share source,
tested every possible fourth-share fiber on its support, classified the
small conditional fiber types, and tested one reverse joint-design mechanism.
These are bounded actual-law results, not entropy-relaxation witnesses.
The stable manuscript remains unchanged.

## 1. A new source, chosen for a concrete affirmative target

Use three secret values and six values each for U,V,T. The common UV graph is

    G={(u,v) in Z6 x Z6 : v != u and v != u+1}.

Its missing edges form a twelve-cycle, and its degree four exceeds the
secret count three. This escapes the degree-equals-secret closure that
made the earlier quaternary examples unusually rigid. Six decoder
partitions are specified explicitly in `sprint14_new_design.md`; their
72 allowed rows have probability 1/72 each. Independent integer marginal
calculations verify uniform S,U,V,T, UT and VT independence, UV independence
given ST, recovery from UT/VT, UV privacy and completion from SUV.

The positive target was six W values, each with a four-symbol U/V/T palette
and twelve rows. Such a completion would have Delta=log2(9/8)>0, refuting Q.
It would not by itself violate L3 or construct a seven-participant scheme.
No such completion was assumed in constructing the core.

## 2. Exact result: the new core admits no W at all

For any positive W value, privacy and completion require the same U,V,T
palettes under every secret, with a common size n<=6. For each secret,
the rows form a perfect three-way matching of those palettes. All 3n UV
pairs must be distinct so that UVW recovers S.

Two independent algorithms exhaust these conditions: one enumerates
source-row subsets; the other constructs decoder-compatible T-to-U and
T-to-V bijections. They agree exactly:

| n | Common palette triples | Matching triples tested | Largest distinct UV count | Required |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 3 |
| 2 | 0 | 0 | 0 | 6 |
| 3 | 8 | 8 | 3 | 9 |
| 4 | 9 | 9 | 8 | 12 |
| 5 | 216 | 216 | 13 | 15 |
| 6 | 1 | 64 | 15 | 18 |

All 297 compatible matching triples repeat a UV pair across secrets.
There is not even one admissible W fiber, so neither exact-cover assembly
nor an optimization of weights can start. These support conditions do not
use the numerical row weights: ANY strictly positive reweighting of the
same 72-row support is also excluded. Dropping rows, changing decoder
tables and coupled tensor copies are outside this conclusion.

For n=4 a short graph argument also limits the U/V palettes to three pairs:
the omitted four vertices must be spaced three apart in the missing
twelve-cycle. The induced graph is K4,4 minus a matching. The final failure
still depends on the displayed T decoders, so this does not exclude all
sources on that graph. Proof and saved per-palette certificates:
`sprint14_new_design.md`; independent review: `sprint14_independent_review.md`.

## 3. The conditional fibers have two types, not just the familiar one

Three secrets on four-symbol U,V,T palettes can be normalized so the first
secret's U and V permutations are identity. All 576 pairs of compatible
derangement pairs give 48 valid normalized fibers. An independent route
through complete Latin squares reproduces the result. Under separate
coordinate and secret relabelings there are two orbits:

* twelve fibers extend to a four-secret orthogonal array;
* thirty-six do not. One representative is
  U_s(t)=(t,t+2,t+1), V_s(t)=(t,t+1,t+2) over Z4.

In the second type the forced fourth rows both equal t+3 and repeat an
already used UV diagonal. It is a valid three-secret conditional design
despite failing four-secret completion. Both types have commuting
normalized palette permutations. The fourth-share search allowed both;
restricting it to the usual four-field construction would be incomplete.
This finite classification is not a universal source theorem or a claim
of historical novelty. Details: `sprint14_label_inequality.md`.

## 4. Reverse test: design the W fibers and rectangles together

The fixed-core failure suggested a direct adversarial test of that design
order. Choose a twelve-row conditional fiber, then develop six W values
by adding w modulo six to U,V,T and adding w modulo three to S. All 48
normalized fiber patterns, fifteen T palettes and 360 injections per
coordinate side were permitted. Separate filters enforce the required
decoder-cell sizes; a joint filter enforces ST product rectangles.

The bounded test completes without reaching its cap: 720 pattern/palette
pairs, 864 separately filtered U candidates and 864 V candidates, and
3,888 joined pairs. None has the required Cartesian ST rectangles. Thus
no actual law is produced by this particular cyclic development rule.
The UV privacy/completion filter is not even reached. This is not an
exclusion of all W-first designs, all cyclic symmetries, all six-symbol
sources, or nonuniform schemes. An independent finite check accompanies
the development calculation in `research_sprint14/review/`.

The independent audit identifies an exact defect: 2,592 candidates have
I(U;V|S,T)=1 bit and 1,296 have 1/3 bit, under the specified uniform law.
Each failing ST cell is a two-edge perfect matching, rather than a full
two-by-two product, and contains two rows per edge with different W labels.
Consequently SUV also fails to determine W at the SUPPORT level in every
candidate. Strictly positive reweighting cannot repair this deterministic
failure; removing rows changes the construction and is not covered.
The numerical lower defect 1/3 applies to the uniform family, not arbitrary
reweightings or general schemes approaching an optimum.

## Research decision

The attempted nonlinear construction failed; it is not evidence of
universal 8/5 optimality. Its value is a small exact negative control for
the joint compatibility issue, including two distinct fiber types and
an independent matching implementation. Continuing to vary decoder tables
on this same graph would accumulate narrow exclusions rather than address
the main problem, so that search stops here.

A next construction needs a mechanism that couples the W fibers and the
ST rectangles without imposing the particular failed cyclic development.
An arbitrary new three-share core alone is not a credible completion
strategy. On the proof side, the open target remains a source-uniform
restriction on this SAME compatibility, strong enough to imply L3 or to
exclude the closed endpoint face. No such theorem is established here.
The true stochastic tension reduction of piece 13 remains valid, but its
disproved standalone cap must not be reused. The unrestricted optimum and
the possibility of a better global nonlinear construction remain open.

One weighting shortcut was considered and left unused. Uniform S plus
private-pair completion makes full-row probabilities equal whenever two
rows share any maximal private pair. The resulting support components
therefore carry uniform conditional row laws and retain secret privacy,
decoding and completion. This alone does NOT justify preserving UT/VT
independence or the ST Markov relation when conditioning on the component.
Without that additional proof, replacing arbitrary weights by uniform
component sources is not a valid reduction of the full problem.

## Reproduction and preservation

All computations use bounded local CPU, exact integers and the Python
standard library. The two source/fiber checks use different algorithms;
the two trade-classification checks use different enumerations.

    python research_sprint14/design/build_rectangle_core.py
    python research_sprint14/design/complete_rectangle_core.py
    python research_sprint14/design/check_rectangle_core.py
    python research_sprint14/labels/classify_three_four_trades.py
    python research_sprint14/review/check_rectangle_completion_review.py
    python research_sprint14/review/check_trade_classification_review.py
    python research_sprint14/design/develop_W_first.py
    python research_sprint14/design/check_W_first_development.py
    python research_sprint14/review/check_W_first_review.py

See `sprint14_independent_review.md` for the additional development audit.
These are independent AI-assisted checks, not human peer review. The
paper and output match stable 8871149 exactly. No manuscript integration,
push or publication. Stop and report after this focused piece.
