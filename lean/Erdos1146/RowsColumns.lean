import Erdos1146.Basic

/-!
# Proposition 7 (rows and columns)

For `0 < ρ ≤ 1/6`, `M ≥ 1` and `‖θ‖ ≥ 1/M`, at least `log M / (2 log 3)` of the pairs `(a,b)` with
`2^a 3^b ≤ M` satisfy `‖2^a 3^b θ‖ ≥ ρ`.
-/

namespace Erdos1146

open Finset

/-- The exponent pairs of `T_M = H ∩ [1, M]`. -/
def T (M : ℕ) : Finset (ℕ × ℕ) :=
  ((range (M + 1)) ×ˢ (range (M + 1))).filter (fun p => 2 ^ p.1 * 3 ^ p.2 ≤ M)

lemma mem_T {M : ℕ} {p : ℕ × ℕ} : p ∈ T M ↔ 2 ^ p.1 * 3 ^ p.2 ≤ M := by
  unfold T
  rw [mem_filter, mem_product, mem_range, mem_range]
  constructor
  · exact fun h => h.2
  · intro h
    have h1 : p.1 < 2 ^ p.1 := Nat.lt_two_pow_self
    have h2 : p.2 < 3 ^ p.2 := Nat.lt_pow_self (by norm_num)
    have h3 : 2 ^ p.1 ≤ 2 ^ p.1 * 3 ^ p.2 := Nat.le_mul_of_pos_right _ (by positivity)
    have h4 : 3 ^ p.2 ≤ 2 ^ p.1 * 3 ^ p.2 := Nat.le_mul_of_pos_left _ (by positivity)
    exact ⟨⟨by omega, by omega⟩, h⟩

open Classical in
/-- The detected pairs: `(a,b) ∈ T_M` with `‖2^a 3^b θ‖ ≥ ρ`. -/
noncomputable def detected (M : ℕ) (ρ θ : ℝ) : Finset (ℕ × ℕ) :=
  (T M).filter (fun p => ρ ≤ |resid ((2 : ℝ) ^ p.1 * 3 ^ p.2 * θ)|)

lemma mem_detected {M : ℕ} {ρ θ : ℝ} {a b : ℕ} (h1 : 2 ^ a * 3 ^ b ≤ M)
    (h2 : ρ ≤ |resid ((2 : ℝ) ^ a * 3 ^ b * θ)|) : (a, b) ∈ detected M ρ θ := by
  classical
  unfold detected
  rw [mem_filter]
  exact ⟨mem_T.mpr h1, h2⟩

/-- Rows `0, …, n-1` that each contain a detected point give `n` detected points. -/
lemma card_ge_of_rows (M : ℕ) (ρ θ : ℝ) (n : ℕ)
    (h : ∀ b < n, ∃ a, 2 ^ a * 3 ^ b ≤ M ∧ ρ ≤ |resid ((2 : ℝ) ^ a * 3 ^ b * θ)|) :
    n ≤ (detected M ρ θ).card := by
  classical
  have hsub : range n ⊆ (detected M ρ θ).image Prod.snd := by
    intro b hb
    obtain ⟨a, ha1, ha2⟩ := h b (mem_range.mp hb)
    exact mem_image.mpr ⟨(a, b), mem_detected ha1 ha2, rfl⟩
  calc n = (range n).card := (card_range n).symm
    _ ≤ ((detected M ρ θ).image Prod.snd).card := card_le_card hsub
    _ ≤ (detected M ρ θ).card := card_image_le

/-- Columns `0, …, n-1` that each contain a detected point give `n` detected points. -/
lemma card_ge_of_cols (M : ℕ) (ρ θ : ℝ) (n : ℕ)
    (h : ∀ a < n, ∃ b, 2 ^ a * 3 ^ b ≤ M ∧ ρ ≤ |resid ((2 : ℝ) ^ a * 3 ^ b * θ)|) :
    n ≤ (detected M ρ θ).card := by
  classical
  have hsub : range n ⊆ (detected M ρ θ).image Prod.fst := by
    intro a ha
    obtain ⟨b, hb1, hb2⟩ := h a (mem_range.mp ha)
    exact mem_image.mpr ⟨(a, b), mem_detected hb1 hb2, rfl⟩
  calc n = (range n).card := (card_range n).symm
    _ ≤ ((detected M ρ θ).image Prod.fst).card := card_le_card hsub
    _ ≤ (detected M ρ θ).card := card_image_le

/-- `log M < n log q` when `M < q^n`. -/
lemma log_lt_of_lt_pow {M q n : ℕ} (hM : 1 ≤ M) (h : M < q ^ n) :
    Real.log M < n * Real.log q := by
  have hM' : (0 : ℝ) < M := by exact_mod_cast hM
  have : (M : ℝ) < (q : ℝ) ^ n := by exact_mod_cast h
  calc Real.log M < Real.log ((q : ℝ) ^ n) := Real.log_lt_log hM' this
    _ = n * Real.log q := by rw [Real.log_pow]

