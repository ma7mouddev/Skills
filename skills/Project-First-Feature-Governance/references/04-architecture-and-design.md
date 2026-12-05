# Architecture and Technical Design

## Design principles

- Fit the existing system before proposing a rewrite.
- Keep one canonical path for a responsibility; avoid parallel implementations without a migration plan.
- Put behavior near the domain concept and state it owns.
- Make boundaries and dependencies explicit.
- Minimize public surface area and hidden coupling.
- Prefer boring, observable, reversible solutions.
- Introduce abstraction only where it protects a real variation, boundary, or testing seam.

## Design record

For each important decision capture:
- decision and context;
- constraints and evidence;
- alternatives considered;
- chosen option and rationale;
- consequences and trade-offs;
- reversibility and conditions that would trigger reconsideration.

## Component and contract design

Describe component responsibilities, inputs/outputs, ownership, allowed dependencies, and forbidden cross-boundary access. Define interfaces and schemas where relevant. Identify who owns validation, authorization, transaction boundaries, retries, and side effects. Keep UI state, server state, domain state, and persisted state distinct.

For TypeScript/full-stack systems, explicitly consider browser/server boundaries, API clients, shared packages, runtime validation, type/schema drift, server actions/routes, cache invalidation, and environment-specific code. For other stacks, map the equivalent boundaries rather than copying this list mechanically.

## Data design

Specify entities, relationships, keys, constraints, indexes, uniqueness, nullability, ownership, tenant scoping, lifecycle, retention, deletion, audit, and consistency needs. Identify source of truth and derived data. Define migration order, old/new application compatibility, backfill, verification, and rollback/forward-fix. Do not assume a migration is reversible just because a down migration file can be written.

## Stateful behavior

For workflows, model states and transitions. Define allowed transitions, invalid transitions, actor permissions, timeouts, retries, duplicate events, cancellation, expiration, and recovery. Identify invariants that must hold across transaction boundaries and asynchronous processing.

## Failure and distributed behavior

For each external or asynchronous boundary, consider timeout, retry budget, exponential backoff/jitter, idempotency key, deduplication, ordering, dead-letter handling, circuit breaker, rate limit, partial success, compensation, and observability. Use only the mechanisms the system actually needs; record why.

## Security and privacy design

Map assets, actors, trust boundaries, attacker-controlled inputs, authorization decisions, sensitive data, secrets, and audit events. Define authentication separately from authorization. Include object-level/tenant-level access, least privilege, secure defaults, validation at trust boundaries, output encoding, CSRF/CORS policy, file safety, SSRF controls, cryptographic choices, logging redaction, and retention/consent as relevant. Load `references/08-security-and-privacy-review.md` for the detailed review.

## Performance and scale design

Tie proposed optimizations to workload assumptions and identified bottlenecks. Consider indexes, query plans, pagination, batching, caching/invalidation, queue pressure, connection pools, memory, payload sizes, network hops, and frontend bundle/render cost. Avoid speculative caching or premature microservices.

## Operability

Define logs, metrics, traces, dashboards, alerts, SLO/SLI impact, support diagnostics, feature flags, rollout guardrails, and rollback. Make errors actionable without leaking secrets or personal data.

## Design review questions

- Does each module have a clear responsibility and one obvious owner?
- Are public contracts explicit and backward-compatible?
- Are state and side effects owned by the right boundary?
- Can failures leave inconsistent or duplicated state?
- Are permission checks performed at the authoritative boundary?
- Are schema and runtime validation aligned?
- Can this be rolled out and observed safely?
- Is there a simpler design with fewer moving parts?
- Is the design justified by current evidence and stated growth, not imagined future scale?
