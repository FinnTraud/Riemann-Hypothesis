# Audit of Alpöge's Lean proof of the Riemann Hypothesis

Repository `FinnTraud/Riemann-Hypothesis`, branch `audit-alpoege`, December 2026. Written for a reader who will turn it into a thesis chapter. All paths are relative to the repository root. `audit/sources/…` paths are local snapshots of the cited web pages; their URLs and SHA-256 hashes are in Section 2 and in `audit/sources/SOURCES.md`.

Status labels used throughout:

- **[EXTERNAL]**: checked by a named third party, with a primary source cited.
- **[VERIFIED]**: checked mechanically by this audit (two spot checks and a few tool runs), and only for exactly what was checked.
- **[EVIDENCE]**: supported by sources or reading, but not mechanically checked.
- **[UNCLEAR]**: could not be decided.
- **[NOT RUN]**: the check was impossible here; the reason is given.

This audit does **not** verify or refute the proof. It reports the verdicts on the criteria below and nothing more.

## 1. Summary

1. The audit asked two narrow questions. Does the published Lean proof state the real Riemann Hypothesis (Check A)? And does its method hold up against the 15 failure modes in this repository's knowledge base (Check B)?
2. For Check A it collected the public verification of 20–28 November 2026 and mapped it onto five criteria. All five pass on third-party checks [EXTERNAL]: Sutherland (MIT), Rubinstein (Waterloo), Sonoda (RIKEN), Toledo, and the Lean FRO/Mathlib Initiative joint statement. Two of our own text-level spot checks agree [VERIFIED]: the main theorem's type is literally Mathlib's `RiemannHypothesis`, and Sernau's editions contain no `sorry`, `axiom`, `admit`, `native_decide`, `implemented_by` or `opaque` outside the sorry-stubbed challenge file.
3. For Check B, the method as described in Alpöge's note and in Sernau's readable edition avoids 11 of the 15 failure modes, hits none, and does not address 4. It reduces GRH to a one-sided bound on a von-Mangoldt-weighted prime sum. That reduction uses the Euler product, which the Davenport–Heilbronn function lacks, so the argument does not "prove too much" in the sense of the knowledge base [VERIFIED for the separating property, EVIDENCE for its place on the route].
4. A blind reviewer agreed with 20 of 23 verdicts (87%). The disagreements concern only how absent techniques (F3, F4, F14) are labelled.
5. Not checked: we built nothing and replayed no kernel (one public Comparator run took 122 h 45 min), we did not download the 17-million-line original, the Check B structure comes from Sernau's rewritten edition rather than the original, and nobody has yet published a refereed human-readable proof.

## 2. Sources

All files were fetched on 5 December 2026 with `curl` (GitHub metadata with `gh api`). Text snapshots (`.txt`) were extracted from HTML with BeautifulSoup and from the PDF with pypdf. The full list of 70+ files, including the 24 added by the Statement agent (GitHub issue/PR JSON, Clay page, Schoenfeld repository files and tarball), is in `audit/sources/SOURCES.md`.

