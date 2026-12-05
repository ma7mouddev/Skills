# Implementation Planning and Plan Review

## Plan quality

The plan must be executable by an engineer who has not participated in the investigation. It must tell them what decisions are fixed, which interfaces are shared, where work belongs, and how each task is verified—without transcribing entire implementation bodies.

## File/surface inventory

For every likely file or subsystem, state:
- `CREATE`, `MODIFY`, `DELETE`, or `MIGRATE`;
- exact path or best-known path;
- responsibility and reason for change;
- public/internal contracts affected;
- dependencies and consumers;
- test location;
- whether the path is confirmed or provisional.

Do not fabricate exact line numbers or signatures when the repository has not been inspected enough.

## Task decomposition

Split work into small independently reviewable tasks. Each task should contain:
- task ID and goal;
- dependencies and sequencing;
- files/surfaces;
- interfaces consumed and produced;
- linked requirement/acceptance IDs;
- test-first steps and exact checks where known;
- expected outcome;
- rollback or checkpoint if risk warrants it.

A task is too large when it combines independently reviewable behaviors or unrelated boundaries. A task is too small when it creates tracking overhead without a meaningful review/test boundary.

## Traceability

Every Must Have requirement must map to:
1. one or more design elements;
2. one or more implementation tasks;
3. at least one verification case;
4. relevant risk/monitoring when operationally significant.

No implementation task should exist without a requirement, enabling prerequisite, or explicitly approved maintenance purpose.

## Plan sequencing

Typical dependency order (adapt to the project):
1. safe prerequisites and compatibility scaffolding;
2. contracts/schema/migrations with compatibility plan;
3. domain/backend behavior;
4. API/event integration;
5. frontend/client behavior;
6. observability and operational guardrails;
7. tests and documentation;
8. rollout and post-deploy verification.

This is not a universal order. For test-first work, test tasks precede the corresponding implementation inside each behavior slice.

## Plan self-review

Challenge the plan with a fresh pass:
- Requirement coverage: which criterion has no task or test?
- Interface consistency: do names/types/contracts agree across tasks?
- Dependency order: can each task compile and be tested when it is reached?
- Scope: is any unrelated refactor or dependency upgrade included?
- Failure paths: are input classes and error scenarios covered?
- Security: are authz, tenant isolation, validation, secrets, and abuse tests represented?
- Data: are uniqueness, concurrency, migrations, backfill, rollback, and compatibility covered?
- Operations: can the feature be observed, disabled, and recovered?
- Proportion: is the plan describing decisions, or duplicating source code?

## Approval packet

The approval packet must clearly show plan version, scope, files/surfaces, architecture choice, task order, tests, quality gates, risk register, unresolved questions, and deployment/data actions that require separate authorization. The agent must stop after presenting it.
