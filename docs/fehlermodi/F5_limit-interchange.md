---
id: blk-limit-exchange
f_mode: F5
title: "F5 — Illegitimate interchange"
type: blocker
tier: 1
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F5 — Illegitimate interchange

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 1** · Blocker ID `blk-limit-exchange`

> Conditionally convergent zero sums, contours or double series are freely rearranged.

The most frequent TECHNICAL error in flawed proofs; so far listed only as an error form in docs/35 and docs/56 (autopsy A6), not as a blocker of its own. Sum_rho converges only conditionally and pairwise symmetrically (rho <-> 1-conj(rho)); every rearrangement changes the value. Tier 1, because the error is demonstrable as soon as one looks for it -- it is not an open problem but a computational mistake.

## Diagnostic question

**Is every interchange justified by dominated convergence / uniform convergence?**

## Escape condition

Justify every interchange of limit, sum and integral individually by dominated or uniform convergence; keep the pairing rho <-> 1-conj(rho) throughout.

## Affected approaches (3)

- [[02_Riemann_von_Mangoldt_formula_explicit_formula]]
- [[26_Nash_failed_attempt]]
- [[27_other_disputed_claimed_proofs]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
