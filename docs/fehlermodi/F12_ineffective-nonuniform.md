---
id: blk-ineffective-constants
f_mode: F12
title: "F12 — Ineffective or non-uniform constants"
type: blocker
tier: 2
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F12 — Ineffective or non-uniform constants

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 2** · Blocker ID `blk-ineffective-constants`

> Bounds are not explicit or not uniform in height and conductor.

A result with an ineffective constant cannot be translated into a computation and cannot be combined with other bounds. This concerns in particular the context of Landau-Siegel zeros (doc-32), where ineffectivity is historically the central hurdle, and the explicit front (doc-49, doc-54), whose entire purpose is to make constants effective. Taken over from the independent classification in PR#5 (there F12); it was missing in this taxonomy.

## Diagnostic question

**Are all constants explicit and uniform in T and in the conductor q?**

## Escape condition

State all constants explicitly and prove uniformity in T and in the conductor q. This is exactly what the ANTEDB program (doc-54) does.

## Affected approaches (3)

- [[32_Landau_Siegel_zeros_Zhang]]
- [[49_live_analytic_frontier]]
- [[54_machine_assisted_number_theory_ANTEDB_Lean]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
