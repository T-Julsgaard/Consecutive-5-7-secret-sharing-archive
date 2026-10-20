# Piece 15: component conditioning does not preserve the local independence premises

20 October 2026. This piece answers the proposed compatibility question
negatively using actual finite probability laws. It does not improve the
unrestricted bounds or provide a counterexample to Q or L3. The stable
manuscript remains unchanged.

## The valid part of the uniform-component reduction

Let the secret S be uniform on m values. Assume privacy and completion
for each maximal private pair P in {UV,UW,VW,TW}. Join two supported full
rows when their P projections agree for any one of these four pairs,
and let Z be the resulting connected-component label.

For every positive full row x, completion and privacy give

    P(P=x_P) = m*P(full=x).

Indeed, for each secret there is exactly one full row over that positive
pair value, and their masses are all P(P=x_P)/m. Adjacent rows therefore
have equal masses. It follows that the conditional law on each component
is uniform. The component label is a deterministic function of each
private pair, since every row with that pair value is adjacent. Moreover
S is independent of Z: independence of S from a private pair implies
independence from its function Z.

Conditioning on Z preserves every access, privacy and completion statement.
For privacy, Z is already a function of the private pair, so S independent
of that pair remains true after conditioning on Z. Recovery and completion
are functional relations and are preserved under restriction of support.
Thus every component is itself a perfect local sharing with the same
privacy/recovery/completion requirements and a uniform secret.

The proposed extra step was to retain, in every component,

    U independent of T,
    V independent of T,
    U independent of V given S,T.

None of these statements follows. The counterexamples below satisfy all
three statements before conditioning and fail one of them in every component.

## Three analytic actual-law counterexamples

All arithmetic in this section is XOR on independent uniform bits
S,c,k,i,j. Use the same three-share core in each example:

    U=(S+c,i), V=(S+c+k,j), T=(c,k).

Writing U=(a,i), V=(b,j), the authorized decoders are
S=a+c from UT and S=b+c+k from VT. Also k=a+b, so SUV determines
all five source bits. The UV law is independent of S. UT and VT are
independent products of two uniform two-bit variables. Given S,T the
only remaining randomness in U and V is respectively i and j, which
are independent. Thus all three additional independence premises hold.

Choose W in any of the following three ways:

| Example | W | Full component label Z | Component defects (I(U;T), I(V;T), I(U;V given S,T)) |
| --- | --- | --- | --- |
| A | (i+j, S+k+i) | i+j | (0,0,1) |
| B | (i+k, S+k+j) | i+k | (1,0,0) |
| C | (j+k, S+k+i) | j+k | (0,1,0) |

The defects are in bits, computed within either component. These are
linear local schemes with 32 equally likely full rows, not candidate
entropy vectors or numerical approximations.

Here is a direct check of all the additional privacy and completion
requirements. In each case, for a fixed secret the map from the four
random bits (c,k,i,j) to any maximal private pair is a bijection onto
its sixteen possible pair values. Hence each private pair is uniform
independently of S and, with S, reconstructs the full source. For UV
this was checked above. For pairs involving W=(z,h), the explicit inverses
are as follows; unspecified bits are already given in the pair.

| Example | Given S,U,W | Given S,V,W | Given S,T,W |
| --- | --- | --- | --- |
| A | j=z+i; k=h+S+i; c=a+S | i=z+j; k=h+S+i; c=b+S+k | i=h+S+k; j=z+i |
| B | k=z+i; j=h+S+k; c=a+S | k=h+S+j; i=z+k; c=b+S+k | i=z+k; j=h+S+k |
| C | k=h+S+i; j=z+k; c=a+S | k=z+j; i=h+S+k; c=b+S+k | j=z+k; i=h+S+k |

Finally, UVW recovers S because UV determines k=a+b and the relevant
local bits: use S=h+k+i in A and C, and S=h+k+j in B. All required
functional and privacy relations therefore hold exactly.

## These labels are the full components, not coarsened invariants

It would not suffice to exhibit an arbitrary common function of the private
pairs: conditioning on a coarsening can introduce dependence even if the
full components do not. Here the actual component graph can be identified.

For each private pair and each source row, the other row with that same
pair value has the opposite S. The resulting source-bit changes are constant
vectors, in coordinate order (S,c,k,i,j):

| Example | UV move | UW move | VW move | TW move |
| --- | --- | --- | --- | --- |
| A | 11000 | 11100 | 10100 | 10011 |
| B | 11000 | 11001 | 10110 | 10001 |
| C | 11000 | 11101 | 11010 | 10010 |

For each example these four vectors span a four-dimensional binary space.
They preserve the stated bit Z, and their span has sixteen elements,
exactly the kernel of that bit. Therefore the component graph has precisely
two components, namely Z=0 and Z=1, each with sixteen rows. This proves
that the labels in the table are the full support-component labels.

The failures of independence are also immediate from the source formulas.
In A, fixing S,T and Z makes j=i+Z; U and V share one remaining bit.
In B, fixing Z makes i=k+Z, so U's second bit and T's second bit are
perfectly correlated; the other two extra independence conditions persist.
Example C is the corresponding correlation between j and k in V and T.
The exact probability checker verifies all three defect values separately.