/-- **Proposition 7.** -/
theorem prop7 (M : ℕ) (hM : 1 ≤ M) (ρ θ : ℝ) (hρ0 : 0 < ρ) (hρ : ρ ≤ 1 / 6)
    (hθ : 1 / (M : ℝ) ≤ |resid θ|) :
    Real.log M / (2 * Real.log 3) ≤ (detected M ρ θ).card := by
  classical
  set D : ℕ := (detected M ρ θ).card with hD
  have hMpos : (0 : ℝ) < M := by exact_mod_cast hM
  have hlog3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hlog23 : Real.log 2 < Real.log 3 := Real.log_lt_log (by norm_num) (by norm_num)
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hlogM : 0 ≤ Real.log M := Real.log_nonneg (by exact_mod_cast hM)
  have hD0 : (0 : ℝ) ≤ D := Nat.cast_nonneg _
  rw [div_le_iff₀ (by positivity)]
  -- emptiness of a row / a column
  by_cases hR : ∃ b, 3 ^ b ≤ M ∧
      ∀ a, 2 ^ a * 3 ^ b ≤ M → |resid ((2 : ℝ) ^ a * 3 ^ b * θ)| < ρ
  swap
  · -- no empty row: every row `b ≤ log_3 M` has a detected point
    push_neg at hR
    set n := Nat.log 3 M + 1
    have hn : n ≤ D := by
      apply card_ge_of_rows
      intro b hb
      have h3b : 3 ^ b ≤ M :=
        le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) (Nat.pow_log_le_self 3 (by omega))
      exact hR b h3b
    have hlt : Real.log M < (n : ℝ) * Real.log 3 :=
      log_lt_of_lt_pow hM (Nat.lt_pow_succ_log_self (by norm_num : 1 < 3) M)
    have hn' : (n : ℝ) ≤ D := by exact_mod_cast hn
    have h1 := mul_le_mul_of_nonneg_right hn' hlog3.le
    have h2 : 0 ≤ (D : ℝ) * Real.log 3 := mul_nonneg hD0 hlog3.le
    linarith
  by_cases hC : ∃ a, 2 ^ a ≤ M ∧
      ∀ b, 2 ^ a * 3 ^ b ≤ M → |resid ((2 : ℝ) ^ a * 3 ^ b * θ)| < ρ
  swap
  · -- no empty column
    push_neg at hC
    set n := Nat.log 2 M + 1
    have hn : n ≤ D := by
      apply card_ge_of_cols
      intro a ha
      have h2a : 2 ^ a ≤ M :=
        le_trans (Nat.pow_le_pow_right (by norm_num) (by omega)) (Nat.pow_log_le_self 2 (by omega))
      exact hC a h2a
    have hlt : Real.log M < (n : ℝ) * Real.log 2 :=
      log_lt_of_lt_pow hM (Nat.lt_pow_succ_log_self (by norm_num : 1 < 2) M)
    have hn' : (n : ℝ) ≤ D := by exact_mod_cast hn
    have h1 := mul_le_mul_of_nonneg_right hn' hlog2.le
    have h2 : (D : ℝ) * Real.log 2 ≤ D * Real.log 3 := mul_le_mul_of_nonneg_left hlog23.le hD0
    have h3 : 0 ≤ (D : ℝ) * Real.log 3 := mul_nonneg hD0 hlog3.le
    linarith
  -- both an empty row and an empty column: take the first ones
  set b1 := Nat.find hR with hb1def
  set a1 := Nat.find hC with ha1def
  have hb1 := Nat.find_spec hR
  have ha1 := Nat.find_spec hC
  rw [← hb1def] at hb1
  rw [← ha1def] at ha1
  -- the rows below `b1` and the columns left of `a1` are not empty
  have hDb : b1 ≤ D := by
    apply card_ge_of_rows
    intro b hb
    have hmin := Nat.find_min hR (show b < Nat.find hR from hb1def ▸ hb)
    have h3b : 3 ^ b ≤ M := le_trans (Nat.pow_le_pow_right (by norm_num) hb.le) hb1.1
    push_neg at hmin
    exact hmin h3b
  have hDa : a1 ≤ D := by
    apply card_ge_of_cols
    intro a ha
    have hmin := Nat.find_min hC (show a < Nat.find hC from ha1def ▸ ha)
    have h2a : 2 ^ a ≤ M := le_trans (Nat.pow_le_pow_right (by norm_num) ha.le) ha1.1
    push_neg at hmin
    exact hmin h2a
  -- row `b1`: θ is close to `n / 3^b1`
  have h3pos : 0 < 3 ^ b1 := by positivity
  have h2pos : 0 < 2 ^ a1 := by positivity
  set A := Nat.log 2 (M / 3 ^ b1)
  have hA1 : 2 ^ A * 3 ^ b1 ≤ M :=
    (Nat.le_div_iff_mul_le h3pos).mp (Nat.pow_log_le_self 2 (Nat.div_pos hb1.1 h3pos).ne')
  have hA2 : M < 2 ^ (A + 1) * 3 ^ b1 :=
    (Nat.div_lt_iff_lt_mul h3pos).mp (Nat.lt_pow_succ_log_self (by norm_num) _)
  have hrow : |resid ((3 : ℝ) ^ b1 * θ)| * (2 : ℝ) ^ A < ρ := by
    have := orbit_small 2 (by norm_num) ρ (by norm_num; linarith) ((3 : ℝ) ^ b1 * θ) A
      (by
        intro a ha
        have hle : 2 ^ a * 3 ^ b1 ≤ M :=
          le_trans (Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) ha)) hA1
        have := hb1.2 a hle
        push_cast
        rwa [← mul_assoc])
    simpa using this
  -- column `a1`: θ is close to `m / 2^a1`
  set B := Nat.log 3 (M / 2 ^ a1)
  have hB1 : 3 ^ B * 2 ^ a1 ≤ M :=
    (Nat.le_div_iff_mul_le h2pos).mp (Nat.pow_log_le_self 3 (Nat.div_pos ha1.1 h2pos).ne')
  have hB2 : M < 3 ^ (B + 1) * 2 ^ a1 :=
    (Nat.div_lt_iff_lt_mul h2pos).mp (Nat.lt_pow_succ_log_self (by norm_num) _)
  have hcol : |resid ((2 : ℝ) ^ a1 * θ)| * (3 : ℝ) ^ B < ρ := by
    have := orbit_small 3 (by norm_num) ρ (by norm_num; linarith) ((2 : ℝ) ^ a1 * θ) B
      (by
        intro b hb
        have hle : 2 ^ a1 * 3 ^ b ≤ M := by
          have := Nat.mul_le_mul_right (2 ^ a1) (Nat.pow_le_pow_right (by norm_num : 1 ≤ 3) hb)
          rw [mul_comm (2 ^ a1)]; exact le_trans this hB1
        have := ha1.2 b hle
        push_cast
        calc |resid ((3 : ℝ) ^ b * ((2 : ℝ) ^ a1 * θ))|
            = |resid ((2 : ℝ) ^ a1 * 3 ^ b * θ)| := by ring_nf
          _ < ρ := this)
    simpa using this
  -- real versions of the bracketing inequalities
  have hA2r : (M : ℝ) < 2 * (2 : ℝ) ^ A * (3 : ℝ) ^ b1 := by
    have : ((M : ℕ) : ℝ) < ((2 ^ (A + 1) * 3 ^ b1 : ℕ) : ℝ) := by exact_mod_cast hA2
    push_cast at this; rw [pow_succ] at this; linarith
  have hB2r : (M : ℝ) < 3 * (3 : ℝ) ^ B * (2 : ℝ) ^ a1 := by
    have : ((M : ℕ) : ℝ) < ((3 ^ (B + 1) * 2 ^ a1 : ℕ) : ℝ) := by exact_mod_cast hB2
    push_cast at this; rw [pow_succ] at this; linarith
  set er := resid ((3 : ℝ) ^ b1 * θ) with her
  set ec := resid ((2 : ℝ) ^ a1 * θ) with hec
  set n := round ((3 : ℝ) ^ b1 * θ)
  set m := round ((2 : ℝ) ^ a1 * θ)
  have hP2 : (0 : ℝ) < (2 : ℝ) ^ a1 := by positivity
  have hP3 : (0 : ℝ) < (3 : ℝ) ^ b1 := by positivity
  have h2A : (0 : ℝ) < (2 : ℝ) ^ A := by positivity
  have h3B : (0 : ℝ) < (3 : ℝ) ^ B := by positivity
  -- the integer k = n 2^a1 - m 3^b1 equals 3^b1 ec - 2^a1 er
  set k : ℤ := n * 2 ^ a1 - m * 3 ^ b1 with hk
  have hkr : (k : ℝ) = (3 : ℝ) ^ b1 * ec - (2 : ℝ) ^ a1 * er := by
    simp only [hk, her, hec, resid, n, m]; push_cast; ring
  -- |k| M < 5 ρ 2^a1 3^b1
  have hkM : |(k : ℝ)| * M < 5 * ρ * ((2 : ℝ) ^ a1 * (3 : ℝ) ^ b1) := by
    have h1 : (2 : ℝ) ^ a1 * |er| * M < 2 * ρ * ((2 : ℝ) ^ a1 * (3 : ℝ) ^ b1) := by
      have : |er| * M ≤ |er| * (2 * (2 : ℝ) ^ A * (3 : ℝ) ^ b1) :=
        mul_le_mul_of_nonneg_left hA2r.le (abs_nonneg _)
      have : |er| * (2 : ℝ) ^ A * (2 * (3 : ℝ) ^ b1) < ρ * (2 * (3 : ℝ) ^ b1) :=
        mul_lt_mul_of_pos_right hrow (by positivity)
      nlinarith
    have h2 : (3 : ℝ) ^ b1 * |ec| * M < 3 * ρ * ((2 : ℝ) ^ a1 * (3 : ℝ) ^ b1) := by
      have : |ec| * M ≤ |ec| * (3 * (3 : ℝ) ^ B * (2 : ℝ) ^ a1) :=
        mul_le_mul_of_nonneg_left hB2r.le (abs_nonneg _)
      have : |ec| * (3 : ℝ) ^ B * (3 * (2 : ℝ) ^ a1) < ρ * (3 * (2 : ℝ) ^ a1) :=
        mul_lt_mul_of_pos_right hcol (by positivity)
      nlinarith
    have habs : |(k : ℝ)| ≤ (3 : ℝ) ^ b1 * |ec| + (2 : ℝ) ^ a1 * |er| := by
      rw [hkr]
      calc |(3 : ℝ) ^ b1 * ec - (2 : ℝ) ^ a1 * er|
          ≤ |(3 : ℝ) ^ b1 * ec| + |(2 : ℝ) ^ a1 * er| := abs_sub _ _
        _ = (3 : ℝ) ^ b1 * |ec| + (2 : ℝ) ^ a1 * |er| := by
          rw [abs_mul, abs_mul, abs_of_pos hP3, abs_of_pos hP2]
    nlinarith
  -- main claim: M < 2^a1 3^b1
  have hbig : (M : ℝ) < (2 : ℝ) ^ a1 * (3 : ℝ) ^ b1 := by
    by_contra hcon
    push_neg at hcon
    -- then |k| < 1, so k = 0
    have hk1 : |(k : ℝ)| < 1 := by
      by_contra h1; push_neg at h1
      have : (M : ℝ) ≤ |(k : ℝ)| * M := by nlinarith
      nlinarith
    have hk0 : k = 0 := by
      have : |k| < 1 := by exact_mod_cast (show ((|k| : ℤ) : ℝ) < 1 by push_cast; exact hk1)
      exact Int.abs_lt_one_iff.mp this
    -- n 2^a1 = m 3^b1, so 3^b1 ∣ n
    have hdiv : (3 : ℤ) ^ b1 ∣ n := by
      have h' : (3 : ℤ) ^ b1 ∣ n * 2 ^ a1 := ⟨m, by linarith [hk0, hk]⟩
      have hcop : IsCoprime ((3 : ℤ) ^ b1) ((2 : ℤ) ^ a1) :=
        IsCoprime.pow (by rw [Int.isCoprime_iff_gcd_eq_one]; rfl)
      exact hcop.dvd_of_dvd_mul_right h'
    obtain ⟨z, hz⟩ := hdiv
    -- then θ is within 2ρ/M of the integer z
    have her' : er = (3 : ℝ) ^ b1 * (θ - z) := by
      simp only [her, resid, n] at hz ⊢
      rw [hz]; push_cast; ring
    have hθz : |θ - z| * M < 2 * ρ := by
      have h1 : |er| * (2 : ℝ) ^ A < ρ := hrow
      rw [her', abs_mul, abs_of_pos hP3] at h1
      have : |θ - z| * M ≤ |θ - z| * (2 * (2 : ℝ) ^ A * (3 : ℝ) ^ b1) :=
        mul_le_mul_of_nonneg_left hA2r.le (abs_nonneg _)
      nlinarith
    have h1 : 1 ≤ |resid θ| * M := by
      have := mul_le_mul_of_nonneg_right hθ hMpos.le
      rwa [div_mul_cancel₀ (1 : ℝ) hMpos.ne'] at this
    have h2 : |resid θ| ≤ |θ - z| := abs_resid_le_abs_sub_int θ z
    have : |resid θ| * M ≤ |θ - z| * M := mul_le_mul_of_nonneg_right h2 hMpos.le
    linarith
  -- conclude: log M < a1 log 2 + b1 log 3 ≤ 2 D log 3
  have hlt : Real.log M < a1 * Real.log 2 + b1 * Real.log 3 := by
    have := Real.log_lt_log hMpos hbig
    rwa [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow] at this
  have ha' : (a1 : ℝ) ≤ D := by exact_mod_cast hDa
  have hb' : (b1 : ℝ) ≤ D := by exact_mod_cast hDb
  nlinarith

end Erdos1146
