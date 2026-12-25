# Session 56 | Four points and the complex second derivative

**Conditional result for 234446.a1 over Q.** The December 19 paper supplies a proposed direct implication from rational points to complex vanishing. Accept just its forward inequality. Four independent points below give exact L''(E,1)=0. With the Session 54 Mellin assumptions and the refined bound below, both ranks are four and

    8.815 < L⁽⁴⁾(E,1)/24 < 9.073.

AI-assisted application of external work, unreviewed. Neither a new general proof nor a claim of independent formal verification. The leading-coefficient identity in BSD remains separate.

## 1. A checkable algebraic input

Take y²+xy=x³−x²−79x+289, with discriminant 468892. The four columns below correspond to P₁=(−10,7), P₂=(−9,19), P₃=(−7,25), P₄=(0,17). These labels are local to this note. Write F(x)=4x³−3x²−316x+1156=(2y+x)² on E. A nontrivial rational point of order two would give a root of F. The rational root theorem makes its denominator prime to 3, yet F has no root mod 3. Thus the rational torsion subgroup has odd order.

For each good q, reduce to E(F_q) and project to E(F_q)/2E(F_q). The table records 1 for a point outside the subgroup of doubles.

| q | unique root of F mod q | group order | P₁ | P₂ | P₃ | P₄ |
|---|---|---|---|---|---|---|
| 47 | 22 | 56 | 1 | 0 | 0 | 0 |
| 5 | 4 | 10 | 0 | 1 | 0 | 0 |
| 11 | 8 | 18 | 0 | 0 | 1 | 0 |
| 13 | 7 | 20 | 0 | 0 | 0 | 1 |

The [finite test](../proof_labs/session56_four_points.py) enumerates every point and every double in the original coordinates. The image has index two in each case, so these are homomorphisms to F₂. It also compares each entry with the nonsquare test for x−root. Only the enumeration is needed. Every odd-order torsion point is a double. A relation modulo torsion therefore has four even coefficients by the identity matrix. Halving the coefficients still gives a relation modulo torsion, so infinite descent forces all four to be zero.

The initial candidate q=29 has three roots 1,16,20 and subgroup index four. The binary membership argument would fail there. The script rejects it, a repeated column, a perturbed point and an incorrect root. No rank database, Selmer descent or choice of saturated basis enters this lower bound.

## 2. Exact external dependency

Source snapshot [openai/math, Dec 19 edition](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/history.md), commit 25d68c071b4859f800ddbe07a3d51f37830104d2. See [manuscript source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex), label `thm:rank-upper` (Vanishing from points), and its proof after the mean estimates. Its L is the Hasse–Weil Euler product continued from Re(s)>3/2, centered at 1. For m independent rational points modulo torsion it asserts vanishing of the Taylor coefficients of degrees below m. In particular, **three** columns already suffice for L''(1)=2! c₂=0. Four remove any need to invoke parity for the fourth-order lower bound. No twist product or identification of cyclotomic and complex orders enters this deduction.

The paper bounds algebraic rank by the limiting infimum of a score over layouts, bounds this by its averaged limit, and identifies that limit with analytic rank. The uniform score lower bound (`thm:score`), mean reduction (`mean:reduce`), and analytic estimates including the [symmetric powers companion](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf) are substantive external dependencies. This audit checked the implication and its target, not those proofs in full. The converse direction in Part II is unnecessary here.

The [Lean statement](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/EllipticRank/Statement.lean) uses the integer module rank of the rational point group and analytic order of an entire continuation of the actual Euler product. [EllipticRank.upper](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/EllipticRank.lean) invokes the arithmetic argument and modularity. The [full comparator solution](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/WeakBSD.lean) invokes RADCOM.main. The placeholder in the challenge file is a target, not that solution. The [scope guide](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md) reports formalization. No local Lean toolchain was installed and this review did not replay the transitive imports or comparator. Accepting the external forward result is explicit. Withhold it and the fourth derivative alone still permits order two.

Separately the [finiteness paper](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), label `thm:main`, applies to this elliptic curve as an abelian variety over Q. Its [elliptic comparator solution](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/ShaFiniteness/Comparator.lean) targets finiteness. Accepting that separate result gives finite Sha, without determining its order. Neither this application nor the earlier 2- and 11-primary computations is needed as an input to our four-point calculation.

## 3. Leading coefficient and normalization

The [refined calculation](../proof_labs/session56_leading.py) repeats the [signed Mellin enclosure](2026-12-25-whole-problem.md) with step 1/1024, all 8,193 nodes checked against rational exponential bounds, and the same two tail allowances. It gives 16304 ≤ Λ⁽⁴⁾(1) ≤ 16779. Here Λ(s)=(√234446/(2π))ˢ Γ(s)L(E,s). The multiplier is analytic and nonzero at 1, so order cannot exceed four. The forward inequality and the points force equality of both ranks with four. Only now do the lower derivative terms in the product rule disappear. Multiplication by 2π/(24√234446) gives the outward thousandths above, using rational bounds for π and the square root. This is a Taylor coefficient, not a proof of the BSD formula.

Run from the repository root:

```sh
python3 -I -B research/proof_labs/session56_four_points.py
python3 -I -B research/proof_labs/session56_leading.py
```

## 4. Whole-problem review WPR-2026-12-25-03

C-0001 through C-0053 retain their existing evidence classes. C-0054 is conditional. The project's proof flags stay false pending review. H1 and H2 address Selmer and height information. H3's proposed third derivative comparison can be bypassed for this conditional rank application. H4 and H6 still lack independently established comparisons. H5 supplies the upper bound and coefficient interval. No new unconditional general BSD implication is asserted.

Next priority is to independently replay the precise forward theorem and check its hypotheses. For the refined formula, certify a saturated Mordell–Weil basis, Néron period including both real components, regulator and local factors. Compare their product with the interval. Even a unique integer candidate for #Sha under the predicted formula cannot prove the identity. Reject any inference of trivial Sha from finiteness or of the leading coefficient formula from rank equality alone.
