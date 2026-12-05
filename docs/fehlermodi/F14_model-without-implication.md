---
id: blk-model-circularity
f_mode: F14
title: "F14 — Circularity of the model assumption"
type: blocker
tier: 3
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F14 — Circularity of the model assumption

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 3** · Blocker ID `blk-model-circularity`

> Random-matrix and probabilistic models presuppose the RH in order to be formulated at all.

The GUE statistics of the zeros is formulated after 'unfolding' — this requires the zeros as a real sequence, which already uses the RH. Montgomery's pair-correlation theorem is proved under RH. Cramér's model is a heuristic and was refuted by Maier in an important regime. Models thus supply predictions and plausibility, but no direction of implication towards the RH. An exception, and therefore noteworthy: doc-53 shows pair-correlation results WITHOUT RH.

## Diagnostic question

**What in the model would break if a zero lay off the line? If nothing: no route to a proof.**

## Escape condition

Unconditional formulation: statements about zeros without assuming that they lie on the line (doc-53 is the prototype).

## Affected approaches (8)

- [[06_Montgomery_pair_correlation_RMT]]
- [[07_Keating_Snaith_moments]]
- [[33_statistical_mechanics_Lee_Yang]]
- [[39_Cramer_probabilistic_model]]
- [[53_pair_correlation_alternative_hypothesis]]
- [[74_hybrid_Euler_Hadamard_product]]
- [[75_extreme_values_FHK_multiplicative_chaos]]
- [[76_higher_correlations_Rudnick_Sarnak]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
