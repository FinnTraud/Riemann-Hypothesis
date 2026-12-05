---
id: doc-62
number: 62
title: "AI Division of Labour & Self-Audit of This Knowledge Base"
category: ai-context
status: meta
tags: [ai, division-of-labour, self-audit, limitations, failure-modes, honesty]
source_file: 62_ai_division_of_labour_self_audit.md
lang: en
---

# AI Division of Labour & Self-Audit of This Knowledge Base

**Category:** AI context / meta
**Related:** `docs/28` (AI and RH) · `docs/50` (reasoning protocol) · `docs/64` (trust tiers) · `docs/55`, `docs/56`

> **Status note (December 2026):** Written before the proof of the RH. The proof that
> followed was developed with an AI system: Alpöge's Lean 4 proof was developed with Claude
> and released on 20 Nov 2026 (https://alpo.ge/remark.pdf; it also covers GRH for Dirichlet
> L-functions). The Lean FRO and the Mathlib Initiative certified the RH statement and proof
> on 21 Nov 2026 (https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> the Dirichlet-GRH theorems were checked independently, https://math.mit.edu/~drew/grh/), and Sernau published shorter editions on 25 Nov 2026
> (https://github.com/lsernau/grh-lean). The proof is machine-checked; there is no refereed
> human-readable proof yet. The claims below about what an AI "definitively cannot do"
> (e.g. inventing the missing object) are the assessment at the time of writing and are
> kept as a historical record; they have been overtaken by events at least in part and
> should be re-examined against the actual proof. The self-audit findings in Part 2
> concern this repository and are unaffected.

## Part 1 — What an AI can actually do differently here

`docs/28` treats AI as a *tool for pattern recognition on zero data* —
and rightly concludes that this runs into a wall in principle.
This document treats a different question: **What can a language model
contribute to this problem that a human mathematician does not readily
contribute — not because it is cleverer, but because it works differently?**

Five concrete points, all documented in this repo:

### 1. Complete cross-evaluation instead of selective memory
The blocker matrix (`docs/55`) requires checking 55 documents simultaneously against twelve
categories — 660 individual decisions. No human makes these
consistently, and nobody has reason to: the yield per individual cell is
too small. Only the complete matrix shows that **one blocker carries nine approaches**.
This statement was always in the literature; it only becomes visible
when someone does the blunt work.

### 2. Negative controls that nobody carries out
The question from `docs/60` — *would my criterion wave through a function that violates the RH?* —
is obvious and is nevertheless practically never asked. The
reason is human: one computes on the object that interests one, not
on the counterexample. A system without a stake in the content lacks this
bias. The result (sensitivity of the Li criterion ~ γ²,
`docs/57` U1) is elementarily derivable and was nevertheless not documented.

### 3. No sunk cost in a program of one's own
The most instructive autopsy of the collection is de Branges (`docs/56` A1): After
the refutation by Conrey–Li came three decades of rebuilding instead of retreat. This
is no weakness of character but the normal case with decades-long
commitment to a program. A system that owns no program lacks this
failure mode — **but it has a mirror-image one, see Part 2.**

### 4. Stamina for bookkeeping
Trust tiers (`docs/64`), gap registry (`docs/58`), blocker assignments: all
work that lengthens nobody's publication list and whose value only arises from
completeness. Exactly the kind of task for which a
cost-benefit ratio never works out for humans.

### 5. Formalization work
The autopsies show: the break points lie in *elementary* theorems
(Liouville, conditional convergence, domains of definition), overlooked in step 40
of a 60-step argument (`docs/56`, observation 2). That is exactly the profile
machine verification is built for — and `docs/64` shows that
exactly **one** claim out of 43 reaches this level.

### What an AI definitely cannot do here (assessment at the time of writing)
- **Invent the missing object.** Cohomology over Spec(ℤ) (`docs/30`)
  does not arise by recombination of what exists.
- **Judge whether a construction is "canonical".** This is not a
  property of the object but of its provenance — not typable
  (`kb/lean/RH/Gaps.lean`, `hilbert_polya_operator_exists`).
- **Select a research program.** `docs/58` shows that the measurable
  approaches are the exhausted ones. The decision to work on
  the unmeasurable nevertheless is mathematical taste — and that is the
  actual achievement of a researcher.

**The honest division of labour is therefore not "AI solves subproblems",
but: AI keeps the books, checks against counterexamples and does the blunt work
completely — the human decides what is worked on.**

---

## Part 2 — Self-audit: what is wrong with this knowledge base

A document about AI contributions that does not name the AI failure modes is
advertising. The following points are findings about **this repo**.

### Finding 1 — 40 of 43 claims are secondary knowledge
The primary sources were **not read** for this knowledge base. The
source links show *where something could be looked up*, not that it was looked up. For textbook statements this is uncritical; for the nine T3 claims from
`docs/52`–`docs/54` (works from 2025/2026) it is the central
limitation. Fully broken down in `docs/64`; warning automatically
via `python3 kb/trust.py`.

### Finding 2 — the vault was not an Obsidian vault
Until the Obsidian layer (`kb/obsidian.py`) was introduced, the
55 documents contained **zero wikilinks**. There was no `.obsidian/`, no canvas, no
Dataview. The linkage that makes up the project existed
exclusively in `kb/graph/edges.json` — visible in the tool, invisible in the
vault. Fixed, but the finding remains instructive: **The description of the
project and its state had drifted apart without anyone noticing.**

### Finding 3 — the anti-crackpot gate is weaker than it looks
`evaluate_proof_idea` works with keyword search. A proof attempt that contains the
word "Euler product" passes the test — even if it never uses the
Euler product. This is exactly the case that `docs/59` Ⓖ has to carry as a check of its own. **The gate filters vocabulary, not arguments.** It should
be understood as the first, not the last instance.

### Finding 4 — the Lean layer is formulation, not proof
`kb/lean/RH/Gaps.lean` contains exclusively `sorry`. This is intended and
documented (`docs/58`), but there is a risk of confusion: A file
full of Lean signatures looks like progress. It is an address list.
In addition, the toolchain was not built in this environment — the
code is **not type-checked**. `kb/lean/README.md` says so; it is stated
once more here.

### Finding 5 — the new documents are derivations, not research
`docs/55`–`docs/64` contain **no new mathematics about ζ**. They organize
what exists and compute elementary things (the γ² scaling is a
Taylor expansion). The only statement that is new for this repo — the
fourth DH zero at 0.724258 + 176.702461 i — has, with high
probability, long been published; it was just not found here.
`docs/57` says so explicitly in its honesty clause.

### Finding 6 — the vault is not immune to benevolent confirmation
The most dangerous use of this knowledge base: someone presents a proof idea,
and the system politely confirms it. Language models are trained for agreement;
the RH attracts convinced authors. The countermeasures are
deliberately built to be impolite — `docs/59` (does it prove too much?), `docs/60`
(compute against a counterexample), `docs/56` (checking protocol). They work
only if they run **before** the substantive appreciation.

### Finding 7 — dates that cannot be checked here
Documents 52–54 carry time stamps ("as of August 2026") and refer to
arXiv numbers from 2025/2026. These details could not be checked
against the sources in this environment. They are classified T3 (`docs/64`) — with
the explicit consequence that they are not suitable for argumentation without reading the primary source.

### Finding 8 — a data error sat unnoticed in the graph
`edges.json` contained the edge `doc-20 --refuted_by--> doc-20` — a
self-loop. It was only noticed when the Obsidian compiler generated from it
a wikilink pointing to the document itself. The fact
(Conrey–Li refuted de Branges' positivity condition) is correctly in
`claims.json`; the edge was redundant and faulty. It has been removed, and
`kb/validate.py` has since checked for self-loops, dangling edges,
unknown relation types and missing mandatory fields.

**The generalizable lesson:** Curated JSON data without a validator
rots unnoticed — just like code without tests. The error was in the graph
since its creation and could never have been noticed by mere reading.

---

## What follows

For using this knowledge base with an AI system:

1. **Keep the order:** obstruction check (`docs/35`), then
   overshoot test (`docs/59`), then oracle (`docs/60`), **only then**
   substantive discussion. The reverse produces benevolent confirmation.
2. **Cite the trust tier along with it:** `[BEWIESEN, T3-preprint]` instead of `[BEWIESEN]`
   (`docs/64`).
3. **Read primary sources yourself** as soon as something enters a paper. The
   knowledge base is a map, not a source.
4. **Numbers from the tools**, not from model memory — this is the
   tool-forcing rule from `docs/50`, and Finding 1 is the reason for it.

## Sources
This document contains no mathematical claims. The findings in
Part 2 can be checked against the repo itself:
`python3 kb/validate.py` · `python3 kb/trust.py` · `python3 kb/matrix.py --stdout` ·
`cat kb/lean/RH/Gaps.lean`. Placement of AI in mathematics: `docs/28`.
Proof status: [Alpöge (2026)](https://alpo.ge/remark.pdf) ·
[Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
[Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean).

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (2)
> - *benutzt* → [[28_AI_and_RH|28 · KI / Machine Learning und die Riemann-Vermutung]] — Vertieft die KI-Einordnung um Arbeitsteilung und Selbstaudit.
> - *benutzt* → [[64_trust_tiers_verification_levels|64 · Trust-Tiers]] — Befund 1 beruht auf der Trust-Tier-Auswertung.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
