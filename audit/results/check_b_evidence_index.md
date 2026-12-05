# Check B: evidence index (no verdicts)

Plain list of every evidence item used in Check B. Paths: `R:` = `audit/sources/primary/alpoge_remark.txt`; `S:` = `grh/src/<path>` at commit 72fead10 of Sernau's readable edition (clone outside the repo, read only); `TI:` = `audit/sources/sernau_72fead10/grh_theorem_index.txt`; `G:` = `audit/sources/sernau_72fead10/grh_GUIDE.md`; `I:` = `audit/sources/sernau_72fead10/grh_INDEX.md`; `RM:` = `audit/sources/sernau_72fead10/grh_README.md`.

## Commands (all run by `python3 audit/approach_audit.py`)

- `python3 kb/compare.py diagnose "<K1..K10, and their concatenation>"` → `audit/results/check_b_diagnose.txt`
- `python3 kb/compare.py profile app-zero-free | app-weil-deligne | app-arakelov | app-langlands | app-mertens-riesz` → `audit/results/check_b_profiles.txt`
- `python3 kb/compare.py bridge app-zero-free app-weil-deligne` → `audit/results/check_b_profiles.txt:210-233`
- `python3 kb/compare.py modes` → `audit/results/check_b_modes.txt`
- `python3 kb/invariants.py` → `audit/results/check_b_invariants.txt`
- `python3 kb/invariants.py --json` → `audit/results/check_b_invariants_json.txt`
- `python3 kb/counterexample.py all -T 120` → `audit/results/check_b_counterexample.txt`
- log-derivative coefficient support of −f′/f for ζ, χ mod 5, Davenport–Heilbronn (n ≤ 60, stdlib code in `audit/approach_audit.py`) → `audit/results/check_b_logderiv_support.txt`
- grep of 18 Lean declaration patterns in `S:` → `audit/results/check_b_lean_greps.txt`
- `grep -rniE "stepanov|gelfond|schnirelman|theta lift|theta-lift" docs kb/graph` → `audit/results/check_b_kb_grep.txt`

## Key-idea sentences fed to `diagnose`

- K1 R:24-27 (Stepanov, multiplicity)
- K2 R:28-32 (chain of theta lifts, von Mangoldt sum, length √X)
- K3 R:121-122 (switch to Λ; Guinand–Weil sign)
- K4 R:154-157 (iterated theta lifts between definite unitary groups, m ~ √X)
- K5 R:166 (Bost slope inequality)
- K6 S:New/Reduction/Zeros/Criterion.lean:8-10
- K7 S:New/Reduction/MainInequality.lean:7-16
- K8 S:New/Reduction/MainInequality.lean:71-75
- K9 S:New/Reduction/PrimeSums.lean:13-14
- K10 I:17

## Raw-output locations

- `audit/results/check_b_diagnose.txt:829-840`, `:1388-1400`
- `audit/results/check_b_profiles.txt:4-16`
- `audit/results/check_b_invariants.txt:13-15`, `:22`, `:26-30`, `:50-91`
- `audit/results/check_b_counterexample.txt:117-135`, `:140-176`, `:262-291`
- `audit/results/check_b_logderiv_support.txt:4-17`

## Primary source (remark)

R:6-8, R:24-27, R:28-34, R:41-45, R:68-72, R:101-106, R:111-181, R:119, R:121-122, R:154-157, R:166

## Lean source (Sernau edition, @72fead10)

- S:Main.lean:5, S:Main.lean:13
- S:New/Main.lean:36-37, :57-58, :60-62
- S:New/Reduction/OneSidedBound.lean:200-202, :200-235, :239, :240-241, :245, :263-264, :265-266
- S:New/Reduction/Zeros/Criterion.lean:8-10, :20-26, :37, :43-46, :52-55, :65-74, :66-78, :78
- S:New/Reduction/Zeros/PrimeError.lean:45, :70-77, :76, :263, :267, :281-282
- S:New/Reduction/PrimeSums.lean:13-14
- S:New/Reduction/MainInequality.lean:7-16, :57-67, :71-75, :87
- S:New/Derivatives/Divisibility/Count.lean:11, :39-44
- S:Lib/Analytic/EntireLFunction.lean:15-16, :143-152, :152, :153
- S:Lib/Analytic/Landau.lean:6-9, :17
- S:Lib/Analytic/QuadraticTwist.lean:29-31
- S:Lib/Analytic/ZeroSymmetry.lean:6-8
- TI:3314, TI:3315, TI:3404, TI:3511, TI:3874, TI:17260
- `kb/compare.py:267-287` (implementation of `diagnose`)

## Sernau documentation

RM:8, RM:10, RM:15-20, RM:21-22, RM:27-28; G:21-28, G:42, G:46, G:108, G:136; I:17, I:33-34, I:41

## Knowledge base

- docs/fehlermodi/F1_no-euler-product.md:18, :28
- docs/fehlermodi/F2…F15: lines 18 (short form), 24 (diagnostic question), 28 (escape condition)
- docs/fehlermodi/F10_analogy-transfer-gap.md:24-28
- docs/59_invariants_test_vectors.md:46, :86-90
- docs/60_counterexample_oracle.md:50-52
- docs/78_approach_comparison_matrix.md:42, :47, :50
- kb/graph/approaches.json (entries app-zero-free, app-weil-deligne, app-arakelov, app-langlands, app-mertens-riesz)
- kb/graph/blockers.json (F1–F15)

## Secondary sources

- audit/sources/external/tao_polymath_2026-11-24.txt:979
- audit/sources/external/toledo_audit.txt:13, :267
- audit/sources/external/rubinstein_verification.txt:197-198
