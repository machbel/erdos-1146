import Mathlib

/-!
# Lemma 1 (almost-invariance)

Abstract form: let `A ⊆ S ⊆ ℕ`, let `h ≥ 1` with `a + h ∈ S` for every `a ∈ A`, and suppose
`α n ≤ A(n)` for all `n` (this is what `σ(A) = α` gives). Then
`m_h(N) ≤ 2 (S(N) - α N)` for every `N ≥ h`, where `m_h(N)` counts the `n ≤ N - h` with
`1_A(n) ≠ 1_A(n+h)`. For `S = A + H` (with `0` adjoined) the hypotheses hold for every `h ∈ H`.
-/

namespace Erdos1146

open Finset

open Classical

/-- The counting function `X(n) = #(X ∩ [1,n])`. -/
noncomputable def cnt (X : Set ℕ) (n : ℕ) : ℕ := ((Icc 1 n).filter (fun k => k ∈ X)).card

/-- `m_h(N) = #{n ∈ [1, N-h] : 1_A(n) ≠ 1_A(n+h)}`. -/
noncomputable def mh (A : Set ℕ) (h N : ℕ) : ℕ :=
  ((Icc 1 (N - h)).filter (fun n => ¬ ((n ∈ A) ↔ (n + h ∈ A)))).card

lemma cnt_split (X : Set ℕ) {h N : ℕ} (hhN : h ≤ N) :
    cnt X N = cnt X h + ((Icc (h + 1) N).filter (fun k => k ∈ X)).card := by
  unfold cnt
  have hU : Icc 1 N = Icc 1 h ∪ Icc (h + 1) N := by
    ext k; simp only [mem_union, mem_Icc]; omega
  have hD : Disjoint (Icc 1 h) (Icc (h + 1) N) := by
    rw [disjoint_left]; intro k hk hk'; simp only [mem_Icc] at hk hk'; omega
  rw [hU, filter_union, card_union_of_disjoint (disjoint_filter_filter hD)]

lemma card_shift (A : Set ℕ) {h N : ℕ} (hhN : h ≤ N) :
    ((Icc 1 (N - h)).filter (fun n => n + h ∈ A)).card
      = ((Icc (h + 1) N).filter (fun k => k ∈ A)).card := by
  have : ((Icc 1 (N - h)).filter (fun n => n + h ∈ A)).image (· + h)
      = (Icc (h + 1) N).filter (fun k => k ∈ A) := by
    ext k
    simp only [mem_image, mem_filter, mem_Icc]
    constructor
    · rintro ⟨n, ⟨⟨h1, h2⟩, h3⟩, rfl⟩; exact ⟨⟨by omega, by omega⟩, h3⟩
    · rintro ⟨⟨h1, h2⟩, h3⟩
      exact ⟨k - h, ⟨⟨by omega, by omega⟩, by rwa [Nat.sub_add_cancel (by omega)]⟩,
        Nat.sub_add_cancel (by omega)⟩
  rw [← this, card_image_of_injective _ (add_left_injective h)]

/-- **Lemma 1.** -/
theorem lemma1 (A S : Set ℕ) (h N : ℕ) (hhN : h ≤ N) (α : ℝ) (hAS : A ⊆ S)
    (hshift : ∀ a ∈ A, a + h ∈ S) (hα : ∀ n, α * n ≤ cnt A n) :
    (mh A h N : ℝ) ≤ 2 * ((cnt S N : ℝ) - α * N) := by
  set I := Icc 1 (N - h)
  set X1 := I.filter (fun n => n ∈ A ∧ n + h ∉ A)
  set X2 := I.filter (fun n => n ∉ A ∧ n + h ∈ A)
  set Y := I.filter (fun n => n ∈ A ∧ n + h ∈ A)
  -- m = |X1| + |X2|
  have hm : mh A h N = X1.card + X2.card := by
    unfold mh
    rw [← card_union_of_disjoint]
    · congr 1; ext n; simp only [mem_filter, mem_union, X1, X2, I]; tauto
    · rw [disjoint_left]; intro n h1 h2
      simp only [mem_filter, X1, X2] at h1 h2; tauto
  -- |X1| ≤ S(N) - A(N)
  have hX1 : X1.card + cnt A N ≤ cnt S N := by
    have himg : X1.image (· + h) ⊆ (Icc 1 N).filter (fun k => k ∈ S ∧ k ∉ A) := by
      intro k hk
      simp only [mem_image, mem_filter, X1, I, mem_Icc] at hk ⊢
      obtain ⟨n, ⟨⟨h1, h2⟩, h3, h4⟩, rfl⟩ := hk
      exact ⟨⟨by omega, by omega⟩, hshift n h3, h4⟩
    have h1 : X1.card ≤ ((Icc 1 N).filter (fun k => k ∈ S ∧ k ∉ A)).card := by
      rw [← card_image_of_injective X1 (add_left_injective h)]; exact card_le_card himg
    have h2 : ((Icc 1 N).filter (fun k => k ∈ S ∧ k ∉ A)).card + cnt A N = cnt S N := by
      unfold cnt
      rw [← card_union_of_disjoint]
      · congr 1; ext k; simp only [mem_filter, mem_union]
        constructor
        · rintro (⟨hk, hS, _⟩ | ⟨hk, hA⟩); exacts [⟨hk, hS⟩, ⟨hk, hAS hA⟩]
        · rintro ⟨hk, hS⟩; by_cases hA : k ∈ A; exacts [Or.inr ⟨hk, hA⟩, Or.inl ⟨hk, hS, hA⟩]
      · rw [disjoint_left]; intro k h1 h2; simp only [mem_filter] at h1 h2; tauto
    omega
  -- |X2| + |Y| = A(N) - A(h) and |X1| + |Y| = A(N - h)
  have hX2 : X2.card + Y.card + cnt A h = cnt A N := by
    have : X2.card + Y.card = (I.filter (fun n => n + h ∈ A)).card := by
      rw [← card_union_of_disjoint]
      · congr 1; ext n; simp only [mem_filter, mem_union, X2, Y]; tauto
      · rw [disjoint_left]; intro n h1 h2; simp only [mem_filter, X2, Y] at h1 h2; tauto
    rw [this, card_shift A hhN, cnt_split A hhN]; ring
  have hY : X1.card + Y.card = cnt A (N - h) := by
    unfold cnt
    rw [← card_union_of_disjoint]
    · congr 1; ext n; simp only [mem_filter, mem_union, X1, Y, I]; tauto
    · rw [disjoint_left]; intro n h1 h2; simp only [mem_filter, X1, Y] at h1 h2; tauto
  -- combine with α h ≤ A(h), α (N-h) ≤ A(N-h), α N ≤ A(N)
  have e1 := hα h
  have e2 := hα (N - h)
  have e3 := hα N
  have hNh : ((N - h : ℕ) : ℝ) = N - h := by push_cast [Nat.cast_sub hhN]; ring
  rw [hNh] at e2
  rw [hm]; push_cast
  have c1 : (X1.card : ℝ) + cnt A N ≤ cnt S N := by exact_mod_cast hX1
  have c2 : (X2.card : ℝ) + Y.card + cnt A h = cnt A N := by exact_mod_cast hX2
  have c3 : (X1.card : ℝ) + Y.card = cnt A (N - h) := by exact_mod_cast hY
  nlinarith