| File (under `audit/sources/`) | URL | Downloaded | SHA-256 |
|---|---|---|---|
| `primary/alpoge_remark.pdf` | https://alpo.ge/remark.pdf | 2026-12-05 | `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d` |
| `external/buzzard_xena_2026-11-12.html` | https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/ | 2026-12-05 | `147c442c9c311cfa3a8d72bc5684bec75874320037f3563eee1940c0db4aed2b` |
| `external/leanfro_joint_statement.html` | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | 2026-12-05 | `000f82acbb362ff1e7e367c106dc756292d1a645e5adf255edb0db1250318808` |
| `external/sutherland_grh.html` | https://math.mit.edu/~drew/grh/ | 2026-12-05 | `c77830e01e90c059f2b7f7919a328d647720c51db886cd89e3bddfc2110d1d69` |
| `external/sutherland_shortgrh.html` | https://math.mit.edu/~drew/shortgrh/ | 2026-12-05 | `b19fb2febcf84f1cf0edfaf1981f0c13398f3affadea00f72c0c98a8c93e08d9` |
| `external/rubinstein_verification.html` | https://mrubinst.github.io/grh-lean-verification/ | 2026-12-05 | `e0b4716c3db3ca88520c94dc8b670228ddd3fe51dae32a664291cc631ae7a200` |
| `external/rubinstein_compact_check.html` | https://mrubinst.github.io/grh-lean-compact-check/ | 2026-12-05 | `cc3dea0736ec09a6b07ea719e29f661972bec32f62a97e00f093ca37f4ffc544` |
| `external/sonoda_grh.html` | https://shosonoda.github.io/lean-rh-alpoge/grh.html | 2026-12-05 | `1c9722a5d9fd462ded7799a664aeb5636b104666edfc72b815b13a881362d887` |
| `external/toledo_audit.html` | https://carlostoledo.co/reports/alpoge-grh.html | 2026-12-05 | `0341d539472f37ba88c13e94cb98330dfcce14f127c79cf7540b6dce19bc2b01` |
| `external/community_README.md` | https://github.com/leanprover-community/riemann-hypothesis/blob/main/README.md | 2026-12-05 | `a87794f83c0347d82835105afbba8948319c162a25a15952de1c0076f973cf9e` |
| `external/challenge_Main.lean` | https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean | 2026-12-05 | `017645ca448f2fd1f6fd5c4c2cb2c6e96e472725be13f6e180ca6e1574360939` |
| `external/community_Statements_40e56bab.lean` | https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean | 2026-12-05 | `79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf` |
| `external/community_Challenge_main.lean` | https://github.com/leanprover-community/riemann-hypothesis/blob/main/Challenge.lean | 2026-12-05 | `b729a3ccbc3290cf9d9356d8dd8009ad19b5bad10bb50d5a4711ff3d5133b055` |
| `external/community_comparator_main.json` | https://github.com/leanprover-community/riemann-hypothesis/blob/main/comparator.json | 2026-12-05 | `af227d4d6a09bd1449d297a745a7a28d1ecd22ecf85ec62deb2825bd0f164304` |
| `external/community_lake-manifest_40e56bab.json` | https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/lake-manifest.json | 2026-12-05 | `fee57ee9ed399d0a638ca955e5ad40a37a36eeb9b6dfd9f5964114fa7bbe4774` |
| `external/mathlib_RiemannZeta_0df444a.lean` | https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean | 2026-12-05 | `db9f37f08bcce379c502549f604c0e98bf4a39b3a3440606861bbac847f2a1a9` |
| `external/gh_community_issue_7560.json` | https://github.com/leanprover-community/riemann-hypothesis/issues/7560 | 2026-12-05 | `e025930bccd0ae27a08e8fa2db61159feb50777be4e0539628600cbaeefe34a1` |
| `external/gh_community_pr_8358.json` | https://github.com/leanprover-community/riemann-hypothesis/pull/8358 | 2026-12-05 | `da3179a8bf29333a9e465f2aa98d6202bb9c66e8dcb78b60939489f0bd7825df` |
| `external/schoenfeld_0e52d7b1_SchoenfeldRH_Main.lean` | https://github.com/AndrewVSutherland/schoenfeld-rh-lean/blob/0e52d7b1a83fb548f6395546828a923a2e3d9627/SchoenfeldRH/Main.lean | 2026-12-05 | `012f1d6a6ebb73652256303d811f756e940dc214da7ab47e7782125ab91d1a90` |
| `external/clay_riemann_hypothesis.html` | https://www.claymath.org/millennium/riemann-hypothesis/ | 2026-12-05 | `37b33f5f61349b59a0b384f7e290fae5dfd2cbf4d3c60f7683f5c37e7383a5d4` |
| `external/tao_polymath_2026-11-24.html` | https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/ | 2026-12-05 | `6affa7b0f2e80b5ac9c3e5a457905850d8cf73779daf551ac1c393478e9687e1` |
| `external/status_overview.html` | https://riemannhypothesissolved.com/status/ (secondary) | 2026-12-05 | `7075e614f106df1455c5cb243f82627b6c679d71b9edb9acaf618755adc34774` |
| `sernau_72fead10/grh_README.md` | https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh | 2026-12-05 | `2b4950f6495cd801359292328c932a0cb8aaf3e6deafd67460e85825e5de6a7a` |

Lean source of Sernau's editions: `lsernau/grh-lean` at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. It was cloned outside the repository (not committed, never built or executed). Only its metadata files and a generated module and theorem index were copied into `audit/sources/sernau_72fead10/`.

**Not obtainable:** `verification/NOTES.md` in `leanprover-community/riemann-hypothesis` returned HTTP 404; no `verification/` path exists on `main` or at commit `40e56bab`. The original archive and its 61 GB export were **not downloaded on purpose**.

**Primary vs. secondary:** `riemannhypothesissolved.com/status` and news sites were used only as pointers. Where a fact appears only there, it is marked "secondary only".

## 3. Check A: external verification

Three artifacts are involved, and they pin different toolchains:

| Artifact | Lean | Mathlib |
|---|---|---|
| Original (alpo.ge, 20 Nov), mirrored as community commit `40e56bab` | v4.33.1 | `0df444a3` |
| Sernau `lsernau/grh-lean` @ `72fead10` (25 Nov), editions `grh/` (803 modules) and `grh-compact/` (794 modules) | v4.35.0 | `56a00585` |
| Community `main` (5 Dec) | v4.37.0-rc1 | not fetched |

### 3.1 Criteria table

