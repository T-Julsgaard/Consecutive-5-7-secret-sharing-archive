# Independent adversarial review of the Piece 7 entropy bridge

20 October 2026. This review assumes the previously audited conditional
source-extension theorem and the four-stage face identity. It checks the
new use of those premises; it does not reprove the general extension
theorem. Reviewed files are `sprint7_entropy_bridge.md`,
`bridge/face_stability.py`, and `bridge/approximate_common_information.py`
under `research_sprint7/` for the scripts.

**Outcome:** the displayed approximate common-information inequality (B)
is valid on its stated finite and almost-entropic domains, conditional on
the prior source-extension premise. No improved main bound follows without
the missing extraction argument. One wording omission in the proposed
future extraction target was corrected: the stated denominator requires
`H(Z|X_P)=0`.

## Exact face estimate and omitted zero rows

The rational representation of H(X_P)-(89/11)H(S) has delta coefficient 6.
The minimum and maximum selected coefficient-to-certificate-weight ratios
are -6 and 33/4, including zero. Together with G0<=4 delta this gives the
joint-entropy interval with coefficients -18 and 39. I reran the exact
face checker, which returned rank 17 and precisely those constants.

Rows whose original substitutions vanish identically under perfectness
are absent from the selected representation. Their representation
coefficient is therefore zero. They must not be dropped from the full
G0 budget after privacy is relaxed. The privacy-lift script correctly
uses the whole saved positive certificate for G_i while using only the
selected rows for the full-entropy representation. Since the omitted
rows remain nonnegative, both coefficient-ratio bounds remain valid.
The script's explicit privacy remainder accounts for all changes in the
selected row identity. No assumption that an omitted row continues to
vanish is used.

## Lifting beyond exact privacy

The replacement H(S,X_A)=H(X_A)+H(S)-rho_A is exact for every private A,
where rho_A=I(S;X_A). Authorized rows still use exact reconstruction.
The source-chain relations use only functionality on the copy base,
the specified deterministic overlap and copy/reduction equations, so
the nonnegativity of D-D_i, iD-e_i and J4 does not require privacy.
Thus the corrected source budget is 33(delta-R), not 33 delta.

The exact remainder calculation checks four different source labels and
finds the same original-coordinate privacy expression R at all of them.
The full-entropy lift has correction T+24R in its lower estimate. I reran
the script and separately checked the relevant coefficient sums:

    negative correction magnitude
      = (32+93+179+20+96+200)/11 = 620/11,

    620/11 - 89/11 - 18*(50/33) = 21.

The resulting coefficient 57 is 39-(-18). These are exact rational
identities; no tolerance or numerical optimization enters the proof.

## Conditioning and privacy leakage

Let j=I(S;Z). For any maximal private U, original perfectness gives

    I(S;X_U|Z) = I(S;Z|X_U)-j <= H(Z|X_U)-j.

If private A is contained in U, conditional data processing gives the
same upper bound for I(S;X_A|Z). Therefore every privacy defect in the
conditioned profile lies between 0 and eta-j. In particular eta>=j.
Discarding the positive lifted correction coefficients and charging
the negative coefficients by eta-j has the correct sign.

The average-share excess after contraction by Z is

    delta_Z = delta - (1/7)sum_i I(X_i;Z) + (50/33)j.

Combining the lifted lower estimate on H(X_P|Z) with the original upper
estimate gives exactly

    I(X_P;Z)+(18/7)sum_i I(X_i;Z)+21 I(S;Z)
           <=57 delta+(620/11)eta.

The participant permutation average keeps Z fixed. Hence j is unchanged,
the singleton loss becomes its actual average, and every averaged
privacy defect remains at most eta-j. It is not legitimate to average
the orientation of Z as well; the proof and stated screen do not do so.

## Almost-entropic scope

For a finite entropic vector, contraction by Z is the nonnegative
weighted sum of the entropy vectors of the conditional laws at each z.
The almost-entropic cone is convex and conic, so this conditional vector
belongs to it. Contraction is linear and continuous and therefore also
preserves limits of almost-entropic profiles. Reconstruction survives
contraction by monotonicity of conditional entropy.

Consequently the lifted source theorem can be applied to the contracted
almost-entropic vector even when the original conditional law is not
perfectly private. This is exactly why the explicit rho correction is
needed. No limiting distribution on a fixed alphabet is required.

## Extraction condition and limitations

The displayed improvement target based on H(Z)>=gamma H(S) and
eta<=kappa delta uses B' and hence must also require H(Z|X_P)=0.
That premise is now explicit in the note. For a wholly arbitrary
auxiliary, one instead has I(X_P;Z)>=H(Z)-eta and obtains denominator
57+(631/11)kappa, rather than 57+(620/11)kappa.

The theorem gives no existence of a positive-entropy approximately
common function. It does not imply that a near-endpoint law is nearly
uniform on its support, that reversible fibers can be repaired, or that
finite endpoint nonattainment would improve the infimum. The independent
noise-padding argument is consistent with the theorem: extraneous
vanishing-rate randomness can keep a probability law far from uniform
without changing its limiting normalized entropy profile.

## Verification checkpoint

Both exact bridge scripts passed in this review. The one-base fresh-secret
certificate had already passed the independently implemented complete
Shannon/marginal/functionality checker. At the final inspection,
`two_bases_feasibility.json` records `exact:false`, a time limit and no
primal. It was therefore not passed off as a verified two-base point.

No manuscript edits, new experiment, bound improvement, or remote action
is made by this review. The review's scientific conclusion is conditional
validity of the new bridge, with the extraction gap clearly preserved.
