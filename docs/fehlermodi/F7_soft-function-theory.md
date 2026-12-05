---
id: blk-softness
f_mode: F7
title: "F7 — Softness barrier (Voronin)"
type: blocker
tier: 1
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F7 — Softness barrier (Voronin)

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 1** · Blocker ID `blk-softness`

> In the critical strip ζ approximates EVERY zero-free analytic function — 'soft' arguments therefore cannot work.

Voronin's universality theorem is a meta-obstruction: in the strip 1/2 < Re s < 1, ζ comes arbitrarily close to any given zero-free holomorphic function. A proof that uses only general function-theoretic properties (growth, normality, approximation behaviour) therefore cannot single out the critical line — there ζ locally behaves like 'anything at all'. Only RIGID, global and arithmetic properties can enforce the line.

## Diagnostic question

**Would the argument also hold for the Hurwitz ζ with a transcendental parameter?**

## Escape condition

The argument must use a global rigidity property (Euler product, degree in the Selberg class, trace formula) that is not visible through local approximation.

## Affected approaches (4)

- [[27_other_disputed_claimed_proofs]]
- [[43_Epstein_zeta_Selberg_class_rigidity]]
- [[46_Voronin_universality]]
- [[77_Bagchi_strong_recurrence]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
