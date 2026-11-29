# No finite perfect scheme attains 3/2

**Theorem.** Every finite perfect scheme for the original cyclic (5,7)
access structure has maximum entropy ratio strictly greater than 3/2.
Consequently its maximum alphabet-log ratio is also strictly greater than 3/2.

This does not establish c(5,7)>3/2: a sequence could approach 3/2.
The verified infimum bounds remain 3/2<=c(5,7)<=8/5. No unrestricted
duality, linear rank restriction, or generic common-information hypothesis
is used in this proof.

## Endpoint entropies

Suppose H(S)=1 and H(X_i)<=3/2 for every i. The exact unsymmetrized
Shannon-face certificate in `endpoint_round3/check_face.py` gives:

* triples have entropy 9/2;
* all ordinary four-sets have entropy 6;
* authorized five-sets have entropy 15/2;
* unauthorized five-sets have entropy 7;
* every six-set and the whole share tuple have entropy 8.

The seven exceptional four-sets have masks 43,45,53,85,86,90,106. Their
entropies remain separate variables throughout the following argument.
Masks index participant i by bit i. Write h(m)=H(X_m).

## A valid common part

Set E={1,2,4}, B=E union {0}, C=E union {5}, A=E union {6}, with masks
22,23,54,86. The forced coordinates imply

    I(X_A;X_B | X_C)=0,     I(X_A;X_C | X_B)=0.

Each is 7+7-6-8=0. The prior Double Markov lemma supplies U with

    H(U | X_B)=H(U | X_C)=0,    I(X_A;X_B,X_C | U)=0.

Choose U to contain X_E. One direct construction is the connected-component
label of the bipartite support graph of (X_B,X_C). Since B and C contain E,
each component fixes E. The two Markov identities make the conditional law
of X_A constant along every graph edge and hence throughout a component.
Thus the asserted independence follows even for distributions with zeros.

This is the Double Markov lemma in Kaced--Romashchenko,
[*Conditional Information Inequalities for Entropic and Almost Entropic
Points*](https://arxiv.org/pdf/1207.5742), Section III-C, Lemma 1.

## Short contradiction without symmetry

Abbreviate

    r=H(U),                  a=H(U,X3),
    b=H(U,X6),               c=H(U,X3,X6),
    e=H(U,X3,S),             g=H(U,X3,X6,S).

The common-part dependencies and Markov equality give b=r+1. Indeed,
H(U,X_B,X_C)=7 and H(U,X_A,X_B,X_C)=8, so the zero conditional mutual
information is b+7-r-8. Also g=8: its original variables contain S and
the unauthorized five-set {1,2,3,4,6}, whose combined entropy is 8; U is
a function of all shares and cannot increase the full entropy 8.

Five ordinary nonnegative conditional mutual informations give

    I(X0;X3 | U)              = a-r-3/2                 >=0,
    I(X0;X5 | U,X3,S)         = 7-e                     >=0,
    I(X3;U | X1,X4,X6)        = h(90)+b-9/2-c           >=0,
    I(X3;U | X1,X2,X4,X6)     = 7+b-h(86)-c             >=0,
    I(X6;S | U,X3)            = c+e-a-g                 >=0.

In particular a>=r+3/2, e<=7 and

    c <= b+5/4+(h(90)-h(86))/2.

Using g<=c+e-a and b=r+1 yields

    8 <= 31/4+(h(90)-h(86))/2,
    h(90)-h(86) >= 1/2.

Apply the same argument after each of the seven cyclic rotations. Both
four-sets 90 and 86 run through the same seven-set orbit, so their entropy
sums cancel. Summing gives 0>=7/2, a contradiction. Each common part is
constructed separately; no consistency assumption about multiple auxiliaries
or symmetry of the scheme is needed. This proves the theorem.

## Independent exact checks

The discovery LP extracted `higher_entropy_round3/dm_single_farkas.json`.
Its six terms are four times the first, second and fifth CMIs above,
twice the third and fourth, and minus four times the zero Markov CMI.
Their sum is exactly -1+2(h(90)-h(86)).

`endpoint_round3/check_dm.py` imports no LP builder, solver, or discovery
closure code. It first checks the rational certificate and then performs
a stronger symbolic audit with all seven exceptional entropies separate.
It independently reconstructs original functional dependencies, eliminates
one auxiliary at a time, verifies every rotated identity, and obtains -7
as a sum of nonnegative terms. Another agent independently expanded the
five CMIs by hand and checked the support-graph common-part construction.

```
python endpoint_round3/check_face.py
python endpoint_round3/check_dm.py higher_entropy_round3/dm_single_farkas.json
```

Both commands use only the Python standard library. Further provenance,
source searches and the earlier support reductions are in
`notes/higher_entropy_round3.md`.

The limiting status of this higher-variable conditional argument is
unresolved. The existence of U used exact Markov premises. The proof has
not been extended to almost-entropic limits or to a quantitative inequality
for nearly optimal schemes. Neither a strict infimum gap nor an exact
unrestricted optimum follows. A bounded primary-source search found no
prior statement of this specialized nonattainment result; this is not an
exhaustive novelty claim.
