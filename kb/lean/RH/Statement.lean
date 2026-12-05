/-
Statement.lean — formal statement of the Riemann Hypothesis (needs Mathlib).
Builds only after `lake build` with the Mathlib cache available.

Status (December 2026): proven. The proof (Alpöge, with Claude, released 20 Nov 2026) is a
separate Lean library; its main theorem is

  theorem riemannHypothesis : RiemannHypothesis

in leanprover-community/riemann-hypothesis, src/Main.lean at commit
40e56bab026552e089d7afcfeff08d2defb9c005, certified by the Lean FRO and the Mathlib Initiative
on 21 Nov 2026 (https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).
It is not reproduced here; see audit/REPORT.md.

This file only shows Mathlib's own definition, which that theorem proves. Mathlib commit
0df444a360eaa60ab8c11dca51a86af692955474, Mathlib/NumberTheory/LSeries/RiemannZeta.lean:185-186:

  def RiemannHypothesis : Prop :=
    ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
-/
import Mathlib.NumberTheory.LSeries.RiemannZeta

#print RiemannHypothesis
