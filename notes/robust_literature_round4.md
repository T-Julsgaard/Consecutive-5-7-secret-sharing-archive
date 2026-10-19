# Robust Double Markov: primary-source audit and the strict-gap consequence

Audit date: 2026-10-19. Scope: the exact Double Markov obstruction in `notes/endpoint_nonattainment.md`, its possible extension to the almost-entropic cone, and explicit quantitative constants. No arbitrary common-information hypothesis or nonlinear duality is used.

## Main finding

The missing closure bridge is an explicit result in a recent primary source. Matveev and Romashchenko, **Structural Properties of Entropic Vectors and Stability of the Ingleton Inequality**, arXiv:2512.02767v2 (2026-03-23), Section 1.4, **Corollary G**, PDF page 8, states that the exact Double Markov common-part lemma holds for almost-entropic points. The preceding Lemma E and Corollary F preserve an entire tuple `(X,Y,A,B,...)`, including additional variables.

An independent, non-tropical derivation with explicit constants is available in L. Csirmaz, **Revisiting the Stability of the Ingleton Inequality: A Tropicalization-Free Approach**, arXiv:2607.16773v1 (2026-07-18), **Construction 2** in Section IV and **Lemma 7** in Section V. Construction 2 applies to an arbitrary finite base set, retaining all original variables. Its proof and Lemma 7 give the general quantitative extension stated below. They therefore establish exactly the kind of full-tuple extension needed by our five-CMI argument, rather than only a four-variable Ingleton conclusion.

Consequently the independently verified endpoint contradiction also excludes **every almost-entropic perfect endpoint profile**. Compactness of normalized profiles then proves

    c(5,7) > 3/2.

The source-and-compactness argument by itself establishes an existential strict gap. The quantitative corollary below also enables explicit rational bounds; REPORT.md records the strongest independently verified numerical certificate from the parent track. No exact equality c(5,7)=8/5 follows from this audit.

## Exact primary references and versions

