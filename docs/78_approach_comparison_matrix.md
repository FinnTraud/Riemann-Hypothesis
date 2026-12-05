---
id: doc-78
number: 78
title: "Approach Comparison Matrix: Axes Instead of Rankings"
category: meta
status: meta
tags: [comparison, axes, matrix, selection, approaches]
source_file: 78_approach_comparison_matrix.md
lang: en
---

# Approach Comparison Matrix: Axes Instead of Rankings

**Category:** Meta / selection aid
**Data source:** `kb/graph/approaches.json` (45 approaches × 8 axes) · tools: `python3 kb/compare.py`
**Related:** `docs/55` (blockers) · `docs/58` (near miss) · `docs/41` (leitmotifs) · `docs/51` (collaboration)
**Origin:** taken over from PR #5; failure-mode column switched to the merged taxonomy.

> **Status note (December 2026):** Written before the proof of the RH (Alpöge, Lean 4,
> 20 Nov 2026, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative statement,
> 21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> Sernau's shorter editions, 25 Nov 2026, https://github.com/lsernau/grh-lean). The proof is
> machine-checked; there is no refereed human-readable proof yet. The axis values (including
> `status: open`) in the matrix below are the curated assessments at the time of writing and
> are deliberately not rewritten: they record how each approach stood before the proof and
> serve as the basis for auditing what the proof does differently.

## Why axes instead of rankings?

A ranking ("which approach is the best?") would be dishonest — nobody knows
which route carries. Approaches are meaningfully comparable only **axis by axis**, and
exactly these axes otherwise get lost in conversation.

| Axis | Values | Why it decides |
|---|---|---|
| `family` | spectral · analytic · alg.-geometric · probabilistic · physical · criterion · computational | Determines toolbox and failure profile |
| `equivalence` | `equivalent` · `conditional` · `partial` · `model` · `none` | **The most important axis.** Only `equivalent` and `conditional` have an implication arrow to the RH at all |
| `euler_product` | `essential` · `partial` · `none` | `none` ⇒ Davenport–Heilbronn disposes of every proof claim (`docs/35`, `docs/60`, `docs/68`) |
| `positivity` | `proves` · `assumes` · `must-prove` · `n/a` | `assumes` ⇒ circular; `must-prove` marks the living fronts (`docs/14`, `docs/71`) |
| `rigor` | `theorem` · `program` · `model` · `heuristic` · `refuted` | Separates the proved from the hoped-for |
| `evidence` | Strength of numerical/structural evidence | Evidence ≠ proof — how strong exactly is stated in `docs/65` |
| `testable` | How well experimentally checkable? | Decides what one can work on *today* (`docs/51`, `docs/63`) |
| `formalizable` | Lean/Mathlib chance for partial results | The only hallucination-free path of progress (`docs/37`, `docs/54`) |

## The matrix

<!-- COMPARE-MATRIX:BEGIN (generiert von kb/compare.py --write) -->

| Ansatz | Familie | Status | Implikation | Euler-Produkt | Positivität | Strenge | Testbar | Fehlermodi |
|---|---|---|---|---|---|---|---|---|
| [[18_Weil_conjectures_function_fields_Deligne|Weil-Vermutungen / RH über endlichen Körpern]] | alg.-geom. | proven | partial | essential | proves | theorem | low | `F10` |
| [[30_F1_field_one_element_arithmetic_site|Körper mit einem Element / arithmetic site]] | alg.-geom. | open | conditional | essential | must-prove | program | low | `F10` `F2` |
| [[31_Deninger_cohomology_foliated_dynamical|Deninger: Kohomologie gefolierter Räume]] | alg.-geom. | open | conditional | essential | must-prove | program | low | `F10` `F2` |
| [[70_Langlands_functoriality_automorphic|Langlands-Funktorialität]] | alg.-geom. | open | none | essential | n/a | program | low | `F10` |
| [[71_standard_conjectures_motives_positivity|Standardvermutungen / Motive]] | alg.-geom. | open | partial | essential | proves | theorem | low | `F10` |
| [[72_Arakelov_geometry_SpecZ_compactification|Arakelov-Geometrie / Spec ℤ]] | alg.-geom. | open | conditional | essential | proves | theorem | low | `F10` |
| [[03_Hardy_1914_infinitely_many_zeros|Hardy: unendlich viele Nullstellen auf der Geraden]] | analytisch | proven | partial | partial | n/a | theorem | medium | `F13` |
| [[04_Levinson_Conrey_positive_proportion|Levinson/Conrey: positiver Anteil (>41%)]] | analytisch | proven | partial | essential | n/a | theorem | medium | `F13` |
| [[12_zero_free_regions|Nullstellenfreie Regionen]] | analytisch | proven | partial | essential | n/a | theorem | high | `F13` `F12` |
| [[17_Lindelof_density_hypothesis|Lindelöf- & Dichte-Hypothese]] | analytisch | open | partial | essential | n/a | theorem | medium | `F13` |
| [[22_Guth_Maynard_2024|Guth-Maynard: Dichteschranke (2024)]] | analytisch | proven | partial | essential | n/a | theorem | medium | `F13` |
| [[23_de_Bruijn_Newman_constant_Polymath15|de-Bruijn-Newman-Konstante / Polymath15]] | analytisch | proven | conditional | essential | must-prove | theorem | high | `F9` |
| [[29_Jensen_Polya_Laguerre_Polya_GORZ|Jensen-Pólya / Laguerre-Pólya (GORZ)]] | analytisch | open | equivalent | partial | must-prove | theorem | high | `F11` `F13` |
| [[32_Landau_Siegel_zeros_Zhang|Landau-Siegel-Nullstellen (Zhang 2022)]] | analytisch | open | partial | essential | n/a | theorem | low | `F12` |
| [[46_Voronin_universality|Voronin-Universalität]] | analytisch | proven | none | essential | n/a | theorem | medium | `F7` |
| [[67_Turan_power_sums_partial_sums|Turán: Partialsummen von ζ]] | analytisch | refuted | conditional | none | n/a | refuted | high | `F9` `F1` |
| [[68_Beurling_generalized_primes|Beurling-Systeme (Obstruktion)]] | analytisch | proven | none | essential | n/a | theorem | medium | `F1` |
| [[24_computational_verification|Numerische Verifikation (Odlyzko, Platt)]] | rechner. | proven | none | partial | n/a | theorem | high | `F6` |
| [[37_formalization_lean_proof_assistants|Formalisierung in Lean/mathlib]] | rechner. | open | none | partial | n/a | theorem | high | `F15` |
| [[13_Nyman_Beurling_Baez_Duarte|Nyman-Beurling / Baez-Duarte]] | Kriterium | open | equivalent | partial | n/a | theorem | high | `F11` |
| [[14_Li_criterion_Bombieri_Lagarias_Weil_positivity|Li-Kriterium / Weil-Positivität]] | Kriterium | open | equivalent | essential | must-prove | theorem | high | `F2` `F11` |
| [[15_Robin_inequality|Robins Ungleichung (Teilersumme)]] | Kriterium | open | equivalent | partial | n/a | theorem | high | `F11` `F6` |
| [[16_Mertens_function_Riesz_criterion|Mertens-Funktion / Riesz-Kriterium]] | Kriterium | open | equivalent | essential | n/a | theorem | high | `F8` `F11` `F6` |
| [[20_de_Branges_Hilbert_spaces|de Branges: Hilberträume ganzer Funktionen]] | Kriterium | refuted | conditional | none | assumes | refuted | low | `F2` `F1` `F15` |
| [[66_Speiser_zeros_of_zeta_prime|Speiser: Nullstellen von ζ′]] | Kriterium | open | equivalent | partial | n/a | theorem | high | `F11` `F13` |
| [[77_Bagchi_strong_recurrence|Bagchi: starke Rekurrenz]] | Kriterium | open | equivalent | none | n/a | theorem | medium | `F7` `F11` |
| [[08_Berry_Keating_xp_model|Berry-Keating H = xp]] | physikal. | open | conditional | none | must-prove | heuristic | low | `F4` `F3` `F1` |
| [[09_Bender_Brody_Muller_2017_Hamiltonian|Bender-Brody-Müller PT-Hamiltonian]] | physikal. | refuted | conditional | none | assumes | refuted | low | `F3` `F4` `F1` |
| [[33_statistical_mechanics_Lee_Yang|Statistische Mechanik / Lee-Yang]] | physikal. | open | model | partial | must-prove | heuristic | medium | `F14` `F1` |
| [[06_Montgomery_pair_correlation_RMT|Montgomery-Paarkorrelation / GUE]] | probab. | proven | model | essential | n/a | theorem | high | `F14` `F13` |
| [[07_Keating_Snaith_moments|Keating-Snaith: Momente via CUE]] | probab. | open | model | essential | n/a | heuristic | high | `F14` |
| [[53_pair_correlation_alternative_hypothesis|Paarkorrelation ohne RH / Alternative Hypothese]] | probab. | open | partial | essential | n/a | theorem | high | `F14` `F13` |
| [[69_Mobius_randomness_Chowla_Sarnak|Möbius-Zufälligkeit (Chowla/Sarnak)]] | probab. | open | none | essential | n/a | theorem | high | `F8` `F14` |
| [[74_hybrid_Euler_Hadamard_product|Hybrides Euler-Hadamard-Produkt]] | probab. | open | model | essential | n/a | theorem | high | `F14` |
| [[75_extreme_values_FHK_multiplicative_chaos|Extremwerte / FHK / multiplikatives Chaos]] | probab. | open | model | essential | n/a | theorem | high | `F14` |
| [[76_higher_correlations_Rudnick_Sarnak|Höhere Korrelationen (Rudnick-Sarnak)]] | probab. | proven | model | essential | n/a | theorem | high | `F14` `F13` |
| [[05_Hilbert_Polya_conjecture|Hilbert-Pólya: selbstadjungierter Operator]] | spektral | open | conditional | partial | must-prove | program | low | `F3` `F4` |
| [[10_Connes_noncommutative_geometry|Connes: NKG-Spurformel]] | spektral | open | conditional | essential | must-prove | program | low | `F2` `F10` |
| [[11_Connes_Moscovici_prolate_spheroidal|Connes-Moscovici: prolate Operatoren]] | spektral | open | partial | essential | must-prove | program | medium | `F9` `F2` |
| [[19_Selberg_trace_formula_zeta|Selberg-Spurformel / Selberg-Zeta]] | spektral | proven | partial | essential | proves | theorem | medium | `F10` |
| [[34_Bost_Connes_system|Bost-Connes-Quantenstatistik]] | spektral | open | model | essential | n/a | theorem | low | `F14` `F10` |
| [[44_Lapidus_fractal_strings_spectral_operator|Lapidus: fraktale Saiten / Spektraloperator]] | spektral | open | equivalent | partial | n/a | theorem | medium | `F11` `F9` |
| [[48_Meyer_Kurokawa_algebraic_programs|Meyer (Distributionen) / Kurokawa (absolute Zeta)]] | spektral | open | partial | essential | must-prove | program | low | `F3` `F10` |
| [[52_Connes_truncated_Weil_spectral_realization|Abgeschnittene Weil-Quadratform (Connes-van Suijlekom)]] | spektral | open | conditional | essential | must-prove | theorem | high | `F9` `F2` |
| [[73_Tate_thesis_adelic_analysis|Tates These / adelische Analysis]] | spektral | proven | none | essential | n/a | theorem | low | `F1` |

<!-- COMPARE-MATRIX:END -->

## Six readings

### 1. Who has an implication arrow at all?
Only `equivalence ∈ {equivalent, conditional}`. Everything with `model` or `none` is —
however good — **no route to a proof** (`blk-model-circularity` / `F14`). This
concerns GUE (`docs/06`), Keating–Snaith (`docs/07`), the hybrid product
(`docs/74`), FHK (`docs/75`), higher correlations (`docs/76`), Bost–Connes
(`docs/34`), Lee–Yang (`docs/33`), Möbius randomness (`docs/69`), Langlands
(`docs/70`), Tate (`docs/73`), Voronin (`docs/46`).

```bash
python3 kb/compare.py list equivalence=conditional
```

### 2. Who does not use the Euler product?
`euler_product = none`: Berry–Keating (`docs/08`), Bender–Brody–Müller
(`docs/09`), de Branges (`docs/20`), Turán (`docs/67`), Bagchi (`docs/77`).
**Four of them are refuted or self-referential** — the axis is thereby
empirically the most discriminating of the whole data set. This is exactly the thesis
that `docs/60` makes machine-checkable.

### 3. Where does the positivity sit?
- `proves` — Weil/Deligne (`docs/18`), Selberg (`docs/19`), standard conjectures
  (`docs/71`), Arakelov (`docs/72`): **there it is known where the sign
  comes from** (intersection form, Hodge index).
- `must-prove` — Connes (`docs/10`, `docs/52`), Deninger (`docs/31`), 𝔽₁
  (`docs/30`), Li/Weil (`docs/14`), Jensen–Pólya (`docs/29`), Hilbert–Pólya
  (`docs/05`): **the living fronts**.
- `assumes` — de Branges (`docs/20`), BBM (`docs/09`): **circular, therefore
  failed** (autopsies A1 and A4 in `docs/56`).

### 4. What is actually workable today?
`testable = high` **and** `equivalence ≠ none`: d_N (`docs/13`), Li coefficients
(`docs/14`), Robin (`docs/15`), de Bruijn–Newman (`docs/23`), Jensen–Pólya
(`docs/29`), truncated Weil form (`docs/52`), Speiser (`docs/66`), Turán's
partial sums as a teaching example (`docs/67`).

> **Restriction from `docs/65`:** "workable" means *computable*, not
> *meaningful*. For d_N, Robin and the Li coefficients it has meanwhile been
> measured that the computation carries nothing as RH evidence. This column is
> a project list, not a list of insights — and `docs/63` says which
> project is worthwhile.

### 5. What is formalizable?
`formalizable = high`: Hardy (`docs/03`), Robin (`docs/15`), Speiser
(`docs/66`), Lean infrastructure (`docs/37`). Candidates for verified,
publishable partial results — and the only axis on which `docs/64`
(trust tier T0) can move at all.

### 6. Who fails at the same point?
The failure-mode column is the actual linking key:

```bash
python3 kb/compare.py bridge doc-52 doc-67   # F9  both hang on the limit passage
python3 kb/compare.py bridge doc-10 doc-31   # F2+F10  both need the same geometry
python3 kb/compare.py bridge doc-13 doc-15   # F11 both are equivalences without new leverage
python3 kb/compare.py bridge doc-06 doc-74   # F14 both are models, not routes to a proof
```

Full evaluation: `docs/55`.

## Three clusters

1. **Positivity cluster** — `docs/10`, `14`, `20`, `29`, `30`, `31`, `52`,
   `71`, `72`. All need the same statement, in different languages. A
   proof of Weil positivity would close several programs at once.
   **The greatest lever in the entire field.**
2. **Model cluster** — `docs/06`, `07`, `39`, `53`, `74`, `75`, `76`.
   Excellent predictive power, no implication arrow. Value: consistency tests
   and falsification attempts (`docs/61`).
3. **Criteria cluster** — `docs/13`, `14`, `15`, `16`, `29`, `44`, `45`, `66`,
   `77`. Proved equivalences. Value: numerics and formalization. **Only
   Speiser (`docs/66`) has historically produced real progress** — he is the
   machine behind Levinson's proportion result.

### An independent confirmation
Cluster 1 was read off here from the axis values of `approaches.json`.
`docs/55` arrives at the same result by a completely different route — the blocker
assignment: nine approaches hang on `blk-positivity-circular`, and
`docs/58` gives the associated gap `gap-weil-positivity` the lowest
near-miss score with at the same time the greatest significance.

**Two independently created data sets, two different methods, the same
result.** This is the strongest indication of this knowledge base that the
positivity question really is the bottleneck — and not an artifact of a
particular classification.

## Limits

The axis values are **curated assessments, not theorems.** They summarize
how the literature describes the respective state. Whoever considers a value
wrong changes it in `kb/graph/approaches.json` and justifies it there —
the documents then update automatically.

According to `docs/64` these assessments are to be classified as `T1`–`T3`, depending on the
underlying work — the axis values themselves carry **no** verification tier of
their own. They are navigation, not statement.

## Sources
No mathematical claims of their own. All axis values summarize the statements documented in
`docs/01`–`docs/77`; the evidence is cited there in each case.
Proof status: [Alpöge (2026)](https://alpo.ge/remark.pdf) ·
[Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
[Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean).

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (6)
> - *ist Blaupause für* → [[51_collaboration_brief|51 · Kollaborations-Leitfaden]] — Liefert die Auswahlhilfe fuer realistische Teilprojekte.
> - *ist Evidenz für* → [[58_gap_registry_near_miss|58 · GAP-Registry & Near-Miss-Bewertung]] — Bestaetigt den Positivitaets-Engpass unabhaengig ueber die Achsenwerte.
> - *verallgemeinert* → [[41_synthesis_what_a_proof_needs|41 · Synthese]] — Erweitert die drei Leitmotive zu acht vergleichbaren Achsen ueber 45 Ansaetze.
> - *ist Instanz von* → **Fehlermodi (Scheiterns-Taxonomie)** — Ordnet jedem Ansatz seine Fehlermodi zu.
> - *benutzt* → [[55_failure_taxonomy|55 · Muster im Scheitern]] — Die Fehlermodus-Spalte verweist auf die zusammengefuehrte Blocker-Taxonomie.
> - ← *wird benutzt von* [[55_failure_taxonomy|55 · Muster im Scheitern]] — Die Matrix ordnet Ansaetze nach Achsen, die Blocker nach Huerden -- komplementaere Sichten.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
