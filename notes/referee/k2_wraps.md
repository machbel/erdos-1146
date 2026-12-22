# Referee report on `notes/k2_wraps.md` (K2 at the linear scale)

Independent automated referee, one session, 2026-12-22. I re-derived every item labelled (a) or (a\*) by hand, re-ran `check.py` (all five checks pass, output identical to `out_check.txt`), and wrote my own exact-integer tests (`ref_p.py`, `ref_p2.py`, output in `out_ref_p.txt`). Evertse's Corollary 1 was read on the page image of the PDF (p. 226–227), not only in the OCR text. Not formalised; no human has checked this report.

**Overall verdict: no fatal and no serious mathematical error.** Every (a)/(a\*) statement is correct as stated or after a one-line repair. The problems found are in the *comparison and novelty claims* around Theorem A (items M1–M3 below), not in the theorems.

## 1. Verdict per item

| Item | Verdict | Comment |
|---|---|---|
| Lemma 1.1 | correct | Tested on the full period, j ≤ 16. |
| Lemma 1.2 (window identity, both readings) | correct | The 3-adic reading is consistent as d grows with the end point fixed. |
| Lemma 1.3 | correct | Wording gap only: "at most a of these wraps fall outside I" should read "at most a detected t have their first wrap outside I (they lie in the last a positions)". The inequalities hold: tested for 9 thresholds, all windows of 10 lengths, j ≤ 16. |
| Corollary 1.4 (K2 ⇔ N ⇔ N\*) | correct | Constants change (C′, η′), as stated. |
| Lemma 1.5 (trivial bound, ℓ_j) | correct | (j−1)log₃2 is irrational, so the floor is right. Longest cyclic run = ℓ_j confirmed for j ≤ 16; L_q of the table re-computed independently for j ≤ 20, all equal. |
| Remark 1.6 | correct | |
| Cited theorem (Evertse, Cor. 1) | correct | Quotation matches (9)–(12) on p. 227 exactly; ‖x‖ = max\|x_k\| for K = ℚ by (2), p. 226. Hypotheses c > 0, 0 ≤ d < 1, n ≥ 1. |
| Lemma 2.1 (i)–(iv) | correct | The four-case argument for (ii) is complete. Tested with random *multi-digit* blocks (5978 tuples, all subsums); the authors' check 5 only uses one-digit blocks. Note gcd g can exceed 1 with multi-digit blocks (seen: 221); the lemma only claims g prime to 6, which is what is used. |
| Theorem B | correct | All hypotheses of Evertse's corollary are verified: integers, sum 0, no vanishing proper subsum (Lemma 2.1(ii), which includes singletons, so all x_k ≠ 0), gcd 1 after division by g, S₀ = {2,3}, c = 1, d = δ ∈ (0,1), n = m+1 ≥ 2. The step "x′ ∈ X ⇒ j ≤ J" is right because g is odd and x₁ ≠ 0. The final inequality follows as written (it even has a spare factor 2^{−m}). Ineffective, as stated. |
| Corollary B1 | correct | |
| Corollary B2 | correct | |
| Corollary B3 | correct, minor gap | In the last sentence J′ must be taken as the maximum of J′(q′,C,ε) over q′ ≤ q (the bound is applied to "all of them", i.e. to q′ < q runs). |
| Lemma 3.1 | correct | The ±1/4 step: Σc_n z_{t+n} ≡ k3^t u/4 (mod 1) with 4 ∤ k3^t u, so the distance to ℤ is 1/4 or 1/2. Counting in (2) is right. |
| Lemma 3.2 | correct | v₂(3^{2^v} − 1) = v+2 for v ≥ 1; degree, term count and norm bounds hold in both cases (r ≤ 2, r ≥ 3). |
| Theorem A | correct | Constants 12 and ℓ = ⌊(e+3)log₃2⌋ are right (ℓ+1 ≤ 0.631e+2.9 ≤ 3(e+1)). Tested on all windows, 1062 triples (j,v,T) with T ≥ 2(e+1)2^v not only at the threshold, j ≤ 18. |
| Corollary A1 (constants 32, √T·log₂T/8) | correct | Tested: 156 pairs (j,T), all windows. |
| "Comparison" paragraph (13.1, 0.63, 103, 2.2·10¹⁰) | **minor error + serious omission** | See M1, M2. |
| Proposition 3.3 | correct | Tested with the true c₀ measured at level j₁: 2640 cases. |
| Corollary A2 | correct, minor gap | The case j ≤ j₁ is not treated (it is Corollary V plus Lemma 1.3 directly). For j > j₁: e < 2A holds (needs only 1 < 2A). |
| Proposition 4.1 | correct | Digit claim tested on 599 890 wraps. Constants c, T₁ do not depend on k. |
| Section 5.1, 5.2 items marked (a) | correct | The balanced-ternary certificate of 2^{j−1} was tested (T4). |

