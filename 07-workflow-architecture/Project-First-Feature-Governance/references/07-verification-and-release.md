# Verification, Independent Review, and Release Readiness

## Evidence before claims

For each claim, identify the command or observable check that proves it, run it on the current tree, read the output and exit status, and report exactly what it demonstrates. A linter does not prove the build; unit tests do not prove deployment configuration; coverage does not prove assertion quality.

## Verification ladder

Select checks by risk and actual project setup:

1. Static inspection of types, contracts, schema, configuration, and changed paths.
2. Focused unit/component tests.
3. Integration and contract tests across changed boundaries.
4. End-to-end tests for user journeys and critical error paths.
5. Lint, formatting check (non-mutating), typecheck, compile/build.
6. Security review, secret scan, dependency/SCA audit, SAST/DAST where available.
7. Migration validation, backfill rehearsal, compatibility tests.
8. Performance/load checks for a performance-sensitive change.
9. Accessibility and browser/device checks for UI changes.
10. Staging smoke tests and runtime observations when authorized and available.

Run narrow checks first, then broader project checks. Discover commands from scripts/config/CI and record exact commands. Do not guess tool names.

## Test matrix

Include applicable:
- happy path;
- invalid, missing, malformed, oversized, and boundary input;
- unauthenticated, unauthorized, cross-object, and cross-tenant access;
- empty state, duplicate request/event, retry, timeout, and rate limit;
- concurrency, race, stale read, and ordering;
- partial failure, external provider failure, and recovery;
- migration from existing data and mixed-version deployment;
- accessibility, keyboard, responsive layout, and browser console/network errors;
- rollback/feature flag disable path.

## Independent correctness oracle

Prefer requirements, public contracts, domain invariants, stable prior behavior, independent fixtures, production traces, or a trusted reference. Tests authored from the same misunderstanding as the implementation are correlated evidence. For high-assurance changes, freeze independent holdout cases or have a separate reviewer derive cases from the original requirements.

## Negative controls

For critical regression checks, verify the test would catch the relevant fault when feasible (e.g., reproduce on the old behavior, mutation testing, or a controlled negative fixture). Do not alter production code or repository state destructively merely to perform a negative control.

## Review dimensions

- requirements and behavior correctness;
- unintended behavior/scope changes;
- architecture and boundary ownership;
- data integrity and migration safety;
- authorization, tenant isolation, input validation, and output encoding;
- errors, retries, concurrency, idempotency, and partial failure;
- performance and resource limits;
- observability and operational recovery;
- test quality and missing negative cases;
- documentation and compatibility.

## Evidence ledger

| Check / command | Environment / revision | Result / exit code | Evidence | Limitations |
|---|---|---|---|---|

Allowed results: `PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, `UNKNOWN`, `FLAKY`. Never turn a skipped or unavailable check into a pass.

## Release readiness

Before declaring a change complete, check:
- all Must Have acceptance criteria are verified;
- no unreviewed scope expansion remains;
- all failures are fixed or explicitly dispositioned;
- migration/compatibility plan is tested as far as environment permits;
- feature flag, rollout, monitoring, and rollback are ready where relevant;
- docs/runbooks/config examples are updated;
- review findings are resolved or accepted by the proper owner;
- required separate approvals are present.

## Final report

Report the actual revision, files/surfaces changed, requirements satisfied, checks and evidence, failed/skipped/blocked checks, security findings and confidence, migration/release steps, residual risks, and recommended next action. Use conditional wording when evidence is limited: “At revision X in environment Y, checks A and B support claims P and Q; R remains unverified.” Never issue a generic 100% correctness score.
