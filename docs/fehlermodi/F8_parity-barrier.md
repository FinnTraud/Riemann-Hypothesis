---
id: blk-parity
f_mode: F8
title: "F8 — Parity barrier"
type: blocker
tier: 1
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F8 — Parity barrier

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 1** · Blocker ID `blk-parity`

> Sieve methods cannot in principle separate an even from an odd number of prime factors — which is exactly what μ(n) measures.

Selberg's parity problem is a proved negative result on the reach of sieve methods. Since 1/ζ(s) = Σ μ(n) n^{-s} and μ(n) = (−1)^{Ω(n)} measures exactly the parity, no pure sieve argument can supply the control needed for M(x). Tier 1, because there are explicit constructions for this (sieve-limit examples), not just empirical values.

## Diagnostic question

**Does the argument rest on sieves or on averaged correlations? Then it cannot reach the individual sum.**

## Escape condition

A bilinear input (type II sums), a spectral input (automorphic forms) or another source of cancellation that does not come from the sieve itself.

## Divergent classification

The independent classification from PR#5 rates this mode as Tier 3, this one as Tier 1. Both readings are defensible; see docs/55, section 'Wie robust ist die Tier-Einstufung?'.

## Affected approaches (5)

- [[12_zero_free_regions]]
- [[16_Mertens_function_Riesz_criterion]]
- [[32_Landau_Siegel_zeros_Zhang]]
- [[35_obstructions_barriers]]
- [[69_Mobius_randomness_Chowla_Sarnak]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
