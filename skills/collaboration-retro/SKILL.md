---
name: collaboration-retro
description: "Analyze significant failures, recurring problems, or meaningful improvement opportunities in AI-assisted work. Use to identify causes and choose proportionate improvements to requirements, context, methods, instructions, tools, verification, or execution environment."
---

# Collaboration Retrospective

## Understand the event

Establish the intended outcome, actual result, and material discrepancy using available evidence. Identify the concrete impact and separate observed facts from hypotheses. Do not assume a failure occurred just because a different approach exists.

Consider possible causes across requirement interpretation, missing or stale context, method selection, instructions, model or tool capability, feedback and tests, authority boundaries, and environmental constraints. Distinguish a recurring mechanism from an isolated error; acknowledge uncertainty rather than inventing a root cause.

## Choose improvements

- Separate correction of the current result from prevention of future failures.
- Compare targeted changes to context, instructions, methods, task decomposition, tools, validation, permissions, or human involvement. Choose the intervention that addresses the supported cause with the least justified overhead.
- Prefer enforceable checks or permission controls over adding prose when a rule can be reliably enforced. Avoid accumulating instructions for every isolated mistake.
- Identify the expected improvement, costs and tradeoffs, and a feasible way to check effectiveness in a comparable task. Include retaining the current approach when warranted.

## Follow through within authority

Report material findings, recommended changes, and evidence limits. Treat recommendations as proposals unless execution is authorized; do not modify global instructions, saved state, tools, permissions, or unrelated projects without authorization. When an authorized improvement is made, verify what changed and assess effectiveness when evidence becomes available.

Stop when significant causes and proportionate next actions are clear enough, or further investigation offers little benefit. Do not require a routine retrospective, persistent log, or new rule for every task.
