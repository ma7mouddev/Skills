# Session Continuity and Long-Running Investigations

## Principle

Long-running work must survive context loss without inventing progress. The agent does not work in the background after a session ends unless the host explicitly provides such a capability. Never promise to think for hours/days later.

## Checkpoint format

Update `STATUS.md` at each phase transition and before ending a session:

```markdown
# Status — <feature-slug>
- Phase: <state>
- Depth: <SCAN|STANDARD|DEEP>
- Repository revision: <commit/branch>
- Working tree: <clean/dirty; summarize user changes>
- Plan version: <vX.Y or not created>
- Approval: <NOT REQUESTED | PENDING | APPROVED | REVOKED>
- Scope approved: <exact scope or none>
- Completed: <evidence-backed items>
- Decisions: <links to decision records>
- Open questions: <question, impact, owner>
- Unknowns / blockers: <what is unavailable and why>
- Checks run: <commands and outcomes>
- Files read / artifacts updated: <paths>
- Next exact action: <one next step>
- Do not do: <forbidden work until next gate>
```

## Resume protocol

1. Read status and all current governance artifacts.
2. Re-read project instructions relevant to the current task.
3. Check current revision and working-tree state.
4. Compare changed files/contracts to the last investigation snapshot.
5. Verify plan version and approval state.
6. Re-open any stale/uncertain evidence that affects decisions.
7. Continue only from the last valid state.

Approval does not survive a material change to the plan or its risk envelope. If the repo changed after approval, determine whether the plan remains valid before writing code.

## Bounded investigation

Use explicit questions and exit criteria. Stop exploring a branch of the codebase when it no longer changes a requirement, design decision, risk rating, or verification plan. If evidence is insufficient, say so and identify the next most informative check instead of endlessly browsing.

## Partial progress

When time, tools, or context run out, return:
- what is verified;
- what is only inferred;
- what remains unknown;
- why the workflow cannot advance;
- the exact resume point.

Never mark a phase complete just to make the status look tidy.
