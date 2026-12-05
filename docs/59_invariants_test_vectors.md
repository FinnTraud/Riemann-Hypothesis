---
id: doc-59
number: 59
title: "Invariants & Test Vectors: Does Your Argument Prove Too Much?"
category: obstruction
status: meta
tags: [invariants, test-vectors, overshoot, verification, anti-crackpot, checklist]
source_file: 59_invariants_test_vectors.md
lang: en
---

# Invariants & Test Vectors: Does Your Argument Prove Too Much?

**Category:** Meta / checking tool
**Data source:** `kb/graph/invariants.json` · CLI: `python3 kb/invariants.py` · MCP tool: `invariant_checklist`
**Related:** `docs/35` (obstructions) · `docs/55` (blockers) · `docs/56` (autopsies) · `docs/60` (oracle)

> **Status note (December 2026):** Written before the proof of the RH (Alpöge, Lean 4,
> 20 Nov 2026, https://alpo.ge/remark.pdf, which also covers GRH for Dirichlet L-functions;
> Lean FRO / Mathlib Initiative statement, 21 Nov 2026,
> https://leanprover-community.github.io/blog/posts/riemann-hypothesis/, certifying the RH
> statement and proof; the Dirichlet-GRH theorems were checked independently, https://math.mit.edu/~drew/grh/; Sernau's shorter editions, 25 Nov 2026,
> https://github.com/lsernau/grh-lean). The proof is machine-checked; there is no refereed
> human-readable proof yet. The overshoot tests below are statements about known
> mathematical facts and remain valid; they also serve to audit what any proof must *not*
> imply.

## The basic idea

The anti-crackpot checklist in `docs/35` checks whether an argument **forgets
something necessary**. This document checks the opposite:

> **Does the argument prove too much?**

The difference is decisive. To find an error of the first kind,
one has to *read and understand* the argument. To find an error of the second kind,
it suffices to **find a known untruth among the consequences** —
one never has to see the faulty line.

This is the strongest available checking technique for submitted proofs, and it
is unusually well stocked in the RH literature: the neighbourhood of the RH is
full of statements that are *almost* true but demonstrably not — the
Mertens conjecture, π(x) < Li(x), Λ < 0, bounded S(T). Each of them is a
sharp blade.

## Part 1 — Test vectors

Concrete functions with a **known** truth value of the RH analogue. An
argument must classify each one correctly.

| Test vector | RH analogue | Euler product | Role |
|---|---|:-:|---|
| ζ (`doc-01`) | was open at the time of writing, conjectured true; since Nov 2026 proved (Lean, machine-checked) | yes | the goal |
| **Davenport–Heilbronn** (`doc-35`) | **FALSE (proved)** | **no** | sharpest negative test |
| **Epstein zeta, h > 1** (`doc-43`) | **FALSE (proved)** | **no** | negative test, *natural* |
| Dirichlet L (`doc-21`) | was open (GRH) at the time of writing; proved per Alpöge (2026), machine-checked independently (https://math.mit.edu/~drew/grh/); the Lean FRO statement names only the RH | yes | diagnosis |
| ζ over 𝔽_q (`doc-18`) | **TRUE (proved)** | yes | blueprint |
| Selberg zeta (`doc-19`) | **TRUE (proved)** | yes | spectral blueprint |

Three observations on this table:

**1. The Euler column separates perfectly.** Both counterexamples have no
Euler product; both proved analogues have one. This is the entire
obstruction `blk-euler-blindness` in one column.

**2. Epstein is the more important negative test.** Against Davenport–Heilbronn it is
regularly objected that it is "artificial" — a hand-built
linear combination. The Epstein zeta function of a binary quadratic form
with class number > 1 is not: it is a natural arithmetic
object (lattice), has a functional equation, comes from number theory —
and has zeros off the line (Potter–Titchmarsh 1935). **The
objection "artificial" does not hold.**

**3. The two proved analogues are positive tests, not negative tests.** They
test not for refutation but for explanatory power: Is the
proposed mechanism recognizable in the proved case? If not,
the argument does not explain why it should work over ℤ — even if it has
no visible error.

## Part 2 — The overshoot tests

Known truths that immediately refute an argument that is too strong. Sorted by
sharpness.

### Ⓐ Λ < 0 — the marginlessness of the RH
**Known:** Λ ≥ 0 (Rodgers–Tao 2018, proved). If the RH holds, then
**Λ = 0 exactly**.
**Consequence:** An argument that also yields Λ < 0 is false.

This is the deepest entry of the list, because it makes a *structural* statement
about provability: **The RH has no margin.** It holds — if it
holds — only just barely. Any argument that creates slack has miscalculated.
And since robust, "soft" arguments typically create slack, Λ = 0 explains
at a stroke why all soft approaches must fail.

### Ⓑ Argument holds without the Euler product
**Known:** Davenport–Heilbronn and Epstein satisfy everything except
multiplicativity and violate the RH.
**Consequence:** false. **Machine-checkable** via `kb/counterexample.py`
(`docs/60`) — the only entry of the list that can be
decided without human judgment.

### Ⓒ |M(x)| < √x
**Known:** The Mertens conjecture is **refuted** (Odlyzko–te Riele 1985),
although it seemed to hold up to 10¹⁴.
**Consequence:** false. The RH only needs M(x) = O(x^{1/2+ε}). Whoever also proves
the stronger bound has proved a demonstrably false statement.

### Ⓓ π(x) < Li(x) for all x
**Known:** Littlewood — infinitely many sign changes, first reversal at
~10³¹⁶.
**Consequence:** false, although the statement holds for every x ever computed.

### Ⓔ Circular positivity
**Known:** Weil, Li and de Branges positivity are **equivalent** to the RH;
Conrey–Li (2000) refuted de Branges' concrete assumption.
**Consequence:** circular.

### Ⓕ Rearrangement of Σ_ρ
**Known:** The sum converges only conditionally, paired ρ ↔ 1−ρ̄.
**Consequence:** false. Second most frequent error of the arXiv class (`docs/56`, A6).

### Ⓖ Argument holds for the whole Selberg class
**Known:** There the RH is expected only with the Euler product axiom.
**Consequence:** false, if the axiom is not used. This is Ⓑ in
axiomatic form — and uncovers arguments that *mention* the Euler product
but do not *use* it.

### Ⓗ Finite numerics as support
**Known:** Mertens and Skewes; and quantitatively the sensitivity analysis in
`docs/65` for four criteria. Excerpt: the Li criterion up to n = 1000 rules out
off-line zeros only up to γ ≈ 3.6 (not even up to the first
ζ zero at 14.13); d_N < 0.01 requires a dimension of N ≈ 10²⁰¹;
Robin's margin only falls like 1/√(log n).
**Consequence:** no proof — and for these three criteria not even a weak indication.
Whoever invokes a numerical criterion check must state
the reach.

### Ⓘ Minimum spacing between zeros
**Known:** Lehmer pairs — zeros come arbitrarily close to each other, there is
no uniform lower bound for the normalized spacing.
**Consequence:** false, if the argument implicitly assumes separation (frequently
hidden in interchanges and contour shifts).

### Ⓙ S(T) bounded
**Known:** Under RH, S(T) is unbounded (Selberg), although small on average.
**Consequence:** false.

### Ⓚ Better zero-free region than Vinogradov–Korobov
**Known:** Essentially unimproved since 1958.
**Consequence:** not automatically false — but whoever incidentally solves a problem
that was open for 65 years should notice it and justify it separately. The only
entry of the list that is a warning instead of a refutation.

## Why this list is unusually strong

For most open problems there are no such blades: one simply does not know
enough about the neighbourhood of the conjecture. For the RH the
neighbourhood is exceptionally well surveyed — and predominantly through
**negative results**: a refuted conjecture (Mertens), a proved
sign reversal (Littlewood), a proved unboundedness (Selberg's
S(T)), a proved lower bound (Λ ≥ 0), two explicit counterexamples
(Davenport–Heilbronn, Epstein).

> **The yield of 165 years of RH research consists to a large part of
> precise statements about what does NOT hold. This is exactly what makes the
> overshoot check so sharp here — and it is the reason why this
> knowledge base keeps the negative results at least as carefully as the
> positive ones.**

## Application

```bash
python3 kb/invariants.py                 # whole checklist, sorted by sharpness
python3 kb/invariants.py --testvektoren  # only the test vectors
python3 kb/invariants.py --json          # machine-readable
```

In the MCP server: `invariant_checklist`. **Order of checking:**

1. `evaluate_proof_idea` — is something necessary missing? (`docs/35`)
2. `invariant_checklist` — is too much proved? (this document)
3. `counterexample_oracle` — what does the machine say? (`docs/60`)
4. Autopsy protocol (`docs/56`) — does the error sit at one of the known places?

Step 2 is the one most likely to be skipped and the one that should be skipped
least: it is the only one that can refute an argument that is *flawless at
first sight*.

## Sources
All factual statements are cited in the individual documents: `docs/02`, `docs/12`,
`docs/14`, `docs/16`, `docs/18`, `docs/19`, `docs/21`, `docs/23`, `docs/24`,
`docs/27`, `docs/35`, `docs/43`. Central primary evidence:
- [Rodgers & Tao, *The de Bruijn–Newman constant is non-negative* (arXiv 1801.05914)](https://arxiv.org/abs/1801.05914)
- [Odlyzko & te Riele, *Disproof of the Mertens conjecture* (J. reine angew. Math. 357, 1985)](https://www.dtc.umn.edu/~odlyzko/doc/arch/mertens.disproof.pdf)
- [On some reasons for doubting the Riemann hypothesis — A. Ivić (arXiv math/0311162)](https://arxiv.org/pdf/math/0311162)
- [Zeros of the Davenport–Heilbronn Counterexample (AMS Math. Comp. 76, 2007)](https://www.ams.org/journals/mcom/2007-76-260/S0025-5718-07-01999-0/S0025-5718-07-01999-0.pdf)
- [Alpöge, L. (2026), remark](https://alpo.ge/remark.pdf) ·
  [Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
  [Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean)

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (6)
> - *benutzt* → [[35_obstructions_barriers|35 · Obstruktionen & Barrieren]] — Ergaenzt die Anti-Crackpot-Checkliste um die Ueberschuss-Pruefung.
> - *benutzt* → [[43_Epstein_zeta_Selberg_class_rigidity|43 · Epstein-Zetafunktionen & Selberg-Klassen-Rigidität]] — Epstein-Zeta als zweiter, natuerlicher Testvektor.
> - *benutzt* → [[23_de_Bruijn_Newman_constant_Polymath15|23 · De-Bruijn–Newman-Konstante]] — Lambda >= 0 als schaerfster Ueberschuss-Test (Marginlosigkeit).
> - *benutzt* → [[16_Mertens_function_Riesz_criterion|16 · Mertens-Funktion & Riesz-Kriterium]] — Widerlegte Mertens-Vermutung als Ueberschuss-Test.
> - *benutzt* → [[65_criterion_sensitivity|65 · Sensitivität der Kriterien]] — Ueberschuss-Test H stuetzt sich auf die gemessenen Reichweiten.
> - ← *gestützt durch* [[60_counterexample_oracle|60 · Das Gegenbeispiel-Orakel]] — Liefert die maschinelle Haelfte der Invariantenpruefung.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
