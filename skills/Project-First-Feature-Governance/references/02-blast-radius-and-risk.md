# Blast Radius, Behavioral Impact, and Risk Analysis

## Goal

Explain the semantic behavior change and its transitive impact. The set of changed files is only the starting point.

## Trace outward from the proposed change

1. Changed behavior, symbols, configuration, or state transitions.
2. Direct callers, callees, imports, dependency injection, middleware, event handlers.
3. Public contracts: API, schema, event, serialization, CLI, config, webhooks.
4. Data consumers: DB tables, indexes, cache keys, queues, search, object storage, reports.
5. UI/client consumers, mobile/web versions, downstream services, partner integrations.
6. Security and tenancy: identity, permission checks, row/object ownership, trust boundaries.
7. Operational surfaces: background workers, deployment, feature flags, metrics, logs, alerts, support tooling.
8. Quality and lifecycle: tests, fixtures, migrations, rollback, compatibility, performance, concurrency.

Search unchanged consumers of changed contracts. Trace both the normal path and failure path. For cross-service features, identify ownership and deployment/version sequencing.

## Behavior delta matrix

| Scenario / precondition | Current behavior | Proposed behavior | Intended? | Evidence / check | Residual risk |
|---|---|---|---|---|---|

Include at least the happy path and the relevant invalid-input, permission-denied, empty/missing, retry, timeout, duplicate, partial-failure, concurrency, stale-data, and migration scenarios.

## Preserve invariants

List behavior that must not change, for example:
- existing callers and API response compatibility;
- tenant isolation and object-level authorization;
- data ownership and referential integrity;
- idempotency and event ordering;
- billing/payment invariants;
- auditability and retention policy;
- latency and availability budgets.

Do not assume invariants; find them in requirements, domain logic, schema constraints, tests, or operational policy.

## Risk register

Score qualitative impact and likelihood as `LOW`, `MEDIUM`, or `HIGH`, with reasons. Do not invent numeric precision.

| Risk | Impact | Likelihood | Evidence / trigger | Mitigation | Detection | Owner / decision |
|---|---|---|---|---|---|---|

Assess:
- data loss, corruption, duplicate writes, replay, inconsistent state;
- security exposure, privilege escalation, cross-tenant access, abuse;
- API/client breakage and deployment skew;
- deadlocks, races, retry storms, queue backlog;
- slow queries, N+1, fan-out, cache stampede, unbounded work;
- external provider outage, rate limits, partial success;
- operational visibility, support burden, rollback feasibility;
- dependency and supply-chain exposure.

## Scalability analysis

Do not say “scalable” without describing the expected growth shape. Record known or assumed:
- active users/tenants, requests/events per second, data volume and retention;
- read/write ratio, hot keys, query patterns, fan-out, batch size;
- peakiness, concurrency, geographic distribution, latency objectives;
- cost envelope and external provider limits.

Then examine bottlenecks and scaling modes: database indexes/partitioning, queue throughput, backpressure, pagination, cache strategy, statelessness, horizontal/vertical scaling, connection pools, rate limiting, and graceful degradation. Label estimates as assumptions unless measured. Avoid premature distributed systems or new infrastructure without evidence.

## Reversibility and rollout

Classify each major operation as reversible, compensatable, or irreversible. Define feature flag/gradual rollout, compatibility window, dual-read/write only if justified, migration/backfill sequencing, monitoring thresholds, abort criteria, and rollback/forward-fix plan.

## Conclusion format

Conclude with:
- highest-impact affected boundaries;
- preserved invariants;
- top risks and how they are controlled;
- compatibility/migration concerns;
- what remains unknown and why;
- recommendation: `PROCEED TO DESIGN`, `REVISE SCOPE`, or `BLOCK PENDING EVIDENCE`.
