---
name: independent-review
description: Request a fresh agent’s evidence-based review of a plan, implementation, design decision, or research result against its original objective.
---

Keep standalone reviews read-only. For an implementation request, only the primary agent may make authorized changes.

## Arrange a fresh review

Prefer T3 Code delegation when host routing permits. Check the available tools and orchestration rules. For `delegate_task`, inspect `orchestrator_capabilities` before first use and send a self-contained review brief. For native Codex subagents, disable history inheritance (for example, `fork_turns: "none"` where supported). If fresh delegation is unavailable, explain why and offer the brief for a new session. Never present self-review as independent.

Give the reviewer the original objective, constraints, acceptance criteria and access to the exact artifacts. Include uncommitted changes and relevant new files when reviewing local work. Check what the reviewer can see. Omit the executor’s conclusions and preferred verdict.

Require read-only inspection with no edits, state-changing checks or further delegation. Use enforced read-only access where available. A review role or approval prompt alone provides no such guarantee.

## Review brief

Ask the reviewer to check objective alignment, correctness, completeness, evidence for key claims, unsupported assumptions, regressions, validation gaps, scope drift and avoidable complexity. Request prioritized findings with a precise reference, evidence, consequence and suggested correction or check. Identify uncertainties and explicitly state when no material issues are found.

## Assess the result

Check each finding against the artifacts and objective. Explain material disagreements and separate confirmed issues from open questions. Return the evidence and remaining uncertainties even when the review is clean.

During implementation, correct justified findings within scope and verify the changes. Count the initial review as cycle one. Use a fresh second review only if warranted. Stop after two cycles unless the user requests more, and report unresolved issues.
