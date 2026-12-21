import Erdos1146.Lemma1
import Erdos1146.RowsColumns
import Erdos1146.Reduction
import Erdos1146.BlockLemma

/-!
# Connecting the abstract statements to the paper's objects

* Lemma 1 stated for `S = A + H` (sums with `0` adjoined) and `α = σ(A)` (Schnirelmann density).
* Distinct exponent pairs give distinct elements `2^a 3^b`, so `detected` counts elements of `T_M`.
* The convergent condition `|β - p/q| < 1/(q q')`, `q ≤ q'`, implies the block lemma's hypothesis.
* Instances showing that the hypotheses of `prop7` and `prop8` can be met.
-/

namespace Erdos1146

open Finset

/-- `H = {2^a 3^b}`. -/
def H : Set ℕ := {n | ∃ a b : ℕ, n = 2 ^ a * 3 ^ b}

/-- The paper's sumset: sums with `0` adjoined to both sets, `0` removed. -/
def sumset (A B : Set ℕ) : Set ℕ := {n | n ≠ 0 ∧ ∃ x ∈ insert 0 A, ∃ y ∈ insert 0 B, n = x + y}

/-- Schnirelmann density `σ(A) = inf_{n ≥ 1} A(n)/n`. -/
noncomputable def schnirel (A : Set ℕ) : ℝ := ⨅ n : {n : ℕ // 1 ≤ n}, (cnt A n : ℝ) / n

lemma schnirel_mul_le (A : Set ℕ) (n : ℕ) : schnirel A * n ≤ cnt A n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  · have hb : BddBelow (Set.range fun n : {n : ℕ // 1 ≤ n} => (cnt A n : ℝ) / n) :=
      ⟨0, by rintro _ ⟨m, rfl⟩; positivity⟩
    have := ciInf_le hb ⟨n, hn⟩
    have hn' : (0 : ℝ) < n := by exact_mod_cast hn
    simp only at this
    rw [le_div_iff₀ hn'] at this
    exact this

/-- **Lemma 1 for `S = A + H`.** For `A ⊆ ℕ_{≥1}` and `h ∈ H ∩ [1, N]`:
`m_h(N) ≤ 2 (S(N) - σ(A) N)`. -/
theorem lemma1_sumset (A : Set ℕ) (hA0 : 0 ∉ A) (h N : ℕ) (hh : h ∈ H) (hhN : h ≤ N) :
    (mh A h N : ℝ) ≤ 2 * ((cnt (sumset A H) N : ℝ) - schnirel A * N) := by
  apply lemma1 A (sumset A H) h N hhN (schnirel A)
  · intro a ha
    exact ⟨fun h0 => hA0 (h0 ▸ ha), a, Or.inr ha, 0, Or.inl rfl, by simp⟩
  · intro a ha
    have h1 : 1 ≤ h := by
      obtain ⟨x, y, rfl⟩ := hh; exact Nat.one_le_iff_ne_zero.mpr (by positivity)
    exact ⟨by omega, a, Or.inr ha, h, Or.inr hh, rfl⟩
  · exact schnirel_mul_le A

/-- **Lemma 1, strictness, for `S = A + H`.** If `0 < σ(A) < 1` then `S(N) > σ(A) N`. -/
theorem lemma1_strict_sumset (A : Set ℕ) (hA0 : 0 ∉ A) (hα0 : 0 < schnirel A)
    (hα1 : schnirel A < 1) (N : ℕ) (hN : 1 ≤ N) :
    schnirel A * N < cnt (sumset A H) N := by
  apply lemma1_strict A (sumset A H) (schnirel A) hα0 hα1
  · intro a ha
    exact ⟨fun h0 => hA0 (h0 ▸ ha), a, Or.inr ha, 0, Or.inl rfl, by simp⟩
  · intro a ha
    exact ⟨by omega, a, Or.inr ha, 1, Or.inr ⟨0, 0, by simp⟩, rfl⟩
  · exact schnirel_mul_le A
  · exact hN

lemma factorization_two (a b : ℕ) : (2 ^ a * 3 ^ b).factorization 2 = a := by
  rw [Nat.factorization_mul (by positivity) (by positivity), Finsupp.add_apply,
    Nat.factorization_pow, Nat.factorization_pow]
  simp [Nat.prime_two.factorization_self,
    Nat.factorization_eq_zero_of_not_dvd (show ¬ 2 ∣ 3 by decide)]

lemma factorization_three (a b : ℕ) : (2 ^ a * 3 ^ b).factorization 3 = b := by
  rw [Nat.factorization_mul (by positivity) (by positivity), Finsupp.add_apply,
    Nat.factorization_pow, Nat.factorization_pow]
  simp [Nat.prime_three.factorization_self,
    Nat.factorization_eq_zero_of_not_dvd (show ¬ 3 ∣ 2 by decide)]

/-- `(a,b) ↦ 2^a 3^b` is injective. -/
lemma h_injective : Function.Injective (fun p : ℕ × ℕ => 2 ^ p.1 * 3 ^ p.2) := by
  intro p p' hpp
  simp only at hpp
  have h1 := factorization_two p.1 p.2
  have h2 := factorization_three p.1 p.2
  rw [hpp, factorization_two] at h1
  rw [hpp, factorization_three] at h2
  exact Prod.ext h1.symm h2.symm

open Classical in
/-- `detected` counts elements `h ∈ H ∩ [1, M]` with `‖hθ‖ ≥ ρ`, not just exponent pairs. -/
theorem card_detected_eq (M : ℕ) (ρ θ : ℝ) :
    (detected M ρ θ).card
      = ((Icc 1 M).filter (fun n => n ∈ H ∧ ρ ≤ |resid ((n : ℝ) * θ)|)).card := by
  rw [← card_image_of_injective _ h_injective]
  congr 1
  ext n
  simp only [mem_image, mem_filter, mem_Icc, detected, mem_T, H, Set.mem_setOf_eq]
  constructor
  · rintro ⟨⟨a, b⟩, ⟨hab, hρ⟩, rfl⟩
    refine ⟨⟨Nat.one_le_iff_ne_zero.mpr (by positivity), hab⟩, ⟨a, b, rfl⟩, ?_⟩
    push_cast; exact hρ
  · rintro ⟨⟨_, hn⟩, ⟨a, b, rfl⟩, hρ⟩
    refine ⟨(a, b), ⟨hn, ?_⟩, rfl⟩
    push_cast at hρ; exact hρ

/-- The convergent condition implies the hypothesis of `block_lemma`. -/
lemma convergent_hyp (β : ℝ) (p q q' : ℕ) (hq : 1 ≤ q) (hqq' : q ≤ q')
    (hconv : |β - p / q| < 1 / ((q : ℝ) * q')) : |β - p / q| * (q : ℝ) ^ 2 ≤ 1 := by
  have hq0 : (0 : ℝ) < q := by exact_mod_cast hq
  have hq1 : (q : ℝ) ≤ q' := by exact_mod_cast hqq'
  have h1 : 1 / ((q : ℝ) * q') ≤ 1 / ((q : ℝ) * q) := by
    apply one_div_le_one_div_of_le (by positivity); nlinarith
  have := lt_of_lt_of_le hconv h1
  rw [lt_div_iff₀ (by positivity)] at this
  nlinarith [abs_nonneg (β - p / q)]

/-! Satisfiability of hypotheses (sanity checks). -/

example : Real.log 2 / (2 * Real.log 3) ≤ (detected 2 (1 / 6) (1 / 2)).card := by
  apply prop7 2 (by norm_num) _ _ (by norm_num) (by norm_num)
  have : round ((1 : ℝ) / 2) = 1 := by rw [round_eq]; norm_num
  simp [resid, this]; norm_num [abs_of_neg]

example : ∃ b, 3 ^ b ≤ 2 ^ 2 ∧ (1 : ℝ) * ((2 / 2 : ℕ) : ℝ) ≤ Npos (1 / 4) (3 ^ b) 2 := by
  classical
  apply prop8 2 (1 / 4) 1 (by norm_num) (fun p => if p = (0, 0) then 1 else 0)
  · intro p _; split_ifs <;> norm_num
  · rw [sum_ite_eq']; simp [mem_T]
  · intro k hk
    have hk1 : k = 1 := by simpa using hk
    subst hk1
    have hmem : ((0 : ℕ), (0 : ℕ)) ∈ detected (2 ^ 2) (1 / 4) ((1 : ℝ) / 2 ^ 1) := by
      apply mem_detected (by norm_num)
      have : round ((1 : ℝ) / 2) = 1 := by rw [round_eq]; norm_num
      simp [resid, this]; norm_num [abs_of_neg]
    rw [sum_ite_eq', if_pos hmem]

end Erdos1146
