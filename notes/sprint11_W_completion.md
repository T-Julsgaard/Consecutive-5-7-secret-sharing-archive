# Piece 11: completing the nonlinear core with an actual fourth share

The Piece 10 nonlinear three-share control has explicit four-share
completions. They obey all local privacy, recovery and private completion
requirements. They do not attain the numerical endpoint, and are not
seven-participant cyclic schemes. The unrestricted bounds are unchanged.

## Explicit completions

Recall the elementary core. For m=4 or m=2 take independent uniform
S,c in Z/mZ and independent bits k,i,j, and put

    U=(S-c,i), V=(S-c-k*g(j),j), T=(c,k),
    g(j)=1+j for m=4, g(j)=1 for m=2.

For m=4 define

    W = S + (i xor k) + 2*(j xor k) mod 4.

For m=2 define the two-bit variable

    W = (i xor k xor S, j xor k).

These are deterministic functions of the old source, with H(W)=2 bits
in either block. At fixed S,U, the four (k,j) choices give all four W
values. At fixed S,V, the four (k,i) choices give all four W values.
At fixed S,T, the four (i,j) choices give all four W values. Consequently
UW,VW,TW are private, and each together with S recovers the full source.
The old UV pair is already private and completes the source with S.
From UV one knows i,j and k; W then determines S. Thus UVW is authorized.
The authorized UT and VT decoders are unchanged.

All these are checked directly on 128 and 32 equally likely outcomes,
respectively. Every one of the 32 subset projections of U,V,T,W,S is
uniform, so the saved entropy coordinates are exact integer bits.

## Any completion of the single m=4 core has exactly two W bits

Assume the original finite core law is fixed and W obeys all the stated
privacy, recovery and private completion conditions. In particular
H(W|S,U,V)=0 makes W a deterministic coloring of the old source.

In any nonempty W color class, let U_w,V_w,T_w be its coordinate palettes.
For each included U value and each of the m secrets, privacy of UW and
completion by S,U,W give exactly one row. The same holds for V and T.
Hence the color class has m*n rows, with all three palettes of size n.
Recovery by UVW forbids two different secrets on the same UV edge inside
one color class.

For m=4, the full UV support is a connected four-regular bipartite graph
on eight left and eight right vertices. Each included U value needs four
different V neighbors in a color class, one per secret. Thus ALL its
neighbors must be included; the same applies from V to U. Connectedness
forces U_w and V_w to be the whole eight-value alphabets. Every color class
therefore has 4*8=32 rows. The source has 128 rows, so there are exactly
four equally likely W values and H(W)=2. This is an equality for every
completion, not just an upper bound reached by the displayed example.

## Any completion of the single m=2 core also has exactly two W bits

Write a=S+c and b=a+k over F2. A color class contains n rows under each
secret, with equal U,V,T palettes and injective U,V,T projections within
each secret. Necessarily 1<=n<=4.

The U first-coordinate counts are the T first-coordinate counts when
S=0 and their reversal when S=1. Equality of the U palette under both
secrets therefore forces equal counts of c=0 and c=1. Thus n is even.

Suppose n=2. The T palette must have the form {(0,k0),(1,k1)}. Equality
of V first-coordinate counts under the two secrets also forces one b=0
and one b=1, so k0=k1=k. The U palette now fixes one i=i_a for each first
coordinate a, and the V palette fixes one j=j_b for each first coordinate
b. For each a, both secrets yield the identical UV edge

    ((a,i_a),(a+k,j_(a+k))).

This contradicts recovery by UVW. Therefore n=4 is the only possibility.
Every nonempty W class has eight rows. The source has 32 rows, giving
exactly four equal classes and H(W)=2 in every completion.

An independent exhaustive finite check confirms this classification.
For each n=1,2,3,4, enumerate the row subsets under each secret whose
U,V,T coordinates are individually injective; match equal palette triples
across secrets, and reject a common UV edge. There are respectively
0,0,0,112 possible classes of sizes 2,4,6,8. No search over arbitrary
large schemes or a nonlinear probability continuum is involved: the fixed
uniform source and exact private completion make this list exhaustive.

In particular a three-bit W, although permitted by a looser candidate
entropy inequality, is impossible even with nonlinear encoders for this
particular binary core. The displayed two-bit completion is optimal here.

## The product and the remaining global issue

Take the original sixteen independent m=4 blocks and one independent m=2
block, and concatenate the displayed W variables blockwise. The resulting
actual nonlinear local scheme has

    H(S)=33, H(U)=H(V)=H(T)=50, H(UV)=84,
    H(W)=34, H(UW)=H(VW)=H(TW)=84,
    every residual triple and full joint entropy =117.

Of all 32 coordinates on S,U,V,T,W, exactly two differ from the proposed
endpoint: W has 34 rather than 42 bits, and SW has 67 rather than 75 bits.
Every other coordinate agrees exactly. The construction therefore locates
the obstruction at W entropy, rather than at inability to add any fourth
share at all.

The local diagnostics are D=2,J=16,r=1 in bits. In particular J<=D is
FALSE under these local qualitative premises: already the m=4 block has
D=0 and J=1. The main proposed inequality r<=D is respected, with slack
one bit in this product. The construction does not establish that inequality
universally.

The single-block classifications do NOT bound a W jointly encoding many
blocks. Such a W can correlate choices between blocks, and its fibers need
not factor into single-block fibers. Nothing here excludes a coupled W
with more than 34 bits for the same product core. A rigorous product-level
palette or information bound is the next relevant question, not an
unsupported addition of the separate maxima.

The separate sufficient-statistic argument developed later in this piece
answers the endpoint exclusion question for the old product core: it bounds
EVERY coupled completion by H(W)<=35, hence excludes 42. That proof and its
independent coefficient audit appear in `sprint11_sufficient_statistic.md`
and `sprint11_statistic_review.md`. Whether 35 or any value between 34 and
35 can be attained remains open. This conclusion uses the full-source
statistic, not an unjustified tensorization of the single-block maxima.

## Reproduce

    python research_sprint11/completion/check_W_completion.py

The code imports no prior core-generation or verification routine. It
enumerates both elementary laws, checks all privacy and recovery statements,
all private completion statements, all exact entropy coordinates, and all
binary admissible color classes. Its JSON records the complete profiles.
This is AI-assisted exact verification, not human peer review or a claim
of historical novelty for these elementary sharing constructions.
