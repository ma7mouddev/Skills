# Upstream skills consulted

This package is an **independently written synthesis**. It does not bundle or redistribute the upstream repositories' complete skill files. The procedures here have been reorganized and rewritten around a stricter, explicit human-approval gate and a single end-to-end lifecycle.

The following upstream files were inspected as design references during preparation:

| Source | Main contribution reflected here |
|---|---|
| [tomzx/agents — SDLC](https://github.com/tomzx/agents/blob/main/skills/sdlc/SKILL.md) | Lifecycle sequencing, phase-specific reviews, feasibility, requirements, specifications, planning, implementation, and learning capture |
| [Data-System-School — investigate-codebase](https://github.com/Data-System-School/agent-skills/blob/main/investigate-codebase/SKILL.md) | Evidence-backed repository mapping, read-only investigation, explicit unknowns, vertical slices |
| [Data-System-School — orient-large-codebase](https://github.com/Data-System-School/agent-skills/blob/main/investigate-codebase/references/orient-large-codebase.md) | Runtime/domain boundaries and focused reading routes |
| [Data-System-School — analyze-pr-impact](https://github.com/Data-System-School/agent-skills/blob/main/investigate-codebase/references/analyze-pr-impact.md) | Semantic behavior delta, transitive impact, preserved invariants, compatibility and rollback |
| [Data-System-School — verify-generated-code](https://github.com/Data-System-School/agent-skills/blob/main/investigate-codebase/references/verify-generated-code.md) | Independent correctness oracles, risk-based verification, calibrated conclusions |
| [bntvllnt/agent-skills — workflow](https://github.com/bntvllnt/agent-skills/blob/main/workflow/SKILL.md) | Spec-first flow, project-specific quality gates, session continuity, test traceability |
| [bntvllnt — plan action](https://github.com/bntvllnt/agent-skills/blob/main/workflow/references/actions/plan.md) | Requirements discovery, test environment profiling, pre-mortems, spec self-review |
| [bntvllnt — ship action](https://github.com/bntvllnt/agent-skills/blob/main/workflow/references/actions/ship.md) | Approved-scope execution loops and quality gate sequencing |
| [mblode — codebase-architecture](https://github.com/mblode/agent-skills/blob/main/skills/codebase-architecture/SKILL.md) | Module contracts, architectural boundaries, guardrails, verification tiers |
| [obra/superpowers — brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) | Clarifying intent, exploring approaches, design approval before implementation |
| [obra/superpowers — writing-plans](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md) | Right-sized tasks, file/interface mapping, testable execution steps, plan self-review |
| [obra/superpowers — test-driven-development](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md) | Red-Green-Refactor and evidence that tests detect the intended behavior |
| [obra/superpowers — verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) | Fresh verification evidence before completion claims |
| [getsentry/skills — security-review](https://github.com/getsentry/skills/blob/main/skills/security-review/SKILL.md) | Source-to-sink analysis, exploitability confidence, false-positive discipline |
| [anthropics/skills — webapp-testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Browser reconnaissance and Playwright-based web application verification |

## Key adaptation

Some upstream workflows optimize for rapid same-day implementation or permit small one-shot changes to bypass a full spec. This pack intentionally does **not** inherit any bypass that would violate the requested approval-first behavior. Its default for covered non-trivial work is to stop before implementation until the complete plan is explicitly approved. Trivial text-only edits can remain outside the skill's trigger scope.

Consult each upstream repository for its own current license and terms before copying or redistributing its files. This package contains links and an original synthesis, not upstream source bundles.
