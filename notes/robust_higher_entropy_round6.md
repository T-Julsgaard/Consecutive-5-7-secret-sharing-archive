# A non-Shannon cut on the joint time-chain witness

Research date: 19 October 2026. This track found an exact obstruction to
the saved full joint Shannon witness. It does not yet prove a stronger
unrestricted bound than 50/33; the chain must be reoptimized with the new
valid inequality before drawing such a conclusion.

## Verified cut

Let F=(X1,X2,X4,W1,W2,W3). Apply the ordinary Zhang--Yeung inequality to
P=W4, Q=X6, R=X0 and T=X5, conditioned on F:

    Ing(P,Q;R,T | F)
      + I(P;Q|F,R) + I(P;R|F,Q) + I(Q;R|F,P) >= 0,

where

    Ing(P,Q;R,T | F)
      = I(P;Q|F,R)+I(P;Q|F,T)+I(R;T|F)-I(P;Q|F).

Conditioning a homogeneous universally valid entropy inequality is valid:
apply it to each conditional distribution and average, then pass to the
almost-entropic closure by continuity.

At `robust_round5/entropy/joint_exact_6_stationary.json`, each of the three
correction CMIs is zero and the conditional Ingleton expression is -1/33.
Thus this saved joint polymatroid is **not almost entropic**. This does not
conflict with its verified Shannon feasibility, stationarity, or the exact
barrier theorem for Shannon time chains alone.

With original share bits 0--6, secret bit 7, and Wi at bit 7+i, the
conditioning mask is 1814. The equivalent unconditioned aggregate groups are

    p=3862=F+W4, q=1878=F+X6, r=1815=F+X0, t=32=X5.

The equality with the conditional form is an exact entropy-coordinate
identity: the extra F terms in I(p;q|t), I(r;t) and -I(p;q) cancel. It is
not an assumed conditional extension property.

The resulting full entropy inequality is

    -h1815-h1847-2h1878+3h1879+h1910
      -2h3862+3h3863+h3894+3h3926-4h3927-h3958 >= 0.

Its exact value at the saved witness is -1/33. The standalone standard-library
checker `robust_round6/stability/higher_check_joint_zy.py` reconstructs the
source coordinates independently, verifies this expansion, and proves the
conditioned/unconditioned identity symbolically. The matching JSON saves all
eleven entropy values and coefficients. No floating-point inference is used.

## How the cut was isolated, and the important premise distinction

The parent's complete aggregate search on the six-stage witness supplied
166 nontrivial zero-defect Double Markov triples. For each, I checked all
285 possible fourth aggregate closures in the three conditional-Ingleton
orientations. Of 141,930 exact tests, 26 give a negative conditional
Ingleton conclusion. One is

    x=1815, y=1878, a=3862, b=32,
    D=I(a;x|y)+I(a;y|x)=0,
    J=I(x;y|a)=0,
    Ing(a,y;x,b)=-1/33.

The relevant unconditional Matús family is

    Ing(a,y;x,b) + (k+1)D/2 + J/k >= 0       (k>=1).

Here k=1 already cuts, giving the ordinary Zhang--Yeung row above. In
particular the coefficient is (k+1)/2, not (k-1)/2: the two additional CMIs
in the source formula also add one whole D. This distinction matters in a
variable-base optimization even though D vanishes at this fixed witness.

The zero-defect equations are **not identities forced by the source chain**.
At the separate same-bound witness `joint_exact_4.json`, the same candidate
has D=1/33 and J=1/33. The parent's first candidate x=23,y=3862,a=64 likewise
has defect 1/33 there, whereas it has zero defect at the six-stage stationary
witness. Consequently a global LP must use the unconditional inequality,
or a correctly quantified robust extension, rather than simply impose
these observed zero equations on arbitrary schemes.

## Primary-source audit and the next valid test

