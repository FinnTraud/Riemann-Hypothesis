# Check B: approach audit (method vs. knowledge base)

Scope: this check classifies the method against the KB (`kb/graph/approaches.json`, `kb/graph/blockers.json`, `docs/fehlermodi/F1`–`F15`). It does not judge whether the proof is correct.

Reproduce: `python3 audit/approach_audit.py` (about 20 s, stdlib plus mpmath for `kb/counterexample.py`). Raw outputs are in `audit/results/check_b_*.txt`.

Short forms used below:
- `R:` = `audit/sources/primary/alpoge_remark.txt` (Alpöge's remark, text extraction of the PDF).
- `S:` = `grh/src/...` @72fead10, Sernau's readable edition. It is read only, and nothing in it was built or executed. Every `S:` line cited here was re-found by `check_b_lean_greps.txt` or appears in `audit/sources/sernau_72fead10/grh_theorem_index.txt` (`TI:`).
- `G:` = `audit/sources/sernau_72fead10/grh_GUIDE.md`, `I:` = `grh_INDEX.md`, `RM:` = `grh_README.md`.

**Proxy caveat [UNCLEAR].** The structural evidence comes from Sernau's edition, not from Alpöge's 17M-line original. That edition "follows that proof's method; many steps are proved by other arguments" (RM:10). A blog comment claims it "uses different mathematics" (`audit/sources/external/tao_polymath_2026-11-24.txt:979`, unverified commenter). Where possible, each structural point is tied to Alpöge's own remark. The remark explicitly names the von Mangoldt sum (R:30, R:121-122), Stepanov with multiplicity (R:24-27), and chains of theta lifts of length about √X (R:28-34, R:154-157).

## Tool runs

| Run | Result | Raw file |
|---|---|---|
| `compare.py diagnose` on K1–K10 (quotes below) + concatenation | No Tier-1 mode triggered for any sentence. Only F15 fires, on K7 and on the concatenation, via the keyword "theorem". The tool is a keyword heuristic (`kb/compare.py:267-269`) with mostly German keywords (`kb/compare.py:271-287`), so it has **no discriminating power here** | `check_b_diagnose.txt:829-840, 1388-1400` |
| `compare.py profile` ×5, `bridge app-zero-free app-weil-deligne` | Both profiles have `euler_product: essential`. Bridge: "Komplementär", no shared failure modes. Graph layer is unavailable (index not built) | `check_b_profiles.txt` |
| `grep -rniE "stepanov\|gelfond\|schnirelman\|theta lift" docs kb/graph` | **exit 1, no match**: the KB has no entry for the method's own key ideas | `check_b_kb_grep.txt` |
| `invariants.py` | DH test vector: Euler product NO, FE yes, RH false. Dirichlet-L: Euler yes, FE yes | `check_b_invariants.txt:13-15, 26-30` |
| `counterexample.py all -T 120` | T2 (multiplicativity) separates ζ/DH. DH: a(6)=1.0 vs a(2)a(3)=−0.0807. T3: 4 DH zeros off the line, Re up to 0.8085 | `check_b_counterexample.txt:117-176, 262-291` |
| log-derivative support check (`approach_audit.py`, stdlib) | Coefficients of −f′/f, n ≤ 60. ζ and χ₅: 0 nonzero values at non-prime-powers (von Mangoldt type). **DH: 18**, e.g. c(6)=1.936, c(14)=−2.852 | `check_b_logderiv_support.txt:4-17` |
| grep of cited Lean declarations | All 18 patterns found | `check_b_lean_greps.txt` |

Key-idea sentences (K1–K10) and their sources are listed in `audit/approach_audit.py` (`KEY_IDEAS`) and in `check_b_evidence_index.md`.

## Route, as read from the sources (needed for B1–B4)

1. `riemannHypothesis := New.zeta_zeros_on_line New.grh` (S:Main.lean:5). The half-plane statement `grh` gives the line via the functional equation (S:New/Main.lean:36-37 for L, :57-58 for ζ).
2. `grh` (S:New/Reduction/OneSidedBound.lean:239) lifts χ mod q to modulus 18480q (:263-264). It drops the finitely many Euler factors `1 − χ(p)p^{−s}` (:265-266) and applies the one-sided criterion `LFunction_ne_zero_of_primeRemainder_le` (S:New/Reduction/Zeros/Criterion.lean:37; TI:3511).
3. The criterion bounds `R_q(x)` for the weight `λ(n) = Λ(n)(1 − (n/d))` on n ≡ 1 mod q (S:PrimeError.lean:45). The bound yields a zero-free half-plane by Landau's lemma (S:Criterion.lean:78; S:Lib/Analytic/Landau.lean:17; TI:17260). Landau's lemma needs `λ ≥ 0` (S:PrimeError.lean:76) and the identity "Dirichlet series of λ = log-derivatives of L-functions" (S:PrimeError.lean:263, :281-282; S:Lib/Analytic/EntireLFunction.lean:143-152, which uses Mathlib's `LSeries_twist_vonMangoldt_eq`).
4. The one-sided bound `R(x) ≤ x^{−1/2+ε}` (S:OneSidedBound.lean:200; TI:3314) comes from `star_inequality` (S:MainInequality.lean:87). There, an upper bound (Theorems A, B: theta-lift chains, sizes) meets a lower bound (Theorem C: product formula for a Gram determinant, `covolume_add_index_nonneg`, TI:3874). I:17 states Theorem C as "A twist for each prime: the product formula …". The literature lineage is listed at S:MainInequality.lean:71-75: Gelfond–Schnirelman, Bombieri's Stepanov exposition, function-field RH.
5. The prime sum enters through p-adic divisibility of theta-function jets at primes inert in K = ℚ(√−d) (S:New/Derivatives/Divisibility/Count.lean:11, :39-44; G:46).

## B2: failure-mode matrix

| ID | Name (docs/fehlermodi) | Verdict | Reasoning (one sentence) | Evidence | Status |
|---|---|---|---|---|---|
| F1 | Euler-Blindheit | AVOIDED | The reduction rests on −L′/L = Σχ(n)Λ(n)n^{−s} (a consequence of the Euler product), and DH provably lacks this identity. | S:PrimeError.lean:263, :281-282; S:EntireLFunction.lean:152 (`LSeries_twist_vonMangoldt_eq`); R:121-122 ("switch to Λ"); `check_b_logderiv_support.txt:14-17`; `check_b_counterexample.txt:117-135` | [EVIDENCE] (the separating property is [VERIFIED]; its use on the route was read from the source, not executed) |
| F2 | Zirkuläre Positivität | AVOIDED | The signs used come from λ(n) = Λ(n)(1−(n/d)) ≥ 0 (since 1−(n/d) ∈ [0,2]) and from the product formula for heights, not from an assumed Weil/Li positivity. | S:PrimeError.lean:70-77; S:Criterion.lean:65-74; G:42 (`HeightLe.nonneg_of_one`); I:17; RM:8 (only 3 standard axioms) | [EVIDENCE] |
| F3 | Nicht-kanonischer Operator | NOT ADDRESSED | No Hilbert–Pólya operator with the zeros as spectrum is built; Hecke operators appear only as tools on spaces of forms. | G:21-27 (folder list); I:41 (Hecke operator elementary divisors) | [EVIDENCE] |
| F4 | Fehlende selbstadjungierte Realisierung | NOT ADDRESSED | Same as F3: no spectral realization of the zeros is part of the route. | G:21-27; route steps 1–4 above | [EVIDENCE] |
| F5 | Unerlaubte Vertauschung | AVOIDED | The route never sums over zeros: it uses residues of a Laplace transform and Landau's lemma, and every limit or sum exchange is in kernel-checked Lean. | S:Criterion.lean:43-46, :78; S:Landau.lean:6-9; RM:27-28 | [EVIDENCE] (depends on Check A for the build; build [NOT RUN] here) |
| F6 | Numerische Extrapolation | AVOIDED | The argument is asymptotic (q₀, d fixed, x → ∞) and uses no numerical table of zeros. | G:108; S:OneSidedBound.lean:200-202 (`∀ᶠ y in atTop`) | [EVIDENCE] |
| F7 | Weichheitsbarriere (Voronin) | AVOIDED | It uses global arithmetic rigidity (Euler product via Λ, Hecke characters of CM fields, inert primes), which a Hurwitz ζ with transcendental parameter does not have. | S:PrimeError.lean:281-282; S:Count.lean:39-44; F7 escape docs/fehlermodi/F7_soft-function-theory.md:28 | [EVIDENCE] |
| F8 | Paritätsbarriere | AVOIDED | The object is a one-sided bound on a Λ-weighted sum (not μ), proved by an automorphic/spectral input (theta lifts), which is the escape the KB names. | S:PrimeSums.lean:13-14; R:28-32; G:23; docs/fehlermodi/F8_parity-barrier.md:28 | [EVIDENCE] |
| F9 | Konvergenz-/Grenzübergangslücke | AVOIDED | The finite-scale inequality is turned into one eventual bound x^{−1/2+ε} valid for all large x, and the error budget is explicit in the scales. | S:OneSidedBound.lean:200-235; S:MainInequality.lean:57-67; docs/fehlermodi/F9_truncation-limit-gap.md:28 | [EVIDENCE] |
| F10 | Fehlende Geometrie über Spec(ℤ) | AVOIDED | The function-field analogy used is Stepanov's multiplicity method, replaced over ℤ by chains of theta lifts and Arakelov-type heights, not Weil's surface C×C, so no surface/Frobenius/polarization over Spec ℤ is required. The KB escape (cohomology over Spec ℤ) is not met literally, though. | R:24-27; R:101-106; S:MainInequality.lean:71-75; I:33-34 (Gaudron, Bost); docs/fehlermodi/F10_analogy-transfer-gap.md:24-28 | [UNCLEAR] |
| F11 | Äquivalenz-Falle | AVOIDED | The one-sided prime-sum criterion is GRH-strength, but its new side is attacked by size-vs-divisibility (Gelfond–Schnirelman/Stepanov type) and theta lifts, methods not applicable to ζ directly, which is the KB's escape. | S:Criterion.lean:20-26; S:MainInequality.lean:71-75; docs/fehlermodi/F11_criterion-restates.md:28 | [EVIDENCE] |
| F12 | Ineffektive/nicht gleichmäßige Konstanten | NOT ADDRESSED | Constants are left ineffective (filters `∀ᶠ`, `choose`/`epsilon`, an existential choice of d), and the qualitative claim, handled per fixed modulus, does not need uniformity in q. | G:108, G:136; S:Lib/Analytic/QuadraticTwist.lean:29-31; S:OneSidedBound.lean:240-241 | [EVIDENCE] |
| F13 | Anteils-Decke (Mollifier) | AVOIDED | Not a mollifier/proportion method: the output excludes all zeros in Re s > 1/2. | TI:3315 (`grh`); S:Main.lean:13; docs/fehlermodi/F13_error-term-ceiling.md:28 | [EVIDENCE] |
| F14 | Zirkularität der Modellannahme | NOT ADDRESSED | No random-matrix or probabilistic model is used. | G:21-28 (folder list); R:111-181 (timeline) | [EVIDENCE] |
| F15 | Nicht-Verifizierbarkeit | AVOIDED | A complete, public, machine-checkable Lean artifact exists (the KB's escape), although no human-readable proof text exists yet. | RM:27-28; docs/fehlermodi/F15_verification-collapse.md:28; R:41-45, R:68-72; `audit/sources/external/toledo_audit.txt:13` (Comparator gave no verdict) | [EVIDENCE] (machine check itself: Check A; [NOT RUN] here) |

**Counts: AVOIDED 11 (F1, F2, F5, F6, F7, F8, F9, F10, F11, F13, F15) · HIT 0 · NOT ADDRESSED 4 (F3, F4, F12, F14).** F10 is AVOIDED with status [UNCLEAR].

## B1: closest approach

`compare.py` has no similarity ranking, and `diagnose` triggers nothing method-specific (`check_b_diagnose.txt`), so this is a reading, not a tool verdict [EVIDENCE]. **By its output form, the sketch is closest to `app-zero-free` (doc-12, "Nullstellenfreie Regionen")**. The final step is a zero-free half-plane obtained from an Euler-product/log-derivative prime sum (route steps 2–3; `check_b_profiles.txt:4-16`: analytic, euler_product essential; docs/78_approach_comparison_matrix.md:50, with doc-18 and doc-72 rows at :42, :47). Its blocker F13 does not apply, because the region is the full half-plane.

**By its engine, it is closest to `app-weil-deligne` (doc-18)**, in the Stepanov variant rather than Weil's intersection theory (R:24-27; S:MainInequality.lean:71-75 cites Bombieri's Stepanov exposition and function-field RH). It is combined with Arakelov heights and slopes (`app-arakelov`, doc-72; R:166 "Bost slope inequality"; I:33-34) and theta lifts on unitary groups (closest KB node `app-langlands`, doc-70). `bridge app-zero-free app-weil-deligne` reports "complementary, no shared failure modes" (`check_b_profiles.txt:210-233`).

**KB gap [VERIFIED]:** the KB has no entry for Stepanov / Gelfond–Schnirelman / theta-lift methods (`check_b_kb_grep.txt`, exit 1). None of the 45 profiles fits fully.

## B3: does it prove too much (Davenport–Heilbronn)?

No: as structured, the argument does not apply to DH.

The step that uses something DH lacks is the reduction lemma `LSeries_lambdaKResidueClass_eq_add_logDerivMean` (S:PrimeError.lean:263; TI:3404). It writes the Dirichlet series of the Λ-weighted prime sum as a combination of L′/L. It does so via `LSeriesHasSum_mul_vonMangoldt` (S:PrimeError.lean:281-282 → S:EntireLFunction.lean:143-152, Mathlib `LSeries_twist_vonMangoldt_eq`), i.e. −L′/L = Σχ(n)Λ(n)n^{−s}. That identity is equivalent to the coefficients of −L′/L being supported on prime powers, which follows from the Euler product.

- [VERIFIED] For DH, the coefficients of −f′/f are **not** supported on prime powers: 18 nonzero values at non-prime-powers up to 60, e.g. c(6)=1.936 and c(14)=−2.852. For ζ and the real character mod 5 there are 0 (`check_b_logderiv_support.txt:4-17`).
- DH coefficients also fail multiplicativity (`check_b_counterexample.txt:117-135`), and DH has zeros off the line (`:140-176`).
- So for DH, no prime sum with nonnegative weights has its zeros as poles. Landau's lemma needs both that link and the nonnegativity `lambdaKResidueClass_nonneg` (S:PrimeError.lean:76; S:Criterion.lean:66-78), so it cannot be applied. That is the F1 escape (docs/fehlermodi/F1_no-euler-product.md:28; docs/59:86-90 Ⓑ; docs/60:50-52).

Further arithmetic inputs DH lacks:
- the step from modulus q to 18480q drops Euler factors (S:OneSidedBound.lean:265-266);
- the prime sum's terms come from p-adic valuations at primes inert in ℚ(√−d) (S:Count.lean:39-44).

Other over-proof tests (`check_b_invariants.txt:50-91`): the claimed output is exactly GRH for Dirichlet L. No stronger statement (|M(x)| < √x, π(x) < Li(x), Λ_dBN < 0) appears among the five theorems (RM:15-20). Test 11 ("better than Vinogradov–Korobov") is triggered trivially, because the claim is GRH itself. Epstein zeta also lacks an Euler product (`check_b_invariants.txt:22`), so the same separation applies. [EVIDENCE]

Limit: whether the deep part (Theorems A–C) would by itself "prove too much" is not checked. It is not needed for B3, because one Euler-product step on the route is enough to block DH. [NOT RUN] (Theorems A–C were not analysed in depth)

## B4: consistency of the Dirichlet generalization

Dirichlet L-functions have exactly the properties the route uses: Euler product yes, functional equation yes (`check_b_invariants.txt:26-30`; docs/59:46). The properties used are:

- (i) −L′/L = ΣχΛ n^{−s} for every χ mod q (Euler product; S:PrimeError.lean:281-282);
- (ii) orthogonality of characters mod q, to isolate n ≡ 1 mod q (S:PrimeError.lean:267);
- (iii) closure under quadratic twist χ·(·/d), with a non-principal twist (S:EntireLFunction.lean:15-16; S:Criterion.lean:52-55);
- (iv) L(s,χ) ≠ 0 on Re s ≥ 1 (Mathlib `LFunction_ne_zero_of_one_le_re`, S:EntireLFunction.lean:153; S:OneSidedBound.lean:245);
- (v) finite Euler factors when changing the level (S:OneSidedBound.lean:265-266);
- (vi) the functional equation, used only in the last step, half-plane → line, also for non-primitive χ (S:New/Main.lean:36-37; S:Lib/Analytic/ZeroSymmetry.lean:6-8).

ζ is the case of the character mod 1 (S:New/Main.lean:60-62), so the generalization is internally consistent [EVIDENCE].

Scope [EVIDENCE]: the claim covers Dirichlet L-functions only (all moduli, all characters, primitive or not; RM:8, RM:21-22). The statements say nothing about zeros with Re s ≤ 0 for L (RM:22). There is no claim for Dedekind zeta or automorphic L-functions (`audit/sources/external/rubinstein_verification.txt:197-198`; `toledo_audit.txt:267`). Alpöge's remark says the method "easily extends" to GRH and hopes for ERH "with more time" (R:6-8). That broader claim is not formalized.

## Criteria not decided

- F10 verdict status [UNCLEAR]: the route avoids the need for a base surface, but the KB's literal escape condition is not met.
- Proxy validity [UNCLEAR]: all Lean-structural evidence is from Sernau's edition, not Alpöge's original.
- B3 for the deep part (Theorems A–C) [NOT RUN].
- `compare.py diagnose` gave no usable classification (keyword heuristic). B1 is therefore a reading [EVIDENCE].

## Errata after review (orchestrator, 2026-12-05)

Added after the blind review (`audit/review.md`). Verdicts unchanged; these correct evidence citations only.

1. The intro sentence "Every `S:` line cited here was re-found by `check_b_lean_greps.txt` or appears in `grh_theorem_index.txt`" is **not true** for several docstring/comment ranges (e.g. `Criterion.lean:20-26`, `:43-46`, `PrimeError.lean:267`, `MainInequality.lean:71-75`, `OneSidedBound.lean:240-241`, `:265-266`). The reviewer confirmed their content by reading the source at 72fead10, but their provenance is a manual read, not a grep record.
2. F12: `OneSidedBound.lean:240-241` is a comment about the choice of modulus and β; it is not evidence of ineffective constants. The remaining F12 evidence (G:108, G:136, `QuadraticTwist.lean:29-31`) stands.
3. F2: `RM:8` (the axiom list) says nothing about where the sign comes from; disregard it as F2 evidence.
4. Citations into `docs/59` and `docs/78` refer to the German versions at commit `3fffcbd`. Those files were translated afterwards; read them with `git show 3fffcbd:docs/<file>`.
5. Reviewer disagreement on F14 (reviewer: AVOIDED, since F14's escape condition is met): see `audit/review.md`. Not changed here; reported as a disagreement.