| # | Criterion | Who checked | Tool | Result | Date (2026) | Primary source | Our spot check | Status |
|---|---|---|---|---|---|---|---|---|
| A1 | Main theorem is Mathlib's `RiemannHypothesis` | Sutherland (original) | con-leche `--compare`, con-ron `--compare`, Comparator v4.33.0, `lake comparator` v4.36.0 | All five theorems match. Comparator: "Your solution is okay!"; `lake comparator` pass after 122 h 45 min | 20, 21, 23, 25 Nov | https://math.mit.edu/~drew/grh/ (`external/sutherland_grh.txt:112-134, 146-169`) | Yes: type is literally `RiemannHypothesis` (`external/challenge_Main.lean:4`) | [EXTERNAL] + [VERIFIED] (text) |
| | | Sutherland, Sonoda, Rubinstein (Sernau editions) | `lake comparator --paranoid` v4.35.0; Comparator v4.35.0 | Pass for both editions (Sonoda: compact 1 h 16 min, readable 1 h 06 min) | 25–26 Nov | https://math.mit.edu/~drew/shortgrh/ ; https://shosonoda.github.io/lean-rh-alpoge/grh.html ; https://mrubinst.github.io/grh-lean-compact-check/ | Challenge.lean byte-identical (SHA-256 `b729a3cc…`) | [EXTERNAL] |
| | | Lean FRO and Mathlib Initiative | "comparator and con-leche –compare" | "exactly Mathlib's statement" | 21 Nov 13:55 | https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (`external/leanfro_joint_statement.txt:29-34`) | — | [EVIDENCE]. The earliest Comparator pass on the original in our sources is dated 23 Nov, after the statement; no primary log of the run it cites: **[UNCLEAR]** |
| A2 | No local redefinition | Community repo, Sernau (files); Buzzard, Toledo (how Comparator works) | Challenge file + Comparator | `Challenge.lean` imports only `Statements`, which imports only `Mathlib` and defines 4 auxiliary Props, none named `RiemannHypothesis`. Comparator "checks that the theorem stated in a trusted file and the theorem proved via untrusted imports are identical" (`external/buzzard_xena_2026-11-12.txt:107-111`) | 20–26 Nov | https://github.com/leanprover-community/riemann-hypothesis (`external/community_README.md:42-47`) | Yes: imports `[Mathlib]`, `RiemannHypothesis_redefined_locally = false`; `Statements.lean` SHA-256 `79ef7ca7…` equals the hash Rubinstein and Sonoda publish | [EXTERNAL] + [VERIFIED] |
| | | — | — | `comparator.json` has `"definition_names": []`; Toledo found his own judge compared types but not definition bodies until fixed (`external/toledo_audit.txt:306`). No source says what the empty list means for the repo's own configuration | | | | [UNCLEAR] (this detail only) |
| A3 | No `sorry`, no extra axioms | Sutherland, Rubinstein, Toledo (original); Sutherland, Rubinstein, Sonoda (Sernau) | `#print axioms`, environment scan, source scans, dependency closure | Only `propext`, `Classical.choice`, `Quot.sound`. No `axiom`/`sorry`/`admit`/`native_decide`/`implemented_by`/`extern`/`unsafe`/`opaque` in 175,187 files; `sorryAx` not in the 1,478,198-declaration closure of `riemannHypothesis` | 20–26 Nov | https://math.mit.edu/~drew/grh/ (`:25-40`); https://mrubinst.github.io/grh-lean-verification/ (`:43-66, 76-98, 126-145`); https://math.mit.edu/~drew/shortgrh/ (`:59-82, 405-432`) | Gap scan of Sernau's editions, see 3.2 | [EXTERNAL] + [VERIFIED] (Sernau text only) |
| A4 | Pinned, vetted definition | Lean FRO/Mathlib (vetting); Sutherland (cross-pin comparison); Toledo (equivalence to textbook form) | Mathlib source; export comparison; Lean equivalence proof | `def RiemannHypothesis` at `Mathlib/NumberTheory/LSeries/RiemannZeta.lean:185-186`, Mathlib `0df444a3`. "Carefully vetted by experts" (no names given). Sutherland: `RiemannHypothesis`, `riemannZeta`, `DirichletCharacter.LFunction` and other top-level terms "are the same terms" at `0df444a3` and `56a00585`; 10,750 of 50,232 lower-level declarations differ, and the two Mathlib versions were "not checked formally" to be equivalent. Toledo proves Mathlib's RH equivalent to the textbook strip statement (Mathlib version not stated) | 21–27 Nov | https://raw.githubusercontent.com/leanprover-community/mathlib4/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean ; https://math.mit.edu/~drew/shortgrh/ (`:332-360`) ; https://carlostoledo.co/reports/alpoge-grh.html (`:65-67`) | Yes, literal text at `0df444a3` only | Definition + pin: [VERIFIED]. Vetting: [EVIDENCE]. Identity across pins: [EXTERNAL] (one party, top level). At community `main` v4.37.0-rc1: [UNCLEAR] |
| A5 | Build and kernel replay | Sutherland, Rubinstein, Toledo (original); Sutherland, Rubinstein, Sonoda (Sernau) | compile, `leanchecker`, nanoda, Lean default + paranoid kernels, con-leche, con-ron, lean4lean, sandboxed rebuild | Original: 175,187/175,187 modules compile and replay, and every kernel accepts. Default kernel 48 h 3 min; paranoid 10 h 0 min; nanoda 27 min 42 s on 80 threads; `lake comparator` 122 h 45 min. A sandboxed rebuild reproduces the 61,570,595,788-byte export byte for byte. Sernau: 803/803 and 794/794 replay; paranoid comparator passes for both editions; exports are byte-identical on two machines | 20–27 Nov | https://math.mit.edu/~drew/grh/ (`:22-24, 46-145, 170-180`); https://math.mit.edu/~drew/shortgrh/ (`:14-18, 83-133, 164-211`); https://mrubinst.github.io/grh-lean-verification/ ; https://shosonoda.github.io/lean-rh-alpoge/grh.html | [NOT RUN] by us (follow-up prompt: no builds) | [EXTERNAL] |

**Buzzard's four criteria** (Xena, 12 Nov 2026, `external/buzzard_xena_2026-11-12.txt`). The joint statement asserts all four are satisfied (`external/leanfro_joint_statement.txt:20-22`).

