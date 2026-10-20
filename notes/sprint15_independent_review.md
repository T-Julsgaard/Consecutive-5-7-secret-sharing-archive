# Piece 15: private-component conditioning and a corrected defect transfer

The finite private-component decomposition is valid for probabilities and
perfect access, but does NOT preserve all local independence premises.
An exact 32-row counterexample confirms this limitation. A corrected
transfer identity also shows a concrete way to retain the decomposition
if a sufficiently robust component inequality can be proved. No such
inequality or new unrestricted bound is claimed here.

## What the component decomposition does preserve

Let S be uniform and suppose each maximal private pair UV,UW,VW,TW is
independent of S and determines the full tuple when combined with S.
Join positive source rows when one of those private pairs agrees, and
let Z be the component label. Every private-pair fiber contains exactly
one row per secret, all of equal probability. Thus all row probabilities
within a component are equal, Z is a function of each private pair, and
S is independent of Z. Conditioning on a positive component preserves
secret uniformity, privacy and all deterministic reconstruction/completion
statements. These conclusions allow arbitrary original positive weights;
uniformity of the complete unconditioned law is not assumed.

However conditional independences involving U,V,T must be checked
separately. Neither equal row weights nor preservation of privacy implies
that those independence conditions survive conditioning.

## Actual counterexample, not a hypothetical entropy vector

Take five independent uniform bits S,c,k,i,j and define

    U=(S xor c,i), V=(S xor c xor k,j), T=(c,k),
    W=(i xor j,S xor k xor i).

The resulting 32-row law satisfies every full local premise: privacy of
UV,UW,VW,TW; recovery by UT,VT,UVW; completion of the full source by S
and every private pair; U independent of T; V independent of T; and
I(U;V|S,T)=0. An independent direct probability implementation checks
all sixteen coalitions and every additional premise.

The private-fiber graph has exactly two components of size sixteen, and
their label is Z=i xor j. All four private pairs determine Z. Conditional
on Z, UT and VT remain independent but

    I(U;V|S,T,Z)=1 bit.

The independent i,j tags become correlated when their parity is fixed.
Thus the full set of premises is NOT closed under private-component
conditioning. Proving a theorem only for uniform connected components
while silently retaining the original Markov condition would be invalid.
This example does not itself establish whether UT or VT independence
can fail in a different component decomposition; that stronger claim is
unneeded for the demonstrated failure.

## Exact information transfer identities

Write

    L=I(U;W|V)+I(V;W|U),
    Delta=I(U;V)-I(U;V|W),
    e=H(Z|U)+H(Z|V), ell=I(Z;W).

A subscript Z means that every information term is additionally
conditioned on Z, hence averages its value over the components. Since
Z is a function of UV,UW,VW, exact chain rules give

    L_Z=L-e,
    Delta_Z=Delta-ell+e,
    Delta-3L=(Delta_Z-3L_Z)+ell-4e.                 (1)

The signs matter: conditioning increases Delta by e-ell, not ell-e.
In the actual counterexample, (L,L_Z,Delta,Delta_Z,e,ell)=(2,0,-1,0,2,1),
which verifies the direction explicitly. A separate signed symbolic
coefficient audit checks the identities without probabilistic sampling,
retaining all determinism defects before setting them to zero.

Consequently if a valid Delta_Z<=3L_Z theorem actually applied to every
component, it could transfer to the original scheme after controlling
ell. The obstruction is the theorem's missing conditional hypotheses,
not failure of all information accounting under the decomposition.

## A robust component theorem would be enough

Define the nonnegative defect budget

    G=I(U;T)+I(U;V|S,T)+I(S;W|T).

For an arbitrary Z the already audited universal eight-term Shannon
identity proves ell<=e+G. It is independently rechecked here. Also

    I(U;T|Z) <= I(U;T)+H(Z|U),
    I(U;V|S,T,Z) <= I(U;V|S,T)+H(Z|V).

The first inequality's slack is I(Z;T)+H(Z|UT). The second slack is
I(Z;ST|V)+I(U;Z|ST)+H(Z|UVST). Both are exact nonnegative decompositions.
Since Z is a function of TW,

    I(S;W|T,Z)=I(S;W|T)-I(S;Z|T) <= I(S;W|T).

Therefore

    G_Z <= G+e.                                      (2)

These bounds use actual conditional entropies and are independent of
alphabet size. They need neither preservation of the original Markov
condition nor continuity of a component support graph.

