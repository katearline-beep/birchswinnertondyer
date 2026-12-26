# Session 58 | From a numerical ratio to a prime-by-prime obstruction

AI-assisted, unreviewed. E/Q is 234446.a1 with coefficients [1,−1,0,−79,289]. Base #100, ccb1b85eff5783744153a388a19475fcc984158e. We use the rank-four arithmetic of C-0051 and the four points of Session 56. Nothing below uses the predicted order of Sha, agreement with the complex leading term, or the December rank-equality paper.

## A finite-layer test that also works at supersingular primes

Let p≥5 be good with surjective residual representation. First assume a_p≠1 mod p. At supersingular p, Hasse gives a_p=0. Let Q_n denote the degree pⁿ cyclotomic layer and R_n=Z_p[Gal(Q_n/Q)], T=γ−1 for γ represented by 1+p. Let θ_n be the **raw** Mazur–Tate element using the real plus symbol. [Kim–Kurihara, Thm. 1.14 and §1.2](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf) gives θ_n in the zeroth Fitting ideal of the dual p-primary Selmer group over Q_n. We need only this inclusion. In particular no equality of Fitting ideals or signed main conjecture is an extra input.

Here is the reduction. The normal subgroup over Q_n fixes no p-torsion: its fixed subspace would be Galois-stable, and the full residual image cannot factor through a cyclic p-group. Thus restriction is injective by inflation-restriction. It preserves the local Selmer conditions. Dually the finite-layer module surjects onto the base dual with trivial action. Since Q_p/Z_p is divisible, the Kummer sequence over Q splits as abelian groups. If the p-primary Sha is finite of order p^s with elementary cyclic exponents e_i, the base dual is Z_p⁴ ⊕ ⨁ Z/p^{e_i}. Its Fitting ideal over R_n is

    (T)⁴ · ∏ (T, p^{e_i}).

Fitting ideals enlarge under quotients. Reduce further into (Z/pⁿ)[T]/(T⁵). This map exists because pⁿ divides binom(pⁿ,k) for 1≤k≤4. It follows that

    [T⁴] θ_n is zero modulo p^min(s,n).

