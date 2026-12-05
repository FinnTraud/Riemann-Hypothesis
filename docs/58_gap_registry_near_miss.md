---
id: doc-58
number: 58
title: "GAP Registry & Near-Miss Assessment: The One Missing Lemma per Approach"
category: meta
status: meta
tags: [gaps, near-miss, missing-lemma, ranking, methodology]
source_file: 58_gap_registry_near_miss.md
lang: en
---

# GAP Registry & Near-Miss Assessment: The One Missing Lemma per Approach

**Category:** Meta / assessment framework
**Data source:** `kb/graph/gaps.json` · ranking computed by `kb/gaps.py`
**Related:** `docs/55` (blockers) · `docs/56` (autopsies) · `docs/59` (invariants) · `docs/63` (experiment value)

> **Status note (December 2026):** Written before the proof of the RH (Alpöge, Lean 4,
> 20 Nov 2026, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative statement,
> 21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> Sernau's shorter editions, 25 Nov 2026, https://github.com/lsernau/grh-lean). The proof is
> machine-checked; there is no refereed human-readable proof yet. The registry records the
> gaps of the individual approaches as they stood before the proof; it does not claim that
> any of these gaps was closed by the Lean proof.

## Purpose and warning in one sentence

This document answers, for every serious approach, the question **"what exactly
is missing?"** — and shows that the obvious follow-up question **"who is
closest?"** has to be posed in a form that inverts almost all intuitive
answers.

## Why "near miss" is a trap for the RH

Logically there is no closeness. As long as no proof exists (the situation when this
document was written), the distance to the RH is, for every open approach, **the same**:
infinite. In particular:

> **An equivalent criterion cannot by definition be a near miss.**
> "RH ⟺ X" means: X is exactly as hard as the RH. Whoever proves Robin's inequality
> has proved the RH — and whoever does not prove it is not a millimetre
> closer than before.

This is not hair-splitting but the most frequent assessment error in the field.
A growing list of equivalent criteria (`docs/13`, `docs/14`, `docs/15`,
`docs/16`, `docs/45`) looks like approach and is none
(`blk-equivalence-trap`, `docs/55`).

**What then?** What can sensibly be measured is not closeness but:

> How much **unconditionally proved structure** does an approach already bring —
> and is there a quantity that has demonstrably moved in the right direction?

This is exactly what the score below measures. It does **not** measure prospects of success. The
difference is the actual result of this document (evaluation 2).

## The axes

| Axis | Question | Weight |
|---|---|---|
| **A** | Is there an *unconditionally proved* partial result in the direction of the goal — not merely an equivalence? | 3 |
| **B** | Is there a movable quantity with documented progress? | 2 |
| **C** | Does a sequence of proved statements converge on the goal — in the *right* direction? | 2 |
| **D** | Is the missing step computationally or mechanically checkable? | 1 |
| **E** | Does the approach fall under a Tier-1 blocker? | −2 |

In addition: can the method reach the goal **in principle**? If not,
the score is capped at 3 — an approach whose goal is structurally unreachable
must not be at the top, no matter how much it has proved.

All axis values appear **with justification** in `kb/graph/gaps.json`. The score
is never entered by hand but computed by `kb/gaps.py` — whoever considers the
weighting wrong changes one line and immediately gets the
alternative ranking.

## The ranking

<!-- GAPS:BEGIN (generiert von kb/gaps.py -- nicht von Hand editieren) -->

**Rechenregel (auditierbar):** `score = 3A + 2B + 2C + D − 2E`, gedeckelt auf 3, falls die Methode das Ziel prinzipiell nicht erreichen kann. Die Achsenwerte stehen mit Begründung in `kb/graph/gaps.json`; berechnet wird der Score von `kb/gaps.py`. **Ein hoher Score bedeutet „viel unbedingt bewiesene Struktur vorhanden“, nicht „aussichtsreich“ — siehe die Auswertung darunter.**

| Rang | Lücke | Dok | Typ | A | B | C | D | E | Score | roh |
|---|---|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | **Schließen der Lücke 0 ≤ Λ ≤ 0,22** | `23` | quantitativ | 1 | 1 | 0 | 1 | 0 | **6** | 6 |
| 2 | **Hyperbolizität der Jensen-Polynome im gemeinsamen Regime d ~ n** | `29` | grenzuebergang | 1 | 1 | 0 | 1 | 0 | **6** | 6 |
| 3 | **Grenzübergang der abgeschnittenen Weil-Quadratform** | `52` | grenzuebergang | 1 | 0 | 1 | 1 | 0 | **6** | 6 |
| 4 | **Von >41 % auf alle Nullstellen** | `04` | quantitativ | 1 | 1 | 0 | 0 | 0 | **3** ⟨gedeckelt von 5⟩ | 5 |
| 5 | **Unbedingte obere Schranke für d_N** | `13` | aequivalenz | 0 | 1 | 0 | 1 | 0 | **3** | 3 |
| 6 | **Von der Nullstellendichte zur Dichte-Hypothese** | `22` | quantitativ | 1 | 1 | 0 | 0 | 0 | **3** ⟨gedeckelt von 5⟩ | 5 |
| 7 | **Ausschluss von Landau–Siegel-Nullstellen** | `32` | quantitativ | 1 | 1 | 0 | 0 | 1 | **3** | 3 |
| 8 | **Ausschluss der Alternativen Hypothese** | `53` | bedingt auf offene vermutung | 1 | 0 | 0 | 0 | 0 | **3** | 3 |
| 9 | **Invertierbarkeit des Spektraloperators außerhalb Re(s)=1/2** | `44` | aequivalenz | 0 | 0 | 1 | 0 | 0 | **2** | 2 |
| 10 | **Kanonische Konstruktion des Hilbert–Pólya-Operators** | `05` | fehlendes objekt | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| 11 | **Weil-Positivität unabhängig beweisen** | `14` | aequivalenz | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| 12 | **Robins Ungleichung für alle n > 5040** | `15` | aequivalenz | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| 13 | **M(x) = O(x^{1/2+ε})** | `16` | aequivalenz | 0 | 0 | 0 | 0 | 1 | **0** ⟨Untergrenze, roh -2⟩ | -2 |
| 14 | **Geometrie über Spec(ℤ) mit Positivität** | `30` | fehlendes objekt | 0 | 0 | 0 | 0 | 0 | **0** | 0 |

**Verteilung nach Lückentyp:** grenzuebergang: n=2, Ø 6.0 · quantitativ: n=4, Ø 3.8 · bedingt auf offene vermutung: n=1, Ø 3.0 · aequivalenz: n=5, Ø 1.0 · fehlendes objekt: n=2, Ø 0.0

**Kennzahlen:** 14 erfasste Lücken · Höchstwert 6 (Dok. 23, 29, 52) · Score 0 bei Dok. 05, 14, 15, 16, 30.

<!-- GAPS:END -->

## Evaluation

### 1. The top is formed by *limit-passage* gaps, not by equivalences
The average by gap type is unambiguous: limit passage 6.0 —
quantitative 3.8 — equivalence 1.0 — missing object 0.0. This is not an artifact
of the weighting but reflects a real distinction: only for
limit-passage and quantity gaps is there anything that *can* move at all.

### 2. The central finding: near miss and prospects are anticorrelated

Compare the two ends of the table:

| | Score 6 (top) | Score 0 (end) |
|---|---|---|
| **Gaps** | Λ ≤ 0 · Jensen polynomials at d ~ n · limit passage of the Weil truncation | Weil positivity · canonical operator · geometry over Spec(ℤ) |
| **Character** | a number or a uniformity statement is missing | an **object** is missing |
| **If solved** | RH proved — but without an explanation of *why* it holds | RH proved **and understood**; whole fields arise |
| **Measurable progress since 1950** | yes (Λ: 1/2 → 0.22; degree: 3 → 8) | no — not possible by construction |

The three gaps with score 0 are exactly those whose solution would change the field.
They have score 0 **because an object either exists or does not** —
there is no intermediate state in which one would have "half" a cohomology theory over
Spec(ℤ). Missing objects produce no measurable intermediate steps.

> **The assessment scale thus does not measure prospects of success, but
> measurability — and measurability is essentially the same as
> "the method is exhausted enough to produce numbers".**

Whoever selects a research program by near-miss score systematically selects
the exhausted methods and avoids the consequential ones. This is the most important
practical hint of this document — and the reason why it should be read directly next to
`docs/63` (decision value of experiments).

### 3. Score 6 does not mean "almost done"
All three top gaps are, as far as known, **equivalent to the RH**:
- Λ ≤ 0 is equivalent to the RH.
- Hyperbolicity of all Jensen polynomials is equivalent to the RH.
- The limit passage of the truncated Weil form presumably yields the full
  Weil positivity and thus the RH.

The score says only: unconditionally proved substance is already present here,
and there is a quantity that has moved. It does **not** say that the last
step is small. For `doc-29` the knowledge base even says so explicitly:
the Hermite approximation controls fixed d as n → ∞, what is needed is
d ~ n — **the proved sequence runs in the wrong direction.** That is why
C = 0 stands there despite a celebrated result.

### 4. A score-0 entry is the most important on the list
`gap-weil-positivity` (`doc-14`) has score 0 and is at the same time the gap toward which
nine approaches converge (`docs/55`, observation 1). Over 𝔽_q this very
positivity is a **theorem** — supplied by the intersection form on C × C. Over ℤ it
is a reformulation of the goal. The whole difference between the proved
and the open case can be read off from this one line.

### 5. Two gaps do not aim at the RH at all
`gap-density-to-lindeloef` (Guth–Maynard) aims at Lindelöf,
`gap-landau-siegel-exclusion` (Zhang) at the GRH. Both are significant
unconditional advances — and both are regularly sold in reception as
"progress on the Riemann hypothesis". The cap `erreichbar=false`
exists in the data model precisely to make this category error visible.

## Lean gap ledger

The gaps are recorded in `kb/lean/RH/Gaps.lean` as Lean 4 skeletons with `sorry`:
each gap gets a signature, a comment with a documentation reference
and an open proof goal. This does three things:

1. **Forced precision.** A gap that cannot be written as a Lean signature
   is not formulated precisely enough. The attempt is the test.
2. **Machine addressability.** A `sorry` is an address onto which work can be
   directed — for humans as for proof assistants.
3. **Honest bookkeeping.** The number of `sorry`s is the number of open
   places. It can only fall by proving, not by reformulating.

Important and explicit: these skeletons are **formulations, not proof
progress**. They make the gaps addressable; they do not make them
smaller. The status of the Lean toolchain in the repo is stated honestly in
`kb/lean/README.md`.

## How to maintain the registry

- **New gap:** entry in `kb/graph/gaps.json` with axis values **and
  justification fields**; re-run `python3 kb/gaps.py`.
- **A result appears:** change the affected axis, update the justification,
  rewrite `bewiesen`/`fehlt` (proved / missing). The score follows automatically.
- **Forbidden:** setting the score by hand. It is a function of the data.

## Sources
All factual statements about proved partial results come from the individual documents
and are cited there: `docs/04`, `docs/05`, `docs/13`, `docs/14`, `docs/15`,
`docs/16`, `docs/22`, `docs/23`, `docs/29`, `docs/30`, `docs/32`, `docs/44`,
`docs/52`, `docs/53`. Central primary evidence for the key figures:
- [Rodgers & Tao, *The de Bruijn–Newman constant is non-negative* (arXiv 1801.05914)](https://arxiv.org/abs/1801.05914)
- [Polymath15, *Effective approximation of heat flow evolution of the Riemann ξ function* (arXiv 1904.12438)](https://arxiv.org/abs/1904.12438)
- [Griffin, Ono, Rolen & Zagier, *Jensen polynomials for the Riemann zeta function* (PNAS 116, 2019)](https://www.pnas.org/doi/10.1073/pnas.1902572116)
- [Guth & Maynard, *New large value estimates for Dirichlet polynomials* (arXiv 2405.20552)](https://arxiv.org/abs/2405.20552)
- [Alpöge, L. (2026), remark](https://alpo.ge/remark.pdf)

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (6)
> - *benutzt* → [[55_failure_taxonomy|55 · Muster im Scheitern]] — Bewertet die Luecken entlang der Blocker-Zuordnung.
> - *benutzt* → [[52_Connes_truncated_Weil_spectral_realization|52 · Abgeschnittene Weil-Quadratform & Zeta-Spektraltrip…]] — Bewertet den Grenzuebergang der abgeschnittenen Weil-Quadratform.
> - *benutzt* → [[23_de_Bruijn_Newman_constant_Polymath15|23 · De-Bruijn–Newman-Konstante]] — Bewertet die Luecke 0 <= Lambda <= 0,22.
> - *benutzt* → [[29_Jensen_Polya_Laguerre_Polya_GORZ|29 · Jensen–Pólya-Programm]] — Bewertet das gemeinsame Regime d ~ n der Jensen-Polynome.
> - ← *gestützt durch* [[78_approach_comparison_matrix|78 · Vergleichsmatrix der Ansätze]] — Bestaetigt den Positivitaets-Engpass unabhaengig ueber die Achsenwerte.
> - ← *wird benutzt von* [[63_experiment_decision_value|63 · Entscheidungswert von Experimenten]] — Kehrseite des Near-Miss-Befunds: messbar heisst ausgereizt.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
