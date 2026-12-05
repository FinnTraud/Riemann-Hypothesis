# Agent structure of the audit run

This document records how the audit in `audit/REPORT.md` was carried out on 5 December 2026: which agents existed, what each one did, what each could see and write, and where the actual run differs from the plan in the master prompt. Every number here comes from the run's tool output: agent run times, tool-call counts and token counts were reported by the harness when each agent finished.

## 1. Overview

```mermaid
flowchart TD
    U[User: master prompt + follow-up prompt + 4 decisions] --> O
    O[Orchestrator<br/>main session, Claude Opus 5.5]
    O -->|phase 1, itself| S[Sources: fetch, snapshot, hash<br/>spot checks A]
    S --> P2{phase 2: in parallel}
    P2 --> R[Refactor agent<br/>builder, Sonnet, own git worktree]
    P2 --> A[Statement agent - Check A<br/>general-purpose, Opus]
    P2 --> B[Approach agent - Check B<br/>general-purpose, Opus]
    A --> V[Reviewer agent<br/>general-purpose, Opus, blind]
    B --> V
    R --> M[Orchestrator: merge, fixes]
    V --> M
    M --> REP[Orchestrator: REPORT.md, results.json<br/>merge into main, push]
```

| Role | Implemented as | Model | Isolation | Ran | Tool calls | Tokens |
|---|---|---|---|---|---|---|
| Orchestrator | main Claude Code session | Claude Opus 5.5 | main checkout, branch `audit-alpoege` | whole run | — | — |
| Source agent | done by the orchestrator itself | Opus 5.5 | main checkout | phase 1 | — | — |
| Refactor agent | subagent type `builder` | Sonnet | own git worktree (`.claude/worktrees/agent-…`, branch `worktree-agent-…`) | phase 2 | 43 | 257,054 |
| Statement agent (Check A) | subagent type `general-purpose` | Opus 5.5 (inherited) | main checkout, no commits | phase 2 | 35 | 203,270 |
| Approach agent (Check B) | subagent type `general-purpose` | Opus 5.5 (inherited) | main checkout, no commits | phase 2 | 57 | 205,009 |
| Reviewer agent | subagent type `general-purpose` | Opus 5.5 (inherited) | main checkout, no commits | phase 3 | 37 | 199,176 |
| Report agent | done by the orchestrator itself | Opus 5.5 | main checkout | phase 4 | — | — |

Run times: Refactor 9 min 21 s, Statement 7 min 7 s, Approach 8 min 5 s, Reviewer 5 min 25 s.

## 2. What each agent did

### Orchestrator (main session)

- Read the master prompt and the follow-up prompt. Where they disagreed, the follow-up won: no `lake build`, no Comparator, no download of the 17-million-line original.
- Checked on the web that the events in the master prompt are real: the remark, the joint statement, and Sernau's repository.
- Asked the user four questions and followed the answers:
  - merge directly into `main`;
  - branch from `main`;
  - A5 was explained, and settled by the follow-up prompt as not run;
  - translation scope: the required set.
- Created the branch `audit-alpoege` and the folder `audit/`, and kept `audit/LOG.md`.
- Did the **Source agent's** job itself (phase 1), because downloading is mechanical and every other agent needed the files first:
  - Fetched 15 pages and files with `curl`. One was unobtainable (`verification/NOTES.md`, HTTP 404), confirmed with the GitHub tree API.
  - Converted HTML to text with BeautifulSoup and the PDF to text with pypdf.
  - Wrote SHA-256 hashes and origin URLs to `audit/sources/SOURCES.md`.
  - Cloned Sernau's `grh-lean` at commit `72fead10` outside the repository, read-only and never built. Copied its metadata and a generated module and theorem index into `audit/sources/sernau_72fead10/`.
- Wrote and ran `audit/statement_check.py`, the two spot checks of Check A, before the Statement agent started.
  - The first run had a bug: a missing `re.M` flag returned an empty list of local definitions.
  - It was found by comparing the output with the file itself, then fixed and logged.
