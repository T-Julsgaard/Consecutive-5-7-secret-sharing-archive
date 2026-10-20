# Independent review of the finite rectangle-and-label model

20 October 2026. The stated characterization is correct, with its explicit
finite, positive-support, UNIFORM-SECRET hypotheses. It neither proves an
entropy bound nor supplies an almost-entropic support characterization.
The checks below are independent AI-assisted verification, not human peer
review or historical-priority certification.

## Necessity and sufficiency

UT independence, the UT decoder and privacy of T imply

    P(U=u|S=s,T=t)=m*p_U(u)*1_(f_t(u)=s).

The analogous statement holds for V. Conditional UV independence given ST
therefore gives exactly the claimed core law

    P(s,u,v,t)=m*p_U(u)*p_V(v)*p_T(t)

on matching decoder cells. Cell masses 1/m normalize this law and imply
the required UT,VT independence and ST privacy. This calculation does not
assume uniform U,V,T or equally weighted support rows.

Completion by SUV makes rectangles for a fixed secret disjoint. UV privacy
then requires every supported UV edge under every secret, with unique t_s;
the condition is precisely equality of p_T(t_s) across secrets. Conversely
this condition gives UV privacy directly, so no missing compatibility
assumption is concealed at the three-share stage.

The W characterization is also exact. Completion by SUV makes W a
deterministic label. UVW recovery is exactly separation of the labels on
different secrets above the same UV edge. For a positive UW pair, completion
and uniform-secret privacy say there is one row under each secret with the
same probability. In the product law the fixed factors m*p_U(u) cancel,
leaving equality of p_V(v_s)*p_T(t_s). The VW and TW conditions follow by
cancelling their respective fixed factors. Conversely those unique-row and
weight-balance conditions give all three private-pair privacy/completion
requirements. All smaller private coalitions inherit privacy, and the three
minimal authorized coalitions give every authorized superset's decoder.

Uniformity is required of the SECRET, not of the probability law. With a
nonuniform secret these displayed formulas change: decoder cell masses
become P(S=s), and the core factor is 1/P(S=s) rather than m. One cannot
apply the stated formulas unchanged to an arbitrary nonuniform secret.
That limitation is explicit in the theorem and is not a defect.

## Conditioning and the endpoint scale

Apply the model separately to every positive E=e only when its conditional
premises hold. Unconditional UT independence alone would not imply
conditional UT independence. At the exact cyclic endpoint the needed
facts do hold: EUT and EVT are authorized five-tuples with full independent
laws; the required conditional Markov defect is zero; and E plus each
listed private pair has the original privacy and completion properties.
Nonnegative conditional defects averaging to zero vanish at every positive
E value. Since E is private, S remains uniform after conditioning.

For the finite ALPHABET endpoint, E plus each of U,V,T is a covered four-set
inside an authorized five-set. Consequently those conditional marginals are
uniform on all q=b^50 symbols. The secret has m=b^33 values; each decoder
cell has r=q/m=b^17 symbols. Every secret has q disjoint r-by-r rectangles.
Their common UV graph has q*r^2=b^84 edges. The core probability on every
positive (s,u,v,t) is m/q^3=b^-117, so every UV edge has mass b^-84 and every
vertex has degree r^2=b^34. These counts are consistent and correctly scoped.

This does not imply that W is uniform on b^42 values at each E=e. Its
endpoint conditional entropy is an average over E, and exceptional-four
projections need not have uniform laws. The root note does not make that
invalid inference. Nor does the exact finite description automatically
extend to limits of growing alphabets.

## Independent nonuniform probability control

`research_sprint13/review/check_rectangle_review.py` independently builds a
binary local scheme with a Bernoulli(1/3) bit appended to U and W. There
are 64 positive rows, of probabilities 1/96 and 1/48, with uniform binary S.
It checks all sixteen coalition privacy/recovery conditions, all private
completion statements and conditional independence using exact rational
arithmetic, including zero joint cells. It reconstructs the ENTIRE law
from the decoder cells and marginal-product formula, checks every label
balance, and rejects a probability mutation preserving the secret law.
It imports neither root checker nor root generator.

## Independent audit of the anchored-product obstruction

The broad monodromy lemma in `sprint13_nonlinear_decoder.md` is correct.
With H_i=g_0...g_(i-1), the anchored window assumptions give period k for
v_i=H_i(a), and periodic letters give v_(i+n)=G(v_i), G=H_n. Thus G^k fixes
every v_i. Its orbit length both divides k and is at most r; the stipulated
coprimality forces a fixed point. Hence v has periods n and k and is
constant when gcd(n,k)=1, forcing each individual letter to fix a.
Composition order and the periodic-prefix identity are used consistently.

If the anchor is a positive-probability secret output, singleton privacy
transfers that stabilizer restriction to every other secret, contradicting
decoding. This excludes arbitrary share alphabets and weights mapped into
that permutation action, not only the nine selected involutions. It does
require the common anchor and common interpretation of output states;
position-dependent output relabelings are not automatically covered.

