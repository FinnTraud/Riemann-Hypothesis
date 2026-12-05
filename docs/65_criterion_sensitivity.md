---
id: doc-65
number: 65
title: "Sensitivity of the Criteria: How Far Does Numerical Evidence Really Carry?"
category: verification
status: reference
tags: [sensitivity, resolution, robin, baez-duarte, li-criterion, de-bruijn-newman, calibration]
source_file: 65_criterion_sensitivity.md
lang: en
---

# Sensitivity of the Criteria: How Far Does Numerical Evidence Really Carry?

**Category:** Verification / calibration
**Implementation:** `kb/sensitivity.py` · log: `kb/research/results/sensitivity_report.json`
**Related:** `docs/57` (U1, starting point) · `docs/59` (Ⓗ) · `docs/60` (T6) · `docs/63` (experiment ②) · `docs/13`, `docs/14`, `docs/15`, `docs/23`

> **Status note (December 2026):** Written before the proof of the RH (Alpöge, Lean 4,
> 20 Nov 2026, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative statement,
> 21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> Sernau's shorter editions, 25 Nov 2026, https://github.com/lsernau/grh-lean). The proof is
> machine-checked; there is no refereed human-readable proof yet. The sensitivity
> measurements are mathematical/numerical facts independent of the proof; where the text
> speaks of "RH evidence" it refers to the pre-proof situation.

## The question

`docs/58` shows: a criterion equivalent to the RH is **logically** exactly as
hard as the RH. This document shows the other half:

> **Numerically, equivalent criteria differ in sharpness by many orders
> of magnitude.** "The criterion was numerically confirmed" is an empty statement without
> stating *up to which height*.

This is experiment ② from `docs/63` — rated there as the best cost-benefit ratio,
because **both** outcomes are informative. The outcome has occurred:
all criteria examined scale badly, but in three quite different
ways, and one of the four cases behaves completely differently than expected.

## The overall comparison

| Criterion | Budget | Cost law | Reached | Test objects compressible? |
|---|---|---|---|:-:|
| **Direct zero computation** (`docs/24`) | height T | linear in T | γ ≈ 3·10¹² rigorous | no |
| **Li coefficients λ_n** (`docs/14`) | order n | n ~ γ² | n ≤ 10⁹ carries up to γ ≈ 2089 | no |
| **Robin's inequality** (`docs/15`) | size n | margin ~ K/(√log n · log log n) | margin 2.5·10⁻⁴ at log n ≈ 88,000 | **yes** |
| **Báez-Duarte d_N** (`docs/13`) | dimension N | d_N² ~ C/log N | N = 32, d_N = 0.117 | no |
| **de Bruijn–Newman Λ** (`docs/23`) | — | *no computational budget* | 0 ≤ Λ ≤ 0.22 | — |

Reproducible with `python3 kb/sensitivity.py all --max-logn 600000`.

---

## 1 · Li coefficients — quadratic in the height

From `docs/57` U1, repeated here for context. The contribution of a zero
ρ = β + iγ to λ_n contains −(1 − 1/ρ)ⁿ, and

```
|1 − 1/ρ| = 1 + (1 − 2β)/(2γ²) + O(γ⁻⁴)
```

The rate falls off **quadratically with height**, so the required order grows like
γ². A budget of n ≤ 1000 — more than is usually computed — reaches
γ ≈ 3.6, i.e. not even the first ζ zero at 14.13.

## 2 · Robin's inequality — measured, not estimated

The only case in which the sensitivity can be **measured directly**, without
assuming any asymptotics.

**Procedure.** If any n violates Robin's inequality, then so does a
*colossally abundant* number. These are the sharpest test location — and they
can be constructed: for the parameter ε the exponent of p is

```
a_p(ε) = ⌊ log( (p^{1+ε} − 1)/(p^ε − 1) ) / log p ⌋ − 1
```

From the exponent vector log n and σ(n)/n follow exactly. What is measured is

```
R(n) = σ(n) / ( e^γ · n · log log n ),     margin := 1 − R(n)
```

Robin's inequality holds for n > 5040 if and only if R(n) < 1.

**Result** (excerpt from `kb/sensitivity.py robin`):

| ω(n) | largest prime factor | log n | digits of n | R(n) | margin |
|---:|---:|---:|---:|---:|---:|
| 4 | 7 | 7.83 | 3.4 | 1.01321590 | **−0.0132** ⟵ *Robin violated (n = 2520)* |
| 42 | 181 | 192.3 | 84 | 0.98866703 | 0.01133 |
| 221 | 1,381 | 1,398 | 607 | 0.99683278 | 0.00317 |
| 1,311 | 10,753 | 10,834 | 4,705 | 0.99914201 | 0.000858 |
| 8,529 | 87,833 | 87,995 | 38,220 | 0.99975335 | **0.000247** |

The first row is the self-check: the procedure finds the known
exception n = 2520 (one of the known exceptions below 5041) by itself, without
being told where it lies.

**Measured decay law.** Over three orders of magnitude in log n (112 to
88,000, 11 measurement points)

```
margin  ≈  K / ( √(log n) · log log n ),      K = 0.839   (relative scatter 14 %)
```

equivalent to an absolute gap

```
e^γ · log log n  −  σ(n)/n   ≈   1.50 / √(log n)
```

*Note on reliability:* The coefficient 1.50 is **measured here**, not
taken from the literature and not reconciled with it. The form
1/√(log n) corresponds to the known shape of the Robin bounds; the concrete
numerical value is to be classified as `T4-repo-numerik` (`docs/64`).

**Reach:**

| Target margin | log n | digits of n | primes needed ω(n) |
|---|---|---|---|
| 10⁻³ | 8,600 | 10³⁷³⁴ | ≈ 950 |
| 10⁻⁴ | 4.2·10⁵ | 10¹⁸³ ⁰⁰⁰ | ≈ 3.2·10⁴ |
| 10⁻⁶ | 1.6·10⁹ | 10⁶·¹⁰⁸ | ≈ 7.4·10⁷ |
| 10⁻⁸ | 8.0·10¹² | 10³·¹⁰¹² | ≈ 2.7·10¹¹ |

**The surprising part.** The column "digits of n" looks devastating —
a number with 600 million digits. But it is misleading:

> **Robin's test objects are compressible.** A colossally abundant number is
> never written out, but stored as an exponent vector over the primes up to
> ≈ log n. The actual costs therefore grow only like
> π(log n) — the row with 38,220 digits was computed for this document in
> **seconds**.

Robin is thus the only criterion of the collection whose practical reach
clearly exceeds its nominal one. Margin 10⁻⁶ is attainable with ~7.4·10⁷ primes
— laborious, but possible.

**And nevertheless:** The margin approaches zero only like 1/√(log n). Even at the
outermost feasible edge Robin's inequality would remain orders of magnitude away from
a violation. **Every Robin computation takes place where the
inequality holds comfortably.**

## 3 · Báez-Duarte d_N — the worst criterion

Under the BBLS conjecture (RH with simple zeros)

```
d_N²  ~  C / log N,      C = Σ_ρ 1/|ρ|² = 2 + γ − log(4π) = 0.046191418…
```

The repo's own experiment (`kb/research/results/dn_experiment_note.md`)
confirms the constant: measured (log N)·d_N² ≈ 0.048 at N = 32 against
the predicted 0.0462.

From this the resolution limit — which N is needed for d_N to fall below δ?

| Resolution | log N | N |
|---|---|---|
| d_N < 0.1 | 4.62 | 10² |
| d_N < 0.05 | 18.5 | 10⁸ |
| d_N < 0.01 | 462 | **10²⁰¹** |
| d_N < 10⁻³ | 46,191 | 10²⁰ ⁰⁶¹ |
| d_N < 10⁻⁶ | 4.6·10¹⁰ | 10²·¹⁰¹⁰ |

**Why this is final.** Unlike Robin, there is no
compression here: N is the **dimension of a least-squares problem** whose
condition number grows with N (the repo experiment measures cond(G) ≈ 2.7·10³
already at N = 32). To push d_N below 0.01 one would need a matrix with
10²⁰¹ rows. This is not "expensive" but not representable in this universe.

> **d_N is worthless as a numerical criterion** — not because too little is
> computed, but because the 1/log N convergence stops every attainable
> dimension before the first significant digit.

*Caveat:* The asymptotics is a **conjecture**, not a theorem. The table is
conditional accordingly — but the direction does not change thereby, because
the measured d_N values of the repo experiment follow exactly this law.

## 4 · Λ — the exception, and therefore the most interesting case

The de Bruijn–Newman constant does **not** fit this scheme, and that is
a result, not a deficiency.

Λ has no computational budget whose increase improves the resolution. What is known is
0 ≤ Λ ≤ 0.22 (Rodgers–Tao 2018 / Polymath15 2019), and the upper bound
fell from 1/2 (1950) to 0.22 (2019) — so it moves, but not
through more computing time.

The reason is structural: The method gains its power from the **smoothing
of the heat-flow deformation H_t at t > 0**. As t → 0 exactly this smoothing
vanishes — H_0 *is* the ξ function. It is not a wall of computing time
but a wall of method.

> **Λ is the only criterion of the collection for which "computing more"
> fundamentally does not help — and at the same time the only one with a movable
> quantity.** The two are connected: Λ moves because humans improve the method,
> not because machines run longer.

This is exactly why Λ stands at the top of the near-miss ranking in `docs/58` and
at the same time not among the worthwhile experiments in `docs/63`.

---

## What follows

**1. The ranking is unambiguous.** Direct zero computation ≫
Li criterion ≫ Robin ≫ d_N. Between the reference yardstick (γ ≈ 3·10¹²) and the
worst criterion (d_N) lie so many orders of magnitude that a
comparison becomes almost meaningless.

**2. Numerical criterion checking is systematically worthless as RH evidence.**
Outcome A from `docs/63` ② has occurred. This corrects the
evidence assessment in `docs/13`, `docs/14`, `docs/15` and `docs/45`: What appears there
as "numerical confirmation" takes place without exception in regimes in
which the respective criterion is blind.

**3. There is nevertheless a reason to compute these criteria — just a
different one.** They are good for *validating implementations* (the
d_N experiment hit the BBLS constant to within 4 % and thereby proved the
correctness of the self-derived formulation), for *self-checking*
(the Robin computation found the exception n = 2520 by itself) and for
*intuition*. As evidence for the RH they are not good.

**4. The compression question is an axis of its own.** It was not visible before this
computation and sharply separates Robin from d_N: equally bad
scaling, completely different attainability. Whoever sorts criteria by
numerical usability has to ask both — cost law **and**
representability of the test objects.

**5. There are now numbers for the objection "numerics proves nothing".**
`docs/35` and `docs/59` Ⓗ say this qualitatively (Mertens, Skewes). This
document says for four concrete criteria *how far* the numerics carries — and
the answer for three of them is: practically not at all.

## Still open

- **The measured coefficient 1.50 in the Robin gap** has not been reconciled with the
  literature. There are papers on exactly this asymptotics; if
  the value is found there, that is an independent confirmation of the computation —
  if it is not found, the discrepancy should be examined.
- **Volchkov, Sekatskii, Redheffer** (`docs/45`) were not analysed.
  Redheffer is a determinant criterion and should have a third,
  again different cost profile.
- **The Alternative Hypothesis** (`docs/53`) requires spacing statistics at
  large height — there the sensitivity question is posed differently (sample
  instead of resolution) and is still open.

## Sources
The computations in section 2 were **carried out in this repo**
(`kb/sensitivity.py`, log `kb/research/results/sensitivity_report.json`)
and are to be classified as `T4-repo-numerik` (`docs/64`). The underlying
theorems and conjectures are cited in the individual documents: `docs/13`
(Nyman–Beurling/Báez-Duarte, BBLS asymptotics), `docs/14` (Li criterion),
`docs/15` (Robin), `docs/23` (de Bruijn–Newman), `docs/24` (verification state).
Primary evidence:
- [Robin, *Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann* (J. Math. Pures Appl. 63, 1984)](https://zbmath.org/?q=an%3A0530.10034)
- [Báez-Duarte, *A strengthening of the Nyman-Beurling criterion for the Riemann hypothesis* (arXiv math/0202141)](https://arxiv.org/abs/math/0202141)
- [Rodgers & Tao, *The de Bruijn–Newman constant is non-negative* (arXiv 1801.05914)](https://arxiv.org/abs/1801.05914)
- [Polymath15, *Effective approximation of heat flow evolution of the Riemann ξ function* (arXiv 1904.12438)](https://arxiv.org/abs/1904.12438)
- [Alpöge, L. (2026), remark](https://alpo.ge/remark.pdf) ·
  [Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
  [Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean)

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!warning]- Blocker — woran dieser Ansatz hängt (2)
> - **Äquivalenz-Falle** *(Tier 2)* — Ein Kriterium ist zur RH äquivalent und damit exakt gleich schwer — die Umformulierung erzeugt den Anschein von Fortschritt, ohne die Beweislast zu senken.
>   *Fluchtbedingung:* Eine der beiden Richtungen muss in STRIKT SCHWÄCHERER Form unbedingt bewiesen werden, oder es muss eine quantitative Größe geben, die sich unabhängig von der RH bewegen lässt (Λ ≤ 0.22, Anteil > 41 %, d_N-Raten). Nur solche Bewegungen zählen als Fortschritt — siehe docs/58.
> - **Numerische Extrapolation** *(Tier 3)* — Aus endlicher Rechnung wird auf asymptotisches Verhalten geschlossen — die RH-Landschaft hat dafür berüchtigte Gegenbeispiele.
>   *Fluchtbedingung:* Nicht überwindbar, nur vermeidbar: Numerik darf Hypothesen erzeugen und widerlegen, aber nie stützen. Ein rigoroses Intervall-Zertifikat (doc-54) ist etwas anderes als eine Stichprobe.
> 
> Vollständige Matrix: [[55_failure_taxonomy]]

> [!abstract]- Graph-Nachbarn (8)
> - *ist Evidenz für* → [[13_Nyman_Beurling_Baez_Duarte|13 · Nyman–Beurling-Kriterium & Báez-Duarte-Verschärfung]] — Miss die numerische Reichweite der Baez-Duarte-Distanz d_N.
> - *ist Evidenz für* → [[15_Robin_inequality|15 · Robins Ungleichung & Lagarias' elementares Kriterium]] — Miss die Robin-Marge entlang kolossal abundanter Zahlen.
> - *ist Evidenz für* → [[14_Li_criterion_Bombieri_Lagarias_Weil_positivity|14 · Li-Kriterium, Bombieri–Lagarias & Weil-Positivität]] — Ordnet die Li-Sensitivitaet in den Kriterienvergleich ein.
> - *benutzt* → [[57_untried_directions|57 · Noch nicht Versuchtes]] — Fuehrt die in U1 angekuendigte Sensitivitaetsanalyse aus.
> - *benutzt* → [[63_experiment_decision_value|63 · Entscheidungswert von Experimenten]] — Ist Experiment (2) der Entscheidungswert-Rangliste.
> - *benutzt* → [[23_de_Bruijn_Newman_constant_Polymath15|23 · De-Bruijn–Newman-Konstante]] — Lambda als Ausnahme: methodische statt rechnerische Wand.
> - *benutzt* → [[24_computational_verification|24 · Numerische Verifikation der Riemann-Vermutung]] — Direkte Nullstellenberechnung als Referenzmassstab.
> - ← *wird benutzt von* [[59_invariants_test_vectors|59 · Invarianten & Testvektoren]] — Ueberschuss-Test H stuetzt sich auf die gemessenen Reichweiten.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