Now SUPPOSE one could establish, on every relevant connected component,
a robust inequality

    Delta_component <= 3L_component + c*G_component,
    with 0<=c<=3.                                    (3)

Average (3), use (1), (2), and ell<=e+G to obtain

    Delta-3L <= (c+1)G+(c-3)e <= (c+1)G.

For the original exact local premises G=0, this WOULD prove Delta<=3L.
Thus a component-based route can survive the counterexample if it retains
and pays for the missing independence conditions with coefficient at most
three. This is a precise sufficient reduction, not a proof of (3), and
not evidence that such a coefficient is achievable. At the full cyclic
endpoint one would additionally need to connect the proposed L3 inequality
and its robust defects to the established numerical face.

In particular it would be wrong either to discard all component methods
because one conditional independence fails, or to treat the uniform
connected-component reduction as complete without a defect theorem.

## Stronger symmetric defect identity

The additional proposed identity also passes independent symbolic audit.
Under the original exact local premises, put

    d=I(U;T|Z)+I(V;T|Z)+I(U;V|S,T,Z), j=I(Z;T).

Then

    e-H(Z)=d+j.                                      (4)

The checker verifies the following fully general identity before imposing
any premise:

    d+j-e+H(Z)
      = I(U;T)+I(V;T)+I(U;V|S,T)+I(S;Z|T)
        -H(Z|U,V,S,T)-I(S;Z|U,T)-I(S;Z|V,T).

The right side vanishes here: the first three terms vanish by the original
independences; S is independent of T,Z because Z=f(T,W) and TW is private;
Z=f(U,V); and S is a function of UT and also of VT. This proves (4) without
assuming that any independence survives component conditioning.

Combining (4) with the exact transfer equations gives

    Delta=Delta_Z-d-j-H(Z|W),
    L=L_Z+H(Z)+d+j.                                  (5)

Therefore a connected-component inequality

    Delta_component <=3L_component+4*[I(U;T)+I(V;T)+I(U;V|S,T)]

would suffice to prove the original zero-defect L3 target after averaging.
In fact the independent review obtains an easier sufficient target with
coefficient SEVEN instead of four. Indeed e<=2H(Z) and (4) imply d+j<=H(Z).
If Delta_Z<=3L_Z+7d, then (5) gives

    Delta-3L <=3d-3H(Z)-4j-H(Z|W)
               <=-7j-H(Z|W)<=0.

Neither the coefficient-seven nor the coefficient-four component theorem
has been proved. This is a strengthened sufficient reduction, not an
affirmative L3 theorem. It identifies exactly how much component-induced
independence defect could be tolerated.

## Complete weighted reduction for a robust inequality family

The stronger root theorem is correct. Retain perfect local privacy,
reconstruction and private-pair completion with uniform S, but ALLOW
nonzero original independence defect

    D=I(U;T)+I(V;T)+I(U;V|S,T).

The fully general identity above now reduces to

    d+j-e+H(Z)=D,

since all secret-privacy and deterministic defects still vanish. Therefore

    e=H(Z)+d+j-D,
    Delta=Delta_Z-d-j+D-H(Z|W),
    L=L_Z+H(Z)+d+j-D.

For ANY a>=0 these give the exact gap certificate

    aL+(2a+1)D-Delta
      = [aL_Z+(2a+1)d-Delta_Z]
        +a*(2H(Z)-e)+(2a+1)I(Z;T)+H(Z|W).           (6)

All three correction terms are nonnegative. In particular
2H(Z)-e=I(Z;U)+I(Z;V)>=0. The independent checker verifies the scalar
coefficient identity (affine in a) using formal coordinates, separately
from the entropy-coordinate proof of the component relations.

Thus, for each fixed a>=0, the statement

    Delta<=aL+(2a+1)D

holds for every weighted finite exact-completion local law IF AND ONLY
IF it holds for every uniform connected such law. The forward implication
is inclusion. For the reverse implication, condition on components, which
have uniform row laws and preserve access/completion, apply the assumed
ROBUST theorem with their actual nonzero defects, average, and use (6).
This avoids the false claim that conditioning preserves independence.

For a=3 the equivalent target is Delta<=3L+7D. For a=0 it is the robust
Q target Delta<=D. The theorem establishes these equivalences, not either
target inequality itself. The components can have arbitrary finite support
sizes; no small-alphabet reduction is obtained.

### Precise closure and conditioning scope

