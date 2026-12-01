---
name: decompose-work
description: "Break complex work into manageable units with dependencies, boundaries, relevant context, and verification criteria. Use when complexity, context limits, coordination, delegation, or independent verification warrants decomposition."
---

# Decompose Work

## Plan the work

- Establish the overall outcome, applicable requirements, constraints, priorities, and integration criteria. Inspect the existing work before deciding where to split it.
- Identify deliverable-oriented units with coherent responsibilities and bounded context. Prefer independently reviewable increments; do not split tightly coupled changes merely to increase the task count.
- For each necessary unit, specify its outcome, inputs, dependencies, relevant context, authorized scope, and completion evidence. Record this only at the level of detail that helps execution.
- Identify sequencing constraints, shared interfaces, conflicting changes, and integration risks. Resolve consequential boundary decisions before work that depends on them.

## Coordinate and integrate

Match the extent of planning and execution to the user's request. For a planning-only request, provide the plan and material uncertainties without initiating implementation or delegating implementation work. When execution is requested or already authorized, execute directly or delegate as capabilities and authorization permit. Parallelize only sufficiently independent work; isolate mutable state or coordinate shared changes where necessary. Do not grant additional access or assume unavailable agents, tools, or execution capacity.

Track completed, blocked, and remaining work when useful. If discoveries invalidate the decomposition, adjust affected units while preserving the overall requirements. Surface decisions that change scope or authority.

Integrate outputs in dependency order, resolve conflicts, and check the combined result against the overall goal. Local success alone does not establish system-level success. Report incomplete units and verification limits.

Stop decomposing when units are manageable and checkable enough for the task. Prefer direct execution when planning or coordination would cost more than it saves.
