---
name: verify-result
description: "Verify consequential claims or deliverables against applicable requirements using appropriate evidence, reproduction, tests, counterexamples, or structured review. Use when substantive validation, uncertainty, risk, or completion claims warrant more than routine checks."
---

# Verify Result

## Set the verification target

Identify the current applicable requirements, acceptance criteria, consequential claims, and material risks. Separate requirement satisfaction, factual or behavioral correctness, and structural or long-term quality where relevant.

Choose evidence suited to the target:
- Factual claims: inspect reliable and relevant sources, currency, and corroboration when needed.
- Calculations and analysis: check inputs and assumptions, reproduce or independently calculate material results.
- Software behavior: use appropriate tests, reproduction, static checks, or integration checks.
- Arguments and qualitative work: examine premises, counterexamples, competing explanations, consistency, and explicit evaluation criteria. Use human judgment where necessary.

## Perform the checks

Inspect or execute the available checks rather than treating a plan, assertion, or previous success as fresh evidence. Test important boundaries and negative cases proportionate to risk. Keep a reviewable record of material findings and distinguish confirmed, failed, uncertain, and untested conditions.

If a check fails, identify the likely cause. If remediation is within the requested and authorized scope, correct where appropriate and rerun relevant checks. If the task is limited to review or verification, report findings and proposed corrections without modifying the deliverable. Do not silently redefine the criteria or suppress failures. An inability to verify is neither proof of failure nor proof of success.

## Report and stop

State the conclusion supported by the evidence, the actual sources or checks, material failures, and remaining uncertainty. Do not imply a check proves more than it measures, or conflate functional correctness with maintainability.

Stop when verification is sufficient for the stakes, or additional checks are blocked or unlikely to justify their cost. Escalate unresolved consequential issues rather than claiming complete verification.
