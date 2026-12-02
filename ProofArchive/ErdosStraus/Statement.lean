module

public import Mathlib.Algebra.Field.Rat

/-! # The Erdős–Straus conjecture

The classical formulation allows repeated positive denominators.
Source: https://mathworld.wolfram.com/Erdos-StrausConjecture.html
-/

namespace ProofArchive.ErdosStraus

/-- Every natural number at least two admits the indicated three-term unit-fraction expansion. -/
@[expose] public def Statement : Prop :=
  ∀ n : ℕ, 2 ≤ n →
    ∃ x y z : ℕ, 0 < x ∧ 0 < y ∧ 0 < z ∧
      (4 : ℚ) / (n : ℚ) = 1 / (x : ℚ) + 1 / (y : ℚ) + 1 / (z : ℚ)

end ProofArchive.ErdosStraus
