# Referee report on `notes/cyclic_reformulation.md` (claims labelled (a) and (a\*))

Referee: one automated referee, adversarial reading, 2026-12-22. Every proof listed below was re-derived line by line. Numerical tests are in `referee/ref_checks.py` (log: `ref_checks.log`); the author's `checks.py` was re-run (log: `checks_rerun.log`). Nothing is formalised and no human has checked this report.

## Verdict in one paragraph

**No fatal and no serious error was found.** Theorem O1 (both directions, the single-α form and the safe-set form), Lemma O2, Corollary O2′, the re-derivation of Ruzsa's lemma, Theorem O6, Proposition O7 (all constants), Corollaries O4a and O4b, Propositions O5 and O5′, and the period-24 fact are correct. Theorem 2 of the note is used exactly as stated, and I also re-derived its proof. There is **one false statement of minor weight**: Proposition O4(2) is off by one in an equality case (concrete counterexample below); the fix is one symbol and nothing downstream changes. The other remarks are presentation gaps.

## Verdict per item

| Item | Verdict | Remark |
|---|---|---|
| Lemma O2 (1)–(3) | correct | degenerate case ε = 0, see M1 |
| Corollary O2′ | correct | step count and the constants 2^J re-derived |
| Theorem O1, 2 ⇔ 3 and the statement on g | correct, minor gap | M2 (target must be shifted upward before trimming), M3 (δ = 1/2 with odd q) |
| Theorem O1, 4 ⇒ 1 (non-essential direction) | **correct** | density exactly α; conventions checked, see below |
| Theorem O1, 1 ⇒ 2 (converse direction) | **correct** | every inequality re-derived; constant 6K is right (9K for 3^j) |
| Theorem O1, "single α" and "σ(A)=1/2 only" corollaries | correct | follow from 1 ⇒ 2 ⇒ 4 ⇒ 1 for every α |
| Use of Theorem 2 of the note | correct, used as stated | Φ_α(q_j) is bounded with the note's own S_N(A), including the term T_N |
| Remark "γ(q;δ) > 0", "inf over all q" | correct | |
| Safe-set form | correct | confirmed by brute force for q = 8, 16 |
| Remark on q = 2^i 3^j generators | correct | not used |
| Ruzsa's expansion lemma (Section 3.1) | correct | needs r(0) ≠ 0, X ≠ ∅ (implicit) |
| Theorem O6 | correct | checked for all subsets of Z/16 |
| Proposition O7 (1) | correct | both constants (1/8 and 1/2) right |
| Proposition O7 (2) | correct | Hahn–Banach argument is sound; η_C > 0 argument right |
| Proposition O7 (3) | correct but redundant | M4: it already follows from item 1 |
| Section 3.4, values at 2^64 "(a) given the certificate" | correct | 0.6314 is the value stated in this repository (README, Section 8⁗⁗′) |
| Proposition O4 (1) | correct | |
| Proposition O4 (2) | **wrong as stated (minor)** | W1: off by one; replace ⌈(1−2δ)/c⌉ by ⌊(1−2δ)/c⌋+1 |
| Digit-change Lemma (Section 4.1) | correct | |
| Corollary O4a (1), (2), (3) | correct | not affected by W1 |
| Corollary O4b | correct after W1 | R becomes ⌊(1−2δ)/c⌋+1 |
| Section 4.2, "B_r + G_q = B_{r+1}" | minor slip | M5 |
| Proposition O5 | correct | |
| Proposition O5′ | correct | all numerical constants (17/64, 4/7, 2η, 3√ε) re-derived |
| "\|H mod 2^j\| = 2^{j−1}+2" and the pigeonhole remark | correct | |
| Period-24 fact (Section 6.1) | correct | verified for every admissible class c |
| "{2^a} is not an essential component" | correct (a\*); also provable inside the report | M6 |
| Section 6.3, two bullets labelled (a) | not proved in the text | M7 |

## The points the request singled out

### 1. Direction "liminf g(2^k) = 0 ⇒ not essential" (4 ⇒ 1)

Checked step by step.

