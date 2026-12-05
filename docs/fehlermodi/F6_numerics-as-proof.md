---
id: blk-finite-evidence
f_mode: F6
title: "F6 — Numerical extrapolation"
type: blocker
tier: 3
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F6 — Numerical extrapolation

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 3** · Blocker ID `blk-finite-evidence`

> Asymptotic behaviour is inferred from finite computation — the RH landscape has notorious counterexamples for this.

Not an obstacle to a proof, but a source of error in the assessment of evidence. The Mertens conjecture held up to 10^14 and is false. π(x) < Li(x) holds for every computable x and reverses at ~10^316. S(T) is small on average, but unbounded under RH. Numerics is systematically misleading in the RH context, because the relevant effects scale with log log x. docs/65 measures this blocker quantitatively for the first time: for four criteria it states up to which height numerical evidence carries at all -- for three of them the answer is, practically: not at all.

## Diagnostic question

**Is there an argument that does without the numerical table?**

## Escape condition

Not surmountable, only avoidable: numerics may generate and refute hypotheses, but never support them. A rigorous interval certificate (doc-54) is something different from a sample.

## Divergent classification

The independent classification from PR#5 rates this mode as Tier 1, this one as Tier 3. Both readings are defensible; see docs/55, section 'Wie robust ist die Tier-Einstufung?'.

## Machine-checkable

This blocker is the only one implemented as a test: `kb/counterexample.py` → `T5_rechts_von_1` (see [[60_counterexample_oracle]]).

## Affected approaches (8)

- [[06_Montgomery_pair_correlation_RMT]]
- [[16_Mertens_function_Riesz_criterion]]
- [[23_de_Bruijn_Newman_constant_Polymath15]]
- [[24_computational_verification]]
- [[35_obstructions_barriers]]
- [[39_Cramer_probabilistic_model]]
- [[61_negative_space_if_rh_is_false]]
- [[65_criterion_sensitivity]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