If Sha has an infinite p-primary component the base dual has an additional free Z_p summand (Selmer is cofinitely generated), so the fourth coefficient must vanish modulo pⁿ. Therefore a coefficient with valuation v<n proves finiteness and s≤v. The Cassels pairing forces s even whenever this primary part is finite, by its alternating, nondegenerate pairing on the nondivisible quotient. See [Poonen–Stoll, introduction](https://klein.mit.edu/~poonen/papers/sha.pdf). A unit at n=1 or valuation one at n=2 suffices to prove vanishing. This is a necessary divisibility test, not a converse.

In particular, for every eligible p supporting nonzero Sha, the raw fourth coefficient **must vanish mod p² at layer two**. A zero mod p at layer one alone is inconclusive. A generator change to γ² sends the coefficient to 2⁻⁴ times the original after lower terms vanish.

### Hypotheses

The curve is semistable with c₄=3801, Δ=4·117223 and multiplicative types I₂ and I₁. It has no CM. For every p tested in the range 5–97, the [local check](../proof_labs/session58_check.py) counts points at auxiliary primes q in {3,5,11,23} until a_q²−4q is a nonsquare mod p. This excludes an invariant line. At 117223 the Tate parameter has valuation one, so inertia supplies a transvection on E[p] after at most unramified quadratic extension. Two conjugates with different fixed lines generate SL₂ by elementary matrices and the determinant is cyclotomic. Hence the image is GL₂. In fact [Mazur, Theorem 4, as stated in Daniels, Theorem 1.9](https://hdaniels.people.amherst.edu/Serre_Curves.pdf) gives residual surjectivity **for every p≥11** by semistability. Together with 5 and 7 this removes an infinite family of image checks. Good reduction still excludes 117223.

### Ordinary primes, including the anomalous case

For an ordinary p≥5 with surjective residual image let α be the unit root of x²−a_p x+p. The ordinary coefficient is calculated from the same symbols by replacing M(a/p^{n+1}) with

    α^{−(n+1)}(M(a/p^{n+1}) − α⁻¹ M(a/pⁿ)).

Here and in the raw sum, average over ± by dividing the full sum by two. The ordinary expression uses the two real components. Reduction to the above truncated ring retains the leading digit(s) of the cyclotomic series. The ordinary case of [Stein–Wuthrich, Thms. 6.1 and 7.3 and Prop. 7.2](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf) gives ord_T L_p ≥ ord_T F ≥ 4 and F divides L_p integrally for the Selmer characteristic series F. A resolved fourth coefficient forces order four, nondegenerate height and finite p-primary Sha.

For p=5 we cannot invoke the nonanomalous hypothesis. The following index correction avoids that gap. Set d=v_p(#E(F_p)). Project the reduction of E(Q) onto its p-primary part and take the kernel B. Then [E(Q):B] divides p^d. A single integer coprime to p, namely twice the prime-to-p part of #E(F_p), sends B into the formal group and the good components at bad places. The ordinary sigma height formula as in [Session 55](2026-12-25-whole-problem-02.md) shows the pairing normalized by log(1+p) is integral on B. Passing back to E(Q) costs at most 2d in regulator valuation. The Euler factor (1−α⁻¹)² has valuation exactly 2d since (1−α)(1−p/α)=#E(F_p). Rational torsion is trivial and Tamagawa product is two. The leading valuation formula therefore gives

    v_p(#Sha[p^∞]) ≤ v_p([T⁴]L_p).

This proves the same two-digit necessary condition for the **ordinary** coefficient even at anomalous primes. It explains why simply assuming an integral normalized regulator at 5 would be unsafe.


## Reproduction and result

Write a = z^(pⁿ)·(1+p)^j mod p^(n+1) for 1≤z<p and 0≤j<pⁿ. Sum binom(j,4) M(a/p^(n+1)) over these pairs and divide by two for the raw column. Apply the ordinary substitution above before summing for the last column. The Sage plus symbol is used throughout. A p-unit change of period preserves this test. At n=1 the reduction is mod p. At 7 both first residues vanish, so we also compute n=2 mod 49. At 59 only the raw test applies.

p | a_p | raw | ordinary
---|---:|---:|---:
5 | -4 | 1 | 1
7 | -5 | 0 → 21 | 0 → 21
11 | -6 | 6 | 2
13 | -6 | 6 | 11
17 | -6 | 8 | 4
19 | -8 | 7 | 1
23 | -6 | 18 | 12
29 | -6 | 14 | 2
31 | -4 | 27 | 23
37 | -11 | 24 | 32
41 | -9 | 40 | 1
43 | -4 | 12 | 33
47 | -8 | 10 | 31
53 | -10 | 9 | 25
59 | 0 | 22 | —
61 | -7 | 15 | 14
67 | -7 | 43 | 46
71 | -13 | 26 | 22
73 | -8 | 20 | 14
79 | 10 | 53 | 74
83 | -3 | 36 | 4
89 | -6 | 70 | 86
97 | 7 | 85 | 73

The [num](https://github.com/katearline-beep/birchswinnertondyer/actions/runs/51873170868/job/160374941384) and [eclib](https://github.com/katearline-beep/birchswinnertondyer/actions/runs/51873170868/job/160374941739) rows agree, including the lift. They share Sage and the summation code. Both check the four lower terms, denominators, sign symmetry, coverage and generator change. The Python check independently verifies traces, image witnesses, coefficient compatibility and truncation. It does not recompute symbols. It rejects the false lift of a layer-one residue to mod 49, a zero residue, a nonzero lower term and use at 3.

```sh
python3 -I -B research/proof_labs/session58_check.py
sage -python research/proof_labs/session58_ordinary.py num
sage -python research/proof_labs/session58_ordinary.py eclib
gp -q -f -s 512000000 research/proof_labs/session58_fields.gp
# Separate potentially expensive certification
gp -q -f -s 512000000 research/proof_labs/session58_descent.gp
```


## Separate 3-descent

At 3 the trace is −3. Neither ordinary reduction nor the a_p=0 hypothesis applies. Use instead [Schaefer–Stoll, Lemma 4.5, Prop. 6.4 and the explicit 3-descent](https://www.mathe2.uni-bayreuth.de/stoll/papers/p-descent-long.pdf). With z=2y+x, the third division polynomial is 3x⁴−3x³−474x²+3468x−7108. Elimination against z²=4x³−3x²−316x+1156 gives

    27z⁸ + 232605z⁶ − 8440056z⁴ − 219859707664.

The polynomial scaled to 9z is irreducible. It therefore distinguishes all eight nonzero points, and negation sends z to −z. Let K=Q(z), K⁺=Q(z²). The Weil-pairing descent map injects Sel₃ into the minus part of K({3},3): the eight-point set has cardinality prime to three, all Tamagawa factors are prime to three, and evaluation at the negative point inverts the pairing. Thus valuations away from 3 are multiples of three. There is only one prime above 3 in K (e=8, f=1). In the minus part its valuation must be its own negative modulo three, hence zero modulo three too.

The virtual-unit exact sequence now bounds the dimension by the sum of the minus dimensions in units modulo cubes and Cl(K)[3]. The signatures of K and K⁺ are (2,3) and (2,1), with just ±1 roots of unity. Dirichlet gives unit ranks four and two. Taking plus/minus parts is exact since two is invertible modulo three, so the minus unit dimension is two. **Only the upper bound dim Cl(K)[3] ≤ 2 is needed.** No computation of a norm kernel on ideal classes is required.

[PARI field output](https://github.com/katearline-beep/birchswinnertondyer/actions/runs/51872892706/job/160374027369) reports class groups trivial for K⁺ and C₃×C₃ for K, with discriminants −1484053026732 and −6607240158457230919799472. Accepting the octic upper bound gives dim Sel₃≤4. The four rational directions and no torsion give equality by Kummer, hence Sha[3]=0. The degree-eight field alone suffices for the class-group bound.

**Certification boundary.** The [fast calculation](../proof_labs/session58_fields.gp) uses bnfinit, whose general guarantee depends on GRH. The [separate long check](../proof_labs/session58_descent.gp) calls bnfcertify. The latter is required for a PARI-only unconditional certificate here. The [December 11 ERH source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/384.md) reports the relevant Dedekind and Hecke results. This project has not independently replayed them. Retain an explicit class-group dependency unless full certification is available.


## What would close the remaining gap?

Under the above theorem applications and computations, the p-primary parts vanish for all 23 primes from 5 through 97. Include C-0051 at 2 and the octic upper bound at 3. Then any nontrivial **finite** Sha has order at least 101² = 10201 by alternation. Without the octic bound retain 3 as an exception. No bound on the complex ratio can be used to bound Sha without a further theorem.

For every good p≥5, use the ordinary test if ordinary and the raw test if supersingular. Nonzero Sha[p] forces a zero fourth coefficient mod p² at layer two. This reduces the remaining good-prime problem to a uniform sufficient test. It has no converse. Even a zero mod p² could come from other factors. A proof by this route needs uniform nonvanishing or separate arithmetic for the zero set, and a separate treatment of the multiplicative prime 117223. A finite sweep cannot do this.

### LF-026 | Can finiteness yield an effective cutoff?

The [December 19 finiteness manuscript](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex) is an external input under review. Inspect abseed:requests, abseed:main, prop:square, assembly:main and the proof of thm:main. The argument uses classes of order M tending to infinity, an auxiliary prime ℓ with P=log ℓ of scale (log M)^(1/102), and floor(P^100) binary switches. The signed differences of the weighted classes have period bounded below by M/2^floor(P^100). The intended incompatible estimates c(X,F)/P ≤ δ_e ≤ P^−4 require the same tensor model, sufficiently large scales and positive c(X,F). The formal contradiction requires P³ > 1/c(X,F). Finiteness alone supplies no usable numerical value for these thresholds. We do not rely on the manuscript for the finite-prime tests.

**Prime-order simplification.** Assume finiteness for this step. If p divides the order, alternation gives independent u,v in Sha[p] (the pairing on Sha[p] itself may be degenerate). Put h=floor(log₂ p). Use 2^i u and 2^i v for 0≤i<h. In any nonempty signed difference, one coordinate has a highest nonzero bit which dominates all lower bits, with absolute value between 1 and 2^h−1. Hence every such difference has exact period p. This nearly saturates the two-dimensional limit since 2^m distinct subset sums require 2^m≤p². Restriction preserves the construction over a fixed extension of degree prime to p by corestriction. Even one axis suffices when m≤h. This removes the period loss in the combinatorial step only. It does not justify changing the geometric inputs of the manuscript.

**Next decisive test.** Extract effective constants for one fixed model and field and check scale compatibility before any larger sweep. Reject combining estimates for different models or assuming a large-prime threshold from the word “finite”. Even an effective bound proving Sha trivial would leave the exact complex leading term to establish independently.

## Whole-problem review

H1 prioritizes the uniform divisibility obstruction. H2 retains its height analysis. The octic certification is a separate descent target. H3 retains the independent complex comparison of #99–100 and the denominator question. H4 and H6 remain parked. H5 remains diagnostic. No new analytic vanishing, unconditional finiteness or general BSD result is claimed.

### Separate local check at the split multiplicative prime

At p=117223 we have −c₆=232605, a square mod p, and ordₚ(Δ)=1. Inverting j=q⁻¹+744+196884q+… gives q/p ≡ 11537375136 mod p². With logₚ(p)=0 the normalized Tate factor logₚ(q)/logₚ(1+p) is **114055 mod p**, a unit. See [Stein–Wuthrich, Theorem 6.1](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf). This removes one valuation term only. The regulator and split multiplicative exceptional zero require separate treatment.

```python
p = 117223
assert pow(232605,(p-1)//2,p) == 1
u = 4*pow(3801,-3,p*p) % (p*p)
q = p*((u+744*p*u*u) % (p*p))
assert q//p == 11537375136
assert (3801**3*q-4*p*(1+744*q+196884*q*q)) % p**3 == 0
assert pow(q//p,p-1,p*p) == pow(1+p,114055*(p-1),p*p)
```
