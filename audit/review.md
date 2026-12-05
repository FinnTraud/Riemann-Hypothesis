# Reviewer report: Check A and Check B compared with blind verdicts

## Method

1. **Blind phase.** I read only the raw evidence: `audit/sources/**` (external snapshots, SOURCES.md, the Alpöge remark, the Sernau snapshot), `audit/results/statement_check.json`, `audit/results/check_b_evidence_index.md`, the raw `audit/results/check_b_*.txt` tool outputs, `docs/fehlermodi/F1–F15`, `kb/graph/approaches.json`, and Sernau's source tree `grh/src` @72fead10 (read only, never executed). I wrote my own verdicts for A1–A5, B1, F1–F15, B3 and B4 to `audit/review_blind.md` before opening any of the agents' outputs. I did not open `check_a.*`, `check_b.*`, `LOG.md` or `REPORT.md`, and I read no git messages or diffs under `audit/`. I ran nothing except read-only `sed`/`grep` and a small `python3 -I` reader, with no build and no `lake`.
2. **Comparison phase.** After that I read `check_a.json/.md` and `check_b.json/.md`, compared them item by item, and spot-checked 41 cited `file:line` references against the files.

Note on repository state: while this review was running, HEAD moved from `3fffcbd` (the Check B commit) to `1b5fa41`. In between, commits `7ef81f5` and `cec921e` translated `docs/fehlermodi`, `docs/55–65` and `docs/78` to English. I read the F1–F15 files before that change, in their German version. Check B's `docs/` line references are correct at `3fffcbd` but some of them no longer resolve on HEAD (see "Factual errors" #3).

Status labels follow the brief: [EXTERNAL], [VERIFIED], [EVIDENCE], [UNCLEAR], [NOT RUN]. In my blind file, any Check B item without an explicit label is [EVIDENCE].

## Item-by-item comparison

| id | reviewer verdict | agent verdict | verdict agree | reviewer label | agent label | label agree |
|---|---|---|---|---|---|---|
| A1 | PASS | pass | yes | EXTERNAL | EXTERNAL | yes |
| A2 | PASS | pass | yes | EXTERNAL | EXTERNAL | yes |
| A3 | PASS | pass | yes | EXTERNAL | EXTERNAL | yes |
| A4 | PASS | pass with caveats | yes | EXTERNAL | EXTERNAL | yes |
| A5 | PASS | pass | yes | EXTERNAL (here NOT RUN) | EXTERNAL | yes |
| B1 | hybrid: shell `app-zero-free`, engine `app-weil-deligne` (+ `app-arakelov`); KB lacks the method | same (+ `app-langlands`) | yes | EVIDENCE | EVIDENCE | yes |
| F1 | AVOIDED | AVOIDED | yes | EVIDENCE | EVIDENCE | yes |
| F2 | AVOIDED | AVOIDED | yes | EVIDENCE | EVIDENCE | yes |
| F3 | AVOIDED (n/a) | NOT ADDRESSED | **no** | EVIDENCE | EVIDENCE | yes |
| F4 | AVOIDED (n/a) | NOT ADDRESSED | **no** | EVIDENCE | EVIDENCE | yes |
| F5 | AVOIDED | AVOIDED | yes | EXTERNAL (kernel checks by third parties) | EVIDENCE | **no** |
| F6 | AVOIDED | AVOIDED | yes | EVIDENCE | EVIDENCE | yes |
| F7 | AVOIDED | AVOIDED | yes | EVIDENCE | EVIDENCE | yes |
| F8 | AVOIDED | AVOIDED | yes | EVIDENCE | EVIDENCE | yes |
| F9 | AVOIDED | AVOIDED | yes | EVIDENCE | EVIDENCE | yes |
| F10 | AVOIDED | AVOIDED | yes | EVIDENCE | UNCLEAR | **no** |
| F11 | AVOIDED | AVOIDED | yes | EVIDENCE | EVIDENCE | yes |
| F12 | NOT ADDRESSED | NOT ADDRESSED | yes | EVIDENCE | EVIDENCE | yes |
| F13 | AVOIDED | AVOIDED | yes | EVIDENCE | EVIDENCE | yes |
| F14 | AVOIDED | NOT ADDRESSED | **no** | EVIDENCE | EVIDENCE | yes |
| F15 | AVOIDED | AVOIDED | yes | EXTERNAL | EVIDENCE | **no** |
| B3 | does not apply to DH (Euler-product step: −L′/L = ΣχΛn^−s, λ ≥ 0, residues = zero orders) | same, same step | yes | EVIDENCE (separating property VERIFIED) | EVIDENCE (separating property VERIFIED) | yes |
| B4 | yes, GRH-first; needs the full character family, Euler products, twists, Re s ≥ 1 non-vanishing, FE symmetry | same, properties (i)–(vi) | yes | EVIDENCE | EVIDENCE | yes |

