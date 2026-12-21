import Mathlib
import Erdos1146.TwoAdic

/-!
# Residue counts for Proposition 10 (Section 8″, Step 2)

* **Binary.** For odd `k` and `j ≥ 4`, among any `2^(j-2)` consecutive exponents `t`, at least
  `2^(j-2)/4` of the residues `r = 3^t k mod 2^j` satisfy `2^j ≤ 8 r ≤ 7·2^j`
  (in fact at least `2^(j-3)`).  For `j = 1, 2, 3` every `t` qualifies.
* **Ternary.** For `3 ∤ k` and `j ≥ 1`, among any `2·3^(j-1)` consecutive exponents `t`, at least
  `(2·3^(j-1))/3` of the residues `r = 2^t k mod 3^j` satisfy `3^j ≤ 9 r ≤ 8·3^j`
  (in fact at least `14·3^(j-3)` for `j ≥ 3`, and all of them for `j ≤ 2`).

The proofs use only that `t ↦ r` is injective on a window of one period (from the order of `3`
modulo `2^j`, resp. of `4` modulo `3^j`), and that few odd residues (resp. few residues prime
to `3`) lie outside the middle interval.
-/

namespace Erdos1146

/-- Generic counting: if `g` is injective on `s` and maps every element failing `p` into `A`,
then at least `|s| - |A|` elements of `s` satisfy `p`. -/
lemma card_sub_le_card_filter (s A : Finset ℕ) (p : ℕ → Prop) [DecidablePred p] (g : ℕ → ℕ)
    (hinj : Set.InjOn g s) (hmaps : ∀ t ∈ s, ¬ p t → g t ∈ A) :
    s.card - A.card ≤ (s.filter p).card := by
  have h1 := Finset.card_filter_add_card_filter_not (s := s) p
  have h2 : (s.filter (fun t => ¬ p t)).card ≤ A.card := by
    apply Finset.card_le_card_of_injOn g
    · intro t ht
      rw [Finset.mem_coe, Finset.mem_filter] at ht
      exact Finset.mem_coe.mpr (hmaps t ht.1 ht.2)
    · intro a ha b hb hab
      rw [Finset.mem_coe, Finset.mem_filter] at ha hb
      exact hinj (Finset.mem_coe.mpr ha.1) (Finset.mem_coe.mpr hb.1) hab
  omega

/-! ## Binary -/

