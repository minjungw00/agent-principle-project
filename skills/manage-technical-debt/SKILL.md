---
name: manage-technical-debt
description: "Identify and prioritize technical debt by comparing present remediation costs with future change costs and risk. Use for architecture or maintenance reviews, recurring friction, and decisions about whether to address or defer debt."
---

# Manage Technical Debt

## Diagnose the debt

Inspect evidence from code, tests, dependencies, change history, or actual maintenance friction as available. Describe the specific structural or operational condition, affected work, and how it increases future cost or risk. Distinguish technical debt from ordinary imperfections, a legitimate tradeoff, missing features, and urgent defects.

Identify which estimates are measured and which are uncertain. Consider coupling, change frequency, interface complexity, navigation, regression risk, and operational consequences where relevant.

## Compare responses

- Compare leaving the debt in place, mitigating its effects, incremental improvement, and larger remediation when plausible.
- Estimate the relative costs, benefits, dependencies, reversibility, and risks. Avoid invented precision when evidence is limited.
- Prioritize by actual impact on planned or recurring work, rather than aesthetic preferences or the number of issues found. Include the cost of delaying necessary work.
- Recommend an appropriate trigger or review point for deferred debt when useful. Explain the main tradeoffs and the reasons for the priority.

## Act within scope

A debt review is not authorization for broad cleanup. Respect existing priorities and obtain judgment for consequential scope or cost changes. If remediation is authorized, choose a bounded change, verify the relevant behavior and structural outcome, and keep separate behavior changes explicit.

Conclude when the important debt and a defensible treatment or deferral decision are clear enough. Do not insist on eliminating all debt or maintaining a backlog for a one-off review.
