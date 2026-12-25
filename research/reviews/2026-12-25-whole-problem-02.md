# Session 55 | Does the 11-primary bound survive a different computation?

AI-assisted audit of C-0053, base #97 at c5a5012048d5d7a47306f3fe871c0e3a75fbf54a. No human review or novelty claim. The curve throughout is the original E/Q = [1,−1,0,−79,289]. The symbol T refers to the cyclotomic variable for γ=1+11. This is distinct from the complex variable s and from the anticyclotomic tower.

## Hypotheses checked without the Sage image test

Run `python3 -I -B research/proof_labs/session55_local.py`. The model has c4=3801 and Δ=468892=4·117223 with gcd 1. Trial division checks primality of 117223. Hence it is minimal and semistable with types I₂ and I₁, Tamagawa factors 2 and 1, and squarefree conductor 234446. Multiplicative reduction excludes CM. Direct counts at 3 and 11 give 7 and 18 points. Thus a₃=−3 and a₁₁=−6, so 11 is good ordinary and nonanomalous. Reduction at 3 excludes rational 11-torsion.

Frobenius at 3 has discriminant 9−12=−3, nonsquare modulo 11. This rules out a stable line over F₁₁. At 117223, pass to the unramified splitting extension if necessary. The Tate parameter has valuation one. Its eleventh root gives ramification degree 11 while the eleventh roots of unity are unramified. Thus inertia contains a transvection on E[11]. Irreducibility gives a conjugate with a different fixed line. In a basis along those two lines their powers give all upper and lower elementary matrices over the prime field, generating SL₂. The determinant is cyclotomic and onto, so the image is GL₂(F₁₁). Stein–Wuthrich Prop. 7.2 gives the 11-adic conclusion.

## Why one unit coefficient is decisive

Write Λ=Z₁₁[[T]], F for the cyclotomic Selmer characteristic series and L for the ordinary 11-adic L-series. Use [Stein–Wuthrich, §§3–7 and 11](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf), with the Néron normalization. By Thm. 6.1 and Kato's Thm. 7.3,

    4 ≤ rank E(Q) ≤ ord_T F ≤ ord_T L,     L = F d, d ∈ Λ.

Only the lower bound of C-0051 is needed. If [T⁴]L is an 11-adic unit, both orders are four and both [T⁴]F and d(0) are units. Consequently (F)=(L)=(T⁴) in Λ. The lower coefficients vanish **exactly by the theorem inequality**, never by lifting a zero residue. Theorem 6.1 now gives finiteness of the 11-primary group and nondegeneracy of the cyclotomic height.

