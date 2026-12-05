---
id: blk-unverifiable
f_mode: F15
title: "F15 — Non-verifiability"
type: blocker
tier: 3
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F15 — Non-verifiability

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 3** · Blocker ID `blk-unverifiable`

> There is no checkable proof text — either none at all, or one whose foundation is unpublished, or one that nobody checks any more.

A sociological-epistemic blocker that says nothing mathematically about the RH, but really shapes the landscape of errors. Three forms: (a) no artifact — Nash 1959 left no proof text; (b) unpublished foundation — Atiyah's RH argument was supposed to follow 'easily' from a never-refereed theorem about the Todd function; (c) verification fatigue — de Branges submitted repeatedly revised versions over three decades until the community effectively stopped checking. In all three cases the status is not 'wrong' but 'undecidable with reasonable effort'. This is exactly where formalization and machine verification come in (doc-37, doc-54): they make the verification effort independent of reputation and patience.

## Diagnostic question

**Is every step machine- or expert-checkable? Is there a minimal example on which the argument would have to fail if it were wrong?**

## Escape condition

A complete, public, self-contained proof text — ideally machine-checked. This was the only escape condition in the collection that was already technically attainable at the time of writing. Since November 2026 a machine-checked Lean proof of the RH exists (Alpöge, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative statement, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/); a refereed, human-readable proof is still missing.

## Divergent classification

The independent classification from PR#5 rates this mode as Tier 1, this one as Tier 3. Both readings are defensible; see docs/55, section 'Wie robust ist die Tier-Einstufung?'.

## Affected approaches (6)

- [[20_de_Branges_Hilbert_spaces]]
- [[25_Atiyah_2018_failed_proof]]
- [[26_Nash_failed_attempt]]
- [[27_other_disputed_claimed_proofs]]
- [[37_formalization_lean_proof_assistants]]
- [[54_machine_assisted_number_theory_ANTEDB_Lean]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
