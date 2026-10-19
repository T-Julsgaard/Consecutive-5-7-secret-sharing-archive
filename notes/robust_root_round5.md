# Parent research and verification, round five

Date: 19 October 2026. Starting frontier: 50/33 <= c(5,7) <= 8/5, with linear
optimum exactly 8/5. The repository was clean at commits cc82942 and 17272ca;
the usage allowance had reset. The sustained objective and 90%-consumption
cutoff remain in force. No remote publication is authorized in this round.

## Stronger exact source equations and their finite scope

The previous extension model retained only a mutual-information recurrence
and leakage estimates. The full source construction also gives

    H(T,U_i) = H(T,A,U_(i-1)) - H(A|M),        T subset M.

This follows from the copy identity before reduction and the difference of
the two reduction constants. Starting at U0=E is legitimate when E is
determined by M. Taking M as the five individual original shares with mask
55 gives all 32 contexts, not merely the aggregate contexts empty,23,54,55.
The parent derived this stronger model; both research agents checked its
hypotheses against the primary source. The entropy track generated exact
certificates and independent arithmetic verification.

The joint validity needs care: reduce a FRESH copy of z_i over the entire
original tuple, treating all other z_j and prior U_j as spectators. The
fresh copy has conditional entropy iH(A|M) even though the nested old z_i
may be determined by later z_j. One must not subtract the latter conditional
entropy. The source's Lemma 6 and Construction 2 do precisely the fresh-copy
operation.

The larger models do not improve 50/33. More usefully, the exact full joint
six-stage witness has U6 and U5 deterministically equivalent. Repeating that
terminal label supplies extensions of arbitrary chain length. A three-stage
dual already gives the matching lower bound. Thus this entire fixed-target
Shannon-chain relaxation, even including all joint Shannon inequalities,
has optimum 50/33 for every chain length at least three. This is a proved
relaxation barrier, not an almost-entropic scheme. The parent independently
ran the standard-library full fourteen-variable checker for the stationary
certificate. Details are in `notes/robust_entropy_round5.md`.

## Varying targets: valid lemma, unsuccessful experiments

The copy induction can instead use an arbitrary original aggregate A_i at
each stage. Its reduction constant is

    alpha_i = sum_(j=1)^i H(A_j|M).

For every T subset M the same calculation gives

    H(T,U_i) = H(T,A_i,U_(i-1)) - H(A_i|M).

All original labels and previous reduced auxiliaries remain spectators.
No nesting of the reduced U_i is presumed. The local experiment in
`robust_round5/root/varying_targets.py` keeps M=55 and E=22 and gives each
stage a separate full nine-variable Shannon cone sharing the original
entropy coordinates.

Tested target sequences include alternating 86 and30, repeated secret-
containing214 and158, mixtures of86 and214, and mixtures of86 and94.
They yield only 3/2, except the prefix86,86,214,214 which gives56/37.
Every generated primal and dual was reconstructed as exact fractions and
checked by the generator. No bound improvement is claimed, and these
failed directions do not need a new proof theorem to establish the frontier.
They do not rule out other sequences or larger joint models.

## Four-variable inequalities on the NEW nine-variable witness

The earlier original-eight-variable endpoint scans do not answer whether
the new approximate-common-part auxiliary can be separated by a four-
variable inequality. The parent therefore regenerated the 50/33 nine-variable
witness directly from its rational coordinates and functional dependencies.

`robust_round5/root/zy_extended.py` tests the Zhang--Yeung expression

    2I(a;b|c,E)+I(a;c|b,E)+I(b;c|a,E)
       +I(a;b|d,E)+I(c;d|E)-I(a;b|E).

All four aggregates may overlap and may contain the auxiliary. Functional
closure reduces duplicate aggregates. Every possible common conditioning
aggregate E is covered by the recorded closure enumeration. Cases with
I(a;b|E)=0 follow directly from the nonnegativity of the other five terms.
The remaining **3,641,313,658** evaluated aggregate combinations all pass in
exact integer arithmetic, with minimum zero. This is a fixed-point
feasibility check, not a claim that the witness is almost entropic.

The program also supports the Matúš family

    s*Ing(a,b,c,d) + I(a;b|c)
       +s(s+1)/2 * [I(a;c|b)+I(b;c|a)] >= 0.

The formula is explicitly reproduced in Matveev--Romashchenko,
[arXiv:2512.02767v2, Section 1.3 point 4](https://arxiv.org/html/2512.02767v2).
For each a,b,c, first minimize the Ingleton part over d. The remaining
quadratic is convex in s; its minimum over ALL positive integers occurs
at 1 or an integer adjacent to its exact rational vertex. A zero quadratic
coefficient is handled separately. This avoids mistaking a finite parameter
scan for the infinite family. No claim is made about other non-Shannon
families or all higher-variable inequalities. The precise completed
conditioners and any later additional tests are recorded in the JSON files.

The decomposition also explains these noncuts conceptually. The witness has
U equivalent to E. Its entire original profile is (28/33) times the old
t=23/4 endpoint plus (5/33) times the actual symmetrized F17 profile. This
identity was checked by independently recomputing all coalition ranks. The
old endpoint passes all commonly conditioned four-variable Ingleton instances,
which suffices for every homogeneous four-variable information inequality;
the linear summand is entropic. Convexity proves the same conclusion for
the new point, including U. No four-variable catalogue on this selected
auxiliary can help.

Take all seven rotated auxiliaries simultaneously to be their literal E
tuples. The entire fifteen-variable polymatroid and all seven sharpened
k=4, lambda=1 bounds are valid. The separate standard-library checker
check_convex_barrier.py checks256 original coordinates,512 U substitutions
and all860,160 elemental CMIs. Increasing the number of these particular
rotated auxiliaries cannot improve50/33, even with joint Shannon constraints.

A final separate screen used the nontrivial source U_i profiles from
exact_all_8.json. Unconditional ZY tests at stages1 through6 passed, as did
the exact Matúš family at stage1 and selected common conditioners. The
current script records whether the parameter family was actually screened.
Ingleton tests with minimumzero immediately imply those non-Shannon families.
These finite screens do not establish a barrier for every source-stage
auxiliary or all higher-variable constraints.

## Other verified deductions and priority corrections

`notes/homomorphic_optimum.md` supplies the independently audited direct
8/5 theorem for all finite homomorphic schemes and the broader 1-CI class.
It is a restricted-class result, with general common-information machinery
attributed to prior work.

The nonlinear track independently completed a binary/ternary group-coset
obstruction and then found a simpler spectral proof for arbitrary schemes.
The parent simplified its operator further. A primary-source audit identified
the result as a direct corollary of Bogdanov--Guo--Komargodski (2020), so it
is explicitly recorded as prior knowledge rather than a new discovery.

The new restricted A4^m obstruction was independently audited by the parent:
a four-valued secret, individual privacy and full recovery require some
share alphabet at least12. An exact two-participant example shows that the
constant12 is sharp for this general class statement; it is not a construction
for our access structure. An attempted S4^m extension was rejected: a
transitive cyclic subgroup C4 of S4 intersects the translation V4 in only C2,
so transitivity no longer forces the full translation projection. This
counterexample is preserved to prevent reuse of the false premise.

All these statements retain their exact class and historical qualifications.
None raises the unrestricted numerical lower bound or supplies a nonlinear
construction below8/5.