1. Rostislav Matveev and Andrei Romashchenko, **Structural Properties of Entropic Vectors and Stability of the Ingleton Inequality**. First arXiv submission 2025-12-02; audited version v2, revised 2026-03-23, 26 PDF pages. The author's current publication page describes it as accepted to *Information Geometry*. The theorem locations in this note refer specifically to the arXiv version. [Official record](https://arxiv.org/abs/2512.02767), [primary PDF](https://arxiv.org/pdf/2512.02767v2), [author's publication page](https://www.lirmm.fr/~romashchen/papers.html).

2. Laszlo Csirmaz, **Revisiting the Stability of the Ingleton Inequality: A Tropicalization-Free Approach**. Audited arXiv:2607.16773v1, submitted 2026-07-18, six PDF pages. A publisher search record identifies the journal version as *Mathematics* 14(16), 3015 (August 2026), DOI 10.3390/math14163015. The publisher full text returned access errors during this audit, so theorem numbers are verified against the accessible primary arXiv PDF, not silently assumed identical to the journal version. [Official record](https://arxiv.org/abs/2607.16773), [primary PDF](https://arxiv.org/pdf/2607.16773), [publisher](https://www.mdpi.com/2227-7390/14/16/3015).

3. Tarik Kaced and Andrei Romashchenko, **Conditional Information Inequalities for Entropic and Almost Entropic Points**, *IEEE Transactions on Information Theory* 59(11) (2013), 7149--7167, DOI 10.1109/TIT.2013.2274614. Section III-C, Lemma 1, gives the finite exact common-part lemma used in the earlier proof. Its specified four-variable almost-entropic corollaries alone were insufficient to justify the full-tuple application. The 2026 sources above supply the stronger missing theorem. [Primary PDF](https://arxiv.org/pdf/1207.5742v4).

## Explicit quantitative extension with all spectators retained

Let f be an almost-entropic profile on an arbitrary finite collection of labels containing x,y,a and any additional spectator labels. Define

    J = I_f(x;y),
    delta = I_f(x;a|y) + I_f(y;a|x).

For every integer k>=1, there is an **almost-entropic extension of the entire original profile** by one label w such that

    H(w|x,y) = 0,
    H(w|x)+H(w|y) <= (k-1)*delta,
    I(x,y;a|w) <= k*delta + J/k.                 (R_k)

This precise version is a deduction from Csirmaz's Construction 2 and the proof of Lemma 7. It is not quoted as the literal statement of Lemma 7. That literal statement assumes k>1 and delta<=J/k^2, and concludes

    H(w|x)+H(w|y) <= J/k,
    I(x,y;a|w) <= 2J/k.

Both versions have explicit, alphabet-independent constants. The extending object is an almost-entropic profile; it need not be a single exact finite random variable with all these properties simultaneously.

### Sharper combined bound by averaging (derived jointly in round 4)

For every lambda>=0 and integer k>=1, the same construction supplies **one** auxiliary with

    r + lambda*e <= [1+(1+lambda)*(k-1)/2]*delta + J/k,

where r=I(x,y;a|w) and e=H(w|x)+H(w|y). In particular, lambda=1 gives

    r+e <= k*delta+J/k.                           (C_k)

This is stronger for that combined error than adding the two separate bounds in (R_k). For each i<k, the source inequality gives r_i<=delta+e_i+d_i and Construction 2 gives e_i<=i*delta. Hence

    sum_(i<k) (r_i+lambda*e_i)
       <= [k+(1+lambda)*k*(k-1)/2]*delta + J.

At least one summand is at most the average. No requirement that the same auxiliary minimize each separate error is being imposed. This averaging refinement is derived here from the source construction; it is not presented as a verbatim source statement.

### Proof of (R_k)

Construction 2 partitions the original label set as aMT, with arbitrary spectators T, and produces an almost-entropic extension by w_0,...,w_k. Set M={x,y}. Its properties are:

    w_0 is trivial,
    H(w_i|x,y)=0,
    I(x;y|w_(i+1))=I(x;y|a,w_i),
    H(w_i|x)<=i I(y;a|x),
    H(w_i|y)<=i I(x;a|y).

The construction preserves the entire profile on aMT. Let

    d_i = I(x;y|w_i)-I(x;y|w_(i+1)).

The telescoping sum of d_0,...,d_(k-1) is at most J because the final conditional mutual information is nonnegative. Therefore some i<k has d_i<=J/k; no monotonicity or positivity assumption on each d_i is needed. The Shannon inequality displayed in the proof of Lemma 7 is

    I(x,y;a|w) <= delta + H(w|x)+H(w|y)
                       + I(x;y|w)-I(x;y|a,w).

For the selected w_i, the last difference is d_i by Construction 2. Thus its screening defect is at most (i+1)*delta+J/k<=k*delta+J/k. The sum of its functional defects is at most i*delta<=(k-1)*delta. Discarding the other auxiliaries gives (R_k).

The unconditional formulation is useful for entropy LPs: at fixed k all source constraints are linear, with rational coefficients. Unlike Lemma 7's literal formulation, it needs no side test delta<=J/k^2.

### Grouping and spectator audit

Our application takes x=X_B with B={0,1,2,4}, y=X_C with C={1,2,4,5}, and a=X_A with A={1,2,4,6}. These tuples overlap, and all eight original variables, including S, must remain present.

Create three additional deterministic aggregate labels x,y,a, retaining the original eight as spectators. For an entropic profile this is an ordinary deterministic extension; for an almost-entropic profile it follows by applying the same aggregate construction to approximating entropic profiles, since the entropy-coordinate map is linear and continuous. The probabilistic groups overlap but the aggregate **labels** are distinct, satisfying the source's partition aMT. Apply Construction 2 with M={x,y} and T containing all original labels. Restrict away the aggregate labels after adding w. The source thus retains every original entropy needed by the five-CMI certificate. It is not replacing a triple marginal by an unrelated extension that might fail to couple with the secret or other shares.

If it is convenient to require that w contain E={1,2,4}, replace it by u=(w,X_E). Since X_E is a function of both x and y,

    H(u|x)=H(w|x),   H(u|y)=H(w|y),   H(u|x,y)=0.

Moreover X_E is a function of a and of (x,y), so

    I(a;x,y|u) <= I(a;x,y|w).

Thus appending E never increases any error in (R_k). All these statements follow from ordinary Shannon identities and remain valid for almost-entropic extensions.

## A conditional construction that replaces J=5 by J_E=1/2 at the endpoint

The application has a large explicit common part X_E in both x=X_B and y=X_C. Keeping this part throughout the source construction gives a substantially sharper bound than first building an auxiliary from the unconditional pair. Let E be any original tuple satisfying H(E|x)=H(E|y)=0. Then the derived combined theorem becomes

    H(E|w)=0,   H(w|x,y)=0,
    r+lambda*e <= [1+(1+lambda)*(k-1)/2]*delta
                   + I(x;y|E)/k.                 (CC_k)

The source Markov defects remain delta=I(x;a|y)+I(y;a|x), since E is already contained functionally in both conditioning tuples. At the cyclic endpoint the unconditional I(X_B;X_C) is five secret units whereas I(X_B;X_C|X_E) is only one half.

This conditional form requires a proof rather than an unsupported assertion that arbitrary almost-entropic contraction extensions can be lifted back. The following modification of the source's explicit construction establishes it while preserving every spectator entropy:

1. In Construction 1, start with z_0 as a parallel copy of E instead of a trivial label. Because E is determined by M={x,y}, the induction's initial condition H(z_0|J,M)=0 remains true for every J. Thus the source's induction for properties (b) and (c) goes through unchanged, giving

       H(S,a,z_i)=H(S,z_(i+1)),
       H(z_i|J,M)=i*H(a|M).

   Each recursive z_(i+1)=(r_i,z_i) still determines E.

2. The bound used in the source's Claim 3 acquires only its initial conditional entropy:

       H(z_i|S)<=H(E|S)+i*H(a|S).

   For S=x or y the extra term is zero, exactly what the functional-defect estimate needs.

3. Apply the source's Ahlswede--Korner reduction (Lemma 6) to each z_i over the **entire original tuple**, as in the proof of Construction 2. It preserves H(J|w_i)=H(J|z_i) for every original subset J, and subtracts alpha_i=H(z_i|all original)=H(z_i|M)=i H(a|M) from each entropy containing the auxiliary. Therefore H(w_i|M)=0 and the same recursion for I(x;y|w_i) holds. Since E is an original tuple and H(E|z_i)=0, reduction also preserves H(E|w_i)=0. For i=0 the reduction subtracts zero, so w_0 is equivalent to E.

4. The defect estimates e_i<=i*delta are unchanged. The telescoping sum now begins at I(x;y|w_0)=I(x;y|E). Repeat the averaging proof of (C_k) with this initial value to get (CC_k).

The parent and this agent independently checked every step of this modification against Construction 1, Lemma 6, and Construction 2. It is a specialized derived theorem and should be attributed as such, with the source construction clearly cited. It does not rely on conditioning a limiting distribution separately on atoms, or on an unproved extension-lifting rule.

### Further sharp refinement using H(w_i|x,y)=0

The preceding valid bounds can be strengthened further. Define the conditional source defect at stage i by

    D_i = I(a;x|y,w_i)+I(a;y|x,w_i).

Because w_i is a function of (x,y), the chain rule gives the exact identities

    I(a;x|y,w_i)=I(a;x|y)-I(a;w_i|y),
    I(a;y|x,w_i)=I(a;y|x)-I(a;w_i|x).

Consequently D_i<=delta. Another exact chain-rule identity is

    r_i = D_i + I(x;y|w_i)-I(x;y|a,w_i)
        = D_i+d_i.

Thus r_i<=delta+d_i, improving the source proof's loose estimate delta+e_i+d_i. Averaging r_i+lambda*e_i for i<k now yields the strongest recorded version:

    H(E|w)=0,  H(w|x,y)=0,
    r+lambda*e <= [1+lambda*(k-1)/2]*delta + I(x;y|E)/k.  (SC_k)

In particular, for lambda=1 the source-defect coefficient is (k+1)/2, rather than k. The parent derived this refinement and this agent independently verified the exact two chain-rule identities above. All arguments use Shannon identities/nonnegativity and the already justified construction, so the improvement remains valid on almost-entropic profiles with all spectators retained. The earlier (R_k), (C_k), and (CC_k) bounds remain correct but are weaker.

`robust_round4/literature/check_chain_rules.py` independently expands the entropy-coordinate identities using only rational arithmetic and checks the averaging coefficient for k=1,...,100 and several rational lambda values. It imports neither the construction LP nor any project entropy routine.

## Exact Double Markov on the almost-entropic cone

Suppose delta=0. For each k, (R_k) supplies an extension with both functional defects zero and screening defect at most J/k. Since H(w|x,y)=0, its full entropy is bounded by the entropy of the original tuple. All coordinates of the extended profile are nonnegative and bounded. Take a convergent subsequence as k tends to infinity. The almost-entropic cone is closed, the original marginal stays fixed, and every entropy identity is continuous. The limit is an almost-entropic extension with

    H(w|x)=H(w|y)=0,   I(a;x,y|w)=0.

This is the exact full-tuple Double Markov extension. If J=0 the same argument still works; the displayed bounds are zero without division by J. It agrees with Matveev--Romashchenko's explicitly stated Corollary G.

Applied to the endpoint face, the same source Markov premises and the same five Shannon CMIs therefore give h(90)-h(86)>=1/2 for each cyclic rotation, even when the original profile is only almost entropic. Their seven rotations again contradict one another. The earlier finite proof's only genuinely non-Shannon step has now been justified on the closure.

## From closure exclusion to a strict infimum gap

Suppose finite perfect schemes had maximum alphabet ratios converging to 3/2. Choose uniform secrets and normalize every entropy by H(S). Each resulting profile belongs to the almost-entropic cone because that cone contains entropic profiles and is a cone. Eventually every singleton share entropy is at most, for example, 8/5, and every joint entropy is at most 1+7*(8/5). Hence a subsequence converges in the finite-dimensional entropy-coordinate space.

Its limit is almost entropic, satisfies the perfectness equations (which are linear closed equations), has H(S)=1, and has each singleton entropy at most 3/2. The endpoint face and upgraded Double Markov contradiction exclude exactly such a limit. Therefore no sequence can approach 3/2: some uniform epsilon>0 exists with c(5,7)>=3/2+epsilon. This argument establishes strictness but does not compute epsilon.

This is distinct from the familiar false step of treating finite nonattainment alone as strictness. The new substantive ingredient is closure-valid extension with spectators, proved by the 2026 source and the compactness argument above.

## Why exact finite common functions are still unstable

It would be incorrect to require H(W|x)=H(W|y)=0 for a nearly Double Markov **finite distribution** and then demand small screening defect uniformly. For a simple exact counterexample, let x be a uniform bit, let y=x xor N with independent Bernoulli(p) noise, and take a=x. For 0<p<1 every x/y support edge has positive probability, so their exact common-function component is constant. Yet

    I(x;a|y)=h_2(p),  I(y;a|x)=0,
    I(x,y;a|W)=1 for every exact common function W.

The two premises tend to zero as p tends to zero but the latter defect does not. This does **not** contradict (R_k): there the functional defects may be small rather than zero, and the extension need only be almost entropic. For example W=x already has functional defects zero and h_2(p) and screening defect zero. Thus generic discontinuity of the exact Gacs--Korner component cannot be used to dismiss the new extension theorem.

## Other recent sources and limits of applicability

Matveev--Romashchenko, **Spectral Conditions for the Ingleton Inequality**, arXiv:2602.16536, develops spectral lower bounds for extensions of pairs uniform on biregular support graphs. Its Theorem A / Theorem 5.A has a graph-spectrum hypothesis and an O(log H(XYAB)) residual; Section 7.1.3 says useful fully explicit constants in that residual are not presently known. Neither pair support spectra nor pair uniformity are proved for arbitrary nearly optimal cyclic schemes, so that theorem is not used for the strict-gap deduction. [Primary PDF](https://arxiv.org/pdf/2602.16536).

Their **Beyond Mutual Information: Extension Profiles and Shape Functions of Random Variable Pairs**, arXiv:2606.23849, Theorem 7.1.C, gives a spectral bound on pair entanglement with O(log H(XY)) residual. It provides useful context but still needs the stated uniform-support/spectral hypotheses. Its shape-function formalism is not necessary once the direct full-tuple robust extension above is available. [Primary PDF](https://arxiv.org/pdf/2606.23849).

The new Csirmaz six-variable sum-of-Ingletons family (Theorem 11) is genuinely beyond an individual four-variable inequality. However, the original obstruction is more directly quantified by (R_k); no claim is made that an arbitrary substitution of Theorem 11 automatically yields the desired bound.

## Bounded priority audit of the specialized application

The final search covered exact title/DOI and the formulations c(5,7), c(5, 7), five/seven consecutive participants, cyclic-consecutive secret sharing, complement(C7), complements of cycles, and anticycles. Searches combined these with 2025/2026 and the bound variants 3/2, 8/5, and 50/33; substantive leads were followed to primary arXiv, ePrint, publisher, or author pages. No later primary publication explicitly stating a strict unrestricted lower improvement for this access structure was located.

The currently available [Herranz publication page](https://web.mat.upc.edu/javier.herranz/papers.htm) lists the 2025 consecutive-access article and no 2026 follow-up on this problem. Full-text checks of Csirmaz's audited arXiv version find no consecutive-access, Herranz, or secret-sharing application. Matveev--Romashchenko's audited version has generic secret-sharing methodology references but no consecutive-access application. Thus these general extension theorems do not already state our specialized conclusion in their text.

This remains a bounded search: indexing can miss notation, and no exhaustive priority claim is justified. The supported description is an improvement over the bounds stated in Herranz--Sáez (2025), derived here using recent general entropy-extension theorems. The new conditional starting point and sharper chain-rule averaging are derived corollaries of the prior construction. Neither should be attributed verbatim to Lemma 7, and neither should be advertised as a new general construction unrelated to that source.

## Audit checkpoint

The source theorem, spectator preservation, limiting exact extension, and existential strict-gap argument have been communicated promptly to the parent and entropy agents. The derived fixed-k inequalities permit an explicit rational LP certificate: impose the nine-variable Shannon inequalities, source perfectness, the linear bounds in (R_k), and normalize H(S)=1. Optimize the singleton share cap. Any exact rational lower bound greater than 3/2 from that model is a uniform arbitrary-scheme bound, because the extension premise is now valid for the almost-entropic cone.

The independent rational identity checker was rerun successfully, and the source/doc diff passes `git diff --check`. This note records a substantive correction to the earlier research status. Prior notes correctly withheld a strict-gap claim before the closure bridge was located; the new primary theorem changes that conclusion. SOURCES.md was updated with the parent's explicit authorization; no manuscript or shared report was edited by this agent. The bounded audit is complete and no further searches are being launched.