Kaced and Romashchenko, *Conditional Information Inequalities for Entropic
and Almost Entropic Points*, [arXiv:1207.5742](https://arxiv.org/html/1207.5742),
Section III-B, Theorem 2(ii), gives the unconditional family used above.
Set its B=x, C=a, D=y, E=y, A=b to obtain the displayed formula. Its
Corollary 1 supplies the conditional-Ingleton limit. These claims apply
to almost-entropic points; the paper explicitly distinguishes conditional
inequalities that fail on that closure. The exact finite k=1 row avoids
depending on any observed zero premises.

The recent primary paper by E. P. Csirmaz and L. Csirmaz, *Information
Inequalities for Five Random Variables*,
[arXiv:2512.23316v2](https://arxiv.org/html/2512.23316v2), revised 3 March
2026, supplies infinite five-variable MEM families (Theorems 11 and 16)
and discusses Matús' five-variable family (Theorem 22). These are viable
tests on joint Wi profiles whose four-group Ingleton marginals can be
negative. The older barrier for the selected U=E profile does not transfer
to arbitrary joint Wi profiles. The cut above demonstrates that distinction
already at the simplest family member.

No priority claim is made for the inequality: Zhang--Yeung and Matús are
prior work. The new observation here is its explicit violated substitution
on this research package's joint-chain witness. Reoptimization, an exact
primal/dual certificate, and independent scrutiny remain required before
promoting any improved numerical lower bound to a theorem about c(5,7).

## Reoptimized joint witness: independent verification and a new frontier

The parent added the 24 distinct valid Zhang--Yeung rows and reoptimized
the full four-stage model. It remains feasible at exactly 50/33. The
replacement witness is `robust_round6/root/joint_zy_4.json`.

The independent standard-library checker
`robust_round6/stability/higher_next_check_joint.py` confirms its exact
primal feasibility against all 67,596 elemental Shannon rows, all 128
exact entropy recurrences, the leakage and mutual-information recurrences,
and all 24 added rows. The checker reconstructs each declared ZY row from
its group labels before testing it; merely trusting a saved arbitrary
linear row would not establish validity. It further checks all 1,520,640
conditioned atomic Zhang--Yeung instances on twelve distinct source labels
and literal conditioners. None is negative. This confirms feasibility at
the known universal lower bound; it is not a new lower-bound dual proof.

The same independently reconstructed profile has 277 aggregate functional
closures. Its complete Double Markov scan checks 10,588,602 triples, of
which 261,643 have zero defect. Exactly one has positive screening residual:

    x=1822=(F,X3), y=1878=(F,X6), a=3862=(F,W4), E=F1814,
    D=0, I(a;x,y|E)=1/33.

All three conditional-Ingleton orientations for this triple, with every
fourth aggregate group, pass. A new common-part extension must therefore
be tested directly or through a stronger consequence. The old witness's
26 violated conditional-Ingleton orientations have been removed by valid
cuts; they cannot be recycled to claim further progress on this new point.

An additional bounded exact-integer discovery screen,
`higher_next_matus.py` and its JSON output, considers *all* aggregate groups
P,Q,R,T of this new joint profile with common conditioner Z in
{empty,E22,secret,F1814}. It checks Zhang--Yeung and every positive integer
member of the four-variable Matús family

    k Ing(P,Q;R,T | Z) + I(P;Q|R,Z)
       + k(k+1)/2 [I(P;R|Q,Z)+I(Q;R|P,Z)] >= 0.

For fixed P,Q,R, the same T minimizes the Ingleton term for every k. The
integer quadratic is minimized at the positive integers neighboring its
real stationary point, or handled directly if its quadratic coefficient
vanishes. This covers the entire integer family, rather than a finite
parameter cutoff. Group pairs with I(P;Q|Z)=0 are immediately nonnegative
by Shannon and need no search.

All 47,906 nontrivial P,Q/conditioner cases pass; only 22 have a negative
Ingleton minimum requiring further examination. The batch completed in
approximately 26 seconds. This is an exactly evaluated search record, not
a claim that all four-variable entropy inequalities pass or that the new
profile is almost entropic. The independent standalone checker verifies
the primal and atomic catalogue; it does not duplicate this broader
aggregate-family enumeration. No stronger c(5,7) bound follows yet.

## Independently checked recursive robust model

The parent next applied the conditional robust extension theorem to the
sole residual tuple x1822,y1878,a3862,E1814, preserving the full original
twelve-variable profile. The new auxiliary V has bit4096, contains F1814,
and is determined by x union y=1886. It is **not** assumed to be determined
by the old original-share source M55. These are the correct dependencies
for this recursive construction; a stronger old-source dependency would
not follow from the extension lemma.

At k=16, the extra inequality is

    r+e <= (17/2)D + J/16,
    D=I(a;x|y)+I(a;y|x), J=I(x;y|F),
    r=I(a;x,y|V), e=H(V|x)+H(V|y).

Multiplication by 2k gives the exact integer row

    k(k+1)D + 2J - 2k(r+e) >= 0.

The reoptimized thirteen-variable model remains feasible at 50/33. The
independent standard-library checker `higher_recursive_check.py` verifies
the saved `robust_round6/root/joint_recursive_robust_k16.json` primal
against all 159,757 elemental Shannon inequalities, all 128 original exact
entropy recurrences and their companion leakage/CMI constraints, all 24
Zhang--Yeung rows, the functional dependencies, and the integer robust row.
It reconstructs that row from its mathematical formula before comparing
its coefficients to the saved terms. The check takes less than one second.

The new witness has D=2/33, J=8/33, r=2/33 and e=0; its integer robust-row
slack is 496/33. This makes the premise distinction concrete again: the
zero defect found at the previous fixed witness cannot be imposed on the
reoptimized profile. This check establishes feasible attainment of 50/33
in the specified relaxation, using the already established 50/33 lower
bound; it does not independently verify the newly saved LP dual.

The parent's separate fixed-profile common-part LP reports a positive
minimum 1/33 for the former witness. Without an independent dual check,
that number remains a generator-level candidate rather than a promoted
exact obstruction. No stronger unrestricted lower bound follows from the
recursive experiment completed here.
