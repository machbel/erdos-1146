import Mathlib

/-!
# The block lemma of Proposition 3′

If `p/q` (coprime, `q ≥ 1`) satisfies `|β - p/q| ≤ 1/q²` (true for every convergent of `β`),
then for every `x₀` the `q` points `x₀ - jβ`, `0 ≤ j < q`, meet every interval `[s,t]` of length
at most `1`, taken modulo `1`, at least `q (t - s) - 2` times.
-/

namespace Erdos1146

open Finset

/-- `y` lies in `[s,t]` modulo `1`. -/
def InModOne (y s t : ℝ) : Prop := ∃ z : ℤ, s ≤ y + z ∧ y + z ≤ t

open Classical in
/-- General form: a full coset of `(1/q)ℤ`, each point pushed down by at most `1/q`. -/
theorem block_lemma_gen (q p : ℕ) (hq : 1 ≤ q) (hcop : Nat.Coprime p q) (x0 s t : ℝ)
    (hst : t - s ≤ 1) (e : ℕ → ℝ) (he : ∀ j < q, 0 ≤ e j ∧ e j ≤ 1 / q) :
    (q : ℝ) * (t - s) - 2 ≤
      ((range q).filter (fun j => InModOne (x0 - j * p / q - e j) s t)).card := by
  classical
  have hqpos : (0 : ℝ) < q := by exact_mod_cast hq
  haveI : NeZero q := ⟨by omega⟩
  set lo : ℤ := ⌈(q : ℝ) * (s - x0) + 1⌉ with hlo
  set hi : ℤ := ⌊(q : ℝ) * (t - x0)⌋ with hhi
  have hunit : IsUnit (p : ZMod q) := (ZMod.isUnit_iff_coprime p q).mpr hcop
  have hu : (p : ZMod q)⁻¹ * (p : ZMod q) = 1 := ZMod.inv_mul_of_unit _ hunit
  -- the index `j` whose coset point is `x₀ + n/q` modulo `1`
  let jf : ℤ → ℕ := fun n => ((-(n : ZMod q)) * (p : ZMod q)⁻¹).val
  have hjf_lt : ∀ n, jf n < q := fun n => ZMod.val_lt _
  have hjf_dvd : ∀ n : ℤ, (q : ℤ) ∣ (jf n : ℤ) * p + n := by
    intro n
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
    push_cast
    simp only [jf]
    rw [ZMod.natCast_zmod_val, mul_assoc, hu]; ring
  -- number of `n` with `s + 1/q ≤ x₀ + n/q ≤ t`
  have hlo_le : (q : ℝ) * (s - x0) + 1 ≤ lo := Int.le_ceil _
  have hlo_lt : (lo : ℝ) < (q : ℝ) * (s - x0) + 1 + 1 := Int.ceil_lt_add_one _
  have hhi_le : (hi : ℝ) ≤ (q : ℝ) * (t - x0) := Int.floor_le _
  have hhi_gt : (q : ℝ) * (t - x0) - 1 < hi := Int.sub_one_lt_floor _
  have hcard : (q : ℝ) * (t - s) - 2 ≤ ((Icc lo hi).card : ℝ) := by
    rw [Int.card_Icc]
    have h3 : ((hi + 1 - lo : ℤ) : ℝ) ≤ (((hi + 1 - lo).toNat : ℕ) : ℝ) := by
      have := Int.self_le_toNat (hi + 1 - lo)
      exact_mod_cast this
    push_cast at h3
    nlinarith
  have hwidth : hi - lo ≤ (q : ℤ) - 1 := by
    have : ((hi - lo : ℤ) : ℝ) ≤ ((q - 1 : ℤ) : ℝ) := by push_cast; nlinarith
    exact_mod_cast this
  have hle : (Icc lo hi).card ≤
      ((range q).filter (fun j => InModOne (x0 - j * p / q - e j) s t)).card := by
    apply card_le_card_of_injOn jf
    · intro n hn
      rw [Finset.mem_coe] at hn ⊢
      rw [mem_Icc] at hn
      rw [mem_filter]
      refine ⟨mem_range.mpr (hjf_lt n), ?_⟩
      obtain ⟨z, hz⟩ := hjf_dvd n
      have hzr : ((jf n : ℕ) : ℝ) * p + n = q * z := by
        have := congrArg (Int.cast : ℤ → ℝ) hz; push_cast at this; exact this
      obtain ⟨he0, he1⟩ := he (jf n) (hjf_lt n)
      have hqe : (q : ℝ) * e (jf n) ≤ 1 := by
        have := mul_le_mul_of_nonneg_left he1 hqpos.le
        rwa [mul_one_div_cancel hqpos.ne'] at this
      have hnlo : (lo : ℝ) ≤ n := by exact_mod_cast hn.1
      have hnhi : (n : ℝ) ≤ hi := by exact_mod_cast hn.2
      have hqA : (q : ℝ) * ((jf n : ℝ) * p / q) = (jf n : ℝ) * p := by field_simp
      have hqE : (q : ℝ) * (x0 - (jf n : ℝ) * p / q - e (jf n) + z)
          = q * x0 + n - q * e (jf n) := by
        have : (q : ℝ) * (x0 - (jf n : ℝ) * p / q - e (jf n) + z)
            = q * x0 - q * ((jf n : ℝ) * p / q) - q * e (jf n) + q * z := by ring
        rw [this, hqA]; linarith
      refine ⟨z, ?_, ?_⟩
      · apply le_of_mul_le_mul_left _ hqpos
        rw [hqE]; nlinarith
      · apply le_of_mul_le_mul_left _ hqpos
        rw [hqE]; nlinarith
    · intro n1 hn1 n2 hn2 heq
      rw [Finset.mem_coe, mem_Icc] at hn1 hn2
      have d1 := hjf_dvd n1
      have d2 := hjf_dvd n2
      rw [heq] at d1
      have hd : (q : ℤ) ∣ n1 - n2 := by
        have := dvd_sub d1 d2
        convert this using 1; ring
      have habs : |n1 - n2| < (q : ℤ) := abs_sub_lt_iff.mpr ⟨by omega, by omega⟩
      have := Int.eq_zero_of_abs_lt_dvd hd habs
      omega
  calc (q : ℝ) * (t - s) - 2 ≤ ((Icc lo hi).card : ℝ) := hcard
    _ ≤ _ := by exact_mod_cast hle

open Classical in
/-- **Block lemma** (Proposition 3′). -/
theorem block_lemma (q p : ℕ) (hq : 1 ≤ q) (hcop : Nat.Coprime p q) (β x0 s t : ℝ)
    (hβ : |β - p / q| * (q : ℝ) ^ 2 ≤ 1) (hst : t - s ≤ 1) :
    (q : ℝ) * (t - s) - 2 ≤ ((range q).filter (fun j : ℕ => InModOne (x0 - (j : ℝ) * β) s t)).card := by
  classical
  have hqpos : (0 : ℝ) < q := by exact_mod_cast hq
  set δ := β - p / q with hδ
  have hqδ : (q : ℝ) * |δ| ≤ 1 / q := by
    rw [le_div_iff₀ hqpos]; nlinarith
  rcases le_or_gt 0 δ with hδ0 | hδ0
  · -- points pushed down by `jδ ∈ [0, 1/q]`
    have := block_lemma_gen q p hq hcop x0 s t hst (fun j => j * δ) (by
      intro j hj
      have hj' : (j : ℝ) ≤ q := by exact_mod_cast hj.le
      refine ⟨mul_nonneg (Nat.cast_nonneg _) hδ0, ?_⟩
      rw [abs_of_nonneg hδ0] at hqδ
      nlinarith)
    have heq : ∀ j : ℕ, x0 - (j : ℝ) * p / q - (j : ℝ) * δ = x0 - (j : ℝ) * β := by
      intro j; rw [hδ]; ring
    simp only [heq] at this
    exact this
  · -- points pushed up: shift the base point by `1/q`
    have := block_lemma_gen q p hq hcop (x0 + 1 / q) s t hst (fun j => 1 / q + j * δ) (by
      intro j hj
      have hj' : (j : ℝ) ≤ q := by exact_mod_cast hj.le
      rw [abs_of_neg hδ0] at hqδ
      refine ⟨by nlinarith, by nlinarith⟩)
    have heq : ∀ j : ℕ, x0 + 1 / q - (j : ℝ) * p / q - (1 / q + (j : ℝ) * δ) = x0 - (j : ℝ) * β := by
      intro j; rw [hδ]; ring
    simp only [heq] at this
    exact this

end Erdos1146
