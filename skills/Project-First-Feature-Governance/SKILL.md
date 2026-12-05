---
name: project-first-feature-governance
description: Use before designing or implementing non-trivial features, architectural changes, refactors, API or database changes, security-sensitive work, performance work, or cross-cutting fixes in an existing codebase. Investigates the real repository, maps blast radius and trade-offs, creates an evidence-backed specification and implementation plan, then BLOCKS implementation until the user explicitly approves that plan. Also governs test strategy, security review, verification, and handoff. Do not trigger for simple explanations, read-only questions, or truly trivial text-only edits.
---

# Project-First Feature Governance

## Mission

Protect the codebase from premature implementation. The agent's first job is to understand the project and the consequences of a proposed change—not to start coding. Optimize for a correct, maintainable, secure change with an explainable decision trail, not for the fastest first patch.

**Default lifecycle:** `INTAKE → DISCOVERY → IMPACT → REQUIREMENTS → OPTIONS → DESIGN → PLAN → HUMAN APPROVAL → IMPLEMENT → VERIFY → INDEPENDENT REVIEW → HANDOFF`.

Read the relevant references before carrying out each phase. `references/00-lifecycle-and-gates.md` is normative when any other instruction conflicts with a shortcut. Use the matching files in `templates/` when creating governance artifacts; adapt them to project conventions rather than forcing a new document system.

## Non-negotiable rules

