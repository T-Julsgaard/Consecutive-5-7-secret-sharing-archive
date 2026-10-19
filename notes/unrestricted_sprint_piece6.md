# Focused piece 6: global compatibility and finite-endpoint rigidity

20 October 2026, Europe/Copenhagen. **No stronger unrestricted bound and
no nonlinear construction below 8/5 was established.** The interval is
still

    50/33 <= c(5,7) <= 8/5.

This piece proves a structural reduction for hypothetical FINITE endpoint
schemes with a uniform secret, checks a global-gluing obstruction to one
natural local design, and tests a previously unused six-variable entropy
family on the adaptive witness. The manuscript and stable branch at
8871149 remain preserved. No push or publication is made.

## 1. From the entropy face to reversible private fibers

Let S be uniform on m values and X=(X0,...,X6). Suppose a finite perfect
scheme has maximum entropy ratio exactly a=50/33. The universal inequality
also implies the average-share bound

    sum_i H(Xi) >= 7a H(S).

Indeed independently concatenate all dihedral images; every resulting
singleton entropy is the average of the original singleton entropies,
while secret entropy scales by the same factor. Applying the universal
bound proves the assertion. Thus each original singleton must have entropy
a H(S) at this hypothetical endpoint.

The forced original dihedral face implies three particularly useful
facts, with all entropy quantities below divided by H(S):

* H(X)=267/33=89/11.
* H(X)=H(X_U)+1 for EACH maximal private five-set U, hence
  H(X|S,X_U)=0.
* Every minimal authorized five-set consists of mutually independent
  shares, and every six-share tuple determines the full share tuple.

These assertions are legitimate for unsymmetrized actual schemes too:
joint entropy is rotation invariant, and the relevant entropy losses are
nonnegative. Their zero averages in the unique dihedral face force every
loss to be zero. It is not necessary to assume a symmetric probability law.

Fix a positive private tuple x_U. Privacy makes it possible under every
secret, with the same probability. Reversible completion gives exactly
one full share row under each secret, and full recovery makes these rows
distinct. The U fiber therefore has exactly m equally weighted rows, one
of each secret. This is a support constraint considerably stronger than
arbitrary weighted trades; it applies only at the exact endpoint.

## 2. Endpoint extremality removes all probability-weight mixtures

Join positive full share rows when they agree on some maximal private U.
Let Z label connected components of this private-fiber graph. The equal
weights above propagate along edges, so the law is uniform within each
component. Z is a function of EVERY maximal private tuple, hence is
independent of S. Conditioning on any Z=z preserves perfect privacy and
recovery, with the same uniform secret law.

Apply the average-share lower bound inside each component. Averaging gives

    sum_i H(Xi|Z) >= 7a H(S) = sum_i H(Xi).

Conditional entropy cannot exceed unconditional entropy. All losses must
therefore vanish, and each component separately has average singleton
entropy a H(S). A component need not itself have maximum singleton ratio
a; instead dihedrally concatenate that component. Its symmetrized scheme
does have singleton ratio a. The unique endpoint face then gives

    H(X|Z=z)=(89/11)H(S).

This is the same joint entropy as the original scheme. Since Z is a
function of X,

    H(Z)=H(X)-H(X|Z)=0.

**Conclusion:** every such finite endpoint scheme has a connected private-
fiber graph and is UNIFORM on its positive full share support. Every
maximal private five-projection is also uniform, because each projection
fiber has the same size m.

The argument is a reusable principle: reversible private fibers give
uniform components; an extremal average-share inequality together with
a rigid joint entropy at equality can eliminate the component mixture.
It uses actual finite probability laws. It is not an entropy-cone
uniformization theorem and does not supply a realizing distribution for
the known rational relaxation points.

Uniform S is essential. A two-out-of-two one-time pad with a nonuniform
secret has reversible private fibers and connected support, but a
nonuniform full law. The alphabet objective permits choosing the secret
uniformly, so this restriction is appropriate to hypothetical alphabet
attainment. The separate review records this counterexample and the
sum-versus-maximum distinction explicitly.

## 3. Exact counting consequences, without an impossibility claim

Let D be the size of any maximal private projection. The entropy-endpoint
conclusion implies

    |supp X|=mD,   D^11=m^78.

By prime valuations and gcd(11,78)=1, for some integer t>=2,

    m=t^11,   D=t^78,   |supp X|=t^89.

For the STRONGER hypothesis that the alphabet-log ratio itself is exactly
50/33, all singleton entropy bounds must saturate their alphabet bounds.
Thus every share is uniform and has the same actual alphabet size
q=m^(50/33). Integer q forces m=b^33, giving

    secret alphabet     b^33,
    each share alphabet b^50,
    private-five image  b^234,
    authorized-five     b^250 (full Cartesian product),
    full share support  b^267.

These integer powers are mutually consistent. They are necessary
conditions, not a contradiction, minimum-size realization, construction,
or proof of endpoint nonattainment.

In support terms, distinct rows cannot differ at just one participant.
Changes supported on a nonadjacent pair must change the secret; changes
supported on an adjacent pair preserve it. Every nonadjacent-pair fiber
is a matching with one row of each secret and no repeated coordinate.
This gives a concrete global, overlapping matching problem, rather than
seven unrelated local decoding tables.

## 4. Local consistency still does not settle global gluing

Two controls expose the remaining issue.

