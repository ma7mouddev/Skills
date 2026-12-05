# Repository Discovery and Architecture Reconnaissance

## Purpose

Build the smallest evidence-backed model that explains the parts of the system this change may touch. Avoid a directory tour and avoid pretending to understand the entire codebase.

## 1. Anchor the repository

Record:
- repository root and monorepo/workspace boundaries;
- branch, commit/revision, and comparison base if relevant;
- working-tree state, including pre-existing user changes;
- applicable root and nested instructions;
- language/runtime versions, package manager, lockfiles;
- build, lint, typecheck, test, e2e, migration, and CI commands as actually configured;
- deployment targets and relevant runtime/environment configuration.

Do not overwrite, stash, reset, or clean pre-existing user changes. Keep the user's unrelated modifications out of the analysis.

## 2. Find the real system boundaries

Identify only the boundaries relevant to the feature:

- user-facing applications, services, workers, scheduled jobs, CLI entry points;
- request/event/message entry points and dispatch mechanisms;
- domain modules and ownership of business decisions;
- ownership of mutable state and durable data;
- public APIs, schemas, events, serialization formats;
- databases, caches, queues, object storage, search indexes;
- third-party APIs, identity providers, payment providers, email/SMS;
- feature flags, permissions, tenant boundaries;
- observability and operational controls.

Group by responsibility and runtime flow, not just filesystem folders.

## 3. Trace vertical slices

Choose one to three representative flows. For each:

1. Locate the entry point.
2. Trace routing/dispatch and input parsing.
3. Identify authentication, authorization, and validation.
4. Follow domain logic and state ownership.
5. Trace persistence, cache, queue, and external side effects.
6. Follow response/event emission and error handling.
7. Find tests/fixtures that demonstrate the flow.

Prefer concrete symbols and file paths. If available, use import/dependency search, references, runtime configuration, tests, and git history to validate the route. Do not infer a call chain from names alone.

## 4. Inspect history and conventions

For frequently changed areas, inspect relevant commit history and existing patterns. Find the canonical implementation of similar features. Note conventions for validation, error types, logging, transactions, migrations, test fixtures, API versioning, and UI state.

Check whether architecture docs match reality. Explicitly list stale docs, duplicated patterns, leaking boundaries, or disagreements between code, tests, and config.

## 5. Identify the minimum reading route

Return roughly 5–12 high-value files for a focused feature slice, adjusting for repo size and complexity. For each file, record why it is necessary. Mark files:

- `MUST READ` — defines an entry point, invariant, contract, state owner, or key execution path.
- `SUPPORTING` — clarifies variant behavior, tests, errors, or configuration.
- `OUT OF SCOPE` — interesting but not required for the current question.

## Output

Produce:

1. System purpose and scope boundary.
2. Component map: component → responsibility → contracts → state/side effects.
3. One to three traced vertical slices.
4. Actual project stack and discovered quality commands.
5. Ordered reading route with evidence.
6. Documentation/code discrepancies.
7. Unknowns, inaccessible systems, and the next high-value check.

## Evidence discipline

For every material statement, attach one or more of:
- file path and symbol/line range;
- test or fixture that demonstrates behavior;
- configuration or schema location;
- command and observed output;
- repository history/reference.

Label statements `VERIFIED`, `INFERRED`, `ASSUMED`, or `UNKNOWN`. A source file existing does not prove a runtime path is active. A passing unit test does not prove external infrastructure or production configuration behaves the same way.
