#!/usr/bin/env python3
"""Check B (approach audit): classify the method of Alpöge's RH/GRH proof against the KB.

Runs, and saves raw output to audit/results/check_b_*.txt:
  (a) kb/compare.py diagnose on fixed key-idea sentences quoted from the remark and from the
      docstrings of Sernau's readable edition (commit 72fead10), plus profile/bridge/modes;
  (b) kb/invariants.py and kb/counterexample.py (Davenport-Heilbronn oracle);
  (c) a stdlib check: are the coefficients of -f'/f supported on prime powers (von Mangoldt
      type) for zeta, a real Dirichlet character mod 5, and Davenport-Heilbronn?
  (d) grep of the cited Lean declarations in the Sernau tree (read only, nothing executed);
  (e) grep of the KB for the method's own keywords (Stepanov, Gelfond-Schnirelman, theta lift).

Usage: python3 audit/approach_audit.py [--src <path to grh/src>]
"""
import argparse
import math
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "audit", "results")
DEFAULT_SRC = "/private/tmp/claude-501/s/919317557904/scratchpad/ext/grh-lean/grh/src"

# Key-idea sentences, quoted verbatim (whitespace normalised), with their source.
KEY_IDEAS = [
    ("K1", "audit/sources/primary/alpoge_remark.txt:24-27",
     "In Stepanov's argument resolving Riemann over function fields one uses a divisor involving "
     "multiplicity. This argument is a descendant of Stepanov's, but multiplicity is hard to find "
     "over the integers, corresponding to something like differentiating whole numbers."),
    ("K2", "audit/sources/primary/alpoge_remark.txt:28-32",
     "The simple, new, Fourier-analytic ideas in the toy setting led us to examine chaining theta "
     "lifts if we were to have the same tricks recur but work in a natively automorphic manner. "
     "The line: for the von Mangoldt sum of length X, Claude's suggested length of chain of theta "
     "lifts, in view of each mimicking multiplicity, was sqrt X."),
    ("K3", "audit/sources/primary/alpoge_remark.txt:121-122",
     "definitively switch to Λ aka sum_{n<=X} Λ(n)·(X/n − 1)_+ − X log X + (1 + γ)·X; "
     "Guinand-Weil had the sign"),
    ("K4", "audit/sources/primary/alpoge_remark.txt:154-157",
     "Iterated theta lifts U(X0) → U(X1) → ··· → U(Xm) between totally definite unitary groups, "
     "π ↦ π ⊞ µj[t], wins multiplicity m. Time to take m like sqrt X"),
    ("K5", "audit/sources/primary/alpoge_remark.txt:166",
     "Bost slope inequality."),
    ("K6", "grh/src/New/Reduction/Zeros/Criterion.lean:8-10 @72fead10",
     "an eventual upper bound R_q(x) ≤ x^(β-1) for the remainder of a sum over prime powers ≡ 1 "
     "mod q with weights depending on a prime d, for all d of a suitable class, excludes zeros "
     "s ≠ 1 of the L(s, ψ), ψ mod q, in re s > β."),
    ("K7", "grh/src/New/Reduction/MainInequality.lean:7-16 @72fead10",
     "One covolume, corrected by an index, is bounded from both sides. ... mainAmount ≤ (V + 2 δ) "
     "/ dim ≤ mainAmount - (n / dim) m rem, where the lower bound is Theorem C. The main amount "
     "cancels."),
    ("K8", "grh/src/New/Reduction/MainInequality.lean:71-75 @72fead10",
     "Earlier bounds for sums over primes by size against divisibility: Pritsker, The "
     "Gelfond–Schnirelman method in prime number theory, 2005; Granville–Stark ...; Bombieri, "
     "Counting points on curves over finite fields ...; van Frankenhuijsen, The Riemann "
     "hypothesis for function fields over a finite field, 2008."),
    ("K9", "grh/src/New/Reduction/PrimeSums.lean:13-14 @72fead10",
     "lambdaKResidueClass d q n is Λ_K(n) = Λ(n) (1 - chiK d n) if n ≡ 1 modulo q, and 0 "
     "otherwise; Λ is the von Mangoldt function and chiK d is the Legendre symbol (·/d)."),
    ("K10", "audit/sources/sernau_72fead10/grh_INDEX.md:17",
     "A twist for each prime: the product formula for a Gram determinant, with sizes read "
     "untwisted and valuations twisted."),
]