**Agreement rate.**
- Verdicts: 20 of 23 agree (87%). Check A: 5 of 5. Check B: 15 of 18.
- Status labels: 20 of 23 agree (87%). Check A: 5 of 5. Check B: 15 of 18.

## Disagreements

### F3, F4: AVOIDED (n/a) [reviewer] vs NOT ADDRESSED [agent]
- **Reviewer.** The route builds no Hilbert–Pólya operator and no spectral realization (S:Main.lean:5, S:New/Reduction/OneSidedBound.lean:239-267), so the failure cannot occur.
- **Agent.** The same fact (G:21-27, I:41), read as "the argument does not engage the mode".
- **Better supported: the agent, narrowly.** The brief's three labels have no "not applicable" value. AVOIDED suggests that the mode's escape condition is met, and F3's escape (an arithmetic operator with a trace formula) is not met. NOT ADDRESSED is the more literal reading. Both sides agree on the facts. Recommendation: add an explicit N/A label.

### F14: AVOIDED [reviewer] vs NOT ADDRESSED [agent]
- **Reviewer.** No random-matrix or probabilistic model is used. F14's escape condition, an unconditional statement about zeros that does not assume they lie on the line (`docs/fehlermodi/F14_model-without-implication.md:28`), is met: the result is unconditional, and the only hypotheses in the chain are proved (S:OneSidedBound.lean:263-264).
- **Agent.** The same fact (G:21-28; R:111-181), labelled NOT ADDRESSED.
- **Better supported: the reviewer.** The escape condition is met here, unlike for F3 and F4. The agent is also internally inconsistent: F13 ("not a proportion method") and F6 ("no numerical table") get AVOIDED on the same kind of absence argument, but F14 does not.

### F5 label: EXTERNAL [reviewer] vs EVIDENCE [agent]
- **Reviewer.** Every limit or sum exchange is inside kernel-checked Lean, and named third parties ran those kernel checks.
- **Agent.** [EVIDENCE], noting that it depends on Check A.
- **Better supported: the agent.** The third parties checked the proof terms. They did not classify failure modes. The step "kernel-checked, therefore F5 avoided" is our own reading.

### F15 label: EXTERNAL [reviewer] vs EVIDENCE [agent]
- Same reasoning as F5. The existence of a public, machine-checked artifact is [EXTERNAL] (`external/sutherland_grh.txt:12-16`), but mapping it onto the F15 escape condition is a reading.
- **Better supported: the agent.**

### F10 label: EVIDENCE [reviewer] vs UNCLEAR [agent]
- Both give AVOIDED, and both note that the KB escape condition (cohomology over Spec ℤ with Lefschetz, duality and positivity, `docs/fehlermodi/F10_analogy-transfer-gap.md:28`) is **not** met literally. The argument bypasses it through Stepanov-type multiplicity via theta lifts (R:24-34, R:154-157; S:New/Derivatives/Divisibility/Count.lean:11).
- **Better supported: the agent's [UNCLEAR], slightly.** The verdict depends on whether the KB's narrow escape condition binds. The combination "AVOIDED [UNCLEAR]" is awkward, though. Clearer: "AVOIDED (escape condition superseded) [EVIDENCE]", plus a KB update to F10:28.

### Points the agent caught that I missed (no verdict change)
- A1: the joint statement (21 Nov 13:55) cites a Comparator confirmation, but the earliest Comparator *pass* on the original in our sources is Sutherland's, on 23 Nov (`external/sutherland_grh.txt:112-116`). The con-leche compare passed earlier, on 20 Nov 21:19 (`:154`). Correctly marked [UNCLEAR].
- A2: `comparator.json` has `"definition_names": []` (`external/community_comparator_main.json:11`). Toledo found that his own judge compared types but not bodies until he fixed it (`external/toledo_audit.txt:306`). Correctly marked [UNCLEAR] for this detail.
- A4: Sutherland shows that 10,750 of 50,232 lower-level declarations differ between the two Mathlib pins (`external/sutherland_shortgrh.txt:360`). This is a real caveat, and "pass with caveats" is apt.
- Check B proxy caveat: all Lean-structural evidence comes from Sernau's edition, not from Alpöge's original (RM:10; `external/tao_polymath_2026-11-24.txt:979`). I relied on the same edition without flagging this. The caveat applies equally to my B verdicts.