One can also obtain a single example where all three conditions fail after
component conditioning: take the independent product of A, B and C, with
the secret the three-bit tuple and the component the three-bit tuple of
component labels. The original independence and perfectness statements
tensorize. The component graph is the product of the three component graphs,
because a fixed-private-pair fiber allows any one block's secret to change
while the others remain fixed. Conditional mutual information adds, giving
one bit of each of the three defects in every product component. This is
an algebraic product argument; no larger support search is needed.

## Consequence for compatibility arguments

The distinction matters even though these examples are uniform to begin
with. Their perfectly balanced mixtures of uniform components restore
independence that is absent in the individual components. Treating a law
as a mixture of uniform components is valid; treating each component as
another instance of the full rectangle/Markov model is invalid. A proof
for uniform component laws with the extra independence assumptions cannot
simply be averaged to handle the original law.

The component descriptions still constrain where nonuniform weights can
live, and could be used while retaining their joint weights and all original
independence equations. This piece supplies no theorem controlling that
remaining simultaneous compatibility. The weight-rigidity reduction itself
does not justify discarding mixtures or imposing the three extra conditions
component by component.

All three original examples have I(U;V)=0, Delta=-1 and L=2 bits. They
satisfy Q strictly and do not refute L3. They are not global cyclic schemes
and do not determine endpoint feasibility or the unrestricted infimum.

## Follow-up: a sharp robust inequality in the linear class

The root's component-cost calculation suggests investigating the robust
target Delta<=D without the three additional independence premises, where

    a=I(U;T), b=I(V;T), c=I(U;V|S,T), D=a+b+c.

This target is equivalent, under privacy and completion alone, to
H(T)+H(T|W)>=3H(S). It is not proved for arbitrary distributions here.
It does hold for all linear sources with those privacy and completion
properties. In fact the stronger linear statement is

    Delta <= c+min(a,b) <= D.                         (R)

Here is a self-contained extension of the earlier linear quotient argument.
Let F be the full row space. Quotient by the secret space S. The image of
UV has dimension p=H(UV) and equals F/S, because SUV completes the source.
Privacy makes the images of each individual share injective, so their
dimensions remain u,v,t,w. Write P=barU+barV=F/S and C=barU intersect barV.

The original UV space is the graph of a linear lift f over P; W is the
graph of a lift g over barW. Recovery from UVW gives

    dim ker(g-f)=w-s.

Privacy of UW and VW makes both L_U=barW intersect barU and
L_V=barW intersect barV lie in this kernel. Hence K=L_U intersect L_V
satisfies

    dim K >= (w+u-p)+(w+v-p)-(w-s) = Delta.

For the part outside barT, the map of C into P/barT embeds in
((barU+barT) intersect (barV+barT))/barT. The latter has dimension c.
Therefore dim K-dim(K intersect barT)<=c.

For the part inside barT, privacy of TW makes T's lift agree with W's
lift. On K the U,V,W lifts already agree. Consequently the lift of every
element of K intersect barT is in both original U intersect T and
original V intersect T. Its dimension is at most min(a,b). Combining the
two parts proves (R). No added independence or Markov equality is used.
This is a restricted linear result and no novelty claim is made for it.

The coefficient one in Delta<=D is necessary if such a robust inequality
is to hold for all perfect local laws. Start with the established F17
local equality control, which has Delta=D=0. Append one independent
uniform field symbol N to U,V,W and leave S,T unchanged. Every maximal
private pair contains N, so all privacy, recovery and completion conditions
are retained. The new a and b remain zero; c increases by one, as does
Delta. Thus Delta=D=1 in field-entropy units. This supplies a sharpness
example in the linear class, but the new common noise adds support
components. It does not prove sharpness restricted to an individual
connected component.

This follow-up narrows the next question: a linear counterexample to the
root's robust target is impossible, while its validity for arbitrary
nonlinear laws remains unresolved. It must not be used as an unrestricted
premise. The component counterexamples above demonstrate why simply
reimposing zero defects after conditioning would bypass this difficulty
incorrectly.

## Reproducible verification

`research_sprint15/components/check_conditioning_counterexamples.py` uses
only standard-library rational probability arithmetic. It constructs each
32-row law from the formulas, directly checks all sixteen coalitions,
checks private-pair completion, and checks the three original independences.
It then constructs the full component graph from private-pair projections,
independently of the guessed labels, and verifies the labels, component
sizes, secret laws, preserved perfectness properties and exact conditional
mutual information defects. It also recovers all twelve secret-change
vectors from row pairs and checks their sixteen-element spans. Its JSON
records the full actual rows and verification results. No solver, floating
entropy calculation, or construction-checking module is imported.

`research_sprint15/components/check_robust_linear_sharpness.py` independently
recomputes exact finite-field ranks after the common-noise augmentation of
the F17 and F101 controls. It verifies all local privacy/recovery/completion
relations and the values a=b=0, c=Delta=D=1, with zero slack in the robust
weighted target. The general linear theorem rests on the quotient proof
above, not on these two examples.

These are independently implemented AI-assisted exact checks, not human
peer review. The unrestricted interval remains 50/33 <= c(5,7) <= 8/5.
