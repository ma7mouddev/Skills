# Project-First Feature Governance

**A project-first, approval-gated engineering skill for AI coding agents.**

This pack changes the default behavior from “request → code” to:

**understand the repository → prove the impact surface → challenge requirements → compare designs → write a traceable plan → stop for human approval → implement with tests → independently verify → hand off safely.**

## What it enforces

- Read repository guidance and inspect the actual codebase before proposing changes.
- Analyze architecture, dependencies, blast radius, data/state ownership, migrations, compatibility, operations, security, performance, and scalability.
- Record assumptions, unknowns, alternatives, rejected options, risks, acceptance criteria, and rollback strategy.
- Do not modify production code, schemas, runtime configuration, dependencies, generated code, or deployment state before explicit approval of the written plan.
- Treat implementation, deployment, destructive data actions, and production migrations as separate approval boundaries.
- Use test-first implementation where practical, risk-based security review, and fresh evidence before claiming completion.
- Preserve progress in repository artifacts so a long investigation can resume across sessions.

## Contents

- `SKILL.md` — the main workflow and hard rules.
- `references/` — detailed procedures for each lifecycle phase.
- `templates/` — reusable, traceable engineering documents.
- `examples/` — a sample status record.
- `agents/openai.yaml` — optional display metadata for compatible hosts.
- `SOURCES.md` — upstream skills consulted and scope of this synthesis.

## Installation

Install the **entire** `project-first-feature-governance` directory into the skills directory used by your agent. Common locations:

- Claude Code: `~/.claude/skills/project-first-feature-governance/`
- OpenAI Codex: `~/.codex/skills/project-first-feature-governance/`

For a project-local installation, use the equivalent `.claude/skills/` or `.codex/skills/` folder inside that repository. Follow the current instructions for your host if its skill discovery path differs.

Do not install only `SKILL.md`; its procedures and templates are in the sibling folders.

## How to invoke

Describe the feature normally, or explicitly say:

> Use Project-First Feature Governance. Investigate and design this feature only. Do not implement anything until I approve the complete plan.

To resume:

> Resume the feature governance workflow from `.project-governance/<feature-slug>/STATUS.md`. Do not skip completed gates or assume approval.

To approve:

> APPROVE PLAN: `<feature-slug>` — I approve version `<plan-version>` for implementation, within the stated scope and constraints.

A request to “continue”, “looks good”, or “go ahead” may be sufficient only when it clearly refers to the immediately preceding, complete plan. For critical actions (production migration, destructive data operation, deployment, spending, external communication), ask for a separate explicit approval.

## Important limitation

A skill is an instruction set, not a guarantee of unlimited compute, persistent background work, perfect repository access, or infallible analysis. It cannot literally think for days in the background. This pack instead requires evidence-based stopping criteria, durable artifacts, explicit unknowns, and safe resumption. A host that cannot read files, run commands, or retain artifacts must be told which checks are unavailable; it must not pretend they were completed.