## Factual errors and spot-check results

I checked 41 cited references. Line numbers and quoted contents were accurate for 38 of them, including all 25+ Check A references: Sutherland 22, 46-60, 69-72, 81, 88, 95, 102, 109, 112-134, 141, 154, 167, 213, 238-239, 531-536; Rubinstein 27-32, 94-98, 130, 145, 148-150, 164-165, 184-198; Sonoda 102-124, 199-203, 318-324, 367; Toledo 13-19, 214, 267, 306, 441, 443, 445; Buzzard 28, 73, 80, 112; Clay 55; status_overview 209-212; Tao 979; community_README 19-20, 42-47; Mathlib 185-186; shortgrh 333-334, 360. The Check B references to S:, TI:, G:, I: and RM: all resolve to the quoted declarations or text (TI:3314/3315/3404/3511/3874/17260; G:21-28, 42 incl. `HeightLe.nonneg_of_one`, 46, 108, 136; I:17, 33-34, 41; RM:8, 10, 15-22, 27-28; S:Criterion 20-26, 37, 43-46, 52-55, 65-78; S:PrimeError 45, 70-77, 263, 267, 281-282; S:EntireLFunction 15-16, 143-153; S:OneSidedBound 200-235, 239, 245, 263-266; S:Main 5, 13; S:New/Main 36-37, 57-62; S:Count 39-44). The numeric claims I checked were correct: export sizes 61,570,595,788 vs 61,571,290,481; con-leche 1,468,414 vs 1,468,418; 1,478,198-declaration closure; 803/794 modules; the diagnose result "only F15 on K7 and on the concatenation, via the keyword `theorem`" (`kb/compare.py:286`).

Errors and weaknesses:

1. **check_b.md, intro (overstated claim).** It says: "Every `S:` line cited here was re-found by `check_b_lean_greps.txt` or appears in `grh_theorem_index.txt`." This is false for many cited ranges, which are docstring or comment lines found in neither file: S:Criterion.lean:20-26 and :43-46; S:PrimeError.lean:267; S:EntireLFunction.lean:15-16; S:MainInequality.lean:7-16, :57-67 and :71-75; S:OneSidedBound.lean:240-241 and :265-266; S:ZeroSymmetry.lean:6-8; S:Landau.lean:6-9. I grepped TI and the greps file and got 0 hits for these. Their *content* is correct, since I read every one in the source, but the stated provenance claim is wrong.
2. **check_b F12, weak citation.** `S:OneSidedBound.lean:240-241` is given as evidence of ineffective constants. Those lines are a comment about inducing to modulus 18480q and choosing β, and they show nothing about effectivity. Better evidence would be the `∀ᶠ` at :202 and :218-221, or the existential choice of d at S:QuadraticTwist.lean:29-31, which is also cited.
3. **check_b docs/ references are stale on the current HEAD** (not an agent error). `docs/78_approach_comparison_matrix.md:42, :47, :50` and `docs/59_invariants_test_vectors.md:46, :86-90` were correct at `3fffcbd`, where they point to the German rows for doc-18, doc-72 and doc-12, the Dirichlet-L row, and Ⓑ. After `cec921e` they point to a column description, a generator marker, a table separator, the heading "Part 1 — Test vectors" and the de Bruijn–Newman entry. The same rows are now at docs/78:51, 56, 59 and docs/59:56, 96-100. Check B should pin its `docs/` citations to commit `3fffcbd`.
4. **check_b F2, irrelevant evidence.** "RM:8 (only 3 standard axioms)" is offered against circular positivity. The axiom list says nothing about where the sign comes from. The relevant evidence is the proven `star_inequality` (S:MainInequality.lean:87-88) together with λ ≥ 0 (S:PrimeError.lean:76).
5. **check_b, inconsistent mapping of "absent" modes.** F6 and F13 are absence arguments marked AVOIDED. F3, F4 and F14 are absence arguments marked NOT ADDRESSED. See the disagreements above.
6. **Minor, outside check_a/check_b.** On the new HEAD, `docs/59_invariants_test_vectors.md:56` says Dirichlet-L GRH is "not covered by the Lean FRO certification". The joint statement certifies "the statement and the proof of the Riemann Hypothesis" (`external/leanfro_joint_statement.txt:20`), and its Comparator and con-leche comparison covered all five theorems, including the Dirichlet ones (`external/community_comparator_main.json:4-10`; `external/sutherland_grh.txt:14`). That wording should be checked.

I found no errors in check_a.json or check_a.md. Every Check A reference I sampled was accurate, and its [UNCLEAR] flags are justified.
