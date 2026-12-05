# Audit log (orchestrator)

- 2026-12-05T03:04Z Branch `audit-alpoege` created from origin/main (00a124f).
- Master prompt + follow-up prompt read. Follow-up wins: no lake build, no Comparator, no 17M-line archive download. Nothing heavy was ever started.
- Fetched 15 external/primary sources with curl; 1 unobtainable (verification/NOTES.md, 404). Text snapshots + SHA-256 in sources/SOURCES.md.
- Cloned lsernau/grh-lean at 72fead10 (blob-filtered, outside repo); copied metadata + generated module/theorem index into sources/sernau_72fead10/. Not built.
- Spot check 1+2 via `audit/statement_check.py`. First run had a bug (missing re.M flag → local defs list empty); fixed and rerun. Result: Main theorem type is literally `RiemannHypothesis`; Statements.lean imports only Mathlib, defines 4 auxiliary Props, none named RiemannHypothesis. Gap scan: only 5× `sorry` per edition, all in Challenge.lean (by design).
- Observation: Sernau pins Lean v4.35.0 / Mathlib 56a00585…, community repo pins Lean v4.33.1 / Mathlib 0df444a3…. Must be reported in A4.
- 2026-12-05T03:12Z Statement agent done: check_a.md/json; added 24 source files (issue #7560, PR #8358, Clay page, Schoenfeld repo @0e52d7b1). Secondary-only items flagged. Did not run setup.sh from the Schoenfeld tarball.
- 2026-12-05T03:13Z Approach agent done: check_b.md/json + raw outputs + blind evidence index. Counts AVOIDED 11 / HIT 0 / NOT ADDRESSED 4. compare.py diagnose gave no usable signal (German keyword heuristic) → B1 is a reading [EVIDENCE].
- 2026-12-05T03:23Z Refactor agent done (worktree branch, 4 commits); merged. Orchestrator fixed kb/lean/RH/Statement.lean (still had sorry disjunction).
- Reviewer done: 20/23 agreement. Flagged docs/59 "GRH not covered by the Lean FRO certification": the joint statement only names RH; the wording came from the orchestrator's own brief (taken from a web-search summary). Corrected in README.md, README_RAG.md, docs/59, docs/62. Check B citation errors recorded as errata in check_b.md.
- REPORT.md and results.json written. Removed one memory-sourced detail (journal issue number) from the Schoenfeld reference; replaced Sernau title with the README title. All 71 SHA-256 entries in SOURCES.md re-verified OK.
