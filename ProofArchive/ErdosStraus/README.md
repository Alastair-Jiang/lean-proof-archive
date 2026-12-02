# Erdős–Straus conjecture

**Catalog entry** `erdos-straus` · [Statement](Statement.lean) · [Proof entry point](Proof.lean)

For each integer $n\ge 2$, there are positive integers $x,y,z$ such that

$$
\frac{4}{n}=\frac{1}{x}+\frac{1}{y}+\frac{1}{z}.
$$

| Part of the statement | Lean representation |
| --- | --- |
| All integers from two onwards | `∀ n : ℕ, 2 ≤ n → …` |
| Three positive denominators | `∃ x y z : ℕ, 0 < x ∧ 0 < y ∧ 0 < z ∧ …` |
| Equality of fractions | All four denominators are cast to `ℚ` before division. |
| Repeated denominators | Permitted. There is no ordering or distinctness assumption. |

The conjecture is due to Paul Erdős and Ernst G. Straus. The formulation follows [Eric W. Weisstein, *Erdős–Straus Conjecture*, MathWorld](https://mathworld.wolfram.com/Erdos-StrausConjecture.html).

The Lean declaration is `ProofArchive.ErdosStraus.Statement`. The [catalog](../../catalog.json) records whether a theorem currently establishes it. A result for primes, one residue class, or a finite range needs its own stated hypotheses. To support the full entry, such results must be joined by a Lean proof covering every integer in the displayed range.