/-- **Lemma 1, strictness.** If `0 < α < 1`, `α n ≤ A(n)` for all `n`, `A ⊆ S` and
`a + 1 ∈ S` for `a ∈ A`, then `S(N) > α N` for every `N ≥ 1`. -/
theorem lemma1_strict (A S : Set ℕ) (α : ℝ) (hα0 : 0 < α) (hα1 : α < 1) (hAS : A ⊆ S)
    (hshift : ∀ a ∈ A, a + 1 ∈ S) (hα : ∀ n, α * n ≤ cnt A n) (N : ℕ) (hN : 1 ≤ N) :
    α * N < cnt S N := by
  have hAS' : cnt A N ≤ cnt S N := by
    unfold cnt; apply card_le_card; intro k; simp only [mem_filter]
    exact fun ⟨hk, hA⟩ => ⟨hk, hAS hA⟩
  by_cases hall : ∀ k ∈ Icc 1 N, k ∈ A
  · have : cnt A N = N := by
      unfold cnt; rw [filter_true_of_mem hall]; simp
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
    have : (N : ℝ) ≤ cnt S N := by exact_mod_cast (this ▸ hAS')
    nlinarith
  · push_neg at hall
    -- 1 ∈ A because α > 0
    have h1A : 1 ∈ A := by
      have e1 := hα 1
      by_contra h1
      have hc0 : cnt A 1 = 0 := by
        unfold cnt; rw [card_eq_zero, filter_eq_empty_iff]
        intro k hk; simp only [mem_Icc] at hk; rwa [show k = 1 by omega]
      rw [hc0] at e1; simp at e1; linarith
    -- the least missing element t satisfies t ∈ S \ A
    have hex : ∃ t, t ∈ Icc 1 N ∧ t ∉ A := hall
    set t := Nat.find hex
    obtain ⟨htI, htA⟩ : t ∈ Icc 1 N ∧ t ∉ A := Nat.find_spec hex
    have ht2 : 2 ≤ t := by
      simp only [mem_Icc] at htI
      by_contra hlt; have : t = 1 := by omega
      exact htA (this ▸ h1A)
    have htm : t - 1 ∈ A := by
      have := Nat.find_min hex (show t - 1 < t by omega)
      push_neg at this
      exact this (by simp only [mem_Icc] at htI ⊢; omega)
    have htS : t ∈ S := by
      have := hshift (t - 1) htm; rwa [Nat.sub_add_cancel (by omega)] at this
    have hlt : cnt A N + 1 ≤ cnt S N := by
      unfold cnt
      have hsub : insert t ((Icc 1 N).filter (fun k => k ∈ A)) ⊆ (Icc 1 N).filter (fun k => k ∈ S) := by
        intro k hk
        rw [mem_insert] at hk
        rcases hk with rfl | hk
        · exact mem_filter.mpr ⟨htI, htS⟩
        · rw [mem_filter] at hk ⊢; exact ⟨hk.1, hAS hk.2⟩
      have := card_le_card hsub
      rwa [card_insert_of_notMem (by rw [mem_filter]; tauto)] at this
    have e := hα N
    have : ((cnt A N : ℕ) : ℝ) + 1 ≤ cnt S N := by exact_mod_cast hlt
    linarith

end Erdos1146
