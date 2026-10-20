# Piece 13: a complete finite local decoder model

20 October 2026. This is an elementary necessary-and-sufficient probability
description of the FULL finite local premises, not an improved entropy bound
or a claim of a novel general normal-form theorem. It turns the leakage
question into a design problem for actual distributions, without mistaking
an entropy vector for a scheme. It does not describe every global scheme
away from the endpoint, where these extra local equalities need not hold.

Suppress the common conditioning E. The secret S is uniform on m values.
Require the access structure with minimal authorized sets UT, VT, UVW;
privacy of UV, UW, VW, TW; completion of the whole source by S and each
of those private pairs; U independent of T, V independent of T; and
U independent of V given S,T. Ignore symbols of probability zero.

## The three-share core

Write positive marginal laws p_U,p_V,p_T. The authorized decoders give
functions f_t(u)=S and g_t(v)=S. Independence of UT and VT makes their
domains the FULL Cartesian sets. Since S is private to T, for every s,t,

    sum_(u:f_t(u)=s) p_U(u) = 1/m,
    sum_(v:g_t(v)=s) p_V(v) = 1/m.                 (1)

Conditional on s,t, U and V are independent. Their laws are the original
marginals restricted to those decoder cells, each multiplied by m. Thus
the entire core probability law is forced:

    P(s,u,v,t) = m*p_U(u)*p_V(v)*p_T(t)
                if f_t(u)=g_t(v)=s, and zero otherwise.             (2)

This follows directly from conditional probability; no alphabet uniformity
or group structure is assumed. Conversely (1) and (2) give a normalized law
with S independent of T, U independent of T, V independent of T, the two
decoders, and the required conditional independence.

For fixed s, the allowed U,V pairs are rectangles
A_(s,t) x B_(s,t), where A and B are the two decoder cells. Completion
of the source from S,U,V requires these rectangles to be disjoint as t
varies. UV privacy then has a concrete exact form: every positive U,V
edge occurs for EVERY secret, in a unique rectangle t_s, and

    p_T(t_s) is the same for every s.              (3)

Indeed P(s,u,v)=m*p_U(u)*p_V(v)*p_T(t_s), which must be independent of s.
Pairs occurring for no secret are simply absent. Equations (1)--(3)
are therefore equivalent to all the stated three-share core premises.

## Adding W: orthogonal labels and exact weight balances

Completion from S,U,V forces W to be a deterministic label of (s,u,v,t).
At every positive U,V edge, the W labels for different secrets must be
distinct, precisely so that UVW can recover S.

For each positive pair (u,w), the following conditions are equivalent to
UW privacy AND completion of the whole source from S,U,W:

* for each secret s there is exactly one compatible pair (v_s,t_s);
* p_V(v_s)*p_T(t_s) is the same for every s.

The analogous conditions for each positive (v,w) require unique (u_s,t_s)
and constant p_U(u_s)*p_T(t_s). For each positive (t,w), require unique
(u_s,v_s) and constant p_U(u_s)*p_V(v_s). These follow by applying (2)
to each singleton fiber: its joint probability with s must be independent
of s, and completion forbids more than one outcome under that secret.

Conversely all these label conditions, together with (1)--(3), imply
EVERY stated local premise. UT and VT decode S; UVW decodes it by label
separation. All four maximal private pairs are independent of S and
complete the source with S. Their subsets inherit privacy. This proves
the finite characterization in both directions.

It is not a restriction to the two old nonlinear cores. The decoder
partitions and positive marginal laws can be arbitrary, subject to the
displayed conditions. Their simultaneous design and the W labels are
the hard unresolved step. The model provides no existence shortcut.

## Endpoint scales explain the combinatorial difficulty

For an exact finite uniform ALPHABET endpoint and a fixed conditioning
value E=e, the established uniform projections make S,U,V,T uniform,
with m=b^33 and q=b^50 symbols in each of U,V,T. Every rectangle is
a product of two sets of r=q/m=b^17 symbols. The common U,V graph has
q*r^2=b^84 edges and degree r^2=b^34. For EACH secret it is partitioned
into q disjoint K_(r,r) rectangles. W must simultaneously satisfy the
three private-pair label conditions on this same graph.

The finite model therefore asks for compatible rectangle decompositions
AND orthogonal weighted labels, not merely a graph with prescribed degree
or nonnegative collision counts. The piece-12 scalar witness supplies
neither. This observation does not prove that the decompositions or labels
are impossible. It also does not justify passing this support description
unchanged to the almost-entropic cone or to an approaching sequence.

## Independent exact probability checks

`research_sprint13/root/check_rectangle_normal_form.py` reconstructs the
law from its decoder partitions and marginal products, then compares with
a separate direct implementation of all sixteen coalition conditions,
private-pair completion, and conditional independence.

Both implementations accept the binary, old quaternary and alternative
quaternary controls. They also accept an actual NONUNIFORM control:
append an independent Bernoulli(1/3) variable to U and W in the alternative
scheme. It is available from every completing private pair and preserves
all the premises. No distinct-row uniformity is assumed. Both checkers
reject a constant W, a W revealing S, and a probability perturbation that
keeps S uniform but breaks the required law. Every comparison uses exact
rational probabilities, not entropy rounding.

This is a reusable actual-law interface for further local counterexamples
or proofs. It establishes neither L3 nor Q and supplies no new seven-share
construction or unrestricted lower bound.