For the leading valuation the Euler multiplier (1−α⁻¹)² is 9 modulo 11 because the ordinary root α is 5 modulo 11. The Tamagawa and torsion factors are units. The normalized regulator is integral for a reason independent of the computed determinant. In the good ordinary sigma-function height formula one can take n=lcm(18,2)=18 to put nP in the formal group at 11 and the identity components at both bad primes. The height is −2/n² times the 11-adic logarithm of the sigma-to-denominator ratio. This logarithm lies in 11 Z₁₁. Polarization divides at most by a unit, and log(12) has valuation one. Every entry of the pairing divided by log(12) is therefore integral, on a full Mordell–Weil basis as well. See [Sage 10.6 padics.py](https://github.com/sagemath/sage/blob/10.6/src/sage/schemes/elliptic_curves/padics.py) and Stein–Wuthrich §4 for the height convention.

Thus 0=v₁₁([T⁴]F)=v₁₁(Reg_γ)+v₁₁(#Sha[11^∞]), a sum of nonnegative integers. Both vanish. This argument needs neither a numerical regulator determinant nor a claim of saturation for a chosen point basis. Kummer then gives dim Sel₁₁=4.

## Independent finite calculation

The [moment script](../proof_labs/session55_moments.py) uses Sage's numerical plus symbols, bypassing the eclib symbol engine and the Sage p-adic series, regulator and Sha methods. [Sage documents](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/mod_sym_num.html) rational reconstruction and the optimal Manin constant assumption. [Česnavičius](https://arxiv.org/abs/1703.02951) covers the optimal curve at this squarefree conductor. Comparison with any isogenous model changes the period by an 11-unit since irreducibility excludes a rational cyclic 11-isogeny. The two implementations still share Sage infrastructure and mathematical conventions.

For n=2,3 let a=ζ·12ʲ mod 11ⁿ, with ζ running through the ten Teichmüller representatives and 0≤j<11^(n−1). For plus symbols M normalized by the least real period, the coefficient of Tᵏ modulo 11 is

    Σ binom(j,k) · (M(a/11ⁿ) − α⁻¹ M(a/11^(n−1))) / (2 αⁿ).

The factor 2 counts real components since Δ>0. The plus symbols are integral at 11 by the unitary cusp denominator bound and irreducibility. In the finite group ring the relation (1+T)^(11^(n−1))−1 reduces to T^(11^(n−1)) modulo 11, so k≤4 survives intact already for n=2. Changing γ to γ² gives T_new=2T+T², so the new fourth coefficient multiplied by 16 must equal the old one when lower residues vanish. A zero vector and one with a spurious quadratic term must fail the test.

[The batched check](https://github.com/katearline-beep/birchswinnertondyer/actions/runs/51843126560/job/160278272793) at b6447fe9d771c47d9e61e2ab99898d1e2d72a79b reconstructed 10, 110 and 1210 symbols at denominators 11, 121 and 1331. Both rows are (0,0,0,0,2). For γ² the first layer gives (0,0,0,0,7), and 16·7 ≡ 2 mod 11. This uses Sage's all_values_for_one_denominator with the plus sign. It checks completeness and reflection symmetry. Earlier ae1be9e attempted one integration per cusp. Only the batched run is used as evidence here. The reconstruction relies on the Sage numerical implementation, including its rounding. These are two algorithms, not two independent human reviews.

## Observed Sage 10.6 path

The [trace job](https://github.com/katearline-beep/birchswinnertondyer/actions/runs/51841908660/job/160274402897) on ae1be9efe1acb764d62a81c4f860adad6b682e5c observed function returns. No Sage method was replaced. Source digests calculated inside the container matched the text fetched from the 10.6 tag.

| File and audited functions | SHA-256 |
|---|---|
| [sha_tate.py](https://github.com/sagemath/sage/blob/10.6/src/sage/schemes/elliptic_curves/sha_tate.py) an_padic, p_primary_bound | 25239c6c76a997736906a4b9cd127c7fa1f3dd0051ab854f11ec783d59386c76 |
| [padics.py](https://github.com/sagemath/sage/blob/10.6/src/sage/schemes/elliptic_curves/padics.py) padic_regulator, padic_height | 47cf0c7fc0f195429718c047f94f6497c5de843d85fc7017e295c38eb231928c |
| [padic_lseries.py](https://github.com/sagemath/sage/blob/10.6/src/sage/schemes/elliptic_curves/padic_lseries.py) measure, series, precision bounds | 8cc052cea79aef2a58e5f8c8c91c4525f3c4c95175ec9f00c693f3b2ca37b347 |

Sage checks surjectivity and returns the valuation of an_padic. Although the twist search is enabled, D=1. The ordinary branch uses the default eclib plus symbols, divides by the real component count 2, and takes n=2, γ=12, η=0 with five coefficients. The trace reports O(11⁴), O(11), O(11), O(11), 2+O(11). Only the last residue proves nonvanishing.

The determinant begins 5·11⁴+O(11⁵), while log(12)/11 ≡ 1. Thus the algebraic factor excluding Sha reduces to 2·5·9/1 = 90 ≡ 2 modulo 11. The quotient is 1+O(11), so exponent zero is resolved. This matches the trace and the rank-two control 389a1 returned exponent zero. The control uses the same library. The independent integral argument above avoids relying on the determinant digits.

Reproduce under the [pinned workflow](../../.github/workflows/session55.yml) with `sage -python research/proof_labs/session55_audit.py` and `sage -python research/proof_labs/session55_moments.py`.

## WPR-2026-12-25-02 | Decision

This is an audit of C-0053 / EX-026. C-0001 through C-0052 retain the evidence classifications of the preceding review. No new implication for the vanishing of the complex second derivative or general BSD. The conditional gain is the exact cyclotomic ideal (T⁴), hence μ=0 and λ=4, and a derivation of C-0053 avoiding dependence on Sage's numerical regulator. No claim that the characteristic ideal determines the entire module.

H1 now has a conditional original 11-primary bound. H2 still needs genuine global lifts. H3 requires an identity targeting the original complex derivative. H4 and H6 remain parked without such a map. H5 leaves orders 2 and 4. Neither total Sha finiteness nor the full leading coefficient follows. The safe next check is external review of the symbol normalization and theorem hypotheses. A credible next research test is an explicit theorem audit for a higher Gross–Zagier comparison. A conjectural identification of analytic and cyclotomic orders would settle the rank question here, but assuming it is circular unless independently established. Reject any proposed comparison giving only a p-adic order.
