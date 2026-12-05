---
id: doc-61
number: 61
title: "Negative Space: What Holds If the RH Is False?"
category: meta
status: open
tags: [negative-space, counterfactual, falsity, lambda, robustness]
source_file: 61_negative_space_if_rh_is_false.md
lang: en
---

# Negative Space: What Holds If the RH Is False?

**Category:** Meta / counterfactuals
**Status:** Analytical evaluation of existing results
**Related:** `docs/35` (Ivić's reasons for doubt) · `docs/23` (Λ) · `docs/36` (consequences of the RH) · `docs/59` (invariants) · `docs/60` (quadruple structure in the detector) · `docs/65` (detection limits)
**Origin:** Merger of two independently written versions (PR #5 `docs/67` and PR #6 `docs/61`); the mathematical core with Θ comes from the first, the robustness analysis from the second.

> **Status note (December 2026):** This is a *counterfactual* analysis, written before the
> proof of the RH. The RH is now proven (Alpöge, Lean 4, 20 Nov 2026,
> https://alpo.ge/remark.pdf; certified for the RH statement by the Lean FRO and the Mathlib
> Initiative, 21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> shorter editions by Sernau, 25 Nov 2026, https://github.com/lsernau/grh-lean). The proof is
> machine-checked; there is no refereed human-readable proof yet. All statements below of the
> form "if Θ > 1/2 …" or "¬RH ⟹ …" are conditional and mathematically unchanged; they
> describe what a violation *would* have implied, and they document which parts of the
> knowledge base depend on the hypothesis and which do not. The frontmatter value
> `status: open` is kept for tool compatibility and records the state at the time of writing.

## Why this question is no plaything

`docs/36` collects what **follows** from the RH. This document asks the
opposite direction — for three practical reasons:

1. **Robustness check of the knowledge base.** Which documents would be worthless the day after
   a counterexample, which would remain valid unchanged? A vault that consists to
   80 % of statements that hold only under RH is fragile.
2. **Calibration of one's own conviction.** Whoever cannot say what the world
   would look like if the RH were false does not believe it but presupposes it.
3. **Diagnostics for proof attempts.** An argument that shows why the RH
   *must* hold should be able to explain why the known "near-violations"
   (Λ = 0, Lehmer pairs, unbounded S(T)) turn out so narrow.

## What ¬RH means concretely — a single number

The sharpest version follows from `docs/23`. We have:

```
RH  ⟺  Λ ≤ 0          (de Bruijn, Newman)
Λ ≥ 0                  (Rodgers–Tao 2018, PROVED)
Λ ≤ 0.22               (Polymath15 2019)
```

From this:

> **¬RH is equivalent to Λ > 0. And because of the proved bounds Λ then lies
> in an interval of length 0.22.** The entire question "does the
> Riemann hypothesis hold?" is the question whether a real number that is proved
> to lie in [0, 0.22] equals 0 or not.

This is the most precise formulation of the (then) open problem that the knowledge base
contains — and it has an uncomfortable consequence: **Λ ≥ 0 means that the RH,
if true, has no margin.** It is the borderline case. A counterexample would be
no gross violation, but a hair-thin one.

## The second scalar formulation: Θ

Besides Λ there is a second number that decides the same thing:

```
Θ  :=  sup { Re(ρ) : ζ(ρ) = 0, 0 < Re ρ < 1 }   ∈ [1/2, 1]
RH  ⟺  Θ = 1/2
```

All that was known unconditionally is Θ ≤ 1 (non-vanishing on Re = 1, prime number theorem) and Θ ≥ 1/2
(trivial from the functional equation and Hardy's theorem, `docs/03`). Between these
two bounds lay the entire problem.

**Quadruple structure.** Because of ζ(s̄) = conj(ζ(s)) and ξ(s) = ξ(1−s), zeros
off the line always occur in **fours**: ρ, ρ̄, 1−ρ, 1−ρ̄.
**A single exception cannot exist** — exactly this structure makes the
Turing deficit from `docs/60` a reliable detector: the deficit is
always even, and for the Davenport–Heilbronn function it measures 4 and 8, respectively.

## What provably follows for Θ > 1/2

These consequences are not speculation but proved conditional theorems:

| Quantity | Statement for Θ > 1/2 |
|---|---|
| Prime number theorem error term | ψ(x) − x = Ω_±(x^{Θ−ε}) and = O(x^{Θ+ε}) — the error is **provably larger** than √x |
| π(x) − Li(x) | Littlewood's oscillation theorem holds unchanged; sign changes with amplitude x^Θ/log x |
| Mertens function | M(x) = Ω(x^{Θ−ε}) — **no** bound x^{1/2+ε} (`docs/16`) |
| Robin's inequality | σ(n) < e^γ n log log n would have **infinitely many** exceptions n > 5040 (`docs/15`) |
| Li criterion | at least one λ_n < 0, and moreover exponentially growing negative (`docs/14`) |
| Nyman–Beurling | d_N would **not** converge to 0 (`docs/13`, `docs/45`) |
| de Bruijn–Newman | Λ > 0 — equivalent to "RH false" (`docs/23`) |
| Miller primality test | would lose the O((log n)⁴) bound; AKS would remain untouched (`docs/36`) |
| Cryptography | **no** practical collapse — RSA and ECC do not hang on the RH. A common misunderstanding |

The last row is the one most frequently misreported.

## What collapses

| Affected | What exactly |
|---|---|
| `docs/02` | von Koch's error term π(x) = Li(x) + O(√x log x) — the RH is exactly this bound |
| `docs/13`, `docs/14`, `docs/15`, `docs/16`, `docs/45` | **all** equivalent criteria become false statements: λ_n becomes negative, Robin's inequality fails for some n > 5040, d_N does not converge to 0, M(x) bursts x^{1/2+ε} |
| `docs/36` | every consequence proved "under RH" — among others deterministic Miller–Rabin in polynomial time, explicit class number bounds |
| `docs/23` | Λ > 0, but the program remains meaningful: it would bound Λ instead of pushing it down to 0 |
| `docs/05`–`docs/11` | a self-adjoint Hilbert–Pólya operator cannot exist — the entire program would be refuted, not merely blocked |

Remarkable about this list: **almost everything that collapses are
equivalences and consequences — not methods.** The tools survive, the
conclusions do not.

## What holds unchanged

| Untouched | Why |
|---|---|
| `docs/12`, prime number theorem | proved unconditionally; ζ(1+it) ≠ 0 does not hang on the RH |
| `docs/18`, `docs/19` | RH over 𝔽_q and for the Selberg zeta are **proved theorems about other objects**. A counterexample for ζ does not touch them — it would only show that the analogy does not carry |
| `docs/22` Guth–Maynard, `docs/32` Zhang, `docs/49` | unconditional results |
| `docs/03`, `docs/04` | Hardy and the proportion results remain true: infinitely many and >41 % of the zeros lie on the line — even if not all |
| `docs/29` GORZ (partial results) | the hyperbolicity for d ≤ 8 is unconditional |
| `docs/46` Voronin | unconditional |
| `docs/24` | the verification up to γ ≈ 3·10¹² would remain correct — the counterexample would lie above it |
| `docs/35`, `docs/55`, `docs/56`, `docs/59`, `docs/60` | the **entire obstruction layer** would remain valid and gain in importance |

**This is the actual finding of this document.** The robust part of the
knowledge base is exactly the part that deals with negative results, counterexamples and
method limits. The fragile part are the equivalences. This mirrors
the assessment in `docs/58`: equivalences carry little — here they carry
nothing at all.

## Who would have been right?

**Confirmed would have been:**
- **Ivić** (`docs/35`) with his reasons for doubt — in particular the remark that
  S(T) is unbounded and that very high zeros might show unexpected behaviour.
- The **Lehmer-pair observation** (`docs/23`): that the RH holds only narrowly would have been,
  in retrospect, the decisive warning sign.
- The **Davenport–Heilbronn/Epstein line** (`docs/35`, `docs/43`): that
  ζ-like functions can systematically violate the RH would no longer have been a
  special case of the Euler-product-free world, but the normal case.
- The **Alternative Hypothesis** (`docs/53`) — a scenario in which the
  zero statistics look different from what the GUE picture leads one to expect.

**Refuted would have been:** the entire Hilbert–Pólya program, every
positivity strategy, and — most consequentially — the expectation that the
𝔽_q blueprint (`docs/18`) carries over ℤ at all.

## Where could a counterexample lie?

From the known bounds the search space can be narrowed:

- **Height:** above γ ≈ 3 · 10¹² (`docs/24`, Platt rigorous).
- **Distance from the line:** tiny. Λ ≤ 0.22 and the zero-free
  regions (`docs/12`) press every exception close to Re(s) = 1/2.
- **Density:** at most a set of density 0 — otherwise it would contradict the
  proportion results (`docs/04`) and the zero-density bounds (`docs/22`).

Together: **a counterexample would be an extremely high-lying, extremely narrowly
off-line, extremely sparsely sown exception.** Exactly the kind of
object that is in principle numerically undiscoverable — and that a proof
would have to exclude without ever seeing it.

This explains in passing why `docs/57` U1 turns out as it does: a
criterion with γ² sensitivity would simply have had no chance against a counterexample at
γ ~ 10¹².

### The signature — what one would see first in data

1. **Lehmer pairs with ever smaller spacing** (`docs/23`). This is the
   numerical foreshock. Λ ≥ 0 means precisely that such pairs *must* become
   asymptotically arbitrarily close — the RH holds, if it holds, only just barely.
2. **Outliers in S(T)** (`docs/02`). Under RH, S(T) = O(log T / log log T);
   anomalous jumps would be an indication.
3. **Deviation of the moments** from a_k·g_k (`docs/74`) or of the extreme values
   from the Fyodorov–Hiary–Keating formula (`docs/75`).

**A negative λ_n — with a correction.** A λ_n < 0 found at a computable n
would have been the most direct conceivable refutation. From this it is occasionally
concluded that computing λ_n is therefore a worthwhile experiment.
**`docs/65` shows quantitatively that this is not so:** the detection limit of the
Li criterion scales like γ², a budget of n ≤ 1000 carries up to γ ≈ 3.6 —
below the first ζ zero. A negative λ_n would have been decisive, but
it cannot be found at attainable n. The computation makes sense as
*implementation validation*, not as a search.

*(This correction arose when merging two independently written
versions of this document — one recommended the experiment, the other had
computed it through. It stands here because exactly such contradictions
would have been swallowed by a careless merge.)*

## The honest overall assessment (as of before the proof)

The profession considered the RH predominantly true. The reasons are good
(verification up to 3·10¹², GUE agreement, proved analogues, >41 % on the
line). But they are **all of the kind that looked convincing for the
Mertens conjecture as well** — and the Mertens conjecture
is false.

**For:** GUE statistics over several correlation levels (`docs/76`); the RH is
**proved** in the function-field case (`docs/18`) and for the Selberg zeta (`docs/19`);
over 41 % of the zeros demonstrably lie on the line
(`docs/04`); and all known near-counterexamples violate exactly **one**
structural property — the Euler product (`docs/60`).

**Against (Ivić):** The Mertens conjecture looked just as convincing and is
false; S(T) is unbounded; Lehmer pairs show no safety margin; and
the cases with proved RH all have a geometry that ℤ lacks
(`docs/71`, `docs/72`) — the analogy might break exactly where it counts.

> The honest position at the time of writing was not "the RH is true", but: **"the RH is
> probably true, and all our reasons for this are exactly the type of reason
> that has already deceived once in this field."**

This is exactly why the obstruction layer of this knowledge base is more important than
its evidence layer — and why this document stands here.

**Postscript (December 2026).** The question was settled in favour of the RH: a machine-checked
Lean proof exists (Alpöge, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative,
https://leanprover-community.github.io/blog/posts/riemann-hypothesis/; Sernau,
https://github.com/lsernau/grh-lean). Consequently the counterfactual branch above is
empty for ζ itself; its content remains valid as (i) the list of what the RH implies and
which equivalences are now theorems, (ii) the robustness map of the knowledge base, and
(iii) the guide to which analogies (Davenport–Heilbronn, Epstein) do violate the analogue
of the RH. There is no refereed human-readable proof yet.

## Sources
All factual statements come from the cited individual documents and are
cited there. Central primary evidence:
- [Rodgers & Tao, *The de Bruijn–Newman constant is non-negative* (arXiv 1801.05914)](https://arxiv.org/abs/1801.05914)
- [On some reasons for doubting the Riemann hypothesis — A. Ivić (arXiv math/0311162)](https://arxiv.org/pdf/math/0311162)
- [Odlyzko & te Riele, *Disproof of the Mertens conjecture*](https://www.dtc.umn.edu/~odlyzko/doc/arch/mertens.disproof.pdf)
- [Alpöge, L. (2026), remark](https://alpo.ge/remark.pdf) ·
  [Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
  [Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean)

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!warning]- Blocker — woran dieser Ansatz hängt (1)
> - **Numerische Extrapolation** *(Tier 3)* — Aus endlicher Rechnung wird auf asymptotisches Verhalten geschlossen — die RH-Landschaft hat dafür berüchtigte Gegenbeispiele.
>   *Fluchtbedingung:* Nicht überwindbar, nur vermeidbar: Numerik darf Hypothesen erzeugen und widerlegen, aber nie stützen. Ein rigoroses Intervall-Zertifikat (doc-54) ist etwas anderes als eine Stichprobe.
> 
> Vollständige Matrix: [[55_failure_taxonomy]]

> [!abstract]- Graph-Nachbarn (6)
> - *modelliert* → **Riemann-Vermutung (RH)** — Systematische Gegenprobe: Konsequenzen und numerische Signaturen von Θ>1/2.
> - *ist Obstruktion für* → [[24_computational_verification|24 · Numerische Verifikation der Riemann-Vermutung]] — Verifikation bis 3·10^12 schließt eine Ausnahme nicht aus.
> - *benutzt* → [[36_consequences_of_RH|36 · Konsequenzen der Riemann-Vermutung]] — Kontrafaktik zu den Konsequenzen der RH.
> - *benutzt* → [[23_de_Bruijn_Newman_constant_Polymath15|23 · De-Bruijn–Newman-Konstante]] — Nicht-RH ist aequivalent zu Lambda > 0.
> - *benutzt* → [[16_Mertens_function_Riesz_criterion|16 · Mertens-Funktion & Riesz-Kriterium]] — Mertens-Widerlegung als Kalibrierung der Numerik.
> - *benutzt* → [[15_Robin_inequality|15 · Robins Ungleichung & Lagarias' elementares Kriterium]] — Robin: RH falsch ⇒ unendlich viele Ausnahmen.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
