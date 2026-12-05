---
id: blk-proportion-ceiling
f_mode: F13
title: "F13 — Proportion ceiling of mollifier methods"
type: blocker
tier: 2
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F13 — Proportion ceiling of mollifier methods

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 2** · Blocker ID `blk-proportion-ceiling`

> The Levinson/Conrey technique yields a positive proportion, but is structurally capped far below 100 %.

The mollifier method shows that a positive proportion of the zeros lies on the line (Levinson 1/3, Conrey 2/5, today >41 %). The bound has been growing for 50 years in steps of tenths of a percent. The reason is structural: the length of the mollifier is limited by the available moment estimates, and even an ideal mollifier does not yield 100 %. Important: 100 % in the density sense would in any case NOT be the RH — a set of zeros of density 0 off the line would remain admissible.

## Diagnostic question

**Which mean-value theorem limits the method, and what would be needed to reach 100 percent?**

## Escape condition

A mechanism that captures ALL zeros instead of a proportion — proportion methods cannot in principle complete the RH, not even in the limit.

## Divergent classification

The independent classification from PR#5 rates this mode as Tier 3, this one as Tier 2. Both readings are defensible; see docs/55, section 'Wie robust ist die Tier-Einstufung?'.

## Affected approaches (6)

- [[03_Hardy_1914_infinitely_many_zeros]]
- [[04_Levinson_Conrey_positive_proportion]]
- [[07_Keating_Snaith_moments]]
- [[17_Lindelof_density_hypothesis]]
- [[22_Guth_Maynard_2024]]
- [[66_Speiser_zeros_of_zeta_prime]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
