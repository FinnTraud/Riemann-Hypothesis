# RH Knowledge Base — Guide for MCP Server / RAG Ingestion

This knowledge base is a curated, source-backed collection on **all serious approaches, criteria, failed proofs and obstructions** around the Riemann Hypothesis (RH). It is optimized for embedding into a vector / MCP server.

> **Status note (December 2026):** The RH is proven: Lean 4 proof by Alpöge (20 Nov 2026, https://alpo.ge/remark.pdf), certified for the RH statement by the Lean FRO and Mathlib Initiative (21 Nov 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/; the statement names only the RH; the Dirichlet-GRH theorems were checked independently, https://math.mit.edu/~drew/grh/; GRH beyond Dirichlet L-functions is not claimed), shorter editions by Sernau (25 Nov 2026, https://github.com/lsernau/grh-lean, commit `72fead10`). The proof is machine-checked; there is no refereed human-readable proof yet. The documents were written before the proof; frontmatter `status` values (e.g. `open`) record the state of knowledge at the time of writing.

## Structure

```
Riemann_Hypothesis_Proof_Approaches.md   # overview (single file, EN)
docs/
  00_INDEX.md                            # table of contents + categories
  01..54_*.md                            # one topic per file (originally DE), with YAML frontmatter
README_RAG.md                            # this file
manifest.json                            # machine-readable directory (generated)
```

- **55 documents** (00–54) in the original corpus (the repo now has 79, see `README.md`). Each is a self-contained, retrievable chunk.
- Each file has **YAML frontmatter** (id, number, title, category, status, tags, source_file, lang).
- Each content document follows the same schema: `Metadata → Summary → Mathematical core (formulas/theorems/proof sketches) → Significance/placement → Sources`.

## Frontmatter fields

| Field | Meaning | Values |
|---|---|---|
| `status` | Maturity | `proven`, `open` (unproven at time of writing), `refuted` (refuted/failed), `reference` (fact reference), `meta` (methodology/obstruction) |
| `category` | Topic group | foundations, partial-results, spectral, analytic, criterion, proven-analogue, generalization, breakthrough, numerical, failed-proof, ai-context, solution-program, obstruction, synthesis, glossary, frontier, heuristic, verification, context, reference, index |
| `tags` | Keywords | List (e.g. `euler-product`, `GUE`, `weil-positivity`) |
| `number` | File number | `00`–`49` |

## Recommended chunking strategy

1. **Chunk per `##` section** (not per file) — the documents are structured with clear `##` headings. The ideal chunk size is one section (Summary / Mathematical core / Significance / Sources).
2. **Carry the frontmatter into the vector store as metadata filters** (status, category, tags) — enables filtered retrieval queries, e.g. "only `status:open` + `category:solution-program`".
3. **Context prefix:** prepend `title` + `number` to every chunk (e.g. "[Doc 10 — Connes NCG] …") so embeddings keep their context.
4. **Keep formulas:** code blocks (``` … ```) contain the mathematics — do not strip them; they are essential retrieval content.

## Recommended retrieval hints (system prompt for the RH assistant)

> When answering RH questions: (a) first `40_glossary_notation.md` for terminology; (b) for "could this be a proof?" questions ALWAYS consult `35_obstructions_barriers.md` + `43_Epstein_zeta_Selberg_class_rigidity.md` + `41_synthesis_what_a_proof_needs.md` and apply the anti-crackpot checklist; (c) use `status:refuted` documents as cautionary examples; (d) never accept numerical evidence as proof (see Mertens/Skewes in Doc 35); (e) state that the RH is now proven by a machine-checked Lean proof (cite the sources in the status note above) and that no refereed human-readable proof exists yet.

## "Bulletproof" core documents (for proof assessment)

- `35_obstructions_barriers.md` — why naive approaches fail + checklist
- `43_Epstein_zeta_Selberg_class_rigidity.md` — which property forces the critical line (Euler product!)
- `46_Voronin_universality.md` — why "soft" function-theoretic proofs do not work
- `41_synthesis_what_a_proof_needs.md` — necessary conditions + assessment grid
- `37_formalization_lean_proof_assistants.md` — formal verification as the final filter

## Status legend for users

- ✅ `proven` — established theorem (e.g. RH over finite fields, Hardy, Guth–Maynard density)
- ⏳ `open` — active, unproven approach/criterion (as of the original writing, before the Nov 2026 proof)
- ❌ `refuted` — failed/refuted (de Branges, Atiyah, Mertens conjecture)
- 📖 `reference` / 🧭 `meta` — fact documents and methodology/obstruction documents, respectively

## Updating
The "live frontier" (`49_live_analytic_frontier.md`) and numerical bounds (`24`) go stale fastest. Recommendation: periodically pull in arXiv feeds on *zero-density estimate*, *subconvexity*, *moments of zeta*, *de Bruijn–Newman*. State of the collection: June 2026, with the proof status updated in December 2026.

## License / provenance
Content gathered via agentic web research from public sources (arXiv, AMS, Wikipedia, university pages, Clay/AIM). Each file lists its sources at the end. For the most recent preprints (2024–2026), cross-check the source before citing in formal work.
