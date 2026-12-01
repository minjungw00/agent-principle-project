---
name: refactor
description: "Improve internal software structure while preserving observable behavior. Use for justified structural problems such as unnecessary coupling, complex interfaces, or costly changes; distinguish refactoring from behavior changes."
---

# Refactor

## Assess before changing

- Identify the concrete structural problem and the expected maintenance or comprehension benefit. Inspect the affected boundaries, dependencies, callers, and project conventions.
- Define the behavior to preserve, including public contracts, relevant outputs, side effects, and compatibility expectations. Examine existing tests and run a relevant baseline where feasible; add characterization coverage when useful.
- Choose a bounded change that reduces complexity or change cost. Prefer simpler interfaces, coherent responsibilities, localized dependencies, and clearer navigation over abstraction for its own sake.

## Make and check the change

Work in reviewable increments within the authorized scope. Preserve behavior, existing user work, and applicable conventions. Keep actual feature or bug changes distinct from structural changes; obtain a decision when the desired contract is uncertain.

Use relevant tests, static checks, and inspection after meaningful changes. Compare the new structure against the specific problem and account for tradeoffs such as a more complex interface or wider coupling. Do not alter checks simply to hide a regression.

If verification is insufficient for a risky change, narrow the change, strengthen evidence, or report the limitation before proceeding further. Do not claim behavior preservation beyond the evidence.

## Completion

Stop when the targeted structural improvement is achieved or the additional benefit no longer justifies the cost and risk. Report the improvement, actual verification results, and remaining limitations. Avoid unrelated cleanup; identify separate opportunities without treating them as approved work.
