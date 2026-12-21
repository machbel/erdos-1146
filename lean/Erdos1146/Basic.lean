import Mathlib

/-!
# Basic notions for Erdős problem #1146

`resid x = x - round x` is the signed distance from `x` to the nearest integer, so
`|resid x| = ‖x‖` in the notation of the paper (README.md).
-/

namespace Erdos1146

/-- Signed distance to the nearest integer. -/
noncomputable def resid (x : ℝ) : ℝ := x - round x

lemma abs_resid_le_half (x : ℝ) : |resid x| ≤ 1 / 2 := by
  unfold resid; exact abs_sub_round x

lemma abs_resid_le_abs_sub_int (x : ℝ) (z : ℤ) : |resid x| ≤ |x - z| := by
  unfold resid; exact round_le x z

lemma resid_intCast (z : ℤ) : resid (z : ℝ) = 0 := by
  simp [resid]

lemma resid_natCast (n : ℕ) : resid (n : ℝ) = 0 := by
  have := resid_intCast (n : ℤ); simpa using this

lemma round_eq_zero_of_abs_lt_half {y : ℝ} (hy : |y| < 1 / 2) : round y = 0 := by
  rw [round_eq, Int.floor_eq_iff]
  constructor
  · simp only [Int.cast_zero]; linarith [neg_abs_le y]
  · simp only [Int.cast_zero, zero_add]; linarith [le_abs_self y]

/-- If `q * resid x` is smaller than `1/2`, multiplying by the integer `q` multiplies the residue. -/
lemma resid_mul_of_small (q : ℤ) (x : ℝ) (h : |(q : ℝ) * resid x| < 1 / 2) :
    resid ((q : ℝ) * x) = (q : ℝ) * resid x := by
  have hx : (q : ℝ) * x = ((q * round x : ℤ) : ℝ) + (q : ℝ) * resid x := by
    unfold resid; push_cast; ring
  have hr : round ((q : ℝ) * x) = q * round x := by
    rw [hx, round_intCast_add, round_eq_zero_of_abs_lt_half h, add_zero]
  unfold resid at *
  rw [hr]; push_cast; ring

/-- **Orbit lemma.** If the orbit `x, qx, …, q^A x` stays within `ρ` of the integers and
`qρ ≤ 1/2`, then the residues just get multiplied by `q`, so `‖x‖ · q^A < ρ`. -/
lemma orbit_small (q : ℕ) (hq : 1 ≤ q) (ρ : ℝ) (hρ : (q : ℝ) * ρ ≤ 1 / 2) (x : ℝ) (A : ℕ)
    (h : ∀ a ≤ A, |resid ((q : ℝ) ^ a * x)| < ρ) : |resid x| * (q : ℝ) ^ A < ρ := by
  have hq0 : (0 : ℝ) < q := by exact_mod_cast hq
  have key : ∀ a ≤ A, resid ((q : ℝ) ^ a * x) = (q : ℝ) ^ a * resid x := by
    intro a
    induction a with
    | zero => intro _; simp
    | succ a ih =>
      intro ha
      have ih' := ih (by omega)
      have hsmall : |((q : ℤ) : ℝ) * resid ((q : ℝ) ^ a * x)| < 1 / 2 := by
        rw [abs_mul]; push_cast
        rw [abs_of_pos hq0]
        calc (q : ℝ) * |resid ((q : ℝ) ^ a * x)| < q * ρ :=
              mul_lt_mul_of_pos_left (h a (by omega)) hq0
          _ ≤ 1 / 2 := hρ
      have := resid_mul_of_small (q : ℤ) ((q : ℝ) ^ a * x) hsmall
      push_cast at this
      rw [pow_succ, mul_comm ((q : ℝ) ^ a) (q : ℝ), mul_assoc, this, ih']
      ring
  have := h A le_rfl
  rw [key A le_rfl, abs_mul, abs_of_pos (pow_pos hq0 A)] at this
  linarith [mul_comm (|resid x|) ((q : ℝ) ^ A)]

end Erdos1146
