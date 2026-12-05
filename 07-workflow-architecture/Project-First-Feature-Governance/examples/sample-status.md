# Status — customer-notification-preferences

- Phase: IMPACT
- Depth: STANDARD
- Repository revision: `a1b2c3d` (illustrative)
- Working tree: DIRTY — unrelated user edits in `src/profile/Avatar.tsx`; do not touch
- Plan version: not created
- Approval: NOT REQUESTED
- Scope approved: none
- Completed: root instructions read; account settings flow traced from route to persistence
- Decisions: none
- Open questions: whether email preferences are global or per workspace (blocking; changes data ownership)
- Unknowns / blockers: production email provider retry policy not visible in this repository
- Checks run: read-only inspection only; no tests run because test DB side effects are unknown
- Files read / artifacts updated: `AGENTS.md`, `package.json`, `src/settings/notifications/*`, `src/server/preferences/*`
- Next exact action: trace notification dispatch and confirm preference lookup/tenant context
- Do not do: no source edits, migrations, dependency installs, or test DB commands before plan approval

> This example is illustrative, not a claim about a real repository.