- **Density change.** Corollary O2′ with target τ_j = α + 2^J ε_j gives Y_j with |Y_j|/q_j ∈ [α, α + 2^{J+1} ε_j] and boundary ≤ 2^J ε_j q_j. This is right, and it is the correct way to get |Y_j| ≥ α q_j (the lower bound is needed by the cycle lemma).
- **Cycle lemma.** Correct. P(0) = 0 ≤ P(q), so the minimum of P over [0,q] is attained at some u ≤ q−1; both cases n ≤ q−u and n > q−u are right. Result: A ⊆ [1,q] with A(n) ≥ αn for **every** 1 ≤ n ≤ q, including n = 1 (so 1 ∈ A whenever α > 0). No small-n problem.
- **Sumset.** The map n ↦ n+u mod q is injective on [1,q], and it sends (A ∪ (A+T_q)) ∩ [1,q] into Y ∪ ∂Y. The elements of T_q themselves (the effect of adjoining 0) are added separately. So |S_q(A)| ≤ |Y| + |∂Y| + |T_q| with exactly the S_q of the note. Φ_α(q_j) → 0 follows because |T_q| = O(log² q).
- **Gluing (Theorem 2 of the note).** Hypothesis needed: liminf_N Φ_α(N) = 0 over arbitrary integers N; that is what is supplied. I re-derived the note's proof: B_j is prefix-α for all n; |E_j| ≤ 3N_{j−1}; A ∩ [1,N_j] = B_j; (A+H) ∩ [1,N_j] = S_{N_j}(B_j) with the README's convention (ℕ = {1,2,…}, σ(X) = inf_{n≥1} X(n)/n, 0 adjoined to both summands and removed from the sum). Conclusion α ≤ σ(A) ≤ σ(A+H) ≤ α, so both densities are **exactly** α. The prefix condition inside one scale and the full interval (N_{j−1}, n_0] between scales take care of all small and intermediate n.
- Numerical test (`ref_checks.py`, part B): Lemma O2, the cycle lemma and the bound on |S_q(A)| hold on 150 random sets for q ∈ {64, 243, 500, 1024, 1536}.

Verdict: **correct.**

### 2. Converse direction (1 ⇒ 2)

- Lemma 1 of the README gives N → ∞ with ε = S(N)/N − α → 0 and m_h(N) ≤ 2εN for h ∈ T_N. Correct use.
- Window: the windows u = iq, i ≤ ⌊N/q⌋−2, cover [1, N−2q]; the chain (1−δ)(1−2/K) ≥ 1−3δ ≥ α+δ ≥ α+ε holds because K ≥ 1/δ and 4δ ≤ 1−α. The discrete continuity argument gives β(u) ∈ [δ, 1−δ] once 1/q ≤ 1−2δ.
- Boundary: each boundary residue r is witnessed either by an element of S∖A in (u, u+2q) with residue r, or by an element of E in (u, u+q] with residue r; distinct residues give distinct witnesses, so |∂X| ≤ (S(N)−A(N)) + |E| ≤ εN + m_q(N) ≤ 3εN ≤ 6Kεq. Here q = 2^k ∈ T_N is used, correctly. The generator h = q contributes nothing.
- Numerical test (part C): the inequality |∂X| ≤ |(S∖A)∩[1,N]| + |E| holds on 200 random (A, N, q, u), q a power of 2 or 3.

Verdict: **correct.**

### 3. Re-derivation of Ruzsa's lemma

φ̂(t) = r(−t) f̂(t), Parseval, Σ_{t≠0}|f̂|² = m|X| − |X|², Cauchy–Schwarz on the support X+G: all correct, and the final expression is exactly the lemma as quoted. In Theorem O6 the step to (1−η²)|X|(q−|X|)/q uses |X| + η²(q−|X|) ≤ q, which needs η ≤ 1 (true: a = δ_0 gives p ≡ 1). The minimum defining η_C is attained (the map a ↦ p_a restricted to Σa = 1 is injective). Brute force over all 65534 proper subsets of Z/16 with η_C(16) ≤ 0.2625: the inequality holds with margin 0.127 (part A).

