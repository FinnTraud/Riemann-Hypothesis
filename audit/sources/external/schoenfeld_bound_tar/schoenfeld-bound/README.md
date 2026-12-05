# Schoenfeld's bound for ψ, from a Lean proof of the Riemann hypothesis

This small Lake project combines two repositories, each at a pinned commit and unmodified, on Lean v4.35.0 and
Mathlib `56a00585`:

- `riemannHypothesis : RiemannHypothesis`, from the compact edition of
  [lsernau/grh-lean](https://github.com/lsernau/grh-lean) at commit `72fead102f663d5c7a407964a13dc0cf9d977207`
  (directory `grh-compact`);
- the equivalence of Schoenfeld's bound with `RiemannHypothesis`, from
  [AndrewVSutherland/schoenfeld-rh-lean](https://github.com/AndrewVSutherland/schoenfeld-rh-lean) at commit
  `0e52d7b1a83fb548f6395546828a923a2e3d9627`.

`BoundChallenge.lean` imports only Mathlib and states

```lean
theorem schoenfeld_strict_bound :
    ∀ x : ℝ, 73.2 ≤ x → |Chebyshev.psi x - x| < Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi)
```

`BoundSolution.lean` proves it in one line. `comparator.json` permits only the axioms `propext`, `Quot.sound` and
`Classical.choice`.

## Running it

```sh
./setup.sh          # clones both repositories at the pinned commits and fetches the Mathlib cache
ulimit -s unlimited
PATH="$(dirname "$(elan which lean)"):$PATH" lake comparator --paranoid
```

`setup.sh` puts both repositories under `.lake/packages/`. They are declared there, and not as paths outside this
directory, because `lake comparator` builds inside a sandbox in which only the project's own `.lake` directory is
writable.

The run compiles grh-compact (about 9,850 modules) and schoenfeld-rh-lean from source, so it costs about as much as
`lake comparator --paranoid` on grh-compact alone: on a 16-core desktop about half an hour for the build and about
two more hours for the checkers. Without `--paranoid` only Lean's kernel and nanoda are run.
