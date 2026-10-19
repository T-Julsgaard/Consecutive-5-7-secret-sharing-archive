# First sprint: simultaneous entropy chains and a stronger source reduction

This note audits the extension premises, not the value of c(5,7). The established interval remains 50/33 <= c(5,7) <= 8/5 unless a separately checked new certificate improves it.

## Simultaneous rotated chains

Several rotated source constructions can be applied sequentially while retaining all earlier auxiliaries as spectators. For each orientation its exact recurrence is justified for T contained in its own five-share support M. Earlier auxiliaries cannot simply be inserted into T unless they are functions of that M. Overlap of supports does not justify a cross-context recurrence. No auxiliary permutation symmetry follows merely from symmetry of the original shares.

## Stronger direct reduction of individual source copies

The primary source is L. Csirmaz, Revisiting the Stability of the Ingleton Inequality: A Tropicalization-Free Approach, arXiv:2607.16773v1, Lemma 5 (https://arxiv.org/html/2607.16773v1). It states that if f is almost entropic and r is a label, subtracting H_f(r | all other labels) from every coordinate containing r preserves almost entropicity. This is a transformation of a profile, not an extension retaining the old version of r.

Let N be the complete original tuple, M a subtuple of N, a an original target, and E a subtuple of M. Write c=H(a|M). For a finite entropic profile, draw R1,...,Rm conditionally IID from the conditional law of a given M, independently of N given M. Then

    H(Ri | N, R_[m]\\i) = c.

Apply the Lemma 5 coordinate transformation successively to the individual Ri. At a later transformation the subtraction already made for another label cancels between the two coordinates defining the later conditional entropy. Consequently each transformation still subtracts exactly c. The resulting almost-entropic profile is

    g(T, R_J) = f(T, R_J) - |J| c

for EVERY original subset T and EVERY subset J of the source labels. All original coordinates are preserved. Also

    H_g(Ri|M) = H_f(Ri|M)-c = 0.

Thus every transformed Ri is a function of M. The full profile remains symmetric under permutations of the Ri because the source was conditionally IID and the subtracted term depends only on their number.

Define Ui as the deterministic aggregate (E,R1,...,Ri), and U0=E. The Ui are genuinely nested: H(Ui|Uj)=0 for i<=j. For every T subset M, conditional IID exchangeability with the original target gives

    H_f(T,E,R1,...,Ri) = H_f(T,E,a,R1,...,R_(i-1)).

Subtracting i*c on the left and (i-1)*c on the right proves

    H_g(T,Ui) = H_g(T,a,U_(i-1)) - c.

These are precisely the 32 exact entropy recurrences previously modelled, now with justified nesting and a stronger individual-copy permutation symmetry. The earlier fresh-copy reduction of whole nested source aggregates did not guarantee nesting. The present proof avoids that issue by transforming individual IID source labels and does not claim to preserve the old source profile jointly with the transformed labels.

For almost-entropic original N, first perform each finite-m construction on approximating entropic profiles. Each source entropy is bounded by H(a) and the total source entropy is bounded by m H(a); a convergent subsequence therefore supplies the required finite-m AE extension. The coordinate transformation is continuous and preserves the original marginal, so the identities pass to the limit.

## Multiple orientations

Draw all source labels in different orientation families conditionally independently given N. For each family t, let its support be M_t and its noise rate c_t=H(a_t|M_t). Its sources depend on N only through M_t, so every source label still has conditional entropy c_t given all other labels. Successively applying Lemma 5 to every individual source label yields a single AE profile with

    g(T, all selected sources) = f(T, selected sources) - sum(selected noise rates).

Each transformed source in family t is a function of M_t. Each family has its own nesting, copy-count symmetry, and exact recurrences. Symmetry exchanging different orientation families is not asserted unless separately obtained by a legitimate original-profile symmetry averaging.

## Status

The argument above is a new extension premise proposed for independent review and exact LP testing. It does not prove a stronger c(5,7) bound by itself. Any numerical improvement must be converted to an exact rational certificate and independently checked before a theorem is reported.

## Exchangeable-source inequalities beyond prefix nesting

For T contained in N and i>=0, write F_i(T)=H_g(T,Ui), with U0=E. Conditional IID permutation invariance means that F_i(T) equals H_g(T,E,R_J) for every i-element source index set J. Consequently source-index exchangeability and Shannon submodularity yield

    F_i(T) + F_j(Q)
      >= F_(i+j-l)(T union Q) + F_l(T intersect Q),

whenever 0<=l<=min(i,j) and i+j-l<=m: take source sets J,K with |J|=i, |K|=j, |J intersect K|=l, and include the common E in both aggregate tuples. The case l=0 has E in the intersection, as required by F0(T)=H(T,E).

In particular, for every original spectator subset T,

    2 F_i(T) >= F_(i-1)(T) + F_(i+1)(T),   1<=i<m.

Nesting alone does not generally imply entropy concavity in the stage index. These cross-count inequalities are therefore additional valid constraints for a reduced prefix-profile LP. They have O(m*256) entropy coordinates even though the full underlying transformed source has m extra labels.

A complete symmetry quotient can instead use H_g(T,R_J) indexed by original T and source count |J|; its zero-count layer is H(T), not H(T,E). The Ui prefix layer is obtained by including E in T. This distinction must be handled carefully in implementations: F0(T)=H(T,E) in the displayed identities, whereas the zero-source layer of the full unsupplemented profile is H(T).

## A limiting consequence, with no finite stationarity assumption

For T subset M the recurrence rewrites

    F_i(T)-F_(i-1)(T) = H_g(a|T,U_(i-1))-c.

The increments are nonnegative because the Ui are nested. They decrease and sum to at most H(M), since every Ui is a function of M. Thus an unbounded compatible family would have increments tending to zero, and I(a;M|Ui) tends to zero. This does not justify imposing stationarity at any prescribed finite stage. A finite-horizon LP requiring early equality of successive Ui can overstate a universal bound. The proved finite-m construction, exchangeability, nesting and exact recurrences are the safe premises.

## Exact outcome: an infinite-horizon barrier for the stronger model

The parent implemented the full elemental Shannon cone after quotienting the transformed individual source labels by permutations, not merely the prefix nesting constraints. Coordinate h(T,k) is the entropy of original subtuple T together with any k distinct transformed source labels, without automatically including E. All original perfectness conditions, all original dihedral symmetry equations, all source-copy functional relations, and all 32 exact recurrences per stage are imposed. Its row classes are original/original conditional mutual information, original/source conditional mutual information, source/source conditional mutual information, and original terminal conditional entropy. This is the complete elemental Shannon system in the source-count symmetry quotient.

The eight-copy file `research_sprint1/exchangeable_8.json` has an exact rational primal and dual at 50/33. The independently implemented standard-library checker `research_sprint1/audit/check_exchangeable.py` imports no generator, solver, NumPy, or project entropy helper. It independently rebuilds authorization and original dihedral classes, checks the coordinate dictionary, and verifies all 26,632 labelled inequalities and copy equations, followed by the exact dual. It also checks

    h(T,8)=h(T,7) for ALL 256 original subsets T.

This establishes an infinite-horizon obstruction for this relaxation. Define the larger-count profile by h_new(T,k)=h_old(T,min(k,7)). Every original/original conditional mutual information at count k>=8 is the old count-seven row. Every original/source conditional mutual information whose conditioning count is at least seven vanishes, because both count layers agree. Every source/source row whose conditioning count is at least seven vanishes; the boundary count-six row is already a checked old row. The terminal original conditional-entropy rows are unchanged. The copy recurrence at every k>=8 repeats the checked old k=8 equation, since both relevant terminal layers equal their count-seven versions. The functional equations for sources determined by M persist at every count.

The old three-stage 50/33 lower-bound certificate applies to the new model: aggregate Ui=(E,V1,...,Vi), use the proved 32 recurrences, and derive the old leakage bounds by conditional subadditivity of the individual Vi. Each Vi has H(Vi|x)=H(a|x)-c when x is one of the original support groups, so H(Ui|x)<=i I(a;y|x), and similarly for y. Consequently the complete exchangeable individually tightened source Shannon relaxation has optimum exactly 50/33 for every source horizon at least three. Truncation of the eight-copy witness covers the smaller horizons; stationary extension covers every larger horizon.

This is a strictly stronger method barrier than the older separately reduced nested-aggregate model. It rules out solving the gap merely by adding more individual conditional copies, imposing their full permutation symmetry, tightening their individual noise coordinates, and using arbitrary Shannon inequalities on the resulting profile. It does not rule out non-Shannon inequalities on the enlarged profiles, additional source constructions with different bases or targets, or nonlinear schemes. In particular the rational witness is not shown almost entropic and is not a secret-sharing construction.

The initial four-copy floating-point primal did not rationalize exactly, although its dual did; that unverified primal is not used in the argument. The eight-copy certificate supplies the exact verified witness.

## Non-Shannon follow-up inside this first piece

The parent found 27 conditioned atomic Zhang-Yeung inequalities violated by the original eight-copy Shannon witness. The independent standard-library program `research_sprint1/audit/check_zy_violations.py` reconstructs each inequality using literal labelled subsets and verifies every recorded slack exactly, without importing the scan or LP generator. Its minimum is -2/33. One such instance has (p,q,r,s)=(X6,V1,X1,X0), conditioned on (X2,X4), in

    2 I(p;q|r,z) + I(p;q|s,z) + I(r;s|z) - I(p;q|z)
       + I(p;r|q,z) + I(q;r|p,z) >= 0.

The saved exact entropy expansion is `research_sprint1/audit/check_zy_violations.json`. Because this information inequality is valid for all entropic profiles, and linear continuity makes it valid for almost-entropic profiles, this proves that the original explicit Shannon witness is not almost entropic. It does not show that every 50/33 extension fails.

After adding all 27 recorded cuts, the parent obtained a replacement witness `research_sprint1/exchangeable_8_zy1.json` at the same value 50/33. The independent checker now reconstructs ZY rows from their declared atomic labels and literal common conditioner, checks every additional cut, and checks the new exact dual. It passes all 26,659 rows, with minimum added ZY slack zero. Its all-256-context terminal profile is also stationary. The stationary extension assertion in the checker remains explicitly restricted to Shannon and copy rows; it makes no claim about as-yet-untested non-Shannon instances. These finite 27 cuts therefore remove an invalid candidate witness but do not improve the universal bound.

The final bounded test adds one unconditional Matús family-(i) inequality, k=2, to those 27 ZY cuts. The independent checker reconstructs the full five-label expression directly from the declared atoms, common conditioner and integer parameter, using the unconditional family in the proof of Theorem 2 of Kaced and Romashchenko, *Conditional Information Inequalities for Entropic and Almost Entropic Points*, https://arxiv.org/html/1207.5742. The formula multiplied by 2k is 2k times the Ingleton expression plus its two correction CMIs, plus twice the small CMI, plus k(k-1) times the two-CMI defect.

`research_sprint1/exchangeable_8_matus5.json` independently passes all 26,660 rows and an exact rational dual at 50/33. The output record is `research_sprint1/audit/check_exchangeable_8_matus5.json`. Although this source family is stated with five labels, the selected instance is equivalent to a four-variable instance after using the D/E source-copy exchangeability; it is not evidence of an intrinsically five-variable obstruction. No bound improves, and the checked finite list must not be confused with every inequality in this family or every conditioned non-Shannon inequality.
