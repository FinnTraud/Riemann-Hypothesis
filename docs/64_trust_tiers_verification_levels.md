---
id: doc-64
number: 64
title: "Trust Tiers: How Well Is Each Claim of This Knowledge Base Supported?"
category: meta
status: reference
tags: [trust, verification-levels, epistemics, provenance, self-limits]
source_file: 64_trust_tiers_verification_levels.md
lang: en
---

# Trust Tiers: How Well Is Each Claim of This Knowledge Base Supported?

**Category:** Meta / epistemics
**Data source:** `kb/graph/claims.json` (fields `trust`, `trust_note`, `zugang`) · CLI: `python3 kb/trust.py`
**Related:** `docs/62` (self-audit) · `docs/37`, `docs/54` (formalization) · `docs/50` (reasoning protocol)

> **Status note (December 2026):** Written before the proof of the RH. The tier counts below
> describe the claims graph as curated at that time; the Lean proof of the RH (Alpöge,
> 20 Nov 2026, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative statement,
> 21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> Sernau's shorter editions, 25 Nov 2026, https://github.com/lsernau/grh-lean) is not yet
> recorded as a T0 claim in `kb/graph/claims.json`. The proof is machine-checked; there is
> no refereed human-readable proof yet. Tier and field identifiers (`T0-lean-verified`,
> `zugang: sekundaer`, …) are kept in their original form because tools depend on them.

## The problem with `status: proven`

The knowledge base carries 43 atomic claims with a `status` field
(`proven` / `open` / `refuted`). This prevents the worst error — stating a
refuted statement as true. But it conceals a second one:

> **`proven` says that something is proved. It does not say how well that proof
> has been checked — and certainly not how well *this knowledge base* has
> checked it.**

Between "Hardy 1914, in every textbook for 110 years" and "arXiv preprint
from 2025, refereeing status unknown" lie worlds. Both stood until now
as `proven`. This document introduces the missing axis.

## The tiers

| Tier | Meaning | Count |
|---|---|:-:|
| **T0-lean-verified** | Machine-checked. No hallucination risk, no slip. | 1 |
| **T1-kanonisch** (canonical) | Textbook material (Titchmarsh, Iwaniec–Kowalski, Edwards); independently checked for decades. | 23 |
| **T2-peer-reviewed** | Published in a refereed journal, but not yet textbook material. | 6 |
| **T3-preprint** | arXiv or very recent work; refereeing status not verified here. | 9 |
| **T4-repo-numerik** (repo numerics) | Computed in this repo, not externally verified. | 3 |
| **T5-konsens** (consensus) | Expert consensus without a refereed paper. | 1 |

Evaluation at any time via `python3 kb/trust.py`.

## The three tiers that need an explanation

### T0 — exactly one claim
Only `claim-lean-pnt` (the strong prime number theorem, formalized in the Lean ecosystem)
stands on the highest tier. **One claim out of 43.** This is the sobering
number of this document and at the same time the best justification for `docs/37` and
`docs/54`: formalization is the only technique that can raise this number,
and it is already available today.

### T4 — what this repo computed itself
Three claims come from our own computation (`docs/57`, `docs/60`):
- the four zeros of the Davenport–Heilbronn function off the line,
- the Turing deficit (4 at T=120, 8 at T=200; for ζ 0 in each case),
- the γ² scaling of the detection limit of the Li criterion.

This tier stands **below** T3, not above. Own computation is not
verification, even if it is reproducible. What speaks for it: for the
DH zeros two independent procedures in the repo agree
(argument-principle deficit and Newton's method), and three of the four zeros
are compatible with the literature. This is a **consistency check**, not
peer review — and that is exactly how it is recorded in the `trust_note`.

### T5 — the most interesting entry
`claim-atiyah` ("Atiyah's proof attempt is flawed") stands at T5. The
rejection is expert consensus — lecture criticism, press, blogs, the
Liouville argument. But **no refereed refutation paper exists**.

This is no quibbling with the consensus: the rejection is
justified and with high probability correct. It is a statement about the
**chain of evidence**. A system that does not mark such cases treats
mathematical proofs and social agreements alike — and this is exactly the
error the knowledge base is not supposed to make.

## The most important limitation: `zugang: sekundaer`

In addition to the tier, every claim carries a field `zugang` (access). The finding is
uncomfortable and therefore stated clearly here:

> **40 of 43 claims carry `zugang: sekundaer` (secondary access). For this knowledge base the
> primary source was not read.** The contents come from
> overviews, summaries and encyclopedia articles. The
> source links at the end of each document show *where something could be looked up* —
> not that it was looked up there.

For T1 statements this is uncritical: Hardy's theorem is not misreported in
secondary literature. For the nine T3 claims from `docs/52`–`docs/54` it is
the decisive limitation — those concern works from 2025/2026 whose
exact statements, assumptions and refereeing status could **not** be
checked here.

**Practical consequence:** Whoever cites from this knowledge base cites the
primary source — after reading it themselves. The knowledge base is a map, not a
source.

## Seven warnings that `kb/trust.py` emits by itself

Seven claims stand as `proven` at source tier T3 — all from `docs/52`
(Connes program), `docs/53` (pair correlation without RH) and `docs/54`
(ANTEDB/Lean). This is no error of recording, but a correct
description of the situation: **these are the most recent and therefore least
secured parts of the knowledge base.** But they are also the most
interesting (`docs/58` places `doc-52` at the top of the
near-miss ranking).

This is no contradiction but the normal state at a research front —
it just has to be visible. That is why `kb/trust.py` emits the warning automatically
instead of burying it in a footnote.

## How the tier changes usage

| Tier | Usable for | Not usable for |
|---|---|---|
| T0 | everything | — |
| T1 | argumentation, citation, derivation | — |
| T2 | argumentation, citation | derivations without a look into the paper |
| T3 | orientation, hypothesis formation | argumentation without reading the primary source |
| T4 | illustration, calibration, plausibility | any proof |
| T5 | placement | citation as a proved statement |

For an AI assistant on this knowledge base this means concretely: The
status labelling from `docs/50` (`[BEWIESEN] / [OFFEN] / [EVIDENZ] /
[HEURISTIK]`, i.e. proved / open / evidence / heuristic) should be supplemented by the tier as soon as a claim is T3 or
worse — i.e. `[BEWIESEN, T3-preprint]` instead of just `[BEWIESEN]`.

## Maintenance

- **New claim:** `trust`, `trust_note` and `zugang` are mandatory fields.
- **Preprint appears refereed:** T3 → T2, update `trust_note`.
- **Primary source is actually read:** set `zugang` to `primaer` —
  and only then.
- **Forbidden:** raising a tier because a statement seems plausible. The
  tier describes the chain of evidence, not conviction.

## Sources
This document makes no mathematical statements. The classifications themselves
stand with justification in `kb/graph/claims.json`; the distribution is
reproducible at any time via `python3 kb/trust.py`.
Proof status: [Alpöge (2026)](https://alpo.ge/remark.pdf) ·
[Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
[Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean).

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (3)
> - *benutzt* → [[37_formalization_lean_proof_assistants|37 · Formalisierung]] — Formalisierung ist die einzige Technik, die T0 erreichbar macht.
> - *benutzt* → [[50_reasoning_protocol|50 · Denkprotokoll]] — Ergaenzt die Statustrennung des Denkprotokolls um die Verifikationsstufe.
> - ← *wird benutzt von* [[62_ai_division_of_labour_self_audit|62 · KI-Arbeitsteilung & Selbstaudit dieser Wissensbasis]] — Befund 1 beruht auf der Trust-Tier-Auswertung.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
