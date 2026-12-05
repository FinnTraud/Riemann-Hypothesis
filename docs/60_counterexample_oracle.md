---
id: doc-60
number: 60
title: "The Counterexample Oracle: Testing Criteria Against a Function That Violates the RH"
category: verification
status: reference
tags: [davenport-heilbronn, counterexample, oracle, turing-method, numerical, calibration]
source_file: 60_counterexample_oracle.md
lang: en
---

# The Counterexample Oracle: Testing Criteria Against a Function That Violates the RH

**Category:** Verification / tool
**Implementation:** `kb/counterexample.py` · logs: `kb/research/results/oracle_*.json`
**Related:** `docs/35` (obstruction) · `docs/43` (Epstein/rigidity) · `docs/57` (derived directions) · `docs/59` (invariants)

> **Status note (December 2026):** Written before the proof of the RH (Alpöge, Lean 4,
> 20 Nov 2026, https://alpo.ge/remark.pdf; Lean FRO / Mathlib Initiative statement,
> 21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/;
> Sernau's shorter editions, 25 Nov 2026, https://github.com/lsernau/grh-lean). The proof is
> machine-checked; there is no refereed human-readable proof yet. The oracle's results are
> numerical facts about ζ and the Davenport–Heilbronn function and are unaffected.

## Inverting the usual question

Every numerical experiment of this knowledge base so far ran on ζ — a
function for which the RH presumably holds. Such computations confirm what
one believes anyway and say **nothing about their own discriminating power**.

The oracle turns the question around:

> **Would my criterion wave through, as RH-compliant, a function for which the RH
> is demonstrably FALSE?**

A test that was never calibrated on a positive case has unknown
sensitivity. A test that does **not** separate ζ and the Davenport–Heilbronn function
can in principle not be part of a proof of the RH.

## The test case

The Davenport–Heilbronn function, in Hurwitz form:

```
τ    = (√(10 − 2√5) − 2)/(√5 − 1)                          = 0.2840790438…
f(s) = 5^{−s} [ ζ(s,1/5) + τ·ζ(s,2/5) − τ·ζ(s,3/5) − ζ(s,4/5) ]
```

Equivalently: the Dirichlet series with mod-5-periodic coefficients
a(n) = [0, 1, τ, −τ, −1] at position n mod 5. Completed with the
gamma factor of an odd character mod 5:

```
ξ_f(s) = (5/π)^{(s+1)/2} · Γ((s+1)/2) · f(s),        ξ_f(s) = ξ_f(1 − s)
```

It has: a functional equation, analytic continuation, real
Dirichlet coefficients, ζ-like growth. It does **not** have: an
Euler product. And it violates the RH.

## The test battery and what it measures

**Only separating tests are informative.** Results from
`kb/research/results/oracle_report_T120.json`, reproducible with
`python3 kb/counterexample.py all -T 120`:

| Test | ζ | Davenport–Heilbronn | separating? |
|---|---|---|:-:|
| **T1** Functional equation ξ(s) = ξ(1−s) | passed (dev. < 2·10⁻²¹) | passed (dev. < 4·10⁻²¹) | **no** |
| **T2** Multiplicativity a(mn) = a(m)a(n) | passed | **failed** | **yes** |
| **T3** Zeros off the line | none found | **4 found** | **yes** |
| **T4** Sign-change deficit (Turing) | deficit **0** | deficit **4** | **yes** |
| **T5** Zeros with Re(s) > 1 | none in the grid | none in the grid | **no** |
| **T6** Detection limit of the Li criterion | — | n ≈ 3.4 · 10⁵ needed | sensitivity |

### T1 — the functional equation does not separate (and that is the point)

Both functions satisfy ξ(s) = ξ(1−s) to over 20 decimal places. The
functional equation is **not an RH indicator**. This is exactly why every proof
that uses only functional equation, continuation and growth is refuted
before one reads it (`docs/35`, `docs/56` A6).

This test is the pedagogically most important of the battery, although — no:
*because* — it separates nothing.

### T2 — multiplicativity separates

```
a(6) = a(1) = 1     but     a(2)·a(3) = τ·(−τ) = −0.0807…
```

A single line of arithmetic. This is the **entire** structural difference
between ζ and a function for which the RH is false. Every proof step
that does not use this difference is ineffective.

### T3 — four zeros off the line

Verified to 15 digits, residual |f(ρ)| < 10⁻²⁹
(`kb/research/results/oracle_offline_zeros.json`):

| Zero | Distance to the critical line |
|---|---|
| 0.808517182456637 + 85.6993484853776 i | 0.3085 |
| 0.650830080609737 + 114.163342730757 i | 0.1508 |
| 0.724257694626810 + 176.702461242856 i | 0.2243 |
| 0.574356050450806 + 166.479305913168 i | 0.0744 |

The first three agree with the literature values (Balanzario–Sánchez-Ortiz 2007);
the fourth was specifically searched for, and found, via the deficit from T4
(see below). **The violation is not marginal:** Re up to 0.81 instead of
0.5.

### T4 — the only test that finds the violation itself

All other tests are told where to search. T4 is not.

For **both** functions Z(t) := ξ(1/2 + it) is real-valued (real
coefficients + functional equation). Every zero **on** the line
generically produces a sign change of Z. The argument principle, by contrast, counts
**all** zeros in the strip:

```
N(T) = (1/π) · Δ arg ξ  along  2 → 2+iT → 1/2+iT        (+1 for a pole)

deficit := N(T) − #{sign changes of Z on (0, T]}
```

A positive deficit is an **existence proof** for zeros off the
line — without locating them. This is Turing's idea, and it is
also the procedure that makes numerical RH verification a
proof for finite heights in the first place (`docs/24`).

Measured:

| | T = 120 | T = 200 |
|---|---|---|
| ζ: N(T) / sign changes / **deficit** | 38 / 38 / **0** | 79 / 79 / **0** |
| DH: N(T) / sign changes / **deficit** | 68 / 64 / **4** | 130 / 122 / **8** |

**The self-consistency check.** Zeros off the line occur for
real coefficients in pairs ρ, 1−ρ̄ — both in the upper half-plane.
A deficit of 4 thus means **two** pairs below T = 120: at
t ≈ 85.70 and t ≈ 114.16. Exactly the two from T3. At T = 200 the
deficit rises to 8, i.e. four pairs. Three were known (85.70 · 114.16 · 166.48);
the fourth was searched for **on the basis of the deficit** and found at
t ≈ 176.70. Counter and searcher confirm each other independently.

**Caveat, explicitly.** The sign changes are sampled with step size
h = 0.1. A very close pair of zeros (Lehmer pair, `docs/23`)
can swallow two sign changes and **feign** a deficit. The
correct procedure is to halve h and re-check — for a real
deficit nothing changes. For ζ, where Lehmer pairs do occur, this is
the practically relevant case.

### T5 — a negative result that proves nothing

In the gridded region 1 < Re(s) ≤ 1.2, 0 < Im(s) ≤ 120 the test finds nothing for
**both** functions. For ζ this is a **theorem**: the Euler product
converges there and no factor vanishes. For DH it is only a
reach limit of the grid — the theory guarantees infinitely many
zeros with Re(s) > 1, but they lie far above the searched
region.

**Identical measurement result, completely different status.** This is
`blk-finite-evidence` in its pure form (`docs/35`, `docs/55`) — and the reason
why T5 stays in the battery although it separates nothing.

### T6 — how blunt an equivalent criterion can be

The contribution of a zero ρ = β + iγ to the Li coefficient λ_n contains
−(1 − 1/ρ)ⁿ with

```
|1 − 1/ρ| = 1 + (1 − 2β)/(2γ²) + O(γ⁻⁴)      >  1   ⟺   β < 1/2
```

A zero to the left of the line thus drives λ_n exponentially to −∞ — at
a rate that **falls off quadratically with height**. Result
(`python3 kb/counterexample.py lisens --func dh`): to see the DH violation at
height 85.7 one would need λ_n up to **n ≈ 3.4 · 10⁵**. Conversely, a
budget of n ≤ 1000 rules out off-line zeros only up to γ ≈ 3.6 — **not
even up to the first ζ zero at 14.13**.

Full tables and context: `docs/57`, entry U1.

## What the oracle does — and what it does not

**It does:**
- A hard, machine-run check against `blk-euler-blindness` — the only
  blocker with an explicit counterexample (`docs/55`, obs. 7).
- Calibration: it measures the discriminating power of a criterion instead of
  confirming it.
- An independent violation detector (T4) that finds zeros off the
  line without being told where.

**It does not:**
- It does not check proof texts, but criteria and procedures. An argument in
  prose has to be mapped by a human (or a model that has read it) onto the question
  "does this also hold for DH?".
- It says nothing about the other eleven blockers. Circular positivity, missing
  geometry and non-canonical operators require judgment, not computation.
- It proves nothing about ζ. A passed DH test is a **necessary**,
  not a sufficient condition.

## Reproduction

```bash
pip install -r kb/requirements.txt

python3 kb/counterexample.py all -T 120      # whole battery (~2 min)
python3 kb/counterexample.py fe              # functional equation (fast)
python3 kb/counterexample.py euler           # multiplicativity (instant)
python3 kb/counterexample.py offline         # off-line zeros (fast)
python3 kb/counterexample.py deficit -T 200  # Turing deficit (~4 min)
python3 kb/counterexample.py lisens --func dh
```

MCP tool: `counterexample_oracle(test="euler")`. Stored logs in
`kb/research/results/`:
`oracle_report_T120.json`, `oracle_offline_zeros.json`, `oracle_li_sensitivity.json`.

## Open extensions

1. **Epstein zeta as a second test vector** (`docs/43`, `docs/59`). Important,
   because against DH the objection "artificial linear combination" is raised — the
   Epstein zeta of a quadratic form with class number > 1 is a
   natural arithmetic object and violates the RH nonetheless. The
   implementation requires the Chowla–Selberg expansion
   (Bessel K functions); not yet implemented.
2. **d_N, Robin, Λ as negative controls** (`docs/57` U1). For d_N an even worse
   sensitivity than for the Li criterion is to be expected, because of
   the 1/log N convergence.
3. **The truncated Weil form against DH** (`docs/57` U2) — the
   most consequential open point: if the positivity holds for DH as well at every reachable
   cutoff, the entire arithmetic burden lies in the passage to the limit.

## Sources
- [Zeros of the Davenport–Heilbronn Counterexample — Balanzario & Sánchez-Ortiz, Math. Comp. 76 (2007)](https://www.ams.org/journals/mcom/2007-76-260/S0025-5718-07-01999-0/S0025-5718-07-01999-0.pdf)
- [On Davenport and Heilbronn-Type of Functions (arXiv 1602.06328)](https://arxiv.org/abs/1602.06328)
- [On some reasons for doubting the Riemann hypothesis — A. Ivić (arXiv math/0311162)](https://arxiv.org/pdf/math/0311162)
- Turing's method for zero counting: presented in `docs/24`; numerics in this document computed by ourselves (mpmath, 20 digits).
- [Alpöge, L. (2026), remark](https://alpo.ge/remark.pdf) ·
  [Lean FRO & Mathlib Initiative (21 Nov 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) ·
  [Sernau (25 Nov 2026)](https://github.com/lsernau/grh-lean)

## Verknüpfungen (auto)

<!-- OBSIDIAN-LINKS:BEGIN (generiert von kb/obsidian.py) -->

> [!abstract]- Graph-Nachbarn (6)
> - *ist Evidenz für* → [[59_invariants_test_vectors|59 · Invarianten & Testvektoren]] — Liefert die maschinelle Haelfte der Invariantenpruefung.
> - *ist Instanz von* → **Euler-Produkt (Multiplikativität)** — Operationalisiert das Euler-Produkt als maschinellen Test.
> - *benutzt* → [[35_obstructions_barriers|35 · Obstruktionen & Barrieren]] — Macht die Davenport-Heilbronn-Obstruktion maschinell pruefbar.
> - *benutzt* → [[24_computational_verification|24 · Numerische Verifikation der Riemann-Vermutung]] — Benutzt Turings Nullstellenzaehlung als Verletzungsdetektor.
> - *benutzt* → [[50_reasoning_protocol|50 · Denkprotokoll]] — Netzwerk ist die Datenbasis des Denkprotokolls.
> - *benutzt* → [[55_failure_taxonomy|55 · Muster im Scheitern]] — Erklärt die Fehlermodus-Notizen im Graphen.

**Meta-Ebene:** [[55_failure_taxonomy|55 · Muster im Scheitern]] · [[56_failure_autopsies|56 · Autopsien]] · [[57_untried_directions|57 · Noch nicht versucht]] · [[58_gap_registry_near_miss|58 · Lücken]] · [[59_invariants_test_vectors|59 · Invarianten]] · [[60_counterexample_oracle|60 · Orakel]] · [[_Statusboard|Statusboard]]

<!-- OBSIDIAN-LINKS:END -->
