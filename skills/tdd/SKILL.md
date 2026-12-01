---
name: tdd
description: "Use test-driven development for testable software behavior changes or bug fixes: demonstrate a failing test, make it pass, then refactor while preserving behavior. Use when meaningful automated tests can express the required behavior."
---

# Test-Driven Development

## Establish a behavior increment

Identify the observable behavior, relevant edge cases, and applicable test conventions. Inspect the implementation and existing tests; run a relevant baseline when feasible. Choose a small behavior increment that delivers meaningful progress. Use tests at a boundary that observes the contract rather than incidental implementation details.

## Red, green, refactor

1. Write or adapt a test that expresses the intended behavior. Run it before implementing the change. Confirm that it fails for the expected behavioral reason rather than a broken fixture, unrelated defect, or environment error.
2. Implement the smallest coherent change that satisfies that behavior. Rerun the test and relevant existing checks. Diagnose failures rather than bypassing them.
3. With tests passing, improve structure where useful without changing the observable behavior. Run the relevant checks again. Repeat the cycle for additional behavior increments as warranted.

Use a regression test that reproduces a reported defect when feasible. Do not weaken meaningful assertions, skip failures, hard-code test-specific answers, or expand scope to make a suite pass. Change tests for legitimate contract changes only when supported by the requirements.

## Completion and limits

Check the complete required behavior, appropriate edge cases, and relevant regressions. Report the actual checks and their outcomes, including baseline failures and checks that could not run. A final passing suite does not demonstrate that the red step occurred or that every requirement is met.

If a meaningful test cannot be written or executed, explain the limitation and choose suitable alternative verification rather than claiming TDD was performed. Do not impose TDD on unrelated or unsuitable work.