/-- `t ↦ 3^t k mod 2^(m+2)` is injective on any window of length `2^m` (`k` odd, `m ≥ 1`). -/
lemma three_pow_mul_mod_inj (m k t1 t2 : ℕ) (hm : 1 ≤ m) (hk : Odd k) (h12 : t1 < t2)
    (hd : t2 < t1 + 2 ^ m) (h : 3 ^ t1 * k % 2 ^ (m + 2) = 3 ^ t2 * k % 2 ^ (m + 2)) : False := by
  obtain ⟨d, rfl⟩ : ∃ d, t2 = t1 + d := ⟨t2 - t1, by omega⟩
  have hcop : Nat.Coprime (2 ^ (m + 2)) (3 ^ t1 * k) := by
    apply Nat.Coprime.pow_left
    apply Nat.Coprime.mul_right
    · exact Nat.Coprime.pow_right _ (by norm_num)
    · exact Nat.coprime_two_left.mpr hk
  have h' : 3 ^ t1 * k * 1 ≡ 3 ^ t1 * k * 3 ^ d [MOD 2 ^ (m + 2)] := by
    unfold Nat.ModEq
    rw [mul_one, show 3 ^ t1 * k * 3 ^ d = 3 ^ (t1 + d) * k by ring]
    exact h
  have h1 := Nat.ModEq.cancel_left_of_coprime hcop h'
  have hz : (3 : ZMod (2 ^ (m + 2))) ^ d = 1 := by
    have := (ZMod.natCast_eq_natCast_iff' 1 (3 ^ d) (2 ^ (m + 2))).mpr h1
    push_cast at this
    exact this.symm
  have hdvd := orderOf_dvd_of_pow_eq_one hz
  rw [orderOf_three m hm] at hdvd
  have := Nat.le_of_dvd (by omega) hdvd
  omega

lemma odd_three_pow_mul_mod (k t j : ℕ) (hk : Odd k) (hj : 1 ≤ j) :
    3 ^ t * k % 2 ^ j % 2 = 1 := by
  rw [Nat.mod_mod_of_dvd _ (dvd_pow_self 2 (by omega))]
  exact Nat.odd_iff.mp ((Odd.pow (by decide : Odd 3)).mul hk)

/-- Binary count, strong form: with `j = n + 4`, at least `2^(n+1) = 2^(j-3)` good exponents
in every window of length `2^(n+2) = 2^(j-2)`. -/
theorem binary_count_strong (k n t0 : ℕ) (hk : Odd k) :
    2 ^ (n + 1) ≤ ((Finset.Ico t0 (t0 + 2 ^ (n + 2))).filter (fun t =>
      2 ^ (n + 4) ≤ 8 * (3 ^ t * k % 2 ^ (n + 4)) ∧
        8 * (3 ^ t * k % 2 ^ (n + 4)) ≤ 7 * 2 ^ (n + 4))).card := by
  set N := 2 ^ n with hN
  have e1 : 2 ^ (n + 1) = 2 * N := by rw [hN]; ring
  have e2 : 2 ^ (n + 2) = 4 * N := by rw [hN]; ring
  have e3 : 2 ^ (n + 3) = 8 * N := by rw [hN]; ring
  have e4 : 2 ^ (n + 4) = 16 * N := by rw [hN]; ring
  have key := card_sub_le_card_filter (Finset.Ico t0 (t0 + 2 ^ (n + 2)))
    (Finset.range N ∪ Finset.Ico (7 * N) (8 * N))
    (fun t => 2 ^ (n + 4) ≤ 8 * (3 ^ t * k % 2 ^ (n + 4)) ∧
        8 * (3 ^ t * k % 2 ^ (n + 4)) ≤ 7 * 2 ^ (n + 4))
    (fun t => 3 ^ t * k % 2 ^ (n + 4) / 2) ?inj ?maps
  · have hA : (Finset.range N ∪ Finset.Ico (7 * N) (8 * N)).card ≤ 2 * N := by
      refine (Finset.card_union_le _ _).trans ?_
      rw [Finset.card_range, Nat.card_Ico]
      omega
    rw [Nat.card_Ico] at key
    omega
  case inj =>
    intro a ha b hb hab
    simp only [Finset.coe_Ico, Set.mem_Ico] at ha hb
    simp only at hab
    have oa := odd_three_pow_mul_mod k a (n + 4) hk (by omega)
    have ob := odd_three_pow_mul_mod k b (n + 4) hk (by omega)
    have hr : 3 ^ a * k % 2 ^ (n + 2 + 2) = 3 ^ b * k % 2 ^ (n + 2 + 2) := by
      show 3 ^ a * k % 2 ^ (n + 4) = 3 ^ b * k % 2 ^ (n + 4)
      omega
    rcases lt_trichotomy a b with h | h | h
    · exact (three_pow_mul_mod_inj (n + 2) k a b (by omega) hk h (by omega) hr).elim
    · exact h
    · exact (three_pow_mul_mod_inj (n + 2) k b a (by omega) hk h (by omega) hr.symm).elim
  case maps =>
    intro t _ hbad
    have o := odd_three_pow_mul_mod k t (n + 4) hk (by omega)
    have hlt := Nat.mod_lt (3 ^ t * k) (show 0 < 2 ^ (n + 4) by positivity)
    rw [Finset.mem_union, Finset.mem_range, Finset.mem_Ico]
    rw [e4] at hbad hlt o ⊢
    generalize 3 ^ t * k % (16 * N) = r at *
    omega

/-- **Binary count** (Step 2, `j ≥ 4`): for odd `k`, among any `2^(j-2)` consecutive `t`, at least
`2^(j-2)/4` have `r = 3^t k mod 2^j` with `2^j ≤ 8 r ≤ 7·2^j`. -/
theorem binary_count (k j t0 : ℕ) (hk : Odd k) (hj : 4 ≤ j) :
    2 ^ (j - 2) / 4 ≤ ((Finset.Ico t0 (t0 + 2 ^ (j - 2))).filter (fun t =>
      2 ^ j ≤ 8 * (3 ^ t * k % 2 ^ j) ∧ 8 * (3 ^ t * k % 2 ^ j) ≤ 7 * 2 ^ j)).card := by
  obtain ⟨n, rfl⟩ : ∃ n, j = n + 4 := ⟨j - 4, by omega⟩
  have hj2 : n + 4 - 2 = n + 2 := by omega
  rw [hj2]
  refine le_trans ?_ (binary_count_strong k n t0 hk)
  rw [show 2 ^ (n + 2) = 2 ^ n * 4 by ring, Nat.mul_div_cancel _ (by norm_num)]
  exact Nat.pow_le_pow_right (by norm_num) (by omega)

/-- **Binary, small `j`**: for `j = 1, 2, 3` and odd `k`, every `t` qualifies. -/
theorem binary_small (k j t : ℕ) (hk : Odd k) (hj1 : 1 ≤ j) (hj3 : j ≤ 3) :
    2 ^ j ≤ 8 * (3 ^ t * k % 2 ^ j) ∧ 8 * (3 ^ t * k % 2 ^ j) ≤ 7 * 2 ^ j := by
  have o := odd_three_pow_mul_mod k t j hk hj1
  have hlt := Nat.mod_lt (3 ^ t * k) (show 0 < 2 ^ j by positivity)
  generalize 3 ^ t * k % 2 ^ j = r at *
  interval_cases j <;> norm_num at hlt ⊢ <;> omega

/-! ## Ternary -/

/-- `4^(3^n) = 1 + 3^(n+1) u` with `3 ∤ u`. -/
lemma four_pow_three_pow (n : ℕ) : ∃ u, ¬ 3 ∣ u ∧ 4 ^ (3 ^ n) = 1 + 3 ^ (n + 1) * u := by
  induction n with
  | zero => exact ⟨1, by norm_num, by norm_num⟩
  | succ n ih =>
    obtain ⟨u, hu, h⟩ := ih
    refine ⟨u + 3 * (3 ^ n * u ^ 2 + 3 ^ (2 * n) * u ^ 3), ?_, ?_⟩
    · intro h3
      exact hu ((Nat.dvd_add_left (dvd_mul_right 3 _)).mp h3)
    · rw [pow_succ 3 n, pow_mul, h]; ring

/-- The order of `4` modulo `3^(n+2)` is `3^(n+1)`. -/
theorem orderOf_four (n : ℕ) : orderOf (4 : ZMod (3 ^ (n + 2))) = 3 ^ (n + 1) := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  apply orderOf_eq_prime_pow
  · intro h
    obtain ⟨u, hu, hpow⟩ := four_pow_three_pow n
    have hcast : ((4 ^ (3 ^ n) : ℕ) : ZMod (3 ^ (n + 2))) = ((1 : ℕ) : ZMod (3 ^ (n + 2))) := by
      push_cast; exact h
    rw [ZMod.natCast_eq_natCast_iff', hpow] at hcast
    have hdvd : 3 ^ (n + 2) ∣ 3 ^ (n + 1) * u := by
      have hmod := Nat.ModEq.symm hcast
      have := (Nat.modEq_iff_dvd' (by omega)).mp hmod
      simpa using this
    rw [show 3 ^ (n + 2) = 3 ^ (n + 1) * 3 by ring] at hdvd
    exact hu (Nat.dvd_of_mul_dvd_mul_left (by positivity) hdvd)
  · obtain ⟨u, _, hpow⟩ := four_pow_three_pow (n + 1)
    have hcast : ((4 ^ (3 ^ (n + 1)) : ℕ) : ZMod (3 ^ (n + 2))) = 1 := by
      rw [hpow, Nat.cast_add, Nat.cast_mul, ZMod.natCast_self, zero_mul, add_zero, Nat.cast_one]
    push_cast at hcast
    exact hcast

lemma two_pow_mod_three_of_odd (e : ℕ) : 2 ^ (2 * e + 1) % 3 = 2 := by
  rw [pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]
  norm_num

/-- `t ↦ 2^t k mod 3^(n+2)` is injective on any window of length `2·3^(n+1)` (`3 ∤ k`).
Equivalently, `2^d ≢ 1 (mod 3^(n+2))` for `0 < d < 2·3^(n+1)`. -/
lemma two_pow_mul_mod_inj (n k t1 t2 : ℕ) (hk : ¬ 3 ∣ k) (h12 : t1 < t2)
    (hd : t2 < t1 + 2 * 3 ^ (n + 1))
    (h : 2 ^ t1 * k % 3 ^ (n + 2) = 2 ^ t2 * k % 3 ^ (n + 2)) : False := by
  obtain ⟨d, rfl⟩ : ∃ d, t2 = t1 + d := ⟨t2 - t1, by omega⟩
  have hcop : Nat.Coprime (3 ^ (n + 2)) (2 ^ t1 * k) := by
    apply Nat.Coprime.pow_left
    apply Nat.Coprime.mul_right
    · exact Nat.Coprime.pow_right _ (by norm_num)
    · exact (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hk
  have h' : 2 ^ t1 * k * 1 ≡ 2 ^ t1 * k * 2 ^ d [MOD 3 ^ (n + 2)] := by
    unfold Nat.ModEq
    rw [mul_one, show 2 ^ t1 * k * 2 ^ d = 2 ^ (t1 + d) * k by ring]
    exact h
  have h1 := Nat.ModEq.cancel_left_of_coprime hcop h'
  have h3 : 1 % 3 = 2 ^ d % 3 := Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega)) h1
  obtain ⟨e, he | he⟩ := Nat.even_or_odd' d
  · subst he
    have h4 : 1 ≡ 4 ^ e [MOD 3 ^ (n + 2)] := by
      rw [show (4 : ℕ) ^ e = 2 ^ (2 * e) by rw [pow_mul]; norm_num]
      exact h1
    have hz : (4 : ZMod (3 ^ (n + 2))) ^ e = 1 := by
      have := (ZMod.natCast_eq_natCast_iff' 1 (4 ^ e) (3 ^ (n + 2))).mpr h4
      push_cast at this
      exact this.symm
    have hdvd := orderOf_dvd_of_pow_eq_one hz
    rw [orderOf_four n] at hdvd
    have := Nat.le_of_dvd (by omega) hdvd
    omega
  · subst he
    rw [two_pow_mod_three_of_odd] at h3
    omega

lemma two_pow_mul_mod_ne_zero (k t j : ℕ) (hk : ¬ 3 ∣ k) (hj : 1 ≤ j) :
    2 ^ t * k % 3 ^ j % 3 ≠ 0 := by
  rw [Nat.mod_mod_of_dvd _ (dvd_pow_self 3 (by omega))]
  intro h
  have hd : 3 ∣ 2 ^ t * k := Nat.dvd_of_mod_eq_zero h
  rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hd with h2 | h2
  · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h2
    omega
  · exact hk h2

/-- Ternary count, strong form: with `j = n + 3`, at least `14·3^n = 14·3^(j-3)` good exponents
in every window of length `2·3^(n+2) = 2·3^(j-1)`. -/
theorem ternary_count_strong (k n t0 : ℕ) (hk : ¬ 3 ∣ k) :
    14 * 3 ^ n ≤ ((Finset.Ico t0 (t0 + 2 * 3 ^ (n + 2))).filter (fun t =>
      3 ^ (n + 3) ≤ 9 * (2 ^ t * k % 3 ^ (n + 3)) ∧
        9 * (2 ^ t * k % 3 ^ (n + 3)) ≤ 8 * 3 ^ (n + 3))).card := by
  set N := 3 ^ n with hN
  have e2 : 3 ^ (n + 2) = 9 * N := by rw [hN]; ring
  have e3 : 3 ^ (n + 3) = 27 * N := by rw [hN]; ring
  have key := card_sub_le_card_filter (Finset.Ico t0 (t0 + 2 * 3 ^ (n + 2)))
    (Finset.range (2 * N) ∪ Finset.Ico (16 * N) (18 * N))
    (fun t => 3 ^ (n + 3) ≤ 9 * (2 ^ t * k % 3 ^ (n + 3)) ∧
        9 * (2 ^ t * k % 3 ^ (n + 3)) ≤ 8 * 3 ^ (n + 3))
    (fun t => 2 * (2 ^ t * k % 3 ^ (n + 3) / 3) + 2 ^ t * k % 3 ^ (n + 3) % 3 - 1) ?inj ?maps
  · have hA : (Finset.range (2 * N) ∪ Finset.Ico (16 * N) (18 * N)).card ≤ 4 * N := by
      refine (Finset.card_union_le _ _).trans ?_
      rw [Finset.card_range, Nat.card_Ico]
      omega
    rw [Nat.card_Ico] at key
    omega
  case inj =>
    intro a ha b hb hab
    simp only [Finset.coe_Ico, Set.mem_Ico] at ha hb
    simp only at hab
    have oa := two_pow_mul_mod_ne_zero k a (n + 3) hk (by omega)
    have ob := two_pow_mul_mod_ne_zero k b (n + 3) hk (by omega)
    have hr : 2 ^ a * k % 3 ^ (n + 1 + 2) = 2 ^ b * k % 3 ^ (n + 1 + 2) := by
      show 2 ^ a * k % 3 ^ (n + 3) = 2 ^ b * k % 3 ^ (n + 3)
      omega
    rcases lt_trichotomy a b with h | h | h
    · exact (two_pow_mul_mod_inj (n + 1) k a b hk h (by omega) hr).elim
    · exact h
    · exact (two_pow_mul_mod_inj (n + 1) k b a hk h (by omega) hr.symm).elim
  case maps =>
    intro t _ hbad
    have o := two_pow_mul_mod_ne_zero k t (n + 3) hk (by omega)
    have hlt := Nat.mod_lt (2 ^ t * k) (show 0 < 3 ^ (n + 3) by positivity)
    rw [Finset.mem_union, Finset.mem_range, Finset.mem_Ico]
    rw [e3] at hbad hlt o ⊢
    generalize 2 ^ t * k % (27 * N) = r at *
    omega

/-- Ternary, `j ≤ 2`: for `3 ∤ k` every `t` qualifies. -/
theorem ternary_small (k j t : ℕ) (hk : ¬ 3 ∣ k) (hj1 : 1 ≤ j) (hj2 : j ≤ 2) :
    3 ^ j ≤ 9 * (2 ^ t * k % 3 ^ j) ∧ 9 * (2 ^ t * k % 3 ^ j) ≤ 8 * 3 ^ j := by
  have o := two_pow_mul_mod_ne_zero k t j hk hj1
  have hlt := Nat.mod_lt (2 ^ t * k) (show 0 < 3 ^ j by positivity)
  generalize 2 ^ t * k % 3 ^ j = r at *
  interval_cases j <;> norm_num at hlt ⊢ <;> omega

/-- **Ternary count** (Step 2): for `3 ∤ k` and `j ≥ 1`, among any `2·3^(j-1)` consecutive `t`,
at least `(2·3^(j-1))/3` have `r = 2^t k mod 3^j` with `3^j ≤ 9 r ≤ 8·3^j`. -/
theorem ternary_count (k j t0 : ℕ) (hk : ¬ 3 ∣ k) (hj : 1 ≤ j) :
    (2 * 3 ^ (j - 1)) / 3 ≤ ((Finset.Ico t0 (t0 + 2 * 3 ^ (j - 1))).filter (fun t =>
      3 ^ j ≤ 9 * (2 ^ t * k % 3 ^ j) ∧ 9 * (2 ^ t * k % 3 ^ j) ≤ 8 * 3 ^ j)).card := by
  rcases (show j ≤ 2 ∨ 3 ≤ j by omega) with hsmall | hbig
  · rw [Finset.filter_true_of_mem (fun t _ => ternary_small k j t hk hj hsmall), Nat.card_Ico]
    omega
  · obtain ⟨n, rfl⟩ : ∃ n, j = n + 3 := ⟨j - 3, by omega⟩
    have hj1 : n + 3 - 1 = n + 2 := by omega
    rw [hj1]
    refine le_trans ?_ (ternary_count_strong k n t0 hk)
    rw [show 2 * 3 ^ (n + 2) = 3 * (6 * 3 ^ n) by ring, Nat.mul_div_cancel_left _ (by norm_num)]
    omega

end Erdos1146