| # | Criterion (verbatim) | Confirmed by | Status |
|---|---|---|---|
| Q1 | "Does the Lean statement match the informal statement?" (`:28`) | Joint statement; Rubinstein (hand reading); Toledo (Lean equivalence to the textbook RH, `external/toledo_audit.txt:65-67`) | [EXTERNAL] |
| Q2 | "does the code compile?" (`:73`) | Sutherland `external/sutherland_grh.txt:22-24`; Rubinstein; Toledo | [EXTERNAL] |
| Q3 | "does the code prove the theorem as stated?" (`:80`), answered with "lake comparator" (`:107-111`) | Sutherland: Comparator and `lake comparator` pass, con-leche/con-ron `--compare` | [EXTERNAL] (the joint statement's own Comparator run: [UNCLEAR]) |
| Q4 | "does the code exploit a bug in Lean's official kernel?" (`:112`), answered with "lake comparator --paranoid" (`:116-118`) | Sutherland: paranoid kernel, nanoda, con-leche, con-ron, lean4lean | [EXTERNAL] |

Two small inconsistencies that the sources do not explain, neither affecting a verdict:

- **Export size of the original:** Rubinstein and Toledo report 61,571,290,481 B; Sutherland reports 61,570,595,788 B. A different export target list is plausible but unstated.
- **con-leche declaration count:** Toledo reports 1,468,414; Sutherland reports 1,468,418.

Full detail with all line references: `audit/results/check_a.md`.

### 3.2 Our two spot checks

Script: `audit/statement_check.py`. Output: `audit/results/statement_check.json`. Both are text-level checks; they elaborate nothing and do not replace Comparator.

**Spot check 1: statement** [VERIFIED]

| Mathlib `0df444a3`, `RiemannZeta.lean:185-186` | Challenge `src/Main.lean:4` (community commit `40e56bab`) |
|---|---|
| `def RiemannHypothesis : Prop :=`<br>`  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2` | `theorem riemannHypothesis : RiemannHypothesis := rhOfAll` |

Result:

- `main_theorem_type = RiemannHypothesis`
- `statements_imports = [Mathlib]`
- `statements_local_defs = [RiemannZetaZerosOnLine, DirichletLNonvanishingRightOfHalf, DirichletLZerosOnLine, PrimitiveDirichletLZerosOnLine]`
- `RiemannHypothesis_redefined_locally = false`
- `literal_match = true`

**Spot check 2: gap scan** of `lsernau/grh-lean` @ `72fead10`, comments stripped, whole-word match [VERIFIED]

| Edition | `.lean` files | sorry | admit | axiom | native_decide | implemented_by | opaque |
|---|---|---|---|---|---|---|---|
| `grh-compact` | 796 | 5 | 0 | 0 | 0 | 0 | 0 |
| `grh` | 805 | 5 | 0 | 0 | 0 | 0 | 0 |

All 10 `sorry` hits are in `Challenge.lean`, lines 8, 11, 14, 17 and 20. That file is the sorry-stubbed statement file for Comparator by design; its docstring says "Nothing imports this file". The file counts exceed Sutherland's 794/803 by 2 because we scanned the whole edition folder, not only `src/`.

### 3.3 What is not covered

| Item | What the sources say | Status |
|---|---|---|
| Dependence on Mathlib's definitions | The checks "rely on … Mathlib's definitions being what they are intended to be" (`external/sutherland_grh.txt:631`). Toledo's Lean equivalence to the textbook form covers 2 of the 5 statements | [EVIDENCE] (residual trust assumption) |
| "Generalized" = Dirichlet L-functions only | "'GRH' here means Dirichlet L-functions: all moduli and all characters. Dedekind zeta functions, Hecke L-functions and automorphic L-functions in general are not among the statements that were checked" (`external/sutherland_grh.txt:238-239`). The joint statement names only the RH | [EXTERNAL] |
| No human-readable or refereed proof | Sernau: "No mathematician has read it through, and no paper comes with it" (`sernau_72fead10/README.md:31-34`). Alpöge: "I decided to only present Lean" (`primary/alpoge_remark.txt:68-72`). Tao's blog hosts a Polymath project for a human-readable proof (24 Nov). "No peer-reviewed paper (checked 4 Dec)" is secondary only | [EXTERNAL] (as of the sources' dates) |
| Kernel-replay issue #7560, fixed by PR #8358 | The issue affected community `main` after PR #5768: 362 of 61,322 declarations rejected (`grind` proofs over ℝ). PR #8358 was merged on 28 Nov ("Statements are unchanged"), after which all kernels accept. That it "never affected the original archive or Sernau's pinned `72fead10`" is **secondary only** (`external/status_overview.txt:79-86`). The primary support is indirect: those artifacts' exports were accepted by every kernel | Issue/fix: [EXTERNAL]. Non-effect: [EVIDENCE] |
| Clay Mathematics Institute | The Clay RH page shows the label "Active" (`external/clay_riemann_hypothesis.txt:55`, fetched 5 Dec) and says nothing about the proof. Reports of a 30 Nov Clay statement are secondary only | [EVIDENCE] (no prize decision) |
| Checks without a full verdict | Toledo's Comparator run on the original was stopped for cost after 53 h. Sutherland's readable-edition paranoid run on machine A ran out of memory (lean4lean, 332 GB) but passed on machine B. Rubinstein's compact run had no sandbox | Notes only |

## 4. Schoenfeld bound in Lean

Source: Sutherland, https://math.mit.edu/~drew/shortgrh/#schoenfeld (`external/sutherland_shortgrh.txt:248-319`).

**What was proved.** Two things:

1. A Lean proof that Schoenfeld's explicit bound |ψ(x) − x| < √x · log²x / (8π) for all x ≥ 73.2 (Schoenfeld 1976, *Math. Comp.* 30, Theorem 10) is **equivalent** to Mathlib's `RiemannHypothesis`.
2. Combined with `riemannHypothesis` from Sernau's compact edition, the bound itself as an **unconditional** Lean theorem whose statement uses only Mathlib.

The page itself says that the repository "proves an equivalence; the bound itself depends on the proof of the Riemann Hypothesis", and that the repository "was written by AI agents and … has passed machine checks only".

**Statements as written in Lean** (identical on the page and in the fetched files):

