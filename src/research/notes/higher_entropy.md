# Higher-variable entropy extensions

Research date: 2026-10-19. Owned implementation and artifacts are in `higher_entropy/`. This track tests the **original** cyclic (5,7) access structure. It does not transfer unrestricted lower bounds through graph duality.

## Verified result: every single joint triple-copy extension still allows 3/2

The same exact rational Shannon-feasible point in `entropy/shannon_certificate.json` extends through a joint conditional copy of **any three distinct original variables**, over **any disjoint nonempty set of original conditioning variables**. The eight original variables include the seven shares and the secret. There are 1,736 raw choices of an unordered copied triple and conditioner, or **145 orbits under D7**. All 145 have stored rational extension witnesses, verified independently.

This is stronger than copying the three-variable tuple as one aggregate auxiliary: the three copied variables retain distinct labels, and every nonempty subset of their components has its own matching marginal constraints. The extended LP has eleven entropy variables, represented by 1,809 unknown coordinates after eliminating perfectness and exploiting symmetry only on the original variables. It imposes 26,452 distinct nontrivial elemental Shannon inequalities.

For a copied triple C=(c1,c2,c3), conditioner K, and new variables Y1,Y2,Y3, the imposed identities are

    H(Y_J,X_B) = H(X_{C_J},X_B)    for all nonempty J⊆{1,2,3}, B⊆K,
    I(Y1,Y2,Y3 ; all original variables | X_K) = 0.

Each witness satisfies all eleven-variable monotonicity and elemental submodularity inequalities exactly. The independent checker re-derives authorization and dihedral orbits without importing the LP builder, SciPy, NumPy, or the previous entropy code.

The preserved artifact is `higher_entropy/three_copy_ipm.json`; reproduce its complete audit with

```powershell
python higher_entropy/check_joint_copy.py higher_entropy/three_copy_ipm.json
```

Output: 145 attempted cases, 145 exact feasible witnesses, complete singleton-orbit coverage true. The point has normalized singleton share entropy 3/2 in every case. This proves that **each** single triple-copy-extended Shannon relaxation has optimum 3/2, using the already proved uniform lower bound. It does not assert that all 145 auxiliary tuples can coexist in one jointly submodular extension. An unconditional copy (K empty) is trivial by a direct-sum extension, so excluding empty conditioners from the enumeration loses no obstruction.

Grouping two of the three copied components also supplies extensions for every joint two-group copy whose source groups together contain exactly three original variables. Larger grouped sources and genuinely iterated copies remain separate questions.

## A targeted joint four-copy also survives

The four-set orbit 43={0,1,3,5} carries the only varying original coordinate on the Shannon optimal face. I jointly copied those **four separate participants**, conditioning on K=212={2,4,6,secret}. This preserves all fifteen nonempty copied-component subsets and all subsets of the conditioner. The twelve-variable model has 3,857 unknown coordinates and 65,877 nontrivial elemental Shannon rows.

The stored extension in `higher_entropy/four_copy_special43.json` passes the independent integer checker. It retains the original point with h(43)=23/4. Thus this natural attempt to exploit the exceptional four-way dependence gives no obstruction.

```powershell
python higher_entropy/check_joint_copy.py higher_entropy/four_copy_special43.json
```

## Iterated joint-pair designs

`higher_entropy/iterated_copy.py` tests two successive **joint pair** copies, creating four separate auxiliaries. The second stage may copy or condition on first-stage auxiliaries. The first-stage conditional independence concerns only variables already present at that stage; it is not incorrectly imposed against future auxiliaries. These designs go beyond two successive aggregate copies or a single jointly copied original pair.

The explicit bounded dictionary has 180 designs, formed from adjacent, distance-two, distance-three, and secret/share source pairs, several conditioner choices, and second-stage source pairs involving first-stage auxiliaries. Only the actually recorded cases are asserted tested. An infeasible endpoint model would require lifting to the unrestricted original entropy coordinates before claiming a uniform improved lower bound.

The experiment is checkpointed in `higher_entropy/iterated_pair_results.json`. Its status and exact-witness counts can be independently audited with

```powershell
python higher_entropy/check_joint_copy.py higher_entropy/iterated_pair_results.json
```

## Solver limits and certification rules

Search uses the already installed local SciPy/HiGHS libraries, with explicit total and per-case time caps. No external compute or network service is used. Initial dual-simplex attempts hit eight-second limits; these timeout records in `singletons_3_results.json` establish no feasibility or infeasibility. HiGHS interior-point search with a sum-of-auxiliary-entropies objective typically found triple-copy witnesses in about two seconds each.

Floating-point solver success is not sufficient. Rational reconstruction tries increasing denominator limits, checking every exact source inequality and every copy identity. Trying small denominators first avoids overfitting numerical error with a spurious large denominator. A floating point that cannot be reconstructed is preserved as **uncertified**, with no exact-feasibility claim. The independent checker counts only exact reconstructed witnesses.

For a genuinely improved unrestricted LP optimum, the builder includes a rational primal/dual audit: nonnegative inequality multipliers, unrestricted equality multipliers, exact coefficient residuals, and exact objective equality. No such improved optimum has been found or asserted in this track.

## Reproduction of bounded searches

Run with Python supporting NumPy and SciPy (the repository's local `.deps` is used by the search). On the current host SciPy's native libraries require an escalated local execution due to the existing file ACL; the standard-library checker does not.

```powershell
python higher_entropy/joint_copy.py --copies 3 --seconds 120 --per-case-seconds 10 --method highs-ipm --output higher_entropy/three_copy_ipm.json
python higher_entropy/joint_copy.py --copies 4 --groups 1,2,8,32 --conditioner 212 --seconds 40 --per-case-seconds 30 --method highs-ipm --output higher_entropy/four_copy_special43.json
python higher_entropy/iterated_copy.py --seconds 100 --per-case-seconds 15 --max-cases 10
```

Completed cases are skipped on resume. To regenerate from scratch, choose a new output path; existing research artifacts need not be deleted.