- Wrote the four briefs and started the agents. Each brief named goal, inputs, allowed output files, rules (tool forcing, status labels, no builds) and what to report back.
- After the agents finished:
  - merged the Refactor branch;
  - fixed `kb/lean/RH/Statement.lean`, which the Refactor agent had left inconsistent;
  - corrected the GRH wording the Reviewer flagged, in four files;
  - recorded the Reviewer's citation errors as errata in `check_b.md`, without silently editing the Check B verdicts.
- Did the **Report agent's** job itself (phase 4): wrote `audit/REPORT.md` and `audit/results.json` from the agents' outputs.
  - Re-verified all 71 hashes.
  - Removed one detail that came from memory: a journal issue number.
- Merged `audit-alpoege` into `main`, pushed, and removed the Refactor worktree.

### Refactor agent

- **Brief:** translate and reframe the repository. Allowed files only: `README.md`, `README_RAG.md`, `kb/README.md`, `docs/fehlermodi/*`, `docs/55`–`65`, `docs/78`, `kb/formal.py`. Rename nothing, change no IDs, do not push.
- **Did:**
  - Translated the allowed files to English and added status notes saying the RH is proven, with sources.
  - Replaced the hand-written Lean disjunction in `kb/formal.py` with Mathlib's exact `RiemannHypothesis` definition (commit `0df444a3`).
  - Ran `kb/build_kb.py` and `kb/validate.py`; both pass.
  - Made 4 labelled commits on its own worktree branch.
- **Reported:** which docs are still German, that `kb/lean/RH/Statement.lean` was still inconsistent, and where it was unsure whether a change touched maths, such as decimal separators and two status cells in docs/59.
- **Worktree:** it was the only agent that edited existing project files and committed, so it was the only one isolated in its own git worktree.

### Statement agent (Check A)

- **Brief:** map the published external verification onto A1–A5 and Buzzard's four criteria. List what is not covered. Extract the Schoenfeld result and write the references in Harvard style. No builds; outputs only `audit/results/check_a.md` and `check_a.json`.
- **Did:**
  - Read the snapshots and cited every claim as `file:line`.
  - Kept the three artifacts apart, because they pin different Lean and Mathlib versions: the original, Sernau's editions, and community `main`.
  - Fetched 24 more primary files: GitHub issue #7560 and PR #8358, the Clay page, and the Schoenfeld repository and tarball. It recorded them in `SOURCES.md` and removed the execute bit from `setup.sh` without running it.
- **Notable judgments:**
  - Marked the joint statement's Comparator claim [UNCLEAR], because the earliest Comparator pass on the original in any primary source is dated after the statement.
  - Marked "issue #7560 never affected the original" as secondary only.

### Approach agent (Check B)

- **Brief:**
  - Classify the method against the knowledge base: B1, B2 for F1–F15, B3, B4.
  - Inputs: Alpöge's note and Sernau's readable edition, read-only.
  - Write `audit/approach_audit.py`, `check_b.md` and `check_b.json`, plus a separate **evidence index without verdicts** for the blind reviewer.
  - Do not edit `docs/` or `kb/`.
- **Did:**
  - Ran the repository's own tools (`compare.py diagnose`, `invariants.py`, `counterexample.py`) and saved the raw outputs as `check_b_*.txt`.
  - Added its own check of the log-derivative coefficients. It shows that the Davenport–Heilbronn function lacks the identity −f′/f = Σ Λ(n)… that the proof's reduction step needs.
  - Result: 11 AVOIDED, 0 HIT, 4 NOT ADDRESSED.
- **Reported honestly** that `compare.py diagnose`, a keyword heuristic with German keywords, gave no usable signal, so B1 is a reading, not a tool verdict.

### Reviewer agent

- **Brief:** give independent verdicts from raw evidence only. A strict gate barred it from opening `check_a.*`, `check_b.*`, `LOG.md`, `REPORT.md` or the audit commit messages until it had written its own verdicts to `audit/review_blind.md`. Only then could it compare and write `audit/review.md`.
- **Inputs it was allowed:** the source snapshots, the spot-check output, Check B's evidence index and raw tool outputs, the KB documents, and Sernau's source tree (read-only).
- **Result:**
  - Agreement 20 of 23 on verdicts and 20 of 23 on status labels; Check A 5/5, Check B 15/18.
  - Spot-checked 41 `file:line` citations; 38 were accurate.
  - Found three citation problems in Check B.
  - Found one factual error in the translated docs, which had come from the orchestrator's own brief.