```lean
theorem schoenfeld_strict_bound_iff_riemannHypothesis :
    (∀ x : ℝ, 73.2 ≤ x → |Chebyshev.psi x - x| < Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi)) ↔
      RiemannHypothesis

theorem schoenfeld_strict_bound :
    ∀ x : ℝ, 73.2 ≤ x → |Chebyshev.psi x - x| < Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi)
```

**Where they live:**

- **Equivalence:** `AndrewVSutherland/schoenfeld-rh-lean` @ `0e52d7b1a83fb548f6395546828a923a2e3d9627`.
  - The proof is in `SchoenfeldRH/Main.lean:39-40` (`schoenfeldBoundStrict_iff_riemannHypothesis : SchoenfeldBoundStrict ↔ RiemannHypothesis`).
  - The challenge file `Challenge.lean:13-16` imports only Mathlib.
  - Pins: Lean v4.35.0 and Mathlib `56a00585`, the same as Sernau's.
- **Bound:** `schoenfeld-bound.tar.gz` on Sutherland's page.
  - `BoundSolution.lean` is `schoenfeldBoundStrict_iff_riemannHypothesis.mpr riemannHypothesis`.
  - `setup.sh` pins grh-lean `72fead10` (compact edition) and schoenfeld-rh-lean `0e52d7b1`. We did not run it.

**Checks (Sutherland):**

- **Equivalence:** `lake comparator --paranoid` passed on 26 Nov at 17:23 UTC. All six kernels accept 64,053 declarations, and only the 3 standard axioms appear.
- **Bound:** a paranoid comparator run, end to end from source, passed on 26 Nov at 19:51 UTC (206,292 declarations).

Status: [EXTERNAL] (one party, one machine each). Our snapshots match the page's statements textually [VERIFIED]. Nothing was built.

**For Chapter 2.4:** the bound is a theorem in Lean only via the RH proof, and the equivalence is the separately checked part. Both rest on Mathlib's definitions of `Chebyshev.psi`, `riemannZeta` and `RiemannHypothesis`.

## 5. Check B: the method against the knowledge base

**Method description used:**

- Alpöge's four-page note (`audit/sources/primary/alpoge_remark.txt`).
- The module and lemma structure of Sernau's readable edition @ `72fead10` (`audit/sources/sernau_72fead10/`, plus source docstrings).
- Toledo's audit and Tao's Polymath post as secondary descriptions.

**Tool runs:** script `audit/approach_audit.py`; raw outputs in `audit/results/check_b_*.txt`. The KB docs were cited at commit `3fffcbd`, before translation.

**Route, as read from the source:**

1. `riemannHypothesis` follows from a half-plane theorem `grh` via the functional equation.
2. `grh` lifts χ mod q to modulus 18480q and applies a one-sided criterion (`New/Reduction/Zeros/Criterion.lean:37`).
3. The criterion bounds a prime sum weighted by λ(n) = Λ(n)(1 − (n/d)) ≥ 0. With Landau's lemma, this gives a zero-free half-plane.
4. The one-sided bound comes from `star_inequality` (`MainInequality.lean:87`). There, an upper bound from chains of theta lifts meets a lower bound from a product formula for a Gram determinant. This is a Stepanov / Gelfond–Schnirelman-type size-vs-divisibility argument, as listed at `MainInequality.lean:71-75` and in Alpöge's note (`R:24-34`).

### 5.1 B2: failure-mode matrix

