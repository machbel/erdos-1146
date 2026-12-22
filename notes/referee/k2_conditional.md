# Referee report on `notes/k2_conditional.md` (K2, K3, B and abc-type conjectures)

Independent automated referee, one session, 2026-12-22. I re-derived every item labelled (a) or (cond) by hand, re-ran `runs_check.py`, `q7_check.py`, `barrier_check.py` (all pass, same counts as in the report) and `depth_pairs.py 10 18 4` (9 rows, identical to the authors' file), and wrote my own exact tests (`ref_q.py`, output in `out_ref_q.txt`). The three conjectures were compared with the text of the two source PDFs in the scratch folder. Not formalised; no human has checked this report.

**Overall verdict: no fatal and no serious error.** All (a) and (cond) statements are correct as stated, with two minor edge cases and a few remarks on interpretation.

## 1. Conjecture statements

| Conjecture | Verdict | Comment |
|---|---|---|
| abc (Waldschmidt, Conj. 2.1) | quoted correctly | Positive, relatively prime, a + b = c, c < κ(ε)R(abc)^{1+ε}. |
| Lang–Waldschmidt (Conj. 2.5) | quoted correctly | Lower bound C(ε)^m·B / (∏\|b_i\|·∏\|a_i\|)^{1+ε}, B = max\|b_i\|, nonzero integers a_i, b_i. |
| n-conjecture (Hölzl–Kleine–Stephan, Conj. 2) | quoted correctly | Sum 0, no vanishing proper subsum, gcd 1, limsup of quality = 2n − 5; lower bound ≥ 2n − 5 is a theorem of Browkin–Brzeziński as quoted there. The working form "max ≤ κ_n(ε)·R^{2n−5+ε} for all tuples" is equivalent to limsup ≤ 2n − 5 (finitely many exceptions go into κ_n). |

## 2. Verdict per item

| Item | Verdict | Comment |
|---|---|---|
| Lemma Q1 (1)–(3) | correct | Tested on 3618 orbits, both pairs (p,q), including τ = 1/(p+1). |
| Lemma Q2 | correct, minor edge case | ρ_j = ⌈log_p(τq^j)⌉ can be ≤ −1 at small levels (e.g. K2, τ = 1/27, j = 2, 3; K3, τ = 1/9, j = 1), and then ⌊T/(ρ_j+1)⌋ is undefined or meaningless. Fix: ρ_j := max(0, ⌈log_p(τq^j)⌉); at those levels every time is bad. |
| Proposition Q4 (cond: abc) | correct | g is prime to q and divides m; a, b, c are pairwise coprime; R(abc) ≤ 6\|e_s e_{s′} m\|/g. The arithmetic skeleton (integrality of m, m ≠ 0, \|m\| ≤ p^d, coprimality, radical bound) tested on 145 599 pairs. |
| Corollary Q5 (cond: abc) | correct | 2 − 1/(1+ε) ≤ 1+ε is used correctly; c₁ is as stated. In the counting step, "W − b ≤ jℓ + bR" also needs R ≤ jℓ when no run is exceptional; this holds for j ≥ j₀ since R + 1 ≤ ½(1+δ)ℓj ≤ ℓj. The numbers 3.17C − 2 and 1.26C − 2 are right. |
| Lemma Q3 | correct | r is odd, the coefficients lie in {±1, ±2}, m ≤ b+2. Re-tested with my own construction (1650 cases). |
| Proposition Q6 (cond: n-conjecture) | correct | The minimal zero-sum subfamily containing r must contain k3^T (parity, j ≥ 2) and has ≥ 3 terms (uses T ≥ j); g ≤ r; the radical divides 6kr; exponent bookkeeping gives 4n′ − 9 + 3ε. The authors use 2^{j(2E+1)} where 2^{2Ej} would do; harmless. Skeleton tested by enumerating minimal subfamilies. |
| Theorem Q7, part 1 (K2 ⇔ L2) | correct | (L2) ⇒ K2(1/9, 4A, 1/(4A)): the arithmetic b ≥ T/A − j − 2 ≥ T/(4A) needs T ≥ 4A, true. K2 ⇒ (L2): the bound ‖3^t x‖ < 3^{a\*−u+2} and the count (m+1)(s+1) are right; j′ = j − 1 ≥ 1 when K is even. Tested on 15 025 adversarial solutions (K odd or twice odd, r of either sign and parity with \|r\| < 2^{j+1}, exponents a_i above T allowed): worst ratio bad/((m+1)(s+1)) = 0.83. |
| Theorem Q7, part 2 (K3 ⇔ L3) | correct | Same proof; the extra "2" in A comes from m = 0 (T < 2j). 30 339 solutions tested, worst ratio 0.78; forward direction 1139 cases. |
| Remarks after Q7 | not checked as theorems | The sentence "the p-adic Subspace Theorem gives T ≤ (λ+ε)j + O_{m,ε}(1)" is true but not immediate from (L2) as written, because K is unbounded when some a_i ≥ T. One first moves the terms with a_i ≥ T to the left side (K′ ≡ K mod 2^j, so v₂(K′) ≤ 1 and \|K′\| ≤ 2^j + 1) and then passes to a minimal vanishing subsum. The report says it is not re-proved there. |
| Lemma Q8 (1)–(4) | correct | Needs θ > 0 and Y ≥ 1 (implicit from B). Linking: \|3^dδ_b − 2^Eδ_{b′}\| < 3^{d+1}τ ≤ 1 exactly when d ≤ D_τ. Non-interleaving, span and count are right. Tested on 6000 cases with five values of τ (D_τ from 1 to 3), 48 553 links, 3029 cases with ≥ 2 clusters. |
| Proposition Q9 (cond: Lang–Waldschmidt) | correct | 1 + Λ = ξ_{b′}/ξ_b = 2^x3^y w′/w with \|x\|, \|y\| ≤ log₂M; at most four terms; B ≥ 1; the case w = w′ is allowed by the conjecture as quoted (no independence required). The identities were tested on 18 470 pairs. |
| Proposition Q10 (1)–(3) | correct | P = 2uR+1; D is primitive because it has a unique cyclic zero-run of length R+1; Q > P from ord ≤ φ(Q). Tested for 20 moduli (R ≤ 7, u ≤ 6), all windows. |
| "Consequence" of Q10 | correct as a logical statement; weak as evidence | See R2. |

## 3. Remarks

**R1 (minor). Summary item 1** writes the two-run bound with an error term O_{ε,C}(1). Corollary Q5 has the term εW = εCj, which is absorbed by renaming ε, as the proof of the second claim does. Fine, but the summary and the corollary should use the same form.

**R2 (interpretation of Q10).** The proposition shows that Lemma Q1 plus the inequality of Q4 does not imply the K2 analogue. That is all it shows. In the model the order of 3 modulo Q is P ≈ log₃Q, so the whole orbit has about log Q points, and Q is not a prime power, so abc itself says nothing about the model. It is not evidence about what abc can or cannot do for 2^j. The report's "What is not proved" paragraph already says this; the phrase "cannot suffice even in principle" in the summary is stronger than what is proved and should be "the two-run inequalities alone do not suffice".

**R3 (cross-reference).** The unconditional statement for a bounded number of terms that the remarks after Q7 attribute to the public log is proved in `notes/k2_wraps.md` (Theorem B there, from Evertse 1984, Corollary 1); I checked that proof and it is correct. The two reports should cite each other.

**R4 (scope).** Nothing here shows that abc does not imply K2; the report says so. Proposition Q6 shows only that this particular use of the n-conjecture is weaker than the trivial bound.

## 4. Summary

- Conjectures: quoted correctly.
- Proposition Q4, Corollary Q5, Proposition Q6, Proposition Q9: correct conditional statements; each gains at most a constant factor, as the report says.
- Theorem Q7: correct in both directions and for both pairs of bases.
- Lemma Q8, Proposition Q10: correct.
- One edge case to repair (ρ_j in Lemma Q2), one wording to soften (R2).

## 5. Files in this folder

| File | Purpose |
|---|---|
| `ref_q.py`, `out_ref_q.txt` | my tests of Q1, Q2, the arithmetic of Q4, Q3, the subfamily argument of Q6, both directions of Q7 for both bases, Q10, Q8 and the identities of Q9 |
| `out_depth_10_18.txt` | re-run of `depth_pairs.py 10 18 4` |
