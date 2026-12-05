---
id: doc-57
number: 57
title: "Not Yet Tried: Directions Derived from the Blocker Gaps"
category: meta
status: open
tags: [open-directions, generative, falsification, research-agenda, li-sensitivity]
source_file: 57_untried_directions.md
lang: en
---

# Not Yet Tried: Directions Derived from the Blocker Gaps

**Category:** Meta / generative
**Type:** Derivations from `docs/55` (matrix) and `docs/56` (autopsies)
**Status:** ⚠️ **Speculative** — see the honesty clause
**Related:** `docs/55`, `docs/56`, `docs/58`, `docs/60`, `docs/63`

> **Status note (December 2026):** This document was written before the proof of the RH
> (Alpöge, Lean 4, 20 Nov 2026, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative
> statement, 21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> Sernau's shorter editions, 25 Nov 2026, https://github.com/lsernau/grh-lean). The proof is
> machine-checked; there is no refereed human-readable proof yet. The frontmatter value
> `status: open` is kept unchanged for tool compatibility and records the state at the time
> of writing. The directions below are preserved as a historical research agenda; the
> sensitivity computations (U1) are mathematical facts independent of the proof.

## Honesty clause — please read first

This document derives directions that are **not documented in this knowledge base**.
This is **not** the same as "not yet tried in mathematics". The RH was, for 165 years,
the most-worked-on open problem of number theory; the basic assumption must be that every
obvious idea has already occurred to someone. The most probable state of every entry below is:

> *known, published, and simply not recorded here.*

The value of the document therefore lies not in claims of originality but
in two other things:

1. **As a literature search plan.** Every entry is formulated precisely enough to be
   searched for specifically. If one finds it, it belongs as a document in the
   knowledge base — the gap was a gap of recording.
2. **As a falsification program.** Every entry has a **stopping criterion**:
   an observation that disposes of it. Without a stopping criterion a proposal is
   not a proposal but a hope.

Entries are sorted by **testability**, not by prospects of success. U1 and
U2 are computable with the existing code today; U5 and U6 are
research programs.

---

## U1 · Counterexample control for every numerical criterion

**Derivation from the matrix.** Five documents carry `blk-finite-evidence`.
All numerical experiments of the knowledge base (λ_n positivity, d_N, GUE,
ψ(x) convergence) run exclusively on ζ — i.e. on a function for which the RH presumably
holds. **Thus not a single experiment measures its
own discriminating power.** A test that was never calibrated on a positive case
(= RH violated) has unknown sensitivity.

**Proposal.** Every numerical criterion gets a **negative-control run**
against the Davenport–Heilbronn function. The question is not "does the
criterion confirm the RH for ζ?", but: **"from what computational effort on would this
criterion notice a known violation?"**

**First result — already computed.** For the Li criterion the answer is
sobering and quantitative. The contribution of a zero ρ = β + iγ to λ_n
contains the term −(1 − 1/ρ)ⁿ with

```
|1 − 1/ρ| = 1 + (1 − 2β)/(2γ²) + O(γ⁻⁴)     >  1  ⟺  β < 1/2
```

A zero to the left of the line thus drives λ_n exponentially to −∞ — but
at a rate that **falls off quadratically with height**. The required order n
therefore grows like γ². Applied to the actual DH zeros
(`kb/counterexample.py lisens`, result in `kb/research/results/oracle_li_sensitivity.json`):

| DH zero (partner left of the line) | Growth rate − 1 | required n |
|---|---|---|
| 0.1915 + 85.699 i | 4.19 · 10⁻⁵ | **342,000** |
| 0.3492 + 114.163 i | 1.16 · 10⁻⁵ | **1,369,000** |
| 0.2757 + 176.702 i | 7.17 · 10⁻⁶ | **2,289,000** |
| 0.4256 + 166.479 i | 2.67 · 10⁻⁶ | **6,577,000** |

And in reverse — up to which height does a given computational budget carry?

| λ_n computed up to n ≤ | rules out off-line zeros up to γ ≈ |
|---|---|
| 100 | **1.4** |
| 1,000 | **3.6** |
| 10,000 | **9.8** |
| 10⁶ | **80** |
| 10⁹ | **2,089** |

**The punchline.** The first ζ zero lies at γ = 14.13. Direct
zero computation has verified the RH up to γ ≈ 3 · 10¹² (`docs/24`).
A Li budget of n ≤ 1000 — more than is usually computed — does
**not even reach the first zero**. Even n ≤ 10⁹ would remain nine
orders of magnitude behind the direct computation.

> **Numerical λ_n positivity is practically worthless as RH evidence** — not
> because too little is computed, but because the criterion is structurally blind at large
> heights. Where λ_n computations are cited as a "confirmation of the RH", that is
> a misinterpretation by orders of magnitude.

This is no criticism of the Li criterion as a *criterion* — as an equivalence it is
correct and useful. It is a statement about its **numerical
discriminating power**, and this statement is largely missing from the literature on
the zeta function, because nobody calibrated the criterion on a counterexample.

**Continuation: carried out.** The announced analysis for d_N, Robin and Λ
has meanwhile been computed — results in **`docs/65`** (`kb/sensitivity.py`).
The conjecture voiced at the time ("d_N similarly bad, Robin even worse")
was **wrong in both directions**:

- **d_N is by far the worst** criterion, not just "similar":
  d_N < 0.01 requires a least-squares dimension of N ≈ 10²⁰¹.
- **Robin is better than expected**, because its test objects are *compressible* —
  colossally abundant numbers are stored as an exponent vector. A
  number with 38,220 digits was computed in seconds.
- **Λ does not fit the scheme at all**: there is no computational budget whose
  increase helps. The wall is methodological, not computational.

The **compression question** was not visible before this computation and is an
assessment axis of its own (`docs/65`, point 4).

**Stopping criterion.** If a paper is found that already carries out this sensitivity analysis,
U1 becomes a regular document.

**Effort.** Done. Volchkov/Sekatskii/Redheffer remain open (`docs/45`).

---

## U2 · Is the truncated Weil form Euler-blind?

**Derivation.** `docs/52` describes the currently most promising program:
Connes–van Suijlekom show for **every finite cutoff Λ** that the zeros
of the truncated Weil quadratic form lie correctly; only the passage to the limit
Λ → ∞ was open (`blk-limit-interchange`). The matrix in `docs/55`
shows, however: **no approach combines this blocker with the counterexample test.**

**The question.** The truncated construction is defined on finite-dimensional
Galerkin spaces and is therefore explicitly computable. If one carries it out for the
**Davenport–Heilbronn function**:

- **Case A — the positivity fails at finite Λ.** Then already
  the truncated construction contains arithmetic information that separates DH from ζ.
  One can say *which* term does this, and that is exactly
  the place where the Euler product enters. Very valuable.
- **Case B — the positivity holds for DH at every reachable Λ.** Then
  the finite construction is Euler-blind, and **the entire arithmetic burden
  lies in the passage to the limit**. That would explain why precisely this step is so
  hard — and it would be sobering but very informative news
  about the program.

Both outcomes are valuable. That is the hallmark of a good experiment
(cf. `docs/63`).

**Stopping criterion.** If the construction from `docs/52` is formally not defined at all for functions without an
Euler product (because it structurally presupposes an adele class space
or an Euler product), the question is
moot — **and this answer would itself be the result:** then the
separation is already built into the definition, and one should say where.

**Effort.** High. Requires the Galerkin matrices from `docs/52` in
implementable form. The most honest first step is the
literature check: is the truncated form available explicitly enough?

---

## U3 · Spectral statistics of the finite model against the Alternative Hypothesis

**Derivation.** `docs/52` supplies finite matrices with *proved*
zero location. `docs/53` supplies a statement about zero spacings without an
RH assumption (Alternative Hypothesis, AH). These two documents are not
connected in the graph — the matrix shows them under different blockers
(`blk-limit-interchange` vs. `blk-model-circularity`).

**The question.** Do the eigenvalues of the truncated Weil form show
GUE spacing statistics, or do they show AH-typical structure (spacings
concentrated on half-integer multiples of the mean spacing)?

**Why this is not cosmetic.** `blk-model-circularity` states that the
GUE statistics of the ζ zeros presuppose the RH. For the finite model this
is **not** so: there the zero location is a theorem, not a postulate. The
statistics are thus unconditionally computable. If they agree with the ζ statistics,
that is a fidelity proof of the model that bypasses the circularity.
If they deviate, one knows which structure the truncation destroys.

**Stopping criterion.** If the eigenvalue density of the finite model is scaled so
differently that an unfolding is not meaningfully defined, the comparison lapses.

**Effort.** Medium — as soon as U2 provides the matrices. The statistics side
is already in place (`kb/research/spacing_vs_gue.py`).

---

## U4 · The empty quadrant: approaches that start from the Euler product

**Derivation.** Observation 4 from `docs/56`: **not a single documented
failed attempt fails because it seriously uses the Euler product.**
All fail because they do not use it, or at an analytic
preliminary stage. In the matrix this is an empty column-row combination: there
is no approach class "works on multiplicativity, but does not get through".

Two readings, and they exclude each other:
- **(a)** The space is empty because this is the right way and all
  serious programs (Connes, Deninger, Weil blueprint) work exactly there —
  just not under this label. Then the gap is a labelling problem of the knowledge base.
- **(b)** The space is empty because nobody has a handle on
  multiplicativity that is strong enough even to fail.

**Proposal.** First check (a), by reclassifying all programs according to
**where exactly multiplicativity enters** —
not whether, but where. The result would be a new column in the matrix:
"Euler entry point". Only if this column remains largely empty is (b)
plausible and the gap real.

**Stopping criterion.** If a precise Euler entry point can be given for every larger
program, U4 is done and the knowledge base is richer by a
useful column.

**Effort.** Medium; pure analysis work on existing documents.

---

## U5 · Three blockers at once — systematic blueprint comparison

**Derivation.** Observation 2 from `docs/55`: the proved case over 𝔽_q solves
`blk-positivity-circular`, `blk-noncanonical-operator` and
`blk-missing-base-geometry` with **one** object. Over ℤ this falls apart into three
problems. In the matrix, however, **no document carries all three** — Connes
(`doc-10`) carries two, all others one.

**Proposal.** A table that states, entry by entry for each transfer program,
what it delivers for each of the three roles — and, more harshly, **what it leaves
owing for the other two**. Not as a judgment, but as bookkeeping:

| Program | Positivity | Operator/spectrum | Base geometry | Connecting object? |
|---|---|---|---|---|
| Weil/Deligne (𝔽_q) | intersection form | Frobenius | C ×_𝔽 C | ✅ *one* object |
| Connes | open | adele class space | partial | ? |
| Deninger | — | flow on foliated space | sought | ? |
| 𝔽₁ / arithmetic site | — | — | under construction | ? |

The decisive column is the last one. In the proved case the three
roles are **the same object in three languages**. A program that supplies three separate
objects has not yet reconstructed the blueprint — even if it
formally fills all three columns.

**Stopping criterion.** If such a juxtaposition exists in the literature
(Connes' survey papers come into question), U5 is a document instead of an
idea.

**Effort.** Medium to high.

---

## U6 · Formalizing the obstructions instead of the theorems

**Derivation.** `docs/37` and `docs/54` treat formalization as a way to verify
*positive* results (Hardy, prime number theorem). The autopsies in
`docs/56` show, however: the break points lie in **elementary** theorems
(Liouville, conditional convergence, domains of definition), and the blocker
`blk-unverifiable` is the only one with an escape condition attainable today.

**Proposal.** Not to formalize the RH, but the **anti-crackpot checklist**:
machine-checkable versions of statements such as
- "This function has a functional equation and continuation, but zeros off the line" (Davenport–Heilbronn as a formalized counterexample),
- "Σ_ρ is only conditionally convergent" (as a type that forbids rearrangement),
- "An entire function that is polynomial on a domain, bounded and non-constant does not exist" (Liouville).

A proof attempt could then be **type-checked** against these formalized
obstructions, instead of being argued against them.

**Why this is the most realistic idea on the list.** It requires no
breakthrough, only work. And it addresses the only blocker that is solvable today.
First skeletons: `kb/lean/RH/Gaps.lean` (see `docs/58`).

**Stopping criterion.** If it turns out that the Davenport–Heilbronn function cannot
be defined in Lean/Mathlib with reasonable effort (Hurwitz zeta,
functional equation), U6 reduces to the purely function-theoretic
points — still useful, but smaller.

**Effort.** High, but fully plannable — and the only idea of this
list **without research risk**.

---

## What is NOT on this list — and why

It follows just as clearly from the blockers what one should **not** try.
The following directions look obvious and are not:

| Obvious idea | Why it is ruled out |
|---|---|
| Yet another equivalent criterion | `blk-equivalence-trap` — logically equally hard, no progress (`docs/55`, obs. 5) |
| Compute higher (verify more zeros) | `blk-finite-evidence` — Mertens/Skewes; and U1 shows how little numerics carries |
| Push the proportion on the line beyond 41 % | `blk-proportion-ceiling` — even 100 % in the density sense is not the RH |
| Specify an operator with spectrum {γ_n} | `blk-noncanonical-operator` — circular (autopsy A4) |
| Train an ML model on zeros | `docs/28`, `docs/62` — predicts, does not prove |

This negative list is practically the most useful part of the document: it
prevents work that is guaranteed not to carry.

## Sources
This document derives and claims nothing new about ζ. The derivations
rest on `docs/13`, `docs/14`, `docs/24`, `docs/35`, `docs/37`,
`docs/52`, `docs/53`, `docs/55`, `docs/56`. The sensitivity computation in U1 is
reproducible via `python3 kb/counterexample.py lisens --func dh`; the
underlying DH zeros are documented in `kb/research/results/oracle_offline_zeros.json`
to 15 digits and checked against
[Balanzario–Sánchez-Ortiz, Math. Comp. 76 (2007)](https://www.ams.org/journals/mcom/2007-76-260/S0025-5718-07-01999-0/S0025-5718-07-01999-0.pdf).
Proof status: [Alpöge (2026)](https://alpo.ge/remark.pdf) ·
[Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
[Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean).

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (5)
> - *ist Evidenz für* → [[14_Li_criterion_Bombieri_Lagarias_Weil_positivity|14 · Li-Kriterium, Bombieri–Lagarias & Weil-Positivität]] — Sensitivitaetsanalyse: die Nachweisgrenze des Li-Kriteriums skaliert wie gamma^2.
> - *benutzt* → [[55_failure_taxonomy|55 · Muster im Scheitern]] — Leitet Richtungen aus den Luecken der Blocker-Matrix ab.
> - *benutzt* → [[56_failure_autopsies|56 · Fehler-Autopsien]] — Nimmt Beobachtung 4 der Autopsien als Ausgangspunkt (leerer Euler-Quadrant).
> - ← *wird benutzt von* [[63_experiment_decision_value|63 · Entscheidungswert von Experimenten]] — Priorisiert die dort abgeleiteten Richtungen.
> - ← *wird benutzt von* [[65_criterion_sensitivity|65 · Sensitivität der Kriterien]] — Fuehrt die in U1 angekuendigte Sensitivitaetsanalyse aus.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