Because the target inequality is homogeneous and linear in finitely many
entropy coordinates, an eventual proof for this exact finite class would
extend to its normalized entropy closure. It also extends after common
conditioning E whenever every positive conditional law has the exact
privacy/reconstruction/completion premises: apply it pointwise and average.
Neither statement needs a uniform alphabet bound.

One cannot infer more from closedness alone. An arbitrary sequence of
perfect cyclic schemes approaching the numerical endpoint may have only
VANISHING NORMALIZED private-completion conditional entropy at each stage,
without any stage satisfying completion exactly. Such a limiting vector
lies on a zero-defect face of the almost-entropic closure; it has not been
proved to lie in the closure of the finite EXACT-completion models.
Intersecting a closure with a zero face need not equal closing the exact
zero-defect probability class. Therefore an exact-completion theorem,
even in this robust-in-independence form, would still need explicit
completion-defect penalties or an appropriate density theorem before it
could automatically exclude unrestricted approaching schemes. This is
a scope limitation, not a failure of the weighted component equivalence.

## The alternative Q formulation

Under the same exact local premises, privacy and completion imply
H(UV)=H(UW)=H(VW)=H(TW)=H(full)-H(S). The decoder and Markov equalities give

    H(full)=H(U)+H(V)+H(T)-H(S).

Consequently the proposed Q slack is exactly

    2H(UV)-H(U)-H(V)-H(S)-H(W)
       = H(T)+H(T|W)-3H(S).

Thus the proposed T-only entropy inequality is indeed equivalent to Q
on this exact domain. The known actual local controls do not refute it:
the old and decoder-rich quaternary completions have zero slack, the
binary completions and the component counterexample have one-bit slack,
and the conditional F17/F101 profiles have zero slack. This review has
not proved it or found an actual counterexample. A robust version would
need explicit error terms for the equalities used above; the equivalent
form alone does not justify dropping those hypotheses.

## Verification and scope

    python research_sprint15/review/check_component_review.py

The independent checker uses standard-library exact integer probability
identities, explicitly constructs the private graph components, computes
all stated bit entropies from uniform projection counts, and verifies
eight symbolic/algebraic identities. No shared discovery code is imported.
The JSON preserves the finite counterexample and transfer checks.

## Independent audit of completion-error corrections

The root's new correction identity is correct on arbitrary perfect local
laws, WITHOUT assuming private completion or the three independences.
Define

    F_a=aL+(2a+1)D-Delta,
    J_a=aH(U)+aH(V)+(2a+1)H(T)+H(T|W)-(6a+3)H(S),

and write epsilon_AB=H(full|S,A,B),
epsilon_ABC=H(full|A,B,C), where full is S,U,V,T,W. Then

    F_a-J_a=-(2a+1)epsilon_UV
              -(a+1)(epsilon_UW+epsilon_VW)
              +(2a+1)(epsilon_UVW+epsilon_UVT)+epsilon_TW.

This was independently verified by reducing the formal bitmask entropy
coefficient vector modulo the full perfect-access equality span, generated
from all sixteen coalitions. No root replacement rule or root checker is
imported. The equality span has rank fifteen. Tests at a=0 and a=1 verify
the affine-in-a identity generally; additional a=3 and a=1/2 controls pass.
The root script was also executed successfully as a separate check.

There is an actual exact control showing the corrections cannot simply
be omitted. For independent uniform bits S,R,A,B put

    U=(R,A), V=(R,B), T=S xor R, W=S xor R xor A xor B.

All local privacy/recovery statements and all three original independence
conditions hold. The independent binary-rank audit confirms

    Delta=L=D=0,
    epsilon_UV=epsilon_UW=epsilon_VW=0, epsilon_TW=1,
    epsilon_UVW=epsilon_UVT=0.

The full source has four bits, H(U)=H(V)=2, H(T)=H(W)=1, and H(TW)=2.
Consequently J_a=-1 for EVERY a, while F_a=0; epsilon_TW provides the
missing bit exactly. The example refutes the completion-dependent weighted
form when completion is omitted, not the original Delta/L targets. It
also supplies no counterexample to an appropriately corrected robust
inequality with explicit completion terms.

    python research_sprint15/review/check_completion_errors_review.py

The distinction matters for any future unrestricted-gap proof. Completion
error terms that vanish after normalization can be tracked through this
identity, but their algebraic visibility does not itself prove a robust
target inequality or justify a uniform component decomposition for
approximately complete laws.

These are independent AI-assisted mathematical checks, not human peer
review. No endpoint nonattainment, strict infimum bound, new cyclic
construction, or historical novelty claim is made.
