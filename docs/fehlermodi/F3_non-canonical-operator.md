---
id: blk-noncanonical-operator
f_mode: F3
title: "F3 — Non-canonical operator"
type: blocker
tier: 2
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F3 — Non-canonical operator

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 2** · Blocker ID `blk-noncanonical-operator`

> A Hilbert–Pólya operator is constructed to have the right spectrum, instead of arising from arithmetic.

For every real sequence there is a self-adjoint operator with exactly this sequence as its spectrum. Whoever specifies an operator whose eigenvalues are the γ_n has therefore shown nothing — he has already presupposed the reality of the γ_n. The blocker applies whenever the operator is not supplied with an independently defined trace formula that reproduces the prime terms of the explicit formula.

## Diagnostic question

**Is the reality of the spectrum used to justify self-adjointness — or the other way round?**

## Escape condition

The operator must live on an arithmetically defined space (adele, arithmetic site, foliated space) AND satisfy a trace formula whose geometric side supplies the prime terms of the explicit formula. Self-adjointness must be proved on an explicitly specified domain, not asserted.

## Affected approaches (6)

- [[05_Hilbert_Polya_conjecture]]
- [[08_Berry_Keating_xp_model]]
- [[09_Bender_Brody_Muller_2017_Hamiltonian]]
- [[11_Connes_Moscovici_prolate_spheroidal]]
- [[35_obstructions_barriers]]
- [[47_physics_layer_primon_gas_quantum_graphs]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