# Lean declarations / docstrings cited in check_b.md: (label, relative path, grep pattern)
LEAN_GREPS = [
    ("criterion", "New/Reduction/Zeros/Criterion.lean", "theorem New.LFunction_ne_zero_of_primeRemainder_le"),
    ("landau_use", "New/Reduction/Zeros/Criterion.lean", "h_polar.landau"),
    ("lambda_def", "New/Reduction/Zeros/PrimeError.lean", "def lambdaKResidueClass"),
    ("lambda_nonneg", "New/Reduction/Zeros/PrimeError.lean", "lemma lambdaKResidueClass_nonneg "),
    ("lseries_logderiv", "New/Reduction/Zeros/PrimeError.lean", "lemma LSeries_lambdaKResidueClass_eq_add_logDerivMean"),
    ("vonMangoldt_use", "New/Reduction/Zeros/PrimeError.lean", "LSeriesHasSum_mul_vonMangoldt"),
    ("mathlib_vonMangoldt", "Lib/Analytic/EntireLFunction.lean", "LSeries_twist_vonMangoldt_eq"),
    ("mathlib_nonvanish_re1", "Lib/Analytic/EntireLFunction.lean", "LFunction_ne_zero_of_one_le_re"),
    ("landau_lemma", "Lib/Analytic/Landau.lean", "New.IsPolar.landau"),
    ("quadtwist_choice", "Lib/Analytic/QuadraticTwist.lean", "exists_entireL_quadTwist_ne_zero"),
    ("onesided", "New/Reduction/OneSidedBound.lean", "theorem eventually_primeRemainder_le_rpow"),
    ("grh", "New/Reduction/OneSidedBound.lean", "theorem grh"),
    ("star", "New/Reduction/MainInequality.lean", "star_inequality"),
    ("fe_dirichlet", "New/Main.lean", "gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero"),
    ("fe_zeta", "New/Main.lean", "completedRiemannZeta_one_sub"),
    ("main_rh", "Main.lean", "theorem riemannHypothesis"),
    ("divisibility_count", "New/Derivatives/Divisibility/Count.lean", "Parameters.norm_jet_minorProd_le_of_hasNormalForm"),
    ("inert_primes", "New/Derivatives/Divisibility/Count.lean", "odd numbers if `p` is inert"),
]


def run(cmd):
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    shown = ["python3" if c == sys.executable else c for c in cmd]
    return f"$ {' '.join(shown)}\n[exit {p.returncode}]\n{p.stdout}{p.stderr}"


def save(name, text):
    path = os.path.join(OUT, f"check_b_{name}.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {os.path.relpath(path, ROOT)}")


