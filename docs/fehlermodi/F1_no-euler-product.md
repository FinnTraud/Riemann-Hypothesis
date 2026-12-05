---
id: blk-euler-blindness
f_mode: F1
title: "F1 — Euler blindness"
type: blocker
tier: 1
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F1 — Euler blindness

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 1** · Blocker ID `blk-euler-blindness`

> The argument uses only the functional equation, continuation and growth — it would hold equally for Davenport–Heilbronn and is therefore wrong.

The hardest known obstruction, because it has an explicit COUNTEREXAMPLE. The Davenport–Heilbronn function has a functional equation of ζ type, analytic continuation, real Dirichlet coefficients and ζ-like growth — and zeros off the critical line. Any proof that uses only these properties is therefore refuted before one reads it. This blocker is the only one that is MACHINE-CHECKABLE: kb/counterexample.py runs the argument against DH.

## Diagnostic question

**Would the same proof go through for the Davenport–Heilbronn function?**

## Escape condition

At least one proof step must use a property that is PROVABLY FALSE for Davenport–Heilbronn — in practice always: multiplicativity of the coefficients / Euler product.

## Machine-checkable

This blocker is the only one implemented as a test: `kb/counterexample.py` → `T2_euler_produkt` (see [[60_counterexample_oracle]]).

## Affected approaches (7)

- [[25_Atiyah_2018_failed_proof]]
- [[27_other_disputed_claimed_proofs]]
- [[35_obstructions_barriers]]
- [[43_Epstein_zeta_Selberg_class_rigidity]]
- [[46_Voronin_universality]]
- [[67_Turan_power_sums_partial_sums]]
- [[73_Tate_thesis_adelic_analysis]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
