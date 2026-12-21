import Erdos1146.RowsColumns

/-!
# Proposition 8 (reduction of the range θ ≥ M^{-1/2} to binary digits of 3^b), finite form

If a probability weighting `w` on `T_{2^K}` detects each frequency `θ_k = 2^{-k}`, `1 ≤ k ≤ ⌊K/2⌋`,
with mass at least `c`, then some `3^b ≤ 2^K` has at least `c ⌊K/2⌋` binary positions `j ≤ K`
with `‖3^b / 2^j‖ ≥ ρ`.
-/

namespace Erdos1146

open Finset

open Classical in
/-- `N_ρ(n)` restricted to the positions `1 ≤ j ≤ J`. -/
noncomputable def Npos (ρ : ℝ) (n J : ℕ) : ℕ :=
  ((Icc 1 J).filter (fun j => ρ ≤ |resid ((n : ℝ) / 2 ^ j)|)).card

/-- A detected pair for `θ = 2^{-k}` has `a < k`, and it detects position `k - a` of `3^b`. -/
lemma detected_shift {a b k : ℕ} {ρ : ℝ} (hρ : 0 < ρ)
    (h : ρ ≤ |resid ((2 : ℝ) ^ a * 3 ^ b * (1 / 2 ^ k))|) :
    a < k ∧ ρ ≤ |resid (((3 ^ b : ℕ) : ℝ) / 2 ^ (k - a))| := by
  by_cases hak : k ≤ a
  · exfalso
    have hpow : (2 : ℝ) ^ a = 2 ^ (a - k) * 2 ^ k := by
      rw [← pow_add]; congr 1; omega
    have : (2 : ℝ) ^ a * 3 ^ b * (1 / 2 ^ k) = ((2 ^ (a - k) * 3 ^ b : ℕ) : ℝ) := by
      rw [hpow]; push_cast; field_simp
    rw [this, resid_natCast, abs_zero] at h
    linarith
  · push_neg at hak
    refine ⟨hak, ?_⟩
    have hpow : (2 : ℝ) ^ k = 2 ^ a * 2 ^ (k - a) := by
      rw [← pow_add]; congr 1; omega
    have : (2 : ℝ) ^ a * 3 ^ b * (1 / 2 ^ k) = ((3 ^ b : ℕ) : ℝ) / 2 ^ (k - a) := by
      rw [hpow]; push_cast; field_simp
    rwa [this] at h

