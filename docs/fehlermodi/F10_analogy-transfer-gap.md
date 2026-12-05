---
id: blk-missing-base-geometry
f_mode: F10
title: "F10 — Missing geometry over Spec(ℤ)"
type: blocker
tier: 2
tags: [blocker, fehlermodus, netzwerk]
lang: en
---

# F10 — Missing geometry over Spec(ℤ)

> [!note] Generated from `kb/graph/blockers.json` by `python3 kb/obsidian.py`.
> Make content changes there, not here.

**Tier 2** · Blocker ID `blk-missing-base-geometry`

> The proved function-field case needs a surface C×_𝔽 C; the analogue Spec(ℤ)×_{𝔽₁}Spec(ℤ) does not exist.

Weil/Deligne prove the RH over 𝔽_q with geometry: cohomology, the Lefschetz fixed-point formula, positivity of the intersection form on a surface over a base. Over ℤ the base is missing — there is no object over which Spec(ℤ) would be a 'curve'. All transfer programs (𝔽₁, Deninger, arithmetic site) work on exactly this one missing object.

## Diagnostic question

**Which surface, which Frobenius, which polarization? If one is missing, the argument is empty.**

## Escape condition

Construction of a cohomology theory over Spec(ℤ) with (a) a Lefschetz formula that reproduces the explicit formula, (b) Poincaré duality, (c) a positivity / index theorem (Hodge-index analogue). All three, not just (a).

## Affected approaches (8)

- [[10_Connes_noncommutative_geometry]]
- [[18_Weil_conjectures_function_fields_Deligne]]
- [[30_F1_field_one_element_arithmetic_site]]
- [[31_Deninger_cohomology_foliated_dynamical]]
- [[34_Bost_Connes_system]]
- [[48_Meyer_Kurokawa_algebraic_programs]]
- [[71_standard_conjectures_motives_positivity]]
- [[72_Arakelov_geometry_SpecZ_compactification]]

## Context

- Full matrix: [[55_failure_taxonomy]]
- Autopsies of concrete cases: [[56_failure_autopsies]]
- Axis comparison of the approaches: [[78_approach_comparison_matrix]]
