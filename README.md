# Riemann-Hypothesis — Research & Knowledge Server

A complete toolkit for understanding the **Riemann Hypothesis (RH)**, visualizing it,
trying out approaches, and examining them with an AI in a structured, analytical way.
Four parts:

1. **Knowledge base** (`docs/`, 79 documents) — every approach, criterion, failed
   proof and obstruction, each with a **mathematical core** (formulas, theorems, proof
   sketches) and sources. Documents 55–64 form a **meta-analysis layer**: patterns in
   failure, autopsies, a gap registry, and checking tools (see below).
2. **Knowledge graph + RAG** (`kb/`) — documents + concepts + atomic *claims* with status,
   connected by typed relations; hybrid search; served as an **MCP server** with tools.
3. **Computing & visualization** (`kb/compute.py`, `kb/visualize.py`) — real ζ / zero
   computations (mpmath) and plots (matplotlib).
4. **Obsidian vault** — the curated graph is visible in the vault as wikilinks, canvas and
   status board (`kb/obsidian.py`, generated idempotently).

> **Status (December 2026):** The Riemann Hypothesis is **proven**. A Lean 4 proof
> developed with Claude was released by Alpöge on 20 Nov 2026
> ([remark](https://alpo.ge/remark.pdf); it also covers GRH for Dirichlet L-functions).
> The Lean FRO and the Mathlib Initiative certified the RH statement and its proof in a
> joint statement on 21 Nov 2026
> ([blog post](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/));
> the joint statement names only the RH. The GRH theorems for Dirichlet L-functions were
> machine-checked independently ([Sutherland](https://math.mit.edu/~drew/grh/)); GRH beyond Dirichlet L-functions is not claimed. Sernau published shorter editions on
> 25 Nov 2026 ([grh-lean](https://github.com/lsernau/grh-lean): a ≈112k-line compact and
> a ≈477k-line readable Lean edition at commit `72fead10`).
> **Caveat:** the proof is machine-checked; there is no refereed, human-readable proof yet.
>
> This knowledge base was written *before* the proof. It is kept as a **historical record
> and learning tool**: the documented approaches, the failure modes (F1–F15) and the
> obstructions describe why earlier attempts failed and remain the basis for auditing
> what the proof does differently (see `docs/35`, `docs/43`, `docs/46`). Passages in the
> documents that treat the RH as unproven reflect the state of knowledge at the time of
> writing.

## What is the Riemann Hypothesis? (in one sentence)
The nontrivial zeros of the Riemann ζ-function, which govern the distribution of the
primes, all lie exactly on the "critical line" Re(s) = 1/2 (the hypothesis, now proven).
Details: `docs/01`, `docs/02`, `docs/38`; terminology: `docs/40_glossary_notation.md`.

## Quick start (for beginners)
```bash
# 1) Computation / plotting libraries (once)
pip install -r kb/requirements.txt        # mpmath, numpy, matplotlib (+ optional mcp)

# 2) Build the index
python3 kb/build_kb.py

# 3) Guided tour (produces figures + an example experiment)
python3 kb/demo.py

# 4) Try it yourself (no installation, stdlib only for these)
python3 kb/query.py search "spektraler Operator" -k 5   # the corpus is indexed in German
python3 kb/query.py status refuted
python3 kb/query.py claim "Mertens"
python3 kb/query.py zero 1            # 1st zero: γ = 14.1347…
python3 kb/query.py scaffold "Ich will die RH beweisen"
```

Only the first 3 zeros (γ values), minimal:
```bash
python3 first_zeros.py
```

## As an AI tool (MCP server)
```bash
pip install "mcp[cli]"
python3 kb/server.py
```
The server provides **~26 tools**: search/graph/claims, reasoning protocol, obstruction
check, ζ / zero computation, plots, experiment log and a Lean verification tool.
Registration & system prompt: `kb/README.md`.

## The meta-analysis layer (docs/55–64)

This layer contains **no new mathematics about ζ**. It analyses documents 01–54 across
the board — and that is exactly where statements arise that no single document shows:

| Doc | What it does | Key finding |
|---|---|---|
| **55** | Blocker taxonomy + obstruction×approach matrix | 56 approaches fail on 15 blockers; *circular positivity* alone accounts for 11. Two independent classifications agree on 12 of 15 modes, but on the **tier** only on 7 of 12 |
| **56** | Failure autopsies | The break never lies in number theory — it lies in Liouville, conditional convergence, domains of definition |
| **57** | Untried directions, with stopping criteria | The detection limit of the Li criterion scales like γ² — n ≤ 1000 does not even reach the first ζ zero |
| **58** | GAP registry with near-miss score | Near-miss and prospects are **anticorrelated**: the three most consequential gaps have score 0 |
| **59** | Invariants: "does your argument prove too much?" | Λ ≥ 0 means: the RH has **no margin** — any argument with slack is wrong |
| **60** | Counterexample oracle | The Turing deficit finds the RH violation on its own: ζ 38/38 → 0, Davenport–Heilbronn 68/64 → **4** |
| **61** | Negative space ¬RH | Exactly the obstruction layer is robust; the equivalences are fragile |
| **62** | AI division of labour + self-audit | 8 disclosed weaknesses of this repo |
| **63** | Decision value of experiments | An experiment with a predictable outcome has value 0 |
| **64** | Trust tiers per claim | **1 of 68** claims is machine-verified; 63 are secondary knowledge |
| **65** | Sensitivity of the criteria | d_N < 0.01 requires dimension **10²⁰¹**; Robin's margin only falls like 1/√(log n) — numerical criterion checking is worthless as RH evidence |
| **78** | Comparison matrix (45 approaches × 8 axes) | Confirms the positivity bottleneck **independently** via a second dataset and a different method |

```bash
python3 kb/counterexample.py all -T 120   # counterexample oracle (core of docs/60)
python3 kb/sensitivity.py all             # reach of the criteria (docs/65)
python3 kb/compare.py stats               # what approaches fail on most often
python3 kb/compare.py bridge doc-10 doc-31   # what connects two approaches
python3 kb/compare.py diagnose "<proof idea>"  # check against all 15 failure modes
python3 kb/invariants.py                  # checklist: does it prove too much? (docs/59)
python3 kb/trust.py                       # verification levels (docs/64)
python3 kb/validate.py                    # consistency of the knowledge graph
python3 kb/matrix.py && python3 kb/gaps.py && python3 kb/obsidian.py   # regenerate everything
```

## As an Obsidian vault
Open the repo in Obsidian as a vault. The configuration lives in `.obsidian/`
(graph color groups by category). Then:
- **Graph View** shows the 209 curated edges instead of isolated dots
- **`docs/_Statusboard.md`** is the dashboard (Dataview optional — a static table is
  built in as a fallback)
- **`Canvas/Zeitachse_Motive.canvas`** — 165 years in four leitmotif columns
- **`Canvas/Obstruktionskarte.canvas`** — blockers with the approaches that hang on them
- Every document ends with **"Verknüpfungen (auto)"** (links, auto-generated): blocker,
  missing statement, graph neighbours — generated from `kb/graph/*.json`, never by hand

Regenerate after changes to the graph data: `python3 kb/obsidian.py`.

## How the AI thinks in a structured, analytical way
Enforced by design (details: `docs/50_reasoning_protocol.md`):
- **Tool forcing** — numbers from `compute_*`, truth values from `get_claim` (status),
  relations from the graph. Nothing "from memory".
- **7-step protocol** (`reasoning_scaffold`) — make precise → classify → assumptions →
  separate status → **obstruction check** → experiment → honest conclusion.
- **Status separation** — every answer labels `[BEWIESEN] / [OFFEN] / [EVIDENZ] / [HEURISTIK]`
  (proven / open / evidence / heuristic; the German label strings are kept as tool keys).
- **Anti-crackpot gate** — `evaluate_proof_idea` checks every proof idea against the known
  obstructions (Euler product needed, do not assume positivity, no "soft" proof …).
  Afterwards: `invariant_checklist` (does it prove too much? `docs/59`) and
  `counterexample_oracle` (what does the machine say? `docs/60`). On the weakness of the
  keyword gate see `docs/62`, finding 3.

## Directory
```
docs/                 79 knowledge documents (00_INDEX.md = entry point)
                      55-65 meta-analysis · 66-78 deeper mathematics + comparison matrix
docs/fehlermodi/      generated: one atomic note per blocker (F1-F15)
docs/concepts/        generated: one hub note per concept
docs/moc/             generated: Maps of Content per approach family
docs/_Statusboard.md  generated dashboard
Canvas/               2 generated Obsidian canvases
.obsidian/            vault configuration (graph color groups)
manifest.json         machine-readable directory
README_RAG.md         ingestion / chunking notes for vector / MCP servers
kb/
  build_kb.py         builds the index
  core.py             search/graph/claims/scaffold (stdlib)
  query.py            CLI for testing
  server.py           MCP server (all tools)
  compute.py          ζ, Z(t), zeros, λ_n, ψ(x)  (mpmath)
  visualize.py        plots (matplotlib) -> kb/figures/
  experiment.py       reproducible experiment log -> kb/experiments/
  formal.py           Lean/Mathlib bridge (formal verification)
  demo.py             guided tour
  counterexample.py   counterexample oracle (Davenport-Heilbronn)  -> docs/60
  sensitivity.py      reach of the criteria (Robin/d_N/Li/Lambda)  -> docs/65
  compare.py          axis comparison, bridges, diagnosis          -> docs/78
  invariants.py       test vectors & excess tests                  -> docs/59
  matrix.py           obstruction x approach matrix                -> docs/55
  gaps.py             near-miss ranking                            -> docs/58
  trust.py            verification levels per claim                -> docs/64
  obsidian.py         wikilinks + canvas + status board + config
  validate.py         consistency check of the graph
  graph/              curated nodes/edges/claims/blockers/gaps/invariants
                      + approaches.json (45 approaches x 8 axes)
  lean/RH/Gaps.lean   Lean gap ledger (sorry address list)         -> docs/58
  README.md           architecture & tool reference
Riemann_Hypothesis_Proof_Approaches.md   overview (single file, EN)
```

## Roadmap (originally planned with a domain expert / professor)
Written before the proof and kept as a historical record. Prioritized by decision
value (`docs/63`) rather than effort:
- **Numerical experiments** — reproducible via the experiment log. But:
  `docs/65` shows that λ_n positivity and BBLS distance are worthless as *evidence*
  (reach γ ≈ 3.6 and dimension 10²⁰¹, respectively). Their value lies in validating
  implementations, not in confirming the RH.
- **Formalizing partial results in Lean** (`docs/37`) — verified, publishable progress
  (e.g. Hardy, de Bruijn–Newman Λ≥0).
- **Exploiting an equivalent criterion computationally** (e.g. the Lapidus spectral
  operator, `docs/44`).

**Explicitly discouraged** was "computing higher" (verifying more zeros): the result is
fully predictable, the reach is zero, the cost is maximal — the worst combination in the
field (`docs/63`, position ⑥).

At the time of writing, a complete machine proof of the RH was considered out of reach
(the obstructions in `docs/35`, `43`, `46`, `55` explain why it was structurally hard).
That assessment has been overtaken: a machine-checked Lean proof exists since November
2026 (see the status note at the top). What is still missing is a refereed,
human-readable proof.

## License / sources — and an important limitation
Content from public sources (arXiv, AMS, Clay/AIM, Wikipedia, university pages),
cited at the end of each document. Numerics is **evidence, not proof**.

> **63 of 68 claims carry `zugang: sekundaer` (secondary access): the primary sources
> were not read for this knowledge base.** The links show *where* something could be
> looked up — not that it was looked up. For textbook statements this is uncritical;
> for the nine preprint claims from `docs/52`–`54` it is the decisive limitation.
> Fully broken down in `docs/64`, verifiable at any time with `python3 kb/trust.py`.
>
> **Whoever cites from this knowledge base cites the primary source — after reading it
> themselves. The vault is a map, not a source.**