/-- **Proposition 8, finite form.** -/
theorem prop8 (K : ℕ) (ρ c : ℝ) (hρ : 0 < ρ) (w : ℕ × ℕ → ℝ)
    (hw0 : ∀ p ∈ T (2 ^ K), 0 ≤ w p) (hw1 : ∑ p ∈ T (2 ^ K), w p = 1)
    (hD : ∀ k ∈ Icc 1 (K / 2), c ≤ ∑ p ∈ detected (2 ^ K) ρ ((1 : ℝ) / 2 ^ k), w p) :
    ∃ b, 3 ^ b ≤ 2 ^ K ∧ c * ((K / 2 : ℕ) : ℝ) ≤ Npos ρ (3 ^ b) K := by
  classical
  by_contra hcon
  push_neg at hcon
  set Ks := Icc 1 (K / 2)
  have hKs : (Ks.card : ℝ) = ((K / 2 : ℕ) : ℝ) := by simp [Ks]
  -- number of frequencies that a pair detects
  set cnt : ℕ × ℕ → ℕ := fun p => (Ks.filter (fun k => p ∈ detected (2 ^ K) ρ ((1 : ℝ) / 2 ^ k))).card
  -- double counting
  have hswap : ∑ k ∈ Ks, ∑ p ∈ detected (2 ^ K) ρ ((1 : ℝ) / 2 ^ k), w p
      = ∑ p ∈ T (2 ^ K), w p * cnt p := by
    have h1 : ∀ k, ∑ p ∈ detected (2 ^ K) ρ ((1 : ℝ) / 2 ^ k), w p
        = ∑ p ∈ T (2 ^ K), if p ∈ detected (2 ^ K) ρ ((1 : ℝ) / 2 ^ k) then w p else 0 := by
      intro k
      rw [← sum_filter]
      congr 1
      ext p
      simp only [mem_filter]
      constructor
      · intro hp; exact ⟨(mem_filter.mp hp).1, hp⟩
      · intro hp; exact hp.2
    simp_rw [h1]
    rw [sum_comm]
    apply sum_congr rfl
    intro p _
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
  -- each pair detects at most N_ρ(3^b) frequencies
  have hcnt : ∀ p ∈ T (2 ^ K), cnt p ≤ Npos ρ (3 ^ p.2) K := by
    intro p _
    apply card_le_card_of_injOn (fun k => k - p.1)
    · intro k hk
      rw [Finset.mem_coe] at hk
      have hk' := mem_filter.mp hk
      have hdet := (mem_filter.mp hk'.2).2
      obtain ⟨hlt, hρk⟩ := detected_shift hρ hdet
      have hkI := mem_Icc.mp hk'.1
      rw [Finset.mem_coe, mem_filter]
      refine ⟨mem_Icc.mpr ⟨by dsimp only; omega, by dsimp only; omega⟩, ?_⟩
      dsimp only
      exact_mod_cast hρk
    · intro k1 hk1 k2 hk2 heq
      rw [Finset.mem_coe] at hk1 hk2
      have h1 := (detected_shift hρ (mem_filter.mp (mem_filter.mp hk1).2).2).1
      have h2 := (detected_shift hρ (mem_filter.mp (mem_filter.mp hk2).2).2).1
      simp only at heq
      omega
  -- some weight is positive
  obtain ⟨p0, hp0T, hp0⟩ : ∃ p ∈ T (2 ^ K), 0 < w p := by
    by_contra hneg; push_neg at hneg
    have : ∑ p ∈ T (2 ^ K), w p ≤ 0 := sum_nonpos hneg
    linarith
  -- the contradiction
  have hlow : c * ((K / 2 : ℕ) : ℝ) ≤ ∑ p ∈ T (2 ^ K), w p * cnt p := by
    rw [← hswap, ← hKs, mul_comm, ← nsmul_eq_mul, ← sum_const]
    exact sum_le_sum hD
  have hup : ∑ p ∈ T (2 ^ K), w p * cnt p < ∑ p ∈ T (2 ^ K), w p * (c * ((K / 2 : ℕ) : ℝ)) := by
    have hlt : ∀ p ∈ T (2 ^ K), (cnt p : ℝ) < c * ((K / 2 : ℕ) : ℝ) := by
      intro p hp
      have h3 : 3 ^ p.2 ≤ 2 ^ K :=
        le_trans (Nat.le_mul_of_pos_left _ (by positivity)) (mem_T.mp hp)
      calc (cnt p : ℝ) ≤ Npos ρ (3 ^ p.2) K := by exact_mod_cast hcnt p hp
        _ < _ := hcon p.2 h3
    apply sum_lt_sum
    · intro p hp
      exact mul_le_mul_of_nonneg_left (hlt p hp).le (hw0 p hp)
    · exact ⟨p0, hp0T, mul_lt_mul_of_pos_left (hlt p0 hp0T) hp0⟩
  rw [← sum_mul, hw1, one_mul] at hup
  linarith

end Erdos1146

namespace Erdos1146

open Finset

/-- Positions `j` with `n < ρ 2^j` are never detected. -/
lemma Npos_le (ρ : ℝ) (n K j0 : ℕ) (hj0 : (n : ℝ) < ρ * 2 ^ j0) : Npos ρ n K ≤ j0 := by
  classical
  unfold Npos
  calc ((Icc 1 K).filter (fun j => ρ ≤ |resid ((n : ℝ) / 2 ^ j)|)).card
      ≤ (Icc 1 j0).card := by
        apply card_le_card
        intro j hj
        rw [mem_filter, mem_Icc] at hj
        rw [mem_Icc]
        refine ⟨hj.1.1, ?_⟩
        by_contra hlt; push_neg at hlt
        have hpos : (0 : ℝ) < 2 ^ j := by positivity
        have hsmall : (n : ℝ) / 2 ^ j < ρ := by
          rw [div_lt_iff₀ hpos]
          have : (2 : ℝ) ^ j0 ≤ 2 ^ j := pow_le_pow_right₀ (by norm_num) hlt.le
          have hρ : 0 < ρ := by
            by_contra hρ; push_neg at hρ
            have : ρ * 2 ^ j0 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hρ (by positivity)
            have : (0 : ℝ) ≤ n := Nat.cast_nonneg n
            linarith
          nlinarith
        have := abs_resid_le_abs_sub_int ((n : ℝ) / 2 ^ j) 0
        simp only [Int.cast_zero, sub_zero] at this
        rw [abs_of_nonneg (show (0 : ℝ) ≤ (n : ℝ) / 2 ^ j by positivity)] at this
        linarith [hj.2]
    _ = j0 := by simp

/-- **Proposition 8, item 1.** If the weightings detect every `2^{-k}`, `1 ≤ k ≤ ⌊K/2⌋`, with
mass `≥ c > 0` for all `K ≥ K₀`, then for every `B` there is `b ≥ B` whose power `3^b` has at least
`c (b log₂3 / 2 - 1)` detected binary positions. -/
theorem prop8_infinite (ρ c : ℝ) (hρ : 0 < ρ) (hc : 0 < c) (K0 : ℕ) (w : ℕ → ℕ × ℕ → ℝ)
    (hw0 : ∀ K ≥ K0, ∀ p ∈ T (2 ^ K), 0 ≤ w K p) (hw1 : ∀ K ≥ K0, ∑ p ∈ T (2 ^ K), w K p = 1)
    (hD : ∀ K ≥ K0, ∀ k ∈ Icc 1 (K / 2),
      c ≤ ∑ p ∈ detected (2 ^ K) ρ ((1 : ℝ) / 2 ^ k), w K p) (B : ℕ) :
    ∃ b ≥ B, ∃ K, 3 ^ b ≤ 2 ^ K ∧ c * (b * Real.log 3 / (2 * Real.log 2) - 1) ≤ Npos ρ (3 ^ b) K := by
  -- positions beyond j0 are undetected for all b < B
  obtain ⟨j0, hj0⟩ : ∃ j0 : ℕ, ((3 ^ B : ℕ) : ℝ) < ρ * 2 ^ j0 := by
    obtain ⟨j0, hj0⟩ := pow_unbounded_of_one_lt (((3 ^ B : ℕ) : ℝ) / ρ) (by norm_num : (1 : ℝ) < 2)
    exact ⟨j0, by rwa [div_lt_iff₀ hρ, mul_comm] at hj0⟩
  obtain ⟨n, hn⟩ := exists_nat_gt ((j0 : ℝ) / c)
  set K := max K0 (2 * n)
  obtain ⟨b, hb, hN⟩ := prop8 K ρ c hρ (w K) (hw0 K (le_max_left _ _)) (hw1 K (le_max_left _ _))
    (hD K (le_max_left _ _))
  have hK2 : (n : ℝ) ≤ ((K / 2 : ℕ) : ℝ) := by
    have : n ≤ K / 2 := by omega
    exact_mod_cast this
  have hbig : (j0 : ℝ) < Npos ρ (3 ^ b) K := by
    have : (j0 : ℝ) < c * n := by rwa [div_lt_iff₀ hc, mul_comm] at hn
    nlinarith
  refine ⟨b, ?_, K, hb, ?_⟩
  · by_contra hbB; push_neg at hbB
    have : ((3 ^ b : ℕ) : ℝ) < ρ * 2 ^ j0 := by
      have : 3 ^ b ≤ 3 ^ B := Nat.pow_le_pow_right (by norm_num) hbB.le
      have : ((3 ^ b : ℕ) : ℝ) ≤ ((3 ^ B : ℕ) : ℝ) := by exact_mod_cast this
      linarith
    have := Npos_le ρ (3 ^ b) K j0 this
    have : (Npos ρ (3 ^ b) K : ℝ) ≤ j0 := by exact_mod_cast this
    linarith
  · -- b log 3 ≤ K log 2 and ⌊K/2⌋ ≥ K/2 - 1
    have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
    have hbK : (b : ℝ) * Real.log 3 ≤ K * Real.log 2 := by
      have : ((3 ^ b : ℕ) : ℝ) ≤ ((2 ^ K : ℕ) : ℝ) := by exact_mod_cast hb
      push_cast at this
      have := Real.log_le_log (by positivity) this
      rwa [Real.log_pow, Real.log_pow] at this
    have hhalf : (K : ℝ) / 2 - 1 ≤ ((K / 2 : ℕ) : ℝ) := by
      have : K ≤ 2 * (K / 2) + 1 := by omega
      have : (K : ℝ) ≤ 2 * ((K / 2 : ℕ) : ℝ) + 1 := by exact_mod_cast this
      linarith
    have : (b : ℝ) * Real.log 3 / (2 * Real.log 2) ≤ K / 2 := by
      rw [div_le_iff₀ (by positivity)]; nlinarith
    nlinarith

end Erdos1146
