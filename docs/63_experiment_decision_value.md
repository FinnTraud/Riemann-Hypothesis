---
id: doc-63
number: 63
title: "Decision Value of Experiments: Which Result Kills Which Cluster?"
category: meta
status: meta
tags: [experiment-design, information-gain, decision-value, prioritization]
source_file: 63_experiment_decision_value.md
lang: en
---

# Decision Value of Experiments: Which Result Kills Which Cluster?

**Category:** Meta / research economics
**Related:** `docs/55` (blocker matrix) · `docs/57` (open directions) · `docs/58` (near miss) · `docs/60` (oracle) · `kb/experiment.py`

> **Status note (December 2026):** Written before the proof of the RH (Alpöge, Lean 4,
> 20 Nov 2026, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative statement,
> 21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> Sernau's shorter editions, 25 Nov 2026, https://github.com/lsernau/grh-lean). The proof is
> machine-checked; there is no refereed human-readable proof yet. The ranking below is a
> historical research-planning document; the "open" entries in the status column mean
> "not carried out in this repo".

## The selection criterion

The experiment log (`kb/experiment.py`) makes experiments reproducible.
It does not say **which** one one should run. For that a
criterion is needed, and it is not "how interesting is the question", but:

> **How many approaches would the result reclassify — and that for *every*
> possible outcome?**

The hardest rule of this document follows immediately:

> **An experiment whose result can be predicted has
> information value zero.** No matter how laborious it is.

This hits the bulk of numerical RH work. "We computed λ_n up to n = 1000
and all were positive" — the result was fixed beforehand, and
`docs/57` U1 shows quantitatively that it excludes nothing even if
one believes it (reach γ ≈ 3.6, below the first ζ zero).

## Assessment grid

| Axis | Question |
|---|---|
| **Predictability** | Do I already know the result? If so → value 0, independent of the rest |
| **Two-sidedness** | Are *both* outcomes informative, or only one? |
| **Reach** | How many blockers/approaches (`docs/55`) would the result reshuffle? |
| **Cost** | Computing time, implementation effort, prior knowledge required |

## The ranking

### ① Truncated Weil form against Davenport–Heilbronn
*(`docs/57` U2 · cost: high · reach: `blk-limit-interchange`, `blk-euler-blindness`, `doc-52`)*

| Outcome | What it means |
|---|---|
| **Positivity fails at finite Λ** | The finite construction already contains the arithmetic information that separates DH from ζ. One can say *which* term does this — the Euler entry point would be localized. |
| **Positivity holds for DH at every reachable Λ** | The finite construction is Euler-blind; the **entire** arithmetic burden lies in the passage to the limit. This explains why precisely this step is so hard. |
| **Construction not definable for DH at all** | The separation is already built into the definition — then it should be said where. |

**All three outcomes are informative, and none is predictable.** This is
the optimum. It is also the only experiment on the list that directly concerns the
top-ranked approach of the near-miss ranking (`docs/58`).

### ② Negative controls for d_N, Robin and Λ
*(`docs/57` U1 · cost: small–medium · reach: `blk-finite-evidence`, `blk-equivalence-trap`, five documents)*

For the Li criterion the analysis is computed: sensitivity ~ γ².
Open were the same analysis for d_N (Báez-Duarte), Robin and the
Λ bounds.

- **Outcome A — similarly bad scaling.** Then the finding from U1 holds
  for the whole family of criteria: **numerical criterion checking is
  systematically worthless as RH evidence.** This would correct the evidence assessment in
  at least five documents.
- **Outcome B — one criterion scales markedly better.** Then a
  numerically superior criterion has been identified, and that is immediately
  practically usable.

Two-sided informative, low cost, broad reach. **Best
cost-benefit ratio of the list.**

> ✅ **Carried out.** Result: `docs/65`. **Outcome A occurred** — all
> three criteria examined scale badly, but in three different ways.
> In addition a finding emerged that was in neither of the two predictions:
> the **compressibility of the test objects** is an assessment axis of its own and
> sharply separates Robin from d_N. This is the normal case for a well-chosen
> experiment — the yield lay partly beside the question asked.

### ③ Epstein zeta as a second test vector
*(`docs/59`, `docs/60` · cost: medium · reach: `blk-euler-blindness`, resistance to objections)*

Not new mathematics, but the removal of a recurring objection:
Davenport–Heilbronn is "artificial". The Epstein zeta of a quadratic form
with class number > 1 is a natural arithmetic object and violates the
RH nonetheless. Result predictable (**value by our own rule: low**) —
the benefit lies not in gain of insight but in the resilience of the
oracle against criticism. Honestly to be labelled as what it is:
tool building, not an experiment.

### ④ Spectral statistics of the finite model vs. Alternative Hypothesis
*(`docs/57` U3 · cost: medium, after ① · reach: `blk-model-circularity`, `doc-52`, `doc-53`)*

For the finite model the zero location is a theorem, not a postulate — the
statistics are thus **unconditionally** computable and bypass the circularity that
burdens GUE comparisons for ζ. Agreement with ζ would be a fidelity proof
of the model; deviation says which structure the truncation destroys.
Two-sided informative, but dependent on ①.

### ⑤ Formalization of the obstructions
*(`docs/57` U6 · cost: high, but plannable · reach: `blk-unverifiable`)*

Not an experiment in the strict sense — there is no unknown outcome. Placed
here because it is the **only** position of the list without research risk:
it requires only work and addresses the only blocker with an escape condition attainable
today (`docs/55`, observation 6).

### ⑥ Compute higher — verify more zeros
*(cost: very high · reach: **zero**)*

Placed here to be explicitly **discouraged**. Result fully
predictable; `blk-finite-evidence` explains why it proves nothing even on success;
`docs/61` shows that a counterexample would have to lie above γ ≈ 3·10¹² and
there is in principle numerically undiscoverable. **Value 0 at
highest cost** — the worst combination in the field, and at the same time the
most widespread form of numerical RH work.

## Summary

| Rank | Experiment | Two-sided? | Predictable? | Cost | Reach | Status |
|---|---|:-:|:-:|---|---|---|
| ① | Weil truncation vs. DH | ✅ | no | high | broad | open |
| ② | Negative controls d_N/Robin/Λ | ✅ | no | **small** | broad | ✅ **done** → `docs/65` |
| ③ | Epstein as test vector | ❌ | **yes** | medium | narrow (tool building) | open |
| ④ | Spectral statistics finite model | ✅ | no | medium | medium | open |
| ⑤ | Formalize obstructions | — | yes | high | narrow, but safe | open |
| ⑥ | Compute higher | ❌ | **yes** | very high | **zero** | discouraged |

**Status:** ② has been carried out (`docs/65`). Next recommendation: **①** — the
only remaining experiment where all outcomes are informative and which
directly concerns the top-ranked approach of the near-miss ranking.

## Relation to docs/58

`docs/58` shows that near-miss score and prospects of success are anticorrelated:
what is measurable is exhausted; what would be consequential produces no measured values.
This document is the practical flip side of that.

> An experiment can only start where something is measurable. Therefore
> **no** experiment can directly attack the three score-0 gaps (Weil positivity, canonical
> operator, geometry over Spec(ℤ)).

What experiments can do is **clearing away**: they show which of the
measurable approaches drop out, and thereby sharpen the question that then has to be
answered by other means. Experiment ① is the most valuable for exactly this reason — it would say whether the work on the most promising program
is to be done at the finite construction or at the passage to the limit.

## Sources
This document contains no mathematical claims. The
sensitivity results it rests on are documented in `docs/57` and
`docs/60` and reproducible via `kb/counterexample.py`.
Proof status: [Alpöge (2026)](https://alpo.ge/remark.pdf) ·
[Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
[Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean).

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (4)
> - *benutzt* → [[55_failure_taxonomy|55 · Muster im Scheitern]] — Bemisst Experimente an der Reichweite in der Blocker-Matrix.
> - *benutzt* → [[57_untried_directions|57 · Noch nicht Versuchtes]] — Priorisiert die dort abgeleiteten Richtungen.
> - *benutzt* → [[58_gap_registry_near_miss|58 · GAP-Registry & Near-Miss-Bewertung]] — Kehrseite des Near-Miss-Befunds: messbar heisst ausgereizt.
> - ← *wird benutzt von* [[65_criterion_sensitivity|65 · Sensitivität der Kriterien]] — Ist Experiment (2) der Entscheidungswert-Rangliste.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