Verdict: **correct.**

### 4. Constants in Proposition O7

- Item 1, lower bound: |μ̂′|² = (1 + 2Re μ̂ + |μ̂|²)/4 ≤ (2 + 2Re μ̂)/4 = 1 − F/4. Right; √(1−λ/4) ≤ 1−λ/8. Constant 1/8 right.
- Item 1, upper bound: Σ_t ν_t Re μ̂(t) ≥ 1−λ/2. Right. Constant 1/2 right.
- Item 2: Parseval bound η² ≥ 1/|G_q^0| − 1/q > 0; the functional has norm 1/η_C on the image; complex Hahn–Banach in (ℂ^{q−1}, ‖·‖_∞) gives ν′ with ℓ¹ norm 1/η_C. Right.
- Item 3: ½F_π(h) ≤ √(2ε)·√(F_π(h)) gives F_π(h) ≤ 8ε. Right. (For |G_q^0| = q the claim is trivial.)
- `checks.py` confirms the inequalities for k ≤ 9; they are far from tight there.

Verdict: **correct.**

## The one wrong statement

**W1. Proposition O4(2) (minor).** The proof shows P(F ≤ r_i) ≥ δ + ic and concludes P(F ≤ r_i) > 1−δ for some i ≤ ⌈(1−2δ)/c⌉. With i = ⌈(1−2δ)/c⌉ one only gets ≥ 1−δ, not >.

- *Counterexample.* q = 16, δ = 1/2, X an optimal half set (g(16) = 1/2 exactly, by exhaustive search), F = 1_{ℤ/16∖X}, L = 1. Then γ(16;1/2) = 1/2 = c, Q_δ = 0, Q⁺_{1−δ} = 1, and the claimed bound is L⌈0/c⌉ = 0 (`ref_checks.py`, part G). The same happens for every even q with δ = 1/2, and can happen for δ < 1/2 whenever (1−2δ)/c is an integer and all the inequalities are equalities.
- *Fix.* Replace ⌈(1−2δ)/c⌉ by ⌊(1−2δ)/c⌋ + 1. Proof: if i\* is the first index with P(F ≤ r_{i\*}) > 1−δ, then δ + (i\*−1)c ≤ 1−δ.
- *Consequences.* None. Corollary O4a(2) uses only "≤ 1/(2γ) + 1", which the corrected bound also satisfies. Corollary O4b holds with R = ⌊(1−2δ)/c⌋ + 1.

## Minor remarks

