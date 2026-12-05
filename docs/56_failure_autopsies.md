---
id: doc-56
number: 56
title: "Failure Autopsies: The Exact Break Point of Each Failed Approach"
category: meta
status: meta
tags: [autopsy, failed-proofs, error-analysis, de-branges, atiyah, bbm, forensics]
source_file: 56_failure_autopsies.md
lang: en
---

# Failure Autopsies: The Exact Break Point of Each Failed Approach

**Category:** Meta / forensics
**Type:** Step-by-step error analysis
**Status:** Evaluation of existing documents; no new mathematical claims
**Related:** `docs/55` (blocker taxonomy) · `docs/35` (obstructions) · `docs/25`, `docs/26`, `docs/27`, `docs/20`, `docs/09`

> **Status note (December 2026):** Written before the proof of the RH (Alpöge, 20 Nov 2026,
> https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative statement, 21 Nov 2026,
> https://leanprover-community.github.io/blog/posts/riemann-hypothesis/; Sernau's shorter
> editions, 25 Nov 2026, https://github.com/lsernau/grh-lean). The proof is machine-checked;
> no refereed human-readable proof exists yet. The autopsies below remain valid as analyses
> of why these particular attempts failed.

## Purpose

"The proof was flawed" is not information. A failed attempt only becomes useful
when one can **name the one line at which it breaks**, and derive from it which class
of future attempts will break at the same line.

This document does that in a uniform schema. Each autopsy has five
fields:

1. **Claim** — what was supposed to be proved
2. **The proof path up to the break point** — what actually works
3. **The break point** — the first step that does not hold (as precisely as possible)
4. **What would have to be true** — the statement that would repair the proof
5. **Transferable lesson** — which future attempts the same error hits

## Three kinds of failure — not the same thing

The knowledge base lists `status: refuted` as one category. Forensically there are
three fundamentally different states:

| State | Meaning | Examples |
|---|---|---|
| **Refuted** | A counterexample exists, or a proof of the negation of the core step | de Branges (Conrey–Li), Atiyah (Liouville) |
| **Not viable** | The proof path contains a gap that nobody could close; no counterexample | Bender–Brody–Müller, Berry–Keating |
| **Not checkable** | There is no artifact that one *could* refute | Nash 1959 |

Only the first state is final. The second is open research with bad press. The
third is not a mathematical statement at all. This distinction is almost
consistently flattened in reception — and it is the reason why `docs/58` rates
approaches in the state "not viable" quite differently from those in the state "refuted".

---

## A1 · Louis de Branges — the most complete autopsy

**Blocker:** `blk-positivity-circular`, `blk-unverifiable` · **Source:** `docs/20` · **State:** refuted (in the proposed form)

**Claim.** The theory of Hilbert spaces of entire functions H(E) yields, for the
space belonging to the ζ-function, a positivity condition from which the
RH follows.

**The proof path up to the break point.** Correct and of independent value up to a
long way in: Hermite–Biehler functions E, the reproducing kernel
K(w,z), the structure theory of nested spaces H(E_a), the phase function φ
with φ′ > 0. This is real, accepted mathematics.

**The break point.** The step from the *general* structure theory to the
*concrete* application to ζ. De Branges needs a certain function associated with the
ζ-space to be positive definite. **Conrey–Li (2000) showed
that it is not** — it takes negative values. Thus the
sufficient condition in the proposed form cannot be satisfied for ζ; the
proof does not break on sloppiness, but on a *false factual claim about ζ*.

**What would have to be true.** A weight function W that (a) is zero-free in the larger
half-plane and (b) generates the ζ-space. Conrey–Li show:
both requirements together cannot be satisfied in the proposed form.

**Transferable lesson — the most important in the whole document.**
After 2000 de Branges did not correct the error but repeatedly rebuilt the construction
(2004, 2009, 2014, 2017). The case thereby moved from the state "refuted" into the
state "not checkable": the community stopped
verifying. **A refuted proof that is revised instead of withdrawn
loses its status as a mathematical object.** It is precisely this
mechanism — not the original error — that makes the case
hopeless.

---

## A2 · Michael Atiyah 2018 — contradiction of a standard theorem

**Blocker:** `blk-euler-blindness`, `blk-unverifiable` · **Source:** `docs/25` · **State:** refuted

**Claim.** A "Todd function" T, constructed as a limit of polynomials,
allows a proof by contradiction: a zero off the line leads via T to F ≡ 0 and thus to a
contradiction.

**The break point — by name.** T is supposed to be simultaneously (i) polynomial on every convex
domain, (ii) non-constant and (iii) bounded as a limit.
Such a function does not exist: **Liouville / identity theorem** forces
constancy. The contradiction therefore does not arise from the assumed zero,
but from the properties ascribed to T. The proof
refutes its own auxiliary construction.

**Why this is forensically instructive.** The error is **not** in the
zeta function. It is in a first-semester standard theorem of function theory.
This is typical: flawed RH proofs almost never fail on arithmetic,
but on a step so elementary that nobody checks it
any more.

**Transferable lesson.** Two checking rules that would have dealt with this case in seconds:
1. **Every newly introduced object needs an existence proof** before it gets
   properties. T was described, not constructed.
2. **Check elementary theorems first, not last.** If an object is supposed to be
   "polynomial and bounded and non-constant", the check is
   trivial and deadly.

Both rules can be enforced mechanically — this is the case that speaks most
clearly for formalization (`docs/37`).

---

## A3 · John Nash 1959 — the case without an object

**Blocker:** `blk-unverifiable` · **Source:** `docs/26` · **State:** not checkable

**Claim.** Announced, never carried out.

**The break point.** There is none. There is no manuscript, no
method, no checkable step — the Columbia lecture was incoherent, and
Nash's surviving work (embedding theorem, Nash–Moser, Nash equilibrium)
has no established connection to the ζ-function.

**Why the case is nevertheless in this collection.** As a **calibration point
for dealing with authority**. The case is regularly cited as "Nash's
RH approach", although there is none. A knowledge base that confuses prominence
with content produces exactly such phantom entries. The
`status` fields of this knowledge base and the trust tiers in `docs/64` exist,
among other things, to exclude this error structurally.

**Transferable lesson.** *No artifact is not an approach.* Where there is no checkable
text, the correct status is not "failed" but
"no statement present".

---

## A4 · Bender–Brody–Müller 2017 — not refuted, but not viable

**Blocker:** `blk-noncanonical-operator` · **Source:** `docs/09` · **State:** not viable

**Claim.** A PT-symmetric Hamiltonian whose eigenvalues formally
correspond to the imaginary parts of the ζ zeros.

**The break point.** The operator is constructed so that its formal
eigenvalue condition reproduces exactly the zero condition. The
construction is thereby **circular in the decisive direction**: self-adjointness
(or the reality of the spectrum via PT symmetry) on an explicitly
specified domain is not proved — it is equivalent to
what is to be shown. In addition: for every real sequence there is
a self-adjoint operator with this sequence as its spectrum. The mere
existence of such an operator therefore has information content zero.

**What would have to be true.** An independently defined trace formula whose
geometric side supplies the prime terms of the explicit formula — i.e.
exactly what Selberg has in the proved case (`docs/19`) and what is missing over ℤ.

**Transferable lesson — the circularity test for spectral approaches.**
> Strike from the construction of the operator every step that refers to the
> zeros of ζ. Is the operator still defined afterwards?
> If not, the construction is circular.

This test can be applied mechanically and disposes of a large part of the
submitted Hilbert–Pólya proposals.

---

## A5 · Berry–Keating xp — the model that explains too much and too little

**Blocker:** `blk-noncanonical-operator` · **Source:** `docs/08` · **State:** not viable (as a proof), successful (as a model)

**The break point.** H = xp is classically elegant and reproduces the
counting behaviour of the zeros astonishingly well. What is missing is a
quantization: a self-adjoint realization on a concrete
Hilbert space with boundary conditions whose spectrum is discrete and yields the correct
counting function. The operator xp is **not** essentially self-adjoint with discrete
spectrum on natural domains.

**Why this case bursts the category "failed".** Berry–Keating is
blocked as a *proof approach*, but extraordinarily successful as a *model*:
it correctly predicts zero statistics, form factors and moments. The
knowledge base should never throw these two roles together.

**Transferable lesson.** **Predictive power is not proof progress.** A
model that delivers the right numbers can nevertheless carry zero burden of proof. This is the
same point as `blk-model-circularity` — only seen here from the
model side.

---

## A6 · The arXiv class — the standard error

**Blocker:** `blk-euler-blindness`, `blk-softness`, `blk-unverifiable` · **Source:** `docs/27` · **State:** refuted (as a class)

This autopsy is not about a single case, but about the statistical modal case.
The typical submitted "elementary proof" has the following structure:

1. It uses the functional equation.
2. It uses analytic continuation and growth estimates.
3. It uses an interchange of limit and zero sum Σ_ρ.
4. It **nowhere** uses the Euler product.

**The break point lies at point 4 and is recognizable independently of the details.**
An argument from 1.–3. holds verbatim for the
Davenport–Heilbronn function, for which the RH is provably false. The
proof is thereby refuted without having to be read.

Point 3 independently yields the second most frequent error: Σ_ρ converges only
conditionally, paired by ρ ↔ 1−ρ̄. Every rearrangement is an error.

**Transferable lesson.** This is the only failure mode of this collection that can
be **automated**: `kb/counterexample.py` (see `docs/60`) runs
exactly this test. Whoever has a proof idea should first run it against the
Davenport–Heilbronn function and only then write it down.

---

## Cross-evaluation: what all autopsies have in common

**Observation 1 — the break point never lies in number theory.**
Conrey–Li: positivity of a concrete function. Atiyah: Liouville.
Bender–Brody–Müller: domain of an operator. arXiv class:
conditional convergence. In not a single case does the error lie where the
problem is hard. The RH is so well defended at its arithmetic front
that attacks collapse at the *analytic flank* long
before they reach the arithmetic.

**Observation 2 — the error is almost always elementary, but deeply hidden.**
All four break points mentioned could be checked in an undergraduate course. They are
overlooked because they sit in step 40 of a 60-step argument
and nobody checks first-semester theorems any more. This is exactly the profile
machine verification is built for.

**Observation 3 — reputation correlates negatively with checking intensity.**
Atiyah (Fields medal), de Branges (Bieberbach proof), Nash (Nobel/Abel):
in all three cases the approach was taken *more seriously than its content* and
at the same time *checked less thoroughly than necessary*. The community
corrected — but slowly.

**Observation 4 — what appears in no autopsy.** Not a single one of the
documented failed attempts fails because it *uses* the Euler product and
does not get through with it. All fail because they do
**not** use it or get stuck at an analytic preliminary stage.
**The space of proofs that seriously start from the Euler product and then fail
is practically empty.** This is either a hint that something is still to be had there,
or that nobody gets that far. `docs/57` takes this observation as its starting point.

## Checking protocol from the autopsies

To be applied to every new proof idea, in this order:

| # | Question | Source |
|---|---|---|
| 1 | Does every introduced object exist (existence proof, not description)? | A2 |
| 2 | Does the argument hold verbatim for Davenport–Heilbronn? | A6, `docs/60` |
| 3 | Does the operator stay defined if one strikes all references to ζ zeros? | A4 |
| 4 | Is a positivity assumed instead of proved? | A1 |
| 5 | Is Σ_ρ rearranged or interchanged with a limit? | A6 |
| 6 | Are the elementary theorems (Liouville, identity theorem, convergence) checked at every step? | A2 |
| 7 | Is there a complete, public text? | A3 |

## Sources
All factual statements come from the individual documents and are cited there:
`docs/08`, `docs/09`, `docs/20`, `docs/25`, `docs/26`, `docs/27`, `docs/35`.
Central primary evidence:
- [A note on some positivity conditions related to zeta and L-functions — Conrey & Li (arXiv math/9812166)](https://arxiv.org/abs/math/9812166)
- [Skepticism surrounds renowned mathematician's attempted proof — Science/AAAS](https://www.science.org/content/article/skepticism-surrounds-renowned-mathematician-s-attempted-proof-160-year-old-hypothesis)
- [Hamiltonian for the zeros of the Riemann zeta function — Bender, Brody, Müller (Phys. Rev. Lett. 118, 130201)](https://arxiv.org/abs/1608.03679)
- Alpöge, L. (2026): remark — https://alpo.ge/remark.pdf

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (7)
> - *benutzt* → [[20_de_Branges_Hilbert_spaces|20 · Louis de Branges]] — Autopsie A1: Bruchstelle bei der Positivitaetsbedingung (Conrey-Li).
> - *benutzt* → [[25_Atiyah_2018_failed_proof|25 · Michael Atiyah]] — Autopsie A2: Bruchstelle bei Liouville/Identitaetssatz.
> - *benutzt* → [[26_Nash_failed_attempt|26 · John Nash]] — Autopsie A3: kein pruefbares Artefakt.
> - *benutzt* → [[27_other_disputed_claimed_proofs|27 · Weitere umstrittene, zurückgezogene & fehlerhafte B…]] — Autopsie A6: der Standardfehler der arXiv-Klasse.
> - *benutzt* → [[09_Bender_Brody_Muller_2017_Hamiltonian|09 · Bender–Brody–Müller]] — Autopsie A4: zirkulaere Operatorkonstruktion.
> - *benutzt* → [[08_Berry_Keating_xp_model|08 · Berry–Keating H = xp Modell]] — Autopsie A5: Modell ohne selbstadjungierte Realisierung.
> - ← *wird benutzt von* [[57_untried_directions|57 · Noch nicht Versuchtes]] — Nimmt Beobachtung 4 der Autopsien als Ausgangspunkt (leerer Euler-Quadrant).

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
