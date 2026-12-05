"""Check A spot checks (own, cheap). No build, no kernel replay.

1. Statement spot check: extract Mathlib's `RiemannHypothesis` definition and the
   challenge file's main theorem plus its local `def`s, and compare them literally.
2. Gap scan: count sorry/admit/axiom/native_decide/implemented_by/opaque in a Lean tree.

Usage:
  python3 -I audit/statement_check.py MATHLIB_RIEMANNZETA.lean MAIN.lean STATEMENTS.lean LEAN_DIR [LEAN_DIR...]
Writes audit/results/statement_check.json and prints a readable summary.
"""
import json
import pathlib
import re
import sys

KEYWORDS = ["sorry", "admit", "axiom", "native_decide", "implemented_by", "opaque"]


def strip_comments(src: str) -> str:
    """Blank out Lean comments (nested /- -/ blocks and -- lines), keeping line numbers."""
    out, i, depth, n = [], 0, 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            depth += 1
            out.append("  ")
            i += 2
        elif depth and src.startswith("-/", i):
            depth -= 1
            out.append("  ")
            i += 2
        elif depth:
            out.append("\n" if src[i] == "\n" else " ")
            i += 1
        elif src.startswith("--", i):
            j = src.find("\n", i)
            j = n if j == -1 else j
            out.append(" " * (j - i))
            i = j
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def extract_def(src: str, name: str) -> str | None:
    m = re.search(rf"^def {re.escape(name)}\b.*?(?=^\S|\Z)", src, re.S | re.M)
    return m.group(0).strip() if m else None


def statement_check(mathlib: str, main: str, statements: str) -> dict:
    rh = extract_def(mathlib, "RiemannHypothesis")
    thm = re.search(r"^theorem riemannHypothesis\b.*$", main, re.M)
    local_defs = re.findall(r"^def (\S+)", statements, re.M)
    imports = re.findall(r"^import (\S+)", statements, re.M)
    thm_type = re.search(r":\s*(\S+)\s*:=", thm.group(0)).group(1) if thm else None
    return {
        "mathlib_RiemannHypothesis": rh,
        "main_theorem": thm.group(0) if thm else None,
        "main_theorem_type": thm_type,
        "statements_imports": imports,
        "statements_local_defs": local_defs,
        "RiemannHypothesis_redefined_locally": "RiemannHypothesis" in local_defs,
        "literal_match": thm_type == "RiemannHypothesis" and "RiemannHypothesis" not in local_defs,
    }


def gap_scan(roots: list[pathlib.Path]) -> dict:
    result = {}
    for root in roots:
        files = sorted(root.rglob("*.lean"))
        counts = {k: 0 for k in KEYWORDS}
        hits = []
        for f in files:
            lines = strip_comments(f.read_text(errors="replace")).splitlines()
            for no, line in enumerate(lines, 1):
                for k in KEYWORDS:
                    if re.search(rf"(?<![\w.']){k}(?![\w'])", line):
                        counts[k] += 1
                        hits.append({"file": str(f.relative_to(root.parent)), "line": no,
                                     "keyword": k, "text": line.strip()[:200]})
        result[root.name] = {"lean_files": len(files), "counts": counts, "hits": hits}
    return result


def main() -> None:
    mathlib, main_lean, statements, *dirs = sys.argv[1:]
    read = lambda p: pathlib.Path(p).read_text()
    out = {
        "statement_check": statement_check(read(mathlib), read(main_lean), read(statements)),
        "gap_scan": gap_scan([pathlib.Path(d) for d in dirs]),
    }
    dest = pathlib.Path(__file__).parent / "results" / "statement_check.json"
    dest.write_text(json.dumps(out, indent=2, ensure_ascii=False))
    s = out["statement_check"]
    print("Mathlib definition:\n" + (s["mathlib_RiemannHypothesis"] or "NOT FOUND"))
    print("\nChallenge main theorem:\n" + (s["main_theorem"] or "NOT FOUND"))
    print(f"\nLocal defs in Statements.lean: {s['statements_local_defs']}")
    print(f"Literal match: {s['literal_match']}")
    for name, g in out["gap_scan"].items():
        print(f"\n{name}: {g['lean_files']} files, counts {g['counts']}")
        for h in g["hits"][:20]:
            print(f"  {h['file']}:{h['line']} [{h['keyword']}] {h['text']}")
    print(f"\nwrote {dest}")


if __name__ == "__main__":
    main()