First, one tempting local obstruction is too weak. For an exceptional
four-set B (whose complement is an independent triple of the seven-cycle),
all three extensions B+i are maximal private. Conditional on B=b, the
three missing coordinates are uniform on k_b values each; the full fiber
has m k_b rows, each pair identifies the third, and each singleton fiber
has one row per secret. This forces k_b>=m. At an alphabet endpoint the
face additionally gives E[log k_b]=42 log b, while m=b^33. These local
numbers are compatible. The exact relation

    (r, r+s, r+2s),  r in F5,  s in {0,1,2,3},

is a small local matching control satisfying the stated conditional
2-of-3 properties. It does not realize the original seven-participant
structure. Local k_b counting alone cannot rule out the endpoint.

Second, locally perfect decoders may still fail globally. Take binary
shares and prescribe on every minimal authorized five-set the uniform
law on the sixteen tuples with parity S. Every proper marginal is uniform,
and all overlaps of these seven prescribed laws agree. Yet their seven
simultaneous parity equations force every share to equal S. The only
global supported row is all-zero for S=0 or all-one for S=1. These rows
cannot have the required local marginals and violate even singleton
privacy. Exact enumeration on all 128 binary rows proves this failure.

This is a counterexample to using compatible overlapping marginals as
a global construction proof; it is not an exclusion of arbitrary local
trades or nonlinear schemes. No compatible seven-trade system with a
competitive alphabet ratio was found in this piece.

## 5. A genuinely new entropy test: six-variable sum-of-Ingletons

The prior pieces did not test the proven six-variable family in Csirmaz,
*Revisiting the Stability of the Ingleton Inequality*, arXiv 2607.16773v1,
Theorem 11, equation (3). With

    D_z=I(x;z|y)+I(y;z|x),

the family is

    ing(x,y,a,b)+ing(x,y,c,d)+D_b
         +I(x;y)/k+(k-1)D_a >= 0,   integer k>=1.

The primary source was checked directly. The publisher returned a 429
access error during the root check; the theorem and its number were
verified against the accessible arXiv text, not assumed identical in
the published version. The paper's conjectural equation (4) is NOT used.
[Audited primary text](https://arxiv.org/html/2607.16773v1).

The exact test uses the final Sprint5 adaptive profile and a declared
pool of original atoms, source blocks, original decoder/support tuples,
and maximal private coalitions, under eight specified conditioners.
Groups may overlap. For fixed x,y, the c,d part can be minimized
independently. Every integer k is handled analytically by minimizing
j/k+(k-1)d at the neighboring integers of sqrt(j/d), with a separate
exact zero-d case.

All 3,776,382 ordered grouped cases in this structured pool pass, involving
5,275,146 finite parameter evaluations after exact all-k optimization.
The test uses a common denominator and Python integers; no tolerance or
floating-point acceptance is used. Independent small-parameter tests
check the minimization against brute force. This is not every six-variable
substitution, and passing does not establish almost-entropic realization.
It yields no new separating cut or lower bound.

An attempted common-information shortcut also fails. Local product laws
and pairwise independence do not force common information beyond an
overlap. An exact rational binary example has connected conditional
support, positive conditional correlation, and no extra common function.
The example and its scope are in `sprint6_entropy_audit.md`.

## 6. The unresolved infimum bridge

Neither endpoint impossibility nor a strict lower bound above 50/33 is
proved. Even if the colored-support endpoint designs were all excluded,
that would initially establish only finite nonattainment. An infimum
improvement must also exclude schemes approaching 50/33.

The current component argument relies on exact H(X|S,U)=0. Small
NORMALIZED conditional entropy does not by itself give a nearly
deterministic finite function uniformly in growing alphabets. For
example, let H(S)=k^2 bits and let an unobserved independent W contain k
uniform bits. Then H(W)/H(S)=1/k tends to zero, but optimal prediction
of W succeeds with probability 2^(-k), which tends to zero too. This
refutes that analytic shortcut; it is not an example of actual schemes
approaching our endpoint.

A robust extension of the compatibility argument, or an exact
contradiction in a genuinely necessary closed almost-entropic extension
system, remains needed to improve the infimum. The six-variable screen
does not provide it. Weighted constructions near 8/5 are not required to
satisfy this endpoint uniformity, so they are not excluded either.

The next genuinely useful step would resolve global matching/decoder
compatibility with an alphabet-independent argument, or construct a
nonlinear compatible design outside the exhausted families. More local
counting or repetition of the same entropy screen does not supply that
missing principle. No historical-priority or human peer-review claim is
made for these deductions.

## 7. Reproduction and stopping checkpoint

All new checks use only the Python standard library:

```
python research_sprint6/endpoint/check_face_consequences.py
python research_sprint6/trades/check_private_fibers.py
python research_sprint6/audit/check_entropy_mechanisms.py
python research_sprint6/audit/six_variable_sum.py research_sprint5/adaptive_s3_4_2_cuts_exact.json --seconds 30
```

The scripts check finite arithmetic and controls. The general uniformity
implication is a mathematical proof audited separately in
`sprint6_trade_structure.md`, `sprint6_endpoint_review.md`, and
`sprint6_entropy_audit.md`; no script pretends to enumerate hypothetical
endpoint schemes. The six-variable run is bounded and takes about seven
seconds on local CPU. No large support search, new external compute,
paper revision, push, or automatic next piece is launched.
