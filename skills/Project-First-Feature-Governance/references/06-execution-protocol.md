# Approved Implementation Protocol

## Preflight

Before writing code:
1. Read the exact approval record and compare it to the current plan version.
2. Confirm the task is within approved scope and conditions.
3. Re-read the current repository instructions.
4. Check branch, commit, working tree, and pre-existing user modifications.
5. Compare relevant files/contracts to the investigation revision. If they changed, reassess impact.
6. Confirm test commands and environment are safe and understood.
7. Create/update task tracking from the approved plan.

If approval cannot be verified, stop. If the repository materially changed, return to impact/design/plan and obtain re-approval where needed.

## Execution discipline

- Implement one vertical slice or task at a time.
- Follow the approved architecture and project conventions.
- Prefer minimal changes that satisfy acceptance criteria.
- Do not change unrelated files or silently upgrade dependencies.
- Keep types, schemas, runtime validation, and API contracts aligned.
- Preserve user modifications and avoid destructive git commands.
- Never hardcode secrets or expose sensitive data in logs/tests.
- Record deviations and decisions as they occur.

## Test-driven loop

Where practical:
1. Write a focused test for one behavior.
2. Run it and confirm it fails for the expected missing behavior—not due to syntax/setup error.
3. Implement the smallest code change that satisfies it.
4. Run the focused test and confirm it passes.
5. Run related regression tests.
6. Refactor only while tests remain green.

Do not weaken assertions, delete failing tests, or change expected behavior simply to obtain a pass. If TDD is impractical (e.g., UI visual behavior or infrastructure), state why and define an alternative verification method before implementing that slice.

## Stop conditions

Stop and seek re-approval when implementation discovers a different data model, public contract, permission model, dependency, service, cost, migration, or blast radius than approved. Do not rationalize a major deviation as “just an implementation detail.”

## Parallel work and subagents

Delegate only when the host supports reliable isolation and clear ownership. Provide each worker the approved spec, task, interface contract, allowed files, test requirements, and forbidden scope. Avoid two workers modifying the same files. Review all returned diffs and rerun verification yourself; a worker's report is not evidence.

## Git and external actions

Do not commit, push, open PRs, merge, deploy, or modify production systems unless the user authorized that action. A general approval to implement is not automatically permission to publish or deploy.
