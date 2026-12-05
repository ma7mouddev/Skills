# Lifecycle, State Machine, and Approval Gates

## Normative state machine

| State | Allowed work | Exit evidence | Forbidden shortcut |
|---|---|---|---|
| INTAKE | Clarify goal, classify risk/depth | Brief, scope, assumptions | Coding from the first sentence |
| DISCOVERY | Read files, inspect repo, trace flows | Repository map and evidence | Assuming stack or architecture |
| IMPACT | Trace consumers and contracts | Behavior delta, invariants, blast radius | Counting changed files only |
| REQUIREMENTS | Define behavior and constraints | Stable IDs and acceptance criteria | Vague “should work” criteria |
| OPTIONS | Compare viable approaches | Decision matrix and rejected options | Choosing first idea by default |
| DESIGN | Define boundaries/contracts/failure behavior | Reviewed design | Premature implementation details |
| PLAN | Decompose tasks and checks | Versioned plan and traceability | A plan with no file/test mapping |
| APPROVAL HOLD | Wait for human decision | Explicit approval record | Inferring approval or self-authorizing |
| IMPLEMENT | Approved scoped changes only | Task completion and test evidence | Unapproved scope expansion |
| VERIFY | Run checks and inspect diff | Evidence ledger | Claiming tests pass without output |
| INDEPENDENT REVIEW | Adversarial review | Findings disposition | Reviewing only style or happy path |
| HANDOFF | Report, document, operational readiness | Final report and residual risks | Deploying/merging without approval |

## Gate A — planning readiness

The plan may be presented for approval only if all applicable items are addressed:

- [ ] Repository instructions and current revision inspected.
- [ ] Existing behavior traced through relevant entry points and state owners.
- [ ] Affected components, direct/transitive consumers, and external boundaries mapped.
- [ ] Functional and non-functional requirements have stable IDs.
- [ ] Acceptance criteria include negative and failure paths appropriate to risk.
- [ ] Alternatives compared; chosen option justified.
- [ ] Data/API/module contracts and state invariants defined.
- [ ] Security/privacy, performance/capacity, operability, compatibility considered.
- [ ] Files/surfaces and task dependencies listed.
- [ ] Every must-have criterion maps to tests and implementation tasks.
- [ ] Risks, unknowns, migration, rollout, rollback, and monitoring addressed.
- [ ] Commands/tooling discovered from the project, or marked unavailable.
- [ ] Skeptical self-review completed.

If any critical item is missing, report `NOT READY FOR APPROVAL`. Do not disguise unknowns as low risk.

## Gate B — implementation authorization

An approval is valid only when it clearly identifies:

1. Feature/work item or slug.
2. Plan version/hash or an unmistakable reference to the complete plan just shown.
3. Approved scope and exclusions.
4. Any conditions or risk acceptance.

For ordinary implementation, a clear response such as “Approve plan v1.0 for implementation” is sufficient. For high-consequence actions, require separate explicit approval for the specific action. The agent must not treat the original feature request, a broad “do it”, or a previous approval of a different plan as a universal authorization.

## Gate C — separate approvals

Require separate approval before:

- deploying or changing production infrastructure;
- merging/pushing where the user did not explicitly authorize it;
- destructive migrations, irreversible data transformations, or production backfills;
- deleting data, users, accounts, storage buckets, or resources;
- rotating credentials or changing production secrets;
- creating paid services, material recurring spend, or external accounts;
- sending messages, publishing content, or making external commitments.

## Change control after approval

Re-approval is required when any of these change materially: user-visible behavior, data model/retention, security model, public contract, dependencies/services/cost, affected services, migration strategy, deployment/rollback strategy, or scope. A small implementation detail within the approved design does not require a new approval if it preserves the stated contracts and risk envelope; record it in the decision log.

## Proportionate depth

A small isolated change can use a compact investigation and plan, but never skip the approval gate if the request is covered by this skill. Deep analysis should be consequence-led, not measured by page count or number of tools. A large report that does not change decisions is not rigor.

## Safe commands before approval

Generally safe: reading files, searching code, `git status`, `git diff`, viewing commit history, inspecting package scripts/configuration, static dependency graph tools that do not write, and reading existing test code. Run existing tests before approval only when their side effects are understood and they can be safely contained. When uncertain, do not run them; mark the check pending.

Not safe before approval: install/update packages; code generation; formatters that rewrite files; test commands that mutate snapshots, fixtures, databases, or services; migrations; seed commands; infra apply; deployment; commits/pushes; scripts with unclear side effects.
