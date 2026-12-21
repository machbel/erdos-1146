import Mathlib

/-!
# The 2-adic input of Lemma 9

For `m ≥ 1`, `3^(2^m) = 1 + 2^(m+2) u` with `u` odd; hence the multiplicative order of `3`
modulo `2^(m+2)` is `2^m`, and `3^b mod 2^j` is periodic in `b` with period `2^(j-2)`.
-/

namespace Erdos1146

lemma three_pow_two_pow (m : ℕ) (hm : 1 ≤ m) :
    ∃ u, Odd u ∧ 3 ^ (2 ^ m) = 1 + 2 ^ (m + 2) * u := by
  induction m with
  | zero => omega
  | succ m ih =>
    rcases Nat.eq_zero_or_pos m with rfl | hm'
    · exact ⟨1, odd_one, by norm_num⟩
    · obtain ⟨u, hu, h⟩ := ih hm'
      refine ⟨u + 2 ^ (m + 1) * u ^ 2, ?_, ?_⟩
      · have : Even (2 ^ (m + 1) * u ^ 2) :=
          (Nat.even_pow.mpr ⟨even_two, by omega⟩).mul_right _
        exact hu.add_even this
      · rw [pow_succ, pow_mul, h]; ring

/-- The order of `3` modulo `2^(m+2)` is `2^m` (`m ≥ 1`). -/
theorem orderOf_three (m : ℕ) (hm : 1 ≤ m) : orderOf (3 : ZMod (2 ^ (m + 2))) = 2 ^ m := by
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
  apply orderOf_eq_prime_pow
  · intro h
    rcases Nat.eq_zero_or_pos k with rfl | hk
    · revert h; decide
    · obtain ⟨u, hu, hpow⟩ := three_pow_two_pow k hk
      have hcast : ((3 ^ (2 ^ k) : ℕ) : ZMod (2 ^ (k + 1 + 2))) = ((1 : ℕ) : ZMod (2 ^ (k + 1 + 2))) := by
        push_cast; exact h
      rw [ZMod.natCast_eq_natCast_iff', hpow] at hcast
      have hdvd : 2 ^ (k + 1 + 2) ∣ 2 ^ (k + 2) * u := by
        have h1 : (1 + 2 ^ (k + 2) * u) % 2 ^ (k + 1 + 2) = 1 % 2 ^ (k + 1 + 2) := hcast
        have hmod := Nat.ModEq.symm h1
        have := (Nat.modEq_iff_dvd' (by omega)).mp hmod
        simpa using this
      have h2 : 2 ^ (k + 1 + 2) = 2 ^ (k + 2) * 2 := by ring
      rw [h2] at hdvd
      have := Nat.dvd_of_mul_dvd_mul_left (by positivity) hdvd
      have hodd := Nat.odd_iff.mp hu
      omega
  · obtain ⟨u, _, hpow⟩ := three_pow_two_pow (k + 1) (by omega)
    have hcast : ((3 ^ (2 ^ (k + 1)) : ℕ) : ZMod (2 ^ (k + 1 + 2))) = 1 := by
      rw [hpow, Nat.cast_add, Nat.cast_mul, ZMod.natCast_self, zero_mul, add_zero, Nat.cast_one]
    push_cast at hcast
    exact hcast

/-- Periodicity: `3^(b + 2^m) ≡ 3^b (mod 2^(m+2))` for `m ≥ 1`. -/
theorem three_pow_periodic (m b : ℕ) (hm : 1 ≤ m) :
    (3 : ZMod (2 ^ (m + 2))) ^ (b + 2 ^ m) = 3 ^ b := by
  have h := pow_orderOf_eq_one (3 : ZMod (2 ^ (m + 2)))
  rw [orderOf_three m hm] at h
  rw [pow_add (3 : ZMod (2 ^ (m + 2))) b (2 ^ m), h, mul_one]

/-- The powers `3^i`, `i < 2^m`, are pairwise distinct modulo `2^(m+2)`. -/
theorem three_pow_injective (m : ℕ) (hm : 1 ≤ m) {i j : ℕ} (hi : i < 2 ^ m) (hj : j < 2 ^ m)
    (h : (3 : ZMod (2 ^ (m + 2))) ^ i = 3 ^ j) : i = j := by
  have := pow_injOn_Iio_orderOf (x := (3 : ZMod (2 ^ (m + 2))))
  rw [orderOf_three m hm] at this
  exact this hi hj h

end Erdos1146