## 2. Points that need correction

**M1 (minor, wrong as stated). "Corollary A1 beats the trivial bound when log₂T ≥ 13.1√j."** This is only asymptotic.
- For j ≤ 77, Corollary A1 never beats the trivial bound, for any T: its proportion is at most 1/48, and the trivial proportion is 1/(ℓ_j+1) ≥ 1/48 as long as ℓ_j + 1 ≤ 48, i.e. j ≤ 77.
- At log₂T = 13.1√j exactly, A1 loses for 158 values of j, the largest being 375 (`ref_p2.py`), because ℓ_j + 1 can be as small as 0.631j − 0.63 while 108j²/λ² = 0.6293j.
- Fix: "for j ≥ 78 and log₂T ≥ 13.5√j" (checked for 78 ≤ j < 200 000, including the −1), or "13.1" with "for large j". √(108/log₃2) = 13.083, so the constant itself is right in the limit.
- The report's own example (j = 20, T = 8192: Theorem A 340, trivial 600) already shows this.

**M2 (serious as a novelty claim, not as mathematics). "For every T < exp(2.2·10¹⁰), Corollary A1 is the only non-trivial bound I know."** `notes/beyond_loglog.md`, Corollary K, gives a positive proportion (T/5 at threshold 1/8, hence ≥ T/10 − 1 wraps) for all j ≤ (R/2)log₃T once T ≥ 70^{2^R}, with no lower limit on T other than that. So below T₀ there is a known bound, and it is stronger than A1 in its range j ≲ log T · log log T. A1 is new only for j above that range. The same correction applies to summary item 4.

**M3 (remark on the method). Theorem A is the pointwise form of a known device.** The step "difference along a stride 2^v, which lowers the level by v+2" is exactly the p-adically chosen stride of Lemma K of `beyond_loglog.md` (van der Corput differencing for Korobov-type sums; the note attributes the method to Korobov and Vandehey, arXiv:1606.07911). Theorem A replaces the L² differencing by an exact linear relation and a union bound. What it adds is a non-trivial (decaying) proportion in the range log T·log log T ≪ j ≪ (log T)², where exponential-sum bounds give nothing below T₀. I did not find Theorem A in the literature, but I would not call the method new.

**M4 (minor). "Corollary V gives T/5".** That is the count at threshold 1/8; in wraps it is ≥ (T/5 − 1)/2 by Lemma 1.3. Harmless.

**M5 (minor). Section 5.5, "T ≥ 2^{c√j}".** Theorem A holds for all T with j ≤ √T·log₂T/8; 2^{c√j} is where it beats the trivial bound.

## 3. Are Theorems A and B known?

Quick search only (two web searches and the files already in the scratch folder). Not exhaustive.

- **Theorem B.** Results of this type for *one* number are classical: Senge–Straus (1973) and Stewart (1980) for the number of non-zero digits of a^n in base b; Blecksmith–Filaseta–Nicol, *A result on the digits of a^n*, Acta Arith. 64 (1993), for the number of digit blocks; Barat–Tichy–Tijdeman (1999) for a quantitative block bound; Bugeaud–Kaneko (arXiv:1704.00432) and Bugeaud (arXiv:1609.07926; and a 2026 note on the binary representation of powers of 3) with the Subspace Theorem. I found no statement uniform in the numerator k, i.e. Theorem B verbatim. It is a direct corollary of Evertse's Corollary 1, and specialists would regard it as routine. The public log quoted in `notes/k2_conditional.md` (GitHub "solved-conjectures", `subspace.md`) announces a bound on "the sum of the sides of triangles meeting one vertical line" from the same theorem; that is the same idea as Corollary B3, so "first improvement on the trivial bound at T = Cj" should be qualified.
- **Theorem A.** Not found. See M3.

## 4. Summary

- Section 1 (balanced ternary form of K2): correct.
- Theorem B and Corollaries B1–B3: correct, given Evertse's Corollary 1, whose quotation and hypotheses check out. Ineffective.
- Theorem A, Corollary A1, Proposition 3.3, Corollary A2: correct. The constants 12, 32, √T log₂T/8, 103 and 2.2·10¹⁰ are right. The constant 13.1 is right only for large j (M1).
- Proposition 4.1: correct.
- The claim that A1 is the only non-trivial bound below exp(2.2·10¹⁰) is false against this repository itself (M2).
- Nothing here proves K2, as the report says.

## 5. Files in this folder

| File | Purpose |
|---|---|
| `ref_p.py`, `out_ref_p.txt` | my tests T1–T7 (Lemmas 1.3, 1.5, 2.1 with multi-digit blocks, Theorem A, Corollary A1, Proposition 3.3, Proposition 4.1) |
| `ref_p2.py` | the 13.1 comparison and an independent recomputation of L_q for j ≤ 20 |
| `pdftext.py` | text extraction used to locate the pages of the Evertse PDF |
