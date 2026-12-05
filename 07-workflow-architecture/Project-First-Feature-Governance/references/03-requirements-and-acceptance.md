# Requirements, Scope, and Acceptance Criteria

## Problem framing

Write the problem independently of the requested solution:
- who experiences it;
- context and trigger;
- current pain or failure;
- desired outcome and measurable signal;
- business/domain constraints;
- explicit exclusions.

Distinguish a product requirement from an implementation preference. Preserve the user's stated constraints; do not silently replace them with generic best practices.

## Requirements model

Give each requirement a stable ID:

- `FR-###` — functional requirement;
- `NFR-###` — non-functional requirement;
- `AC-###` — acceptance criterion;
- `EC-###` — edge/failure case;
- `INV-###` — invariant that must remain true;
- `CON-###` — technical/domain constraint.

For each item, include source (`USER`, `PROJECT`, `CONTRACT`, `INFERRED`), rationale, priority, verification method, and unresolved question if any.

## Functional coverage

Consider actors and permissions, primary journey, alternate journey, empty state, validation, invalid input, duplicate submission, retries, cancellation, partial completion, stale state, concurrency, undo/recovery, and notifications/events. Include accessibility and localization where relevant to the product.

For APIs, define method/path, request/response schema, auth requirements, error contract, pagination/filtering, idempotency, rate limits, versioning, and compatibility expectations as applicable.

For data/stateful features, define creation/update/deletion, ownership, transitions, invariants, retention, erasure, audit trail, and migration expectations.

## Non-functional requirements

Include only relevant and supportable requirements:
- security and privacy;
- performance and latency;
- throughput and scale assumptions;
- reliability and graceful degradation;
- accessibility and usability;
- compatibility and portability;
- observability and operability;
- cost and dependency constraints;
- maintainability and testability.

Avoid adjectives such as “fast”, “secure”, or “enterprise-ready” without a measurable or reviewable meaning. If thresholds are unknown, mark them as open decisions rather than inventing them.

## Acceptance criteria format

Use observable, falsifiable statements. Prefer:

`Given [precondition], when [action], then [observable outcome], while [invariant] remains true.`

Each criterion must specify:
- actor/permission context;
- input/precondition;
- expected result/state/side effect;
- expected error or non-effect where relevant;
- how it will be verified.

Avoid acceptance criteria that prescribe internal code structure unless the structure is itself a contract.

## Scope control

Separate:
- Must have;
- Should have;
- Could have;
- Explicitly out of scope;
- Deferred follow-up.

Record adjacent cleanup opportunities separately. Do not smuggle them into the approved feature.

## Requirements self-review

Check ambiguity, contradictions, missing actor/permission states, missing negative cases, untestable wording, unclear ownership, unspecified failure behavior, and unowned assumptions. If a missing answer changes the architecture or risk, mark it as blocking and ask the user. Otherwise record a conservative assumption with its validation plan.