| ID | Failure mode | Verdict | Evidence (abridged) | Status |
|---|---|---|---|---|
| F1 | No Euler product | AVOIDED | Reduction rests on −L′/L = Σχ(n)Λ(n)n^{−s} (`PrimeError.lean:263, 281-282`; Mathlib `LSeries_twist_vonMangoldt_eq`); DH lacks it (`check_b_logderiv_support.txt`) | [EVIDENCE] |
| F2 | Positivity assumed | AVOIDED | Signs come from λ(n) ≥ 0 and a product formula for heights, not from assumed Weil/Li positivity (`PrimeError.lean:70-77`) | [EVIDENCE] |
| F3 | Non-canonical operator | NOT ADDRESSED | No Hilbert–Pólya operator is built | [EVIDENCE] |
| F4 | No self-adjoint realization | NOT ADDRESSED | No spectral realization of the zeros | [EVIDENCE] |
| F5 | Illegitimate limit interchange | AVOIDED | No sum over zeros; Landau's lemma; all exchanges kernel-checked | [EVIDENCE] |
| F6 | Numerics as proof | AVOIDED | Asymptotic argument, no zero tables | [EVIDENCE] |
| F7 | Soft function theory (Voronin) | AVOIDED | Uses arithmetic rigidity (Λ, CM Hecke characters, inert primes) | [EVIDENCE] |
| F8 | Parity barrier | AVOIDED | One-sided Λ-sum bound via an automorphic input (theta lifts), the KB's named escape | [EVIDENCE] |
| F9 | Truncation/limit gap | AVOIDED | The finite-scale inequality becomes one eventual bound x^{−1/2+ε} | [EVIDENCE] |
| F10 | Analogy-transfer gap (no geometry over Spec ℤ) | AVOIDED | Stepanov's method replaced over ℤ by theta lifts and Arakelov heights; no surface needed. The KB's literal escape (cohomology over Spec ℤ) is not met | [UNCLEAR] |
| F11 | Criterion restates RH | AVOIDED | The GRH-strength criterion is attacked by size-vs-divisibility methods not available to ζ directly | [EVIDENCE] |
| F12 | Ineffective / non-uniform constants | NOT ADDRESSED | Constants left ineffective (`∀ᶠ`, choice); the qualitative claim per fixed modulus does not need uniformity | [EVIDENCE] |
| F13 | Error-term / proportion ceiling | AVOIDED | Not a mollifier method; excludes all zeros in Re s > 1/2 | [EVIDENCE] |
| F14 | Model without implication | NOT ADDRESSED | No random-matrix or probabilistic model used | [EVIDENCE] |
| F15 | Verification collapse | AVOIDED | A complete public machine-checkable artifact exists (the KB's escape), though no human-readable proof | [EVIDENCE] |

**Counts: AVOIDED 11 · HIT 0 · NOT ADDRESSED 4.** Full reasoning and line references: `audit/results/check_b.md`. That file also carries an errata section with corrected citations after the review.

### 5.2 B1: closest approach family

`compare.py diagnose` is a keyword heuristic with mostly German keywords. It gave no discriminating signal (only F15 fired, on the word "theorem"), so B1 is a reading [EVIDENCE], not a tool verdict.

- **By output form,** the method is closest to `app-zero-free` (doc-12, zero-free regions): the last step derives a zero-free half-plane from a Λ-weighted prime sum via Landau's lemma.
- **By engine,** it is closest to `app-weil-deligne` (doc-18) in Stepanov's multiplicity variant, combined with Arakelov heights (`app-arakelov`, doc-72) and theta lifts (nearest node `app-langlands`, doc-70).
- **KB gap [VERIFIED]:** the knowledge base has no entry for Stepanov, Gelfond–Schnirelman or theta-lift methods (`grep` exit 1, `check_b_kb_grep.txt`).

### 5.3 B3: does it prove too much?

No, as structured. The step that uses something the Davenport–Heilbronn function lacks is the reduction lemma `LSeries_lambdaKResidueClass_eq_add_logDerivMean` (`PrimeError.lean:263`). It writes the prime sum's Dirichlet series through L′/L using −L′/L = Σχ(n)Λ(n)n^{−s}, which follows from the Euler product.

- **[VERIFIED]:** for DH, the coefficients of −f′/f are nonzero at 18 non-prime-powers up to n = 60 (e.g. c(6) = 1.936). For ζ and the real character mod 5 there are 0 (`check_b_logderiv_support.txt`).
- `counterexample.py` confirms that DH is not multiplicative and has 4 zeros off the line up to T = 120.
- Without that identity, Landau's lemma cannot be applied.
- Whether the deep part (Theorems A–C) would by itself prove too much was **[NOT RUN]**. It is not needed, because one Euler-product step on the route is enough to block DH. Overall status: [EVIDENCE].

### 5.4 B4: consistency of the Dirichlet generalization

Dirichlet L-functions have every property the route uses:

1. Euler product (so −L′/L is a Λ-sum);
2. orthogonality of characters;
3. closure under quadratic twist;
4. non-vanishing on Re s ≥ 1 (Mathlib);
5. finite Euler factors when changing level;
6. the functional equation, used only in the last step from half-plane to line.

ζ is the character mod 1, so the generalization is internally consistent [EVIDENCE]. The claim covers Dirichlet L-functions only: all moduli and characters, and nothing about Re s ≤ 0. Alpöge's note says the method "easily extends" further (`R:6-8`); that is not formalized.

## 6. Reviewer results

A Reviewer agent first wrote its own verdicts from the raw evidence only (`audit/review_blind.md`), without seeing the other agents' conclusions. It then compared them (`audit/review.md`).

**Agreement:**

- Verdicts: 20 of 23 (87%); Check A 5/5, Check B 15/18.
- Status labels: 20 of 23 (87%).

**Disagreements:**

| Item | Reviewer | Agent | Note |
|---|---|---|---|
| F3, F4 | AVOIDED (n/a) | NOT ADDRESSED | Same facts. The scheme has no "not applicable" value; the reviewer considers the agent's label the better fit |
| F14 | AVOIDED | NOT ADDRESSED | The reviewer argues F14's escape condition is met. It also notes the agent marks absent techniques inconsistently: F6 and F13 AVOIDED, but F3, F4 and F14 NOT ADDRESSED. Left as a disagreement |
| F5, F15 (label) | [EXTERNAL] | [EVIDENCE] | The reviewer accepts the agent's label: mapping a third-party check onto a failure mode is our own reading |
| F10 (label) | [EVIDENCE] | [UNCLEAR] | The reviewer considers the agent's label slightly better calibrated |

**Citation accuracy:** the reviewer spot-checked 41 `file:line` citations; 38 were accurate and no Check A error was found. The errors in Check B were:

- an overstated provenance claim for docstring citations;
- two weak evidence citations (F12, F2);
- docs citations made stale by the later translation.

All are recorded as errata in `audit/results/check_b.md`; no verdict changed.

The reviewer also flagged a wrong sentence introduced by the refactor in `docs/59`: that Dirichlet GRH is "not covered by the Lean FRO certification". It was corrected in this and three other files, because the joint statement simply names only the RH, while Sutherland and others checked the Dirichlet theorems.

## 7. Limits

- **The proof's correctness is not established here.** This audit checked no proof. It relies on third parties for every claim of compilation, kernel acceptance and statement identity.
- **The trust base is Mathlib's definitions and the Lean kernels.** If `riemannZeta` or `RiemannHypothesis` in Mathlib did not mean what mathematicians mean, every check would still pass. Toledo's equivalence proof reduces this risk for 2 of the 5 statements.
- **Three toolchains.** The certified original, Sernau's editions and community `main` pin three different Lean/Mathlib versions. Identity of the definitions across the first two was checked by one party at top level only; at the third, by nobody in our sources.
- **Check B reads a proxy.** All Lean-structural evidence comes from Sernau's rewritten edition, which "follows that proof's method; many steps are proved by other arguments" (`sernau_72fead10/grh_README.md:10`). Check B therefore describes Sernau's route, tied to Alpöge's note where possible.
- **Check B is a reading of the knowledge base, not a test.** The KB's diagnosis tool is a keyword heuristic that had no power here. The verdicts are judgments with cited evidence, and the KB itself lacks the method's main ideas (Stepanov, theta lifts).
- **No human understanding is claimed.** No mathematician has published a refereed reading of the argument as of the sources' dates.
- **Secondary-only facts:** the non-effect of issue #7560 on the original, the Clay 30 Nov remarks, Molnár's run, and "no peer-reviewed paper as of 4 Dec".

## 8. Reproducibility

Audit branch `audit-alpoege`. Commit history: `git log main --oneline` (audit commits from `d210758` on). Tools used: Python 3.12.12 (bs4 4.15.0, mpmath 1.3.0, pypdf via `uv run --with pypdf`), curl 8.7.1, git 2.54.0, gh CLI. Lean was not used.

```sh
# 1. Sources (URLs in audit/sources/SOURCES.md); verify the hashes against SOURCES.md
cd audit/sources && shasum -a 256 -c <(awk -F'`' '/^\| `/{print $4"  "$2}' SOURCES.md)

# 2. Sernau's editions, read-only, outside the repo
git clone --filter=blob:none --no-checkout https://github.com/lsernau/grh-lean.git /tmp/grh-lean
git -C /tmp/grh-lean checkout 72fead102f663d5c7a407964a13dc0cf9d977207

# 3. Check A spot checks
E=audit/sources/external
python3 -I audit/statement_check.py $E/mathlib_RiemannZeta_0df444a.lean $E/challenge_Main.lean \
  $E/community_Statements_40e56bab.lean /tmp/grh-lean/grh-compact /tmp/grh-lean/grh

# 4. Check B tool runs (the original run used the German KB docs at commit 3fffcbd)
python3 audit/approach_audit.py --src /tmp/grh-lean/grh/src

# 5. Knowledge base after the refactor
python3 kb/build_kb.py && python3 kb/validate.py
```

## 9. Repository changes

**Translated to English:**

- `README.md`, `README_RAG.md`, `kb/README.md`
- `docs/fehlermodi/F1`–`F15`
- the meta layer `docs/55`–`docs/65`
- `docs/78`

**Reframed:** the RH is described as proven since November 2026. Status notes cite Alpöge's note, the joint statement, Sutherland's checks and Sernau's editions, and state that no refereed human-readable proof exists yet.

- The history of failed approaches and the failure modes is unchanged.
- In `docs/59`, two status cells ("open") now say "open at the time of writing; since proved".
- `docs/62`'s list of what AI "cannot do" is marked as the assessment at the time of writing.
- Frontmatter `status:` values were left as they were, because tools key on them.

**Fixed:**

- `kb/formal.py` now carries Mathlib's exact `RiemannHypothesis` definition, copied from `0df444a3`, `RiemannZeta.lean:182-186`, with file, commit and URL, and points to the proved theorem.
- `kb/lean/RH/Statement.lean` no longer states a hand-written disjunction with `sorry -- OFFEN`; it prints Mathlib's definition and cites the proof.
- `kb/build_kb.py` and `kb/validate.py` pass (617 chunks, 97 nodes, 209 edges, 68 claims; 0 errors, 0 warnings).

**Still German:**

- `docs/00`–`docs/54` and `docs/66`–`docs/77`
- `docs/_Statusboard.md`, `docs/concepts/`, `docs/moc/`
- generated blocks inside translated docs (from `kb/obsidian.py`, `kb/matrix.py`, `kb/gaps.py`, `kb/compare.py`)
- the tool and key strings in `kb/*.py`, and `kb/graph/blockers.json`

`docs/fehlermodi/*` is generated by `kb/obsidian.py` from `blockers.json`, so rerunning `obsidian.py` would restore the German text until `blockers.json` and the templates are translated.

## 10. How the harness kept the model honest (for Chapter 5.2)

The agent structure (roles, models, isolation, write permissions, order) is documented in `audit/AGENT_STRUCTURE.md`.

1. **Tool forcing in every brief.** Each agent was told: "Tool forcing: every claim must come from one of these files (cite file + line number, get line numbers with `grep -n`) or a URL in SOURCES.md. Nothing from memory. If a fact is only in a secondary source (status overview, news), say 'secondary only'." The effect is visible in Section 3.3: the agent did **not** accept the convenient sentence that issue #7560 "never affected the original archive". It downgraded it to [EVIDENCE] because only a secondary site says so.
2. **A missing source becomes a label, not a guess.** The follow-up prompt pointed to `verification/NOTES.md`. The fetch returned `community_NOTES.md 404 14 https://…/verification/NOTES.md`. A tree query (`gh api repos/leanprover-community/riemann-hypothesis/git/trees/40e56bab…?recursive=1`) confirmed the path does not exist, and the file is listed as "not obtainable" instead of being summarised from memory.
3. **A mechanical check caught the checker.** The first run of `audit/statement_check.py` printed `Local defs in Statements.lean: []` for a file that visibly defines four Props: a missing `re.M` flag. Because the script's output was compared with the file itself, the bug was found, fixed and logged (`audit/LOG.md`) before any verdict used it. After the fix it printed `['RiemannZetaZerosOnLine', 'DirichletLNonvanishingRightOfHalf', 'DirichletLZerosOnLine', 'PrimitiveDirichletLZerosOnLine']`.
4. **Status labels force calibration.** The joint statement (21 Nov, 13:55) says Comparator confirmed the statement, but the earliest Comparator pass on the original in any primary source is dated 23 Nov. With [EXTERNAL] reserved for "named third party, primary source cited", the agent had to mark that specific claim [UNCLEAR] rather than repeat the press framing.
5. **The blind reviewer as a gate.** The Reviewer brief: "Do NOT open, grep or cat these files until Step 3: audit/results/check_a.md, … check_b.json … Write these to audit/review_blind.md BEFORE step 3." The gate surfaced citation errors in Check B and an inconsistency in how absent techniques were labelled. It also found a factual error introduced by the orchestrator's own brief to the refactor agent (the "GRH not covered by the certification" wording, Section 6), which was then corrected in four files.

## 11. References

- Alpöge, L. (2026) [untitled four-page note on the proof of RH and GRH for Dirichlet L-functions], *alpo.ge*, 20 November. Available at: https://alpo.ge/remark.pdf (Accessed 5 December 2026).
- Buzzard, K. [page byline: "xenaproject"] (2026) '…and the proof is checked in Lean', *Xena*, 12 November. Available at: https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/ (Accessed 5 December 2026).
- Clay Mathematics Institute (n.d.) 'Riemann Hypothesis', *Clay Mathematics Institute*. Available at: https://www.claymath.org/millennium/riemann-hypothesis/ (Accessed 5 December 2026).
- Deicyde (2026) '`main` fails the kernel re-check since #5768: `grind` proofs over ℝ that only check inside a `module`', *GitHub, leanprover-community/riemann-hypothesis, issue #7560*, 26 November. Available at: https://github.com/leanprover-community/riemann-hypothesis/issues/7560 (Accessed 5 December 2026).
- Dharmavati213 (2026) 'fix: make the exponent comparisons checkable by a kernel replay (#7560)', *GitHub, leanprover-community/riemann-hypothesis, pull request #8358*, 28 November. Available at: https://github.com/leanprover-community/riemann-hypothesis/pull/8358 (Accessed 5 December 2026).
- Lean FRO and Mathlib Initiative (2026) 'Lean verification of the Riemann Hypothesis', *Lean community blog*, 21 November. Available at: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (Accessed 5 December 2026).
- leanprover-community (2026) 'riemann-hypothesis', *GitHub*, commit 40e56bab, 20 November. Available at: https://github.com/leanprover-community/riemann-hypothesis (Accessed 5 December 2026).
- Loeffler, D. (2023) 'Mathlib/NumberTheory/LSeries/RiemannZeta.lean' [Mathlib commit 0df444a3], *GitHub, leanprover-community/mathlib4*. Available at: https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean (Accessed 5 December 2026).
- Rubinstein, M. [author inferred from the page link and URL] (2026) 'GRH Lean Check: An independent check of the Lean proof of RH and GRH', *GitHub Pages*, 21 November. Available at: https://mrubinst.github.io/grh-lean-verification/ (Accessed 5 December 2026).
- Rubinstein, M. [author inferred as above] (2026) 'Short GRH Lean Check: An independent check of the short Lean proof of RH and GRH', *GitHub Pages*, 26 November. Available at: https://mrubinst.github.io/grh-lean-compact-check/ (Accessed 5 December 2026).
- Sahay, A., Sawin, W. and Silberman, L. (2026) 'G.R.H. Polymath', *What's new* (guest post on T. Tao's blog), 24 November. Available at: https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/ (Accessed 5 December 2026).
- Schoenfeld, L. (1976) 'Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II', *Mathematics of Computation*, 30, pp. 337–360. [Bibliographic data as cited by Sutherland (2026b); not fetched.]
- Sernau, L. (2026) 'GRH for Dirichlet L-functions, in Lean 4', *GitHub, lsernau/grh-lean*, commit 72fead10, 25 November. Available at: https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207 (Accessed 5 December 2026).
- Sharma, S. (2026) 'Has the Riemann hypothesis been solved? Proof status', *riemannhypothesissolved.com*, 4 December. Available at: https://riemannhypothesissolved.com/status/ (Accessed 5 December 2026). [Secondary source.]
- Sonoda, S. (2026) 'Shorter proof: the repository lsernau/grh-lean — Independent build report on Alpöge's Lean formal proof of the Riemann Hypothesis', *shosonoda.github.io*, 26 November. Available at: https://shosonoda.github.io/lean-rh-alpoge/grh.html (Accessed 5 December 2026).
- Sutherland, A. (2026a) 'Verification files for the Lean proof of the Riemann Hypothesis', *MIT*, 27 November. Available at: https://math.mit.edu/~drew/grh/ (Accessed 5 December 2026).
- Sutherland, A. (2026b) 'Verification files for the shorter Lean proof of RH and of GRH for Dirichlet L-functions', *MIT*, 27 November. Available at: https://math.mit.edu/~drew/shortgrh/ (Accessed 5 December 2026).
- Sutherland, A. (2026c) 'schoenfeld-rh-lean', *GitHub*, commit 0e52d7b1, 26 November. Available at: https://github.com/AndrewVSutherland/schoenfeld-rh-lean (Accessed 5 December 2026).
- Toledo, C. (2026) 'Checking Alpöge's Lean release on RH and Dirichlet GRH', *cert-machine*, 24 November. Available at: https://carlostoledo.co/reports/alpoge-grh.html (Accessed 5 December 2026).
