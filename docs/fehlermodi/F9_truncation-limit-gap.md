---
id: blk-limit-interchange
f_mode: F9
title: "F9 — Convergence / limit-passage gap"
type: blocker
tier: 2
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F9 — Convergence / limit-passage gap

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 2** · Blocker ID `blk-limit-interchange`

> Proved for every finite truncation — the passage to the limit was open.

A technically distinct blocker, often confused with blk-positivity-circular. Here the statement is a theorem for every cutoff Λ (or every N, every d); what is missing is uniform control in the passage to the limit. This is qualitatively different from a mere equivalence: there is a sequence of proved statements converging on the goal, and the remaining gap is a compactness or uniformity statement. Approaches with this blocker therefore provide the most honest near-miss candidates (see docs/58).

## Diagnostic question

**Is there a uniform bound independent of N — or only pointwise results per N?**

## Escape condition

A bound INDEPENDENT of Λ (or N, d) — compactness, equicontinuity or an explicit error estimate that permits the passage to the limit.

## Affected approaches (6)

- [[11_Connes_Moscovici_prolate_spheroidal]]
- [[13_Nyman_Beurling_Baez_Duarte]]
- [[29_Jensen_Polya_Laguerre_Polya_GORZ]]
- [[44_Lapidus_fractal_strings_spectral_operator]]
- [[52_Connes_truncated_Weil_spectral_realization]]
- [[67_Turan_power_sums_partial_sums]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