# ---------------------------------------------------------------- (c) log-derivative support
def dirichlet_inverse(a, n_max):
    b = [0.0] * (n_max + 1)
    b[1] = 1.0 / a[1]
    for n in range(2, n_max + 1):
        s = sum(a[n // d] * b[d] for d in range(1, n) if n % d == 0)
        b[n] = -s / a[1]
    return b


def neg_logderiv_coeffs(a, n_max):
    """Coefficients c(n) of -f'/f = (a·log) * a^{-1} for f = sum a(n) n^-s, a(1) != 0."""
    b = dirichlet_inverse(a, n_max)
    c = [0.0] * (n_max + 1)
    for n in range(1, n_max + 1):
        c[n] = sum(a[d] * math.log(d) * b[n // d] for d in range(1, n + 1) if n % d == 0)
    return c


def is_prime_power(n):
    if n < 2:
        return False
    p = next(q for q in range(2, n + 1) if n % q == 0)
    while n % p == 0:
        n //= p
    return n == 1


def logderiv_support(n_max=60):
    tau = (math.sqrt(10 - 2 * math.sqrt(5)) - 2) / (math.sqrt(5) - 1)  # as in kb/counterexample.py
    funcs = {
        "zeta": [0.0] + [1.0] * n_max,
        "chi5 (Legendre mod 5)": [0.0] + [[0, 1, -1, -1, 1][n % 5] for n in range(1, n_max + 1)],
        "davenport_heilbronn": [0.0] + [[0, 1, tau, -tau, -1][n % 5] for n in range(1, n_max + 1)],
    }
    lines = [f"Coefficients c(n) of -f'/f, n <= {n_max}. Von Mangoldt type means c(n) = 0 unless n is a "
             "prime power (true when a(n) is completely multiplicative, i.e. Euler product).",
             f"tau = {tau:.10f}", ""]
    for name, a in funcs.items():
        c = neg_logderiv_coeffs(a, n_max)
        off = [(n, c[n]) for n in range(2, n_max + 1) if not is_prime_power(n) and abs(c[n]) > 1e-9]
        lines.append(f"[{name}] nonzero c(n) at non-prime-powers: {len(off)}")
        lines.append("  first: " + ", ".join(f"c({n})={v:.6f}" for n, v in off[:8]))
        lines.append("  c(2..12): " + ", ".join(f"{c[n]:.4f}" for n in range(2, 13)))
        lines.append(f"  VON_MANGOLDT_TYPE={'yes' if not off else 'no'}")
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------- (d) Lean greps
def lean_greps(src):
    if not os.path.isdir(src):
        return f"[NOT RUN] source tree not found: {src}\n"
    lines = [f"Source tree: {src} (Sernau grh @72fead10; read only, nothing executed)", ""]
    for label, rel, pat in LEAN_GREPS:
        path = os.path.join(src, rel)
        hits = []
        try:
            with open(path, encoding="utf-8") as fh:
                for i, line in enumerate(fh, 1):
                    if pat in line:
                        hits.append(f"grh/src/{rel}:{i}: {line.rstrip()}")
        except OSError as e:
            hits.append(f"ERROR {e}")
        lines.append(f"[{label}] pattern={pat!r}")
        lines.extend("  " + h for h in (hits or ["NO MATCH"]))
        lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=DEFAULT_SRC)
    ap.add_argument("-T", default="120")
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    py = sys.executable

    out = []
    for kid, src, text in KEY_IDEAS:
        out.append(f"### {kid}  source: {src}\n")
        out.append(run([py, "kb/compare.py", "diagnose", text]))
    combined = " ".join(t for _, _, t in KEY_IDEAS)
    out.append("### ALL (K1-K10 concatenated)\n")
    out.append(run([py, "kb/compare.py", "diagnose", combined]))
    save("diagnose", "\n".join(out))

    out = [run([py, "kb/compare.py", "profile", k])
           for k in ("app-zero-free", "app-weil-deligne", "app-arakelov", "app-langlands", "app-mertens-riesz")]
    out.append(run([py, "kb/compare.py", "bridge", "app-zero-free", "app-weil-deligne"]))
    save("profiles", "\n".join(out))
    save("modes", run([py, "kb/compare.py", "modes"]))

    save("invariants", run([py, "kb/invariants.py"]))
    save("invariants_json", run([py, "kb/invariants.py", "--json"]))
    save("counterexample", run([py, "kb/counterexample.py", "all", "-T", args.T]))
    save("logderiv_support", logderiv_support())
    save("lean_greps", lean_greps(args.src))
    save("kb_grep", run(["grep", "-rniE", "stepanov|gelfond|schnirelman|theta lift|theta-lift",
                         "docs", "kb/graph"]))


if __name__ == "__main__":
    main()