- **M1 (Lemma O2, items 2 and 3).** If ε = 0 the intervals (τ−ε, τ] and [τ, τ+ε) are empty. This happens only for X = ∅ or X = ℤ/q. Write the intervals closed, or assume 0 < β < 1.
- **M2 (Theorem O1, 2 ⇒ 3 and the sentence on g).** The trimming argument needs a set of density in [1/2, 1/2+η]. Corollary O2′ with target 1/2 may return a set of density below 1/2, and **adding** points is not cheap (each added point can add |G_q| boundary points). The fix is the device the report itself uses in 4 ⇒ 1: apply Corollary O2′ with target 1/2 + 2^J ε. One sentence should say so.
- **M3.** For q = 3^j and δ = 1/2 no set has δq ≤ |X| ≤ (1−δ)q, so γ(3^j; 1/2) is a minimum over the empty set. For the 3^j version state item 3 for δ < 1/2, or with g.
- **M4 (Proposition O7(3)).** λ_cyc ≤ 8(1−η_C) follows at once from item 1: λ_cyc ≤ 8(1−η_+) ≤ 8(1−η_C). The dual measure of item 2 is not needed for it. Item 2 is still of interest for Section 6.3. The report half-says this ("both are lower bounds for 1−η_C"); it should say that item 3 is not a new inequality.
- **M5 (Section 4.2).** "B_r + G_q = B_{r+1}" is false for r = 0 when q ∉ H (0 ∉ G_q, so 0 ∉ B_0 + G_q). The statement that is used, ∂B_r = {ℓ_q = r+1}, is correct. Also, "the mean of ℓ_q tends to infinity like log q / log log q": only the lower bound is justified by the counting argument given.
- **M6 ({2^a} is not essential).** As an (a\*) statement from Ruzsa's counting theorem it is correct, with the caveat the report already states (the theorem was read only as a statement in lecture notes). The sentence "Section 4 gives explicit sets" needs a bridge: the explicit sets of Corollary O4a(1) live in ℤ/2^k, and to get a set A ⊆ ℕ one needs 4 ⇒ 1 of Theorem O1 for the generator set {2^a}. I checked that the proof of 4 ⇒ 1 (Lemma O2, Corollary O2′, cycle lemma) and the proof of Theorem 2 of the note use only 1 ∈ H and |T_N| = o(N), so they apply verbatim. With that sentence added, the non-essentiality of {2^a} is proved in full inside the report and the note, label (a), with explicit sets and without the cited theorem.
- **M7 (Section 6.3).** Two bullets under the heading (a) have no proof in the text: "each fibre is on average a union of few arcs" (not a precise statement) and "X is not … a union of boundedly many arcs". The second is plausible (it should follow from Proposition O5 with 2^m larger than four times the number of arcs) but is not written. "Not periodic with a bounded period" does follow from the pigeonhole remark of Section 5, for k large enough that 2^a3^b < 2^k covers H mod 2^j. Either prove the two bullets or label them (c).
- **M8 (`checks.py`).** It passes (`ALL CHECKS PASSED`, 7 s). Two descriptions are slightly generous: for the generators 2^a3^b the digit-change check is exhaustive only for k ≤ 10 (for k = 11, 12, 13 it samples every seventh x); and the third assertion of the Proposition O7 check uses the LP lower end for η_C, so it tests a weaker inequality than the one printed. Neither matters, since the lemma has a complete proof and the O7 inequalities hold with a factor of about 4 to spare.
- **M9 (Proposition O5′).** Correct, but its hypothesis 128mε ≤ 1 needs ε ≤ 1/128, while every set found for H has ε ≥ 0.44. So it could not be tested on real data; I checked the proof only by hand. Proposition O5 was tested on seven families of sets for k = 8, 10, 12 and all m (part D).

## Numerical work done

| Test (`ref_checks.py`) | Result |
|---|---|
| A. exact g(8) = g(16) = 1/2 by exhaustive search; safe-set formula gives the same; Theorem O6 for all subsets of ℤ/16 | pass |
| B. Lemma O2 (1)–(3), cycle lemma, \|S_q(A)\| ≤ \|Y\|+\|∂Y\|+\|T_q\| on random sets | pass |
| C. boundary inequality of 1 ⇒ 2 on 200 random instances | pass |
| D. Proposition O5 | pass |
| E. Corollary O4a(1) for k = 8, 12, 16, 20 | pass (boundary 0.43, 0.38, 0.35, 0.32 against bounds 0.60, 0.48, 0.41, 0.37) |
| F. period-24 fact for all 13 admissible classes c | pass |
| G. Proposition O4(2) at δ = 1/2 | **fails as stated** (see W1) |
| `checks.py` (author's) | pass |

## Summary

- Fatal: none. Serious: none.
- Wrong but minor: Proposition O4(2), off by one in an equality case; fix ⌊(1−2δ)/c⌋+1; no consequence.
- Presentation gaps: M1–M3 (edge cases in Lemma O2 and Theorem O1), M6 (one bridging sentence for {2^a}), M7 (two unproved bullets under an (a) heading).
- The main new statement, **Theorem O1 (H is essential ⇔ liminf_k g(2^k) > 0, also for 3^j, also in the single-density form σ(A) = 1/2, and the safe-set form), is correct given Theorem 2 of the note**, which is used exactly as stated and whose proof I also found correct. Theorem O6 and Proposition O7 are correct with the stated constants.
- Limits of this review: one automated referee; the certified value λ(2^64,1) ≥ 0.6314 was taken from this repository and not re-verified; the cited theorems of Ruzsa were not read; Sections labelled (c) and (d) were not refereed.