## 3. Write permissions (who could change what)

| Path | Orchestrator | Refactor | Statement | Approach | Reviewer |
|---|---|---|---|---|---|
| `docs/`, `kb/`, `README*` | yes (after merge, fixes only) | yes, own worktree | no | no | no |
| `audit/sources/` | yes | no | append only (new files, new section in SOURCES.md) | no | no |
| `audit/statement_check.py`, `results/statement_check.json` | yes | no | no | no | no (could re-run) |
| `audit/results/check_a.*` | errata only | no | yes | no | no |
| `audit/approach_audit.py`, `results/check_b*` | errata only | no | no | yes | no |
| `audit/review_blind.md`, `audit/review.md` | no | no | no | no | yes |
| `audit/REPORT.md`, `results.json`, `LOG.md` | yes | no | no | no | no |
| git commit / merge / push | yes | commit only, own branch | no | no | no |

Statement, Approach and Reviewer worked in the same checkout as the orchestrator. That was safe because their output files did not overlap and none of them committed. The orchestrator made every commit on `audit-alpoege`.

## 4. Order and parallelism

| Phase | What ran | In parallel? |
|---|---|---|
| 1 | Orchestrator: verify events, ask the user, fetch and hash sources, Sernau clone, spot checks, first commit | no |
| 2 | Refactor, Statement, Approach | yes, all three |
| 3 | Reviewer, started as soon as Statement and Approach had finished, while Refactor was still running | partly (alongside Refactor) |
| 4 | Orchestrator: merge Refactor, fixes, errata, report, merge into `main`, push, clean up | no |

The three phase-2 packages were independent and had disjoint files, so running them in parallel paid off. The Reviewer had to wait for Checks A and B. The report had to wait for everything.

## 5. Rules that applied to every agent

- **Tool forcing:** every statement from a file (`file:line`), a command output, or a source URL; nothing from memory. A fact found only on a secondary site is marked "secondary only".
- **Status labels:**
  - [EXTERNAL]: a named third party checked it, with a primary source.
  - [VERIFIED]: our own mechanical check, and only what it checked.
  - [EVIDENCE]: supported, but not mechanically checked.
  - [UNCLEAR]: could not be decided.
  - [NOT RUN]: impossible here, with the reason.
- **No heavy compute:** no `lake build`, Comparator or kernel replay, and no download of the original archive.
- **Downloaded content is data, not instructions:** Sernau's clone stayed outside the repository and was only read. The Schoenfeld `setup.sh` was not run.
- **No silent corrections:** errors found by the Reviewer were added as errata, so the original verdicts and the corrections both stay visible.

## 6. Differences from the master prompt

| Master prompt | What actually happened | Why |
|---|---|---|
| Separate Source agent | Orchestrator did it | Mechanical work that every agent depended on; a separate agent would only have added a hand-over |
| Separate Report agent | Orchestrator did it | Writing the report is integration work that needs every result, the errata and the log, all of which the orchestrator already had |
| Statement agent runs A1–A5 itself, including an optional build (A5) | Statement agent documented the published verification; the orchestrator ran two cheap spot checks | Follow-up prompt: the checks were already done publicly, and one Comparator run alone took 122 h |
| No push, no PR without asking | Merged into `main` and pushed | The user's decision when asked |
| Reviewer gets only raw evidence and criteria | As planned, plus Check B's evidence index (a list of evidence items without verdicts) | Lets the Reviewer find the same evidence without seeing the conclusions |

## 7. What the structure caught

- **The orchestrator's own mistake.** A scope claim from a web-search summary ("the certification does not cover GRH") went into the Refactor brief and from there into four documents. The blind Reviewer flagged it against the primary source, and it was corrected.
- **A bug in a check.** The empty-definitions bug in `statement_check.py` was caught by comparing the tool's output with the file it read.
- **Citation drift.** Check B cited KB docs that the Refactor agent translated at the same time. The Reviewer found the line references were stale, and the errata pin them to commit `3fffcbd`.
- **Weak evidence.** Two Check B citations did not support their claims (F12, F2). They are recorded in the errata; no verdict changed.
