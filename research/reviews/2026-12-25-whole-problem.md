# WPR-2026-12-25-01 | Session 54

AI-assisted, conditional, unreviewed. Base #96 at 2505786edbd13ea92daab623119cf8a65bb0d45d. The seven reported workflows on that commit passed. This review carries forward the C-0001 through C-0051 dependency classifications without independently re-proving those claims.

## What changed

C-0052 gives a checkable analytic upper bound on the original curve, independently of an exact second-derivative test. This revisits H5 earlier than planned because it rules out order six and above right now. There is **no new implication proving complex L''(1)=0**. No novelty claim.

Take E/Q with coefficients [1,-1,0,-79,289]. Assume its conductor N=234446, root number +1, modularity with the standard Euler factors, and the Fricke functional equation. Write c=2π/√N and Λ(s)=c^(-s)Γ(s)L(E,s). With f(it/√N)=Σ a_n exp(-cnt), splitting the Mellin integral at 1 and substituting t→1/t in the lower half gives the integrand f(it/√N)(t^(s-1)+t^(1-s)) on [1,∞). Exponential decay permits four differentiations. Thus

    Λ⁽⁴⁾(1) = 2 ∫₀^∞ u⁴ exp(u) Σ a_n exp(-cn exp(u)) du.

The completion factor is analytic and nonzero at 1. A nonzero fourth derivative of Λ excludes order >4. The functional equation gives even order. Accepting even just positive rational rank from #96, the analytic-rank-zero theorem of Gross–Zagier and Kolyvagin excludes order zero. **The remaining possibilities are 2 and 4.** The interval is not for the uncompleted fourth derivative. Only if L''(1)=0 can we now infer rank four and L⁽⁴⁾(1)=c Λ⁽⁴⁾(1).

## Reproduction and error budget

Run `python3 -I -B research/proof_labs/session54_mellin.py`. The two meshes 1/128 and 1/256 return [14656,18429] and [15598,17486] respectively, including tails. A zero vector must give [-1,1]. The meshes share code and are not independent corroboration.

For odd primes the quadratic in y has discriminant 4x³−3x²−316x+1156. Count square roots by residue table, treating 2 by enumeration. Use multiplicativity and the good-prime recurrence except for the bad factor at 2 (117223 is outside the cutoff). The Hasse bound and Euler factors give |a_n|≤d(n)√n≤2n.

On each panel q=exp(-c exp(u)) decreases and w=u⁴exp(u) increases. The dyadic inputs u are exact in the 48-digit decimal context. The q,w values are rounded. The supplied π differs by <10^-38. Correct rounding of sqrt and exp and nearest arithmetic contribute relative errors below 10^-46 per elementary operation. Since exp(u)<3000 and c exp(u)<40, the exponent error is below 10^-35 and exp on the negative axis is 1-Lipschitz. The weight is below 1.3×10^7 with absolute error below 10^-37. Thus truncation at scale 10^24 with two units of padding covers both endpoints. Positive integer floor/ceiling recurrence encloses q^n. For negative coefficients reverse the interval endpoints before weighting. Sum signed bounds before dividing.

For n>2048 use t=exp(u) and log⁴(t)≤t⁴≤exp(4(t−1)). Since c>1/80, the total omitted absolute contribution is at most

    4 Σ n exp(-n/80)/(n/80−4) < 400 Σ exp(-n/80) < 10^-5

where both sums start at 2049. For t≥exp(8)>2980, log⁴(t)≤t² by monotonicity of log⁴(t)/t² there. Summing n exp(-nt/80) geometrically gives a tail at most

    8 ∫₂₉₈₀^∞ t² exp(-t/80) dt
    = 640 exp(-2980/80)(2980²+160·2980+12800) < 10^-5.

One unit per side more than covers both. All interval claims depend on the implementation and trusted inputs above.

An additional independent test, `python3 -I -B research/proof_labs/session54_endpoints.py`, encloses all 2049 endpoint pairs by integer arithmetic, Machin's identity and repeated squaring. Each rational interval must fit inside the decimal padding. Both meshes use subsets of these endpoints.

## Decision across H1–H6

H1 tests a cyclotomic upper bound for original Sha at 11. With rank four and no rational 11-torsion, a verified exponent zero implies Selmer dimension four by Kummer. A timeout, an unsupported hypothesis, or a positive upper exponent cannot show vanishing. H2 still needs genuine global cochains. H3 requires a higher derivative identity with the correct complex target. H4 and H6 remain parked pending a comparison or projector. H5 now has an upper bound. The decisive falsifier for order four would be an interval excluding zero for L'' itself.

The [PARI comparison](https://github.com/katearline-beep/birchswinnertondyer/actions/runs/51832861723/job/160245506300) matched all 2048 coefficients. The next check is external review of the Mellin normalization. Credible route: verify a complete cyclotomic bound including the period normalization and theorem hypotheses. Speculative route: a higher Gross–Zagier formula forcing the original complex second derivative to vanish. No such map is supplied. No proof of total Sha finiteness, leading coefficient, or general BSD.

### References

- [Milne, Elliptic Curves, IV §4, Mellin transform and Hecke theorem](https://www.pdmi.ras.ru/~lowdimma/BSD/Milne-Ell_curves-2006.pdf)
- [Rank zero and one theorem](https://ravif.web.illinois.edu/exposition/seminar_talks/Kolyvagin%27s%20theorem.pdf)
- [Decimal rounding](https://docs.python.org/3/library/decimal.html)
- [Sage primary bound](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/sha_tate.html)

## Original curve at 11 | C-0053

[Inspected Sage 10.6 run 51832536710, job 160244449666](https://github.com/katearline-beep/birchswinnertondyer/actions/runs/51832536710/job/160244449666) on 3c2ca0bdda715cbf5484c3dbe1719bd3e2793cbd, using the pinned container and proof flags. Reproduce with `sage -python research/proof_labs/session54_sha11.py`. The log reports conductor 234446, root number +1, a₁₁=−6, discriminant 468892, control 389a1 exponent 0, surjectivity True, and **BOUND EXPONENT 0**. The warning about the Cremona table concerns modular symbol runtime. The calculation completed.

The [Sage specification for p_primary_bound](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/sha_tate.html#sage.schemes.elliptic_curves.sha_tate.Sha.p_primary_bound) gives an upper bound 11^e for the order, via Stein–Wuthrich and Kato. Here 11>3, reduction is good ordinary by the discriminant and trace, and Sage reports surjectivity. Accepting that implementation and its theorem inputs, e=0 forces **Sha(E/Q)[11^∞]=0**. Sharpness of a positive bound is unnecessary. By #96, rank is four and there is no rational 11-torsion. The Kummer exact sequence therefore gives **dim over F₁₁ Sel₁₁(E/Q)=4**. This is an indirect bound, without constructing an 11-descent. The rank-two control exercises the same software. It is not an independent verification of Sage's normalization, precision or theorem implementation.

No conclusion about all odd primes, total Sha finiteness, or the complex second derivative follows. Next step is independent review of the Sage 10.6 code path, especially the period and regulator factors. A failure there would withdraw this conditional conclusion without affecting C-0052.
