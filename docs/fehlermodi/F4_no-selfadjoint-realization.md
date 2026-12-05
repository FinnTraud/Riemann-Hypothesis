---
id: blk-no-selfadjoint-realization
f_mode: F4
title: "F4 — Missing self-adjoint realization"
type: blocker
tier: 2
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F4 — Missing self-adjoint realization

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 2** · Blocker ID `blk-no-selfadjoint-realization`

> The operator is written down formally, but without domain, boundary conditions and proof of a discrete spectrum.

Finer than blk-noncanonical-operator and therefore listed separately: there the operator is circularly CONSTRUCTED, here it may be canonical but is simply not rigorously defined. Berry-Keating (doc-08) is the model case: H = xp is classically elegant and reproduces the counting function, but on natural domains it has no essentially self-adjoint realization with discrete spectrum. This blocker was only made visible by the independent classification from PR#5 (there F4) -- it had been subsumed in blk-noncanonical-operator and was thereby invisible.

## Diagnostic question

**On which Hilbert space, with which domain, is the operator essentially self-adjoint with discrete spectrum?**

## Escape condition

State the Hilbert space, domain and boundary conditions explicitly and prove essential self-adjointness and discreteness of the spectrum -- do not assert them.

## Affected approaches (5)

- [[05_Hilbert_Polya_conjecture]]
- [[08_Berry_Keating_xp_model]]
- [[09_Bender_Brody_Muller_2017_Hamiltonian]]
- [[11_Connes_Moscovici_prolate_spheroidal]]
- [[47_physics_layer_primon_gas_quantum_graphs]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
