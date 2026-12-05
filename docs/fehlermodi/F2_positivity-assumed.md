---
id: blk-positivity-circular
f_mode: F2
title: "F2 — Circular positivity"
type: blocker
tier: 2
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F2 — Circular positivity

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 2** · Blocker ID `blk-positivity-circular`

> The RH is reduced to a positivity statement that is itself only shown to be equivalent, never proved independently.

By far the most frequent blocker. An approach shows: RH ⟺ (quadratic form ≥ 0) or (function has only real zeros). This is a real gain of insight into the STRUCTURE of the statement, but no progress in proof strength: the positivity is exactly as hard as the RH. A proof only arises when the positivity follows from an independent source (intersection theory, spectral theorem, representation theory) — not from the location of the zeros, which is what one wants to prove.

## Diagnostic question

**Where exactly does the sign come from? Is there a polarized geometry that enforces it?**

## Escape condition

The positivity must follow from a structure defined independently of the location of the zeros. In the proved case 𝔽_q (doc-18) the intersection form on the surface C×C does this — there positivity is a theorem of geometry, not a reformulation of the goal.

## Affected approaches (11)

- [[10_Connes_noncommutative_geometry]]
- [[13_Nyman_Beurling_Baez_Duarte]]
- [[14_Li_criterion_Bombieri_Lagarias_Weil_positivity]]
- [[20_de_Branges_Hilbert_spaces]]
- [[23_de_Bruijn_Newman_constant_Polymath15]]
- [[25_Atiyah_2018_failed_proof]]
- [[29_Jensen_Polya_Laguerre_Polya_GORZ]]
- [[33_statistical_mechanics_Lee_Yang]]
- [[45_further_equivalent_criteria]]
- [[52_Connes_truncated_Weil_spectral_realization]]
- [[71_standard_conjectures_motives_positivity]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
