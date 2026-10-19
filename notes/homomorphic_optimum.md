# Direct 8/5 optimality for homomorphic schemes

Audit date: 19 October 2026. This is a restricted-class result; the
unrestricted lower bound remains 50/33. No nonlinear access-structure
duality is used.

**Theorem.** The maximum alphabet-log ratio for the original cyclic (5,7)
access structure has infimum exactly 8/5 among finite homomorphic schemes.
More strongly, every such scheme has average share entropy at least
(8/5)H(S). This includes finite abelian and mixed-characteristic schemes.

Here the class is specified precisely: for a uniform element g of a finite
group G, the secret is gK and shares are gH_i, where every subgroup K,H_i
is normal in G. The equivalence with the usual homomorphic definition is
prior work of Kaboli--Khazaei--Parviz (2021), discussed in
`notes/robust_nonlinear_round4.md`. This definition does not encompass arbitrary
functions on an alphabet equipped with a group operation.

## Common information, proved directly

For two joint subcollections, let L and M be the intersections of their
subgroup labels. They are normal, so LM is a subgroup. The coset U=g(LM)
is determined by both gL and gM. Uniformity and the elementary product
formula give

    H(gL) = log|G| - log|L|,
    H(gM) = log|G| - log|M|,
    H(gL,gM) = log|G| - log|L intersect M|,
    |LM| = |L||M| / |L intersect M|.

Consequently H(U)=I(gL;gM). Thus U is genuine common information. This
argument establishes the needed fact without using Ingleton as a general
entropy inequality or invoking nonabelian duality.

## Apply a certificate for the original access structure

Independently concatenate the fourteen rotations and reflections of a given
scheme. The secret is the tuple of fourteen independent secrets. Direct
products of the groups and normal subgroups keep the concatenation in the
same class. After normalization by its secret entropy, its original entropy
profile is dihedrally symmetric. Each singleton entropy equals the original
average share entropy divided by H(S).

Use common information for the two share tuples

    B={0,1,2,4},          C={1,2,4,5}.

The exact certificate `robust_round4/nonlinear/original_ci_8_5.json` combines
only original perfectness, dihedral symmetry, nine-variable elementary
Shannon inequalities and

    H(U|X_B)=H(U|X_C)=0,
    H(U)=H(X_B)+H(X_C)-H(X_(B union C)).

Its 163 nonnegative rational multipliers prove that the symmetric singleton
entropy is at least 8/5. A separately implemented standard-library checker
reconstructs all source labels and their entropy-coordinate substitutions,
checks the exact dual identity and verifies the common-information equalities:

    python entropy/check_extensions.py --ci robust_round4/nonlinear/original_ci_8_5.json

The parent reran this check and independently audited the group argument on
resumption. The word "linear" in the discovery tool's historical output is
a label, not an additional source axiom; every source row is explicitly
reconstructed as a Shannon inequality.

For actual uniform coset variables, entropy equals the logarithm of the
actual image alphabet. Therefore the average, and hence maximum, alphabet
ratio is at least 8/5. The existing F17 linear construction is homomorphic
and attains 8/5, proving equality of the class optimum.

The same argument applies to any perfect original tuple admitting common
information for every pair of original subcollections (the 1-CI property).
That property is preserved by independent concatenation. If only a single
pair admits common information, all fourteen dihedral images of the needed
pair must be available before this symmetrization argument can be used.

## Attribution and limits

Common-information methods and the normal-subgroup characterization are
prior results. Khazaei's *Recursive Common Information for
Group-Characterizable Random Variables*,
[ePrint 2026/1644](https://eprint.iacr.org/2026/1644), gives a more general
permutability criterion; our normal-subgroup argument is an elementary
special case. Its application and this direct-original exact certificate
are deductions in the research package. No claim of historical priority
beyond the dated bounded literature audit is made.

Arbitrary nonnormal group-coset schemes need not admit these common
informations. Arbitrary nonlinear schemes need not be group-characterizable.
The theorem therefore supplies no unrestricted 8/5 lower bound.