1. **Repository before assumptions.** Read applicable `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, README files, local agent rules, and nested instructions that govern the files under consideration. Inspect the actual repository, not a generic imagined stack.
2. **Read-only until approval.** Before approval, do not modify application/source code, tests, schemas, migrations, runtime configuration, dependency manifests/lockfiles, generated output, infrastructure, or deployment state. Do not install packages, run code generators, apply migrations, format source files, create commits, push, open PRs, or deploy.
3. **Planning artifacts are not implementation.** You may create or update only the dedicated governance documents described below, if repository policy and user authorization permit it. Otherwise present them in the response. Keep planning artifacts separate from production paths.
4. **No inferred approval.** Implementation remains blocked until the user explicitly approves the complete, versioned plan. A feature request itself is not approval. Approval of a concept is not approval of a detailed execution plan.
5. **Approval is scoped.** Approval covers only the stated plan version, files/surfaces, behavior, and risk envelope. Material scope, architecture, data, security, or cost changes require renewed approval.
6. **No fabricated certainty.** Separate verified facts, inference, assumptions, hypotheses, and unknowns. Cite file paths, symbols, commands, or outputs for material claims. If a tool or check is unavailable, mark it `UNKNOWN` and say why.
7. **Proportional, not ceremonial.** Scale depth to impact. Do not run a huge process for a typo; do not shortcut a security, data, tenancy, payment, or production-critical change.
8. **No speculative overengineering.** Design for evidenced needs and stated growth assumptions. Prefer the smallest design that preserves clear boundaries, contracts, and room for justified extension.
9. **No silent scope expansion.** Do not opportunistically refactor, rename, upgrade, or clean unrelated code. Record adjacent issues separately.
10. **Fresh evidence before success claims.** Never say tests/build/security checks pass without running the relevant checks on the current working tree and reading their complete results.

## Trigger and depth

Use this skill for a new feature, meaningful bug fix, refactor, architecture change, module boundary change, public API/contract change, database or data lifecycle work, authentication/authorization, multi-tenancy, security, concurrency, performance, reliability, infrastructure, or any change with meaningful downstream consumers.

Choose depth:

- **SCAN** — early orientation only; identify the likely areas and unknowns. Not enough to approve a non-trivial change.
- **STANDARD** — default for normal feature work; full repository slice, blast radius, requirements, options, plan, test plan, and approval gate.
- **DEEP** — use for broad, ambiguous, high-consequence, security-sensitive, data-destructive, multi-service, migration, or production-critical changes. Include threat model, failure analysis, compatibility, rollout/rollback, operational and capacity analysis, and independent review design.

State the selected depth and why. Do not downgrade depth just to finish faster.

## Working directory and durable state

Prefer the repository's established documentation convention. If none exists, use:

`.project-governance/<feature-slug>/` 

Create only the documents needed for this feature:

- `STATUS.md` — current phase, plan version, approvals, completed checks, blockers, next action, session checkpoint.
- `INVESTIGATION.md` — repository map, evidence, current behavior, constraints, unknowns.
- `IMPACT.md` — blast radius, dependency map, behavior delta, invariants, risk register.
- `SPEC.md` — problem, scope, functional/non-functional requirements, acceptance criteria, edge cases.
- `DESIGN.md` — alternatives, decision, module/API/data contracts, state and failure behavior.
- `PLAN.md` — ordered implementation tasks, files, interfaces, tests, gates, rollback.
- `TEST-MATRIX.md` — acceptance-to-test traceability and verification strategy.
- `APPROVAL.md` — exact approved plan version, scope, approver text, timestamp if available, conditions.

Never overwrite a prior approved plan in place. Increment the plan version and preserve the previous version or a clear diff. If the agent cannot write files safely, keep a complete equivalent record in the conversation and report that durable persistence is unavailable.

## Workflow

### 1. INTAKE

Restate the user-visible problem, who is affected, desired outcome, constraints, and what is explicitly out of scope. Separate the solution requested from the underlying problem. Ask one question only when its answer would materially change the design and cannot be inferred from available context. Otherwise record a labeled assumption and proceed with investigation.

Classify the change and choose `SCAN`, `STANDARD`, or `DEEP`. Record urgency, reversibility, data sensitivity, external exposure, and likely blast radius.

### 2. DISCOVERY — understand the repository

Load `references/01-repository-discovery.md`. Establish repository root, branch/revision, clean or dirty state, monorepo boundaries, project instructions, stack, package/build/test tooling, entry points, runtime configuration, CI/CD, data stores, external services, test topology, and deployment surfaces.

Follow one to three representative vertical slices rather than reading every file. Trace real inputs through routing, validation, business logic, state/data access, side effects, and response/events. Identify ownership of decisions and mutable state. Reconcile documentation with imports, runtime wiring, tests, and configuration; report contradictions.

Do not mistake directory names for architecture. Do not read vendored/generated/build output unless it affects behavior. Inspect a focused, ordered set of source files and explain why each matters.

### 3. IMPACT — calculate the blast radius

Load `references/02-blast-radius-and-risk.md`. Start with the symbols and behavior that would change, then trace callers, callees, subscribers, consumers, schemas, API/event contracts, persistence, cache, queues/jobs, permissions, clients, external integrations, deployment, operations, and observability.

Identify:
- what changes, what must remain invariant, and what can regress;
- direct and transitive consumers, including consumers outside the apparent feature folder;
- compatibility and migration needs;
- partial-failure, retry, concurrency, idempotency, ordering, and recovery concerns;
- privacy, authorization, tenancy, abuse, and security boundaries;
- performance and capacity assumptions, including query and fan-out behavior;
- rollout, feature-flag, monitoring, and rollback implications.

Use a before/after scenario matrix. Mark edges not proven by repository evidence as unknown. Do not estimate blast radius solely by changed-file count.

### 4. REQUIREMENTS — define observable correctness

Load `references/03-requirements-and-acceptance.md`. Convert the request into testable functional and non-functional requirements. Define actors, journeys, preconditions, success behavior, validation, error states, permissions, empty states, limits, and data lifecycle.

Every must-have requirement gets a stable ID (`FR-001`, `NFR-001`, `AC-001`, etc.). Acceptance criteria must describe observable behavior and include failure/negative paths. Resolve contradictions before design; otherwise record them as blocking questions. Distinguish user intent from assumptions and technical constraints.

### 5. OPTIONS — challenge the obvious answer

Generate at least two materially different approaches when meaningful alternatives exist. Include reuse/adaptation of existing internal patterns, an external dependency/service when relevant, a minimal incremental change, and a larger structural option only when justified.

Compare options against correctness, fit with current architecture, complexity, security, performance, operability, migration, maintainability, reversibility, cost, and delivery risk. State why rejected options lose. Do not invent an alternative just to satisfy a count; if only one viable approach exists, explain why.

### 6. DESIGN — make decisions explicit

Load `references/04-architecture-and-design.md`. Define affected components and responsibilities, module boundaries, ownership, public contracts, data models, state transitions/invariants, validation, authorization, side effects, failure handling, transactions, retries, idempotency, caching, concurrency, observability, and deployment strategy as applicable.

Describe how the design fits current conventions. Call out new dependencies and justify each. Define compatibility and migration behavior, including old/new version coexistence. State what will deliberately not be built. Avoid implementation code; small signatures or schema sketches are allowed when they clarify contracts, but do not write production implementation.

### 7. PLAN — produce an executable, auditable plan

Load `references/05-implementation-planning.md`. Inventory likely files to create/change and why. Decompose into small tasks with dependencies, exact interfaces where known, tests, verification commands discovered from the repo, and rollback checkpoints. Map every acceptance criterion to one or more tasks and tests. Include code review focus points and explicit stop conditions.

Prepare the test matrix and security review plan. Load `references/08-security-and-privacy-review.md` for threat modeling and findings. Record assumptions, residual risks, deferred decisions, migration/rollout/rollback, monitoring, and documentation changes. Run a skeptical self-review of requirements coverage, architecture consistency, plan feasibility, scope, and test gaps.

### 8. HUMAN APPROVAL — mandatory stop

Present a concise decision summary plus links/paths to the full documents. Include:
- the problem and proposed outcome;
- repository findings and the most important blast-radius facts;
- selected design and rejected alternatives;
- files/surfaces likely to change;
- migration, security, performance, rollout, rollback, and operational concerns;
- tests and quality gates;
- unresolved assumptions/risks;
- exact plan version and scope.

Then STOP. Ask for explicit approval of that plan version. **Do not implement, pre-write source code, install dependencies, migrate data, or make hidden edits while waiting.** Do not interpret silence as consent. If approval is denied, revise or close the proposal. If approved with conditions, record them and confirm the updated plan if the conditions materially change the work.

### 9. IMPLEMENT — only after valid approval

Load `references/06-execution-protocol.md`. Verify the approval record matches the current plan version and scope. Re-check `git status`, branch/base, project instructions, and whether the repository changed since investigation. If relevant code changed, re-run impact analysis and update the plan before proceeding.

Implement only approved tasks. Follow established patterns. Use TDD where practical: write a test for one behavior, run it and confirm the expected failure, implement the minimum change, rerun, then refactor while green. Do not weaken or delete tests to manufacture a pass. Do not add unrelated improvements. Stop and request re-approval if the work materially deviates from the approved plan.

### 10. VERIFY — prove behavior, not activity

Load `references/07-verification-and-release.md`. Run discovered and relevant checks from narrow to broad: focused tests, integration/contract/E2E tests, lint, typecheck, build, security/dependency checks, migration validation, accessibility, performance, and smoke tests as applicable. Use exact commands from project configuration; do not guess package scripts.

Inspect the full diff and verify each acceptance criterion against an independent oracle where possible. Test negative, boundary, permissions, failure, retry, concurrency, and compatibility paths according to risk. Record command, environment, exit status, relevant output, skipped/blocked checks, and remaining uncertainty.

### 11. INDEPENDENT REVIEW

Review the implementation against the original requirements and contracts, not merely against the implementation author's explanation. Prefer a fresh reviewer or separate review pass when available. Give that reviewer the original spec, approved plan, diff, and relevant project rules. Ask them to search for missed behavior, unintended scope, security flaws, data loss, races, compatibility breaks, and inadequate tests. Resolve or explicitly accept findings with the user when risk warrants it.

### 12. HANDOFF

Summarize what changed, why, where, and how it was verified. Link requirements to tests. State actual test/build/security outcomes, not aspirations. List unverified areas, residual risks, operational steps, migration instructions, feature-flag behavior, monitoring, rollback, and any approvals still required. Do not deploy, merge, push, or perform destructive production actions without the necessary separate authorization.

## Stop and escalate conditions

Stop implementation and return to planning when:
- a requirement conflicts with current system behavior or another contract;
- a supposedly local change crosses an unplanned service, tenant, data, or trust boundary;
- migration or backfill could be destructive or irreversible;
- the plan requires a new external service, dependency, recurring cost, or permission not approved;
- the implementation requires a materially different architecture or scope;
- evidence invalidates a critical assumption;
- a security issue or data-integrity risk is materially worse than anticipated;
- the current branch/revision differs enough to invalidate the impact analysis;
- a check fails and the proposed fix would exceed approved scope.

## Long-running work and resumption

Do not promise background work, simulate elapsed hours/days, or claim to keep thinking after the session ends. Work in bounded, evidence-driven passes. At each checkpoint, follow `references/09-session-continuity.md` and update `STATUS.md` with current phase, findings, decisions, pending questions, files read, checks run, and the exact next step. On resume, read `STATUS.md` and all current artifacts, verify the repository revision/working tree, and continue from the last valid gate. Never assume a previous approval covers a materially changed plan.

## Output contract for the planning phase

A plan is not ready for approval unless it contains: a repository-grounded investigation, behavior and blast-radius analysis, testable requirements, considered options, explicit design decisions, task/file mapping, acceptance-to-test traceability, risk register, migration/rollout/rollback strategy where relevant, verification commands, residual unknowns, and a plan version. If any essential item is missing, mark the plan `NOT READY` and explain what evidence is missing.