The separate S4 conjugacy-class coloring argument is sound as well. Four
nonempty colors on five classes must include a pure-even and a pure-odd
color. Equal five-window parities around seven positions force each
individual parity to equal the output parity. Those two secrets therefore
have incompatible singleton marginals. Neither obstruction excludes
general contextual or nonassociative decoders.

## Additional audit: sharp leakage in legitimate stationary sources

The saved F17 and F101 controls were independently checked using a new
modular elimination implementation and the explicit saved K rows, without
importing the discovery code. In the canonical cyclic context, conditional
on E, both give, in field-symbol entropy units,

    H(K)=2, H(K|U)=H(K|V)=1, I(K;W)=2.

K is a function of UV and also of W, conditional on E. Its two dimensions
exhaust the common linear observation of UV and W; the remaining five W
dimensions are independent noise relative to UV. All eight saved leakage
defects are exactly zero. The first and stationary source entropy
recurrences on empty,U,V,UV were independently checked.

This is a genuine conditional-copy control. After an invertible linear
change of W coordinates, a raw W copy over UV is (K,fresh independent
five-dimensional noise). Removing that independent modular noise gives
the actual auxiliary K. Repeating with the stationary joint source uses
the same shared K and new independent noise; it is not an arbitrary
polymatroid tightening asserted to be entropic.

Therefore a generic bound I(K;W)<=c*(H(K|U)+H(K|V)) with c<1 is false even
for these legitimate tightened sources in actual cyclic schemes, including
when the eight standard leakage defects vanish. This does NOT disprove
L3, rule out jointly improving a leakage-versus-cost argument, or establish
a stronger unrestricted bound.

    python research_sprint13/review/check_stationary_review.py

## Final audit: stochastic auxiliaries and an affirmative robust condition

The stochastic extension is valid. Generate ANY finite A from UV with fresh
randomness, independently of STW conditional on UV. Define

    Delta=I(U;V)-I(U;V|W),
    G=I(U;T)+I(U;V|ST)+I(S;W|T).

The proposed seven-CMI identity was independently verified in signed
frozenset entropy coordinates. Its two extra terms
I(A;ST|UV), I(A;STW|UV) vanish under this conditional-channel construction.
It therefore proves

    I(A;W) <= I(A;V|U)+I(A;U|V)+G.

The general interaction-information identity also contains the term
I(A;W|UV), which vanishes here. Removing the other nonpositive terms gives

    Delta <= I(A;V|U)+I(A;U|V)+I(U;V|A)+G.

This holds for EVERY stochastic UV channel, not merely deterministic
statistics or the earlier source-extension auxiliaries. Infimizing over
these channels is consequently legitimate. The optimized quantity is
exactly C^1 from Banerjee--Griffith (2015), Section II-D, equation (11),
including their stated cardinality limit |A|<=|U||V|+2:
[primary arXiv source](https://arxiv.org/html/1509.03706).

For a common conditioner E, A may be generated from U,V,E; define the
conditional optimized quantity explicitly as the infimum of the three
conditional CMIs. Equivalently it averages the separate minima over positive
E values. One must not silently restrict to a single channel ignoring E.
The same independently checked identities give

    Delta_E <= C^1(U;V|E)+G_E.

The forced normalized endpoint has Delta_E=7/33 and G_E=0. Thus EVERY
sequence whose normalized profiles approach this face satisfies

    liminf C^1(U;V|E)/H(S) >= 7/33.

This is robust even with growing alphabets: apply the exact finite-law
inequality at each stage and take the limit of Delta_E-G_E. No continuity
of C^1, uniform cardinality bound across the sequence, or exact support
stability theorem is assumed. When starting from unsymmetrized original
schemes, the fixed named context need not individually approach the
dihedrally averaged face. One can instead average the fourteen context
inequalities, obtaining the corresponding averaged necessary bound and
therefore at least one context. This qualification avoids an unproved
claim about every original orientation.

This is an affirmative necessary condition, not a stronger lower bound
for c(5,7): no suitably small universal upper bound on C^1 has been proved.

## A proposed standalone tension cap is false

In fact C^1(U;V)<=3L, for L=I(U;W|V)+I(V;W|U), is FALSE under all the
local premises. The actual old quaternary completion already has W
independent of UV, so L=Delta=0. Its UV support graph is connected and
I(U;V)=1 bit.

C^1 is strictly positive here. The primary source's cardinality bound is
66, making the channel set compact and its entropy objective continuous,
so the minimum is attained. If the minimum were zero, all three
nonnegative CMIs would vanish. The first two force
P(A|u,v)=P(A|u)=P(A|v) along every positive UV edge. Connectedness makes
this conditional law constant, hence A independent of UV. The third term
would then be I(U;V|A)=I(U;V)=1, a contradiction.

The independent checker rebuilds this finite control and verifies the
connected graph, uniform projections and W independence. The full local
premises of the same explicit completion were separately checked in
Piece 11. This counterexample does NOT refute Delta<=3L; its Delta is zero.
It does not exclude a tension upper bound using the full cyclic numerical
conditions, and it does not invalidate the true stochastic reduction.

    python research_sprint13/review/check_stochastic_tension_review.py
