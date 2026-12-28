# Documentation Guide

The repository is organized so the landing page stays short and each document has one responsibility.

## Start here

- [Repository overview](../README.md) — public-facing dashboard, highlights and navigation.
- [Current status](current-status.md) — latest verified state and top blockers.
- [Active work](active-work.md) — PRs/issues, dependencies and next actions.
- [Daily metrics](daily-metrics.md) — target definitions and count methodology.
- [Notification policy](notification-policy.md) — how unread items are reconciled.

## Source of truth

- The README is a navigation-first overview, not a detailed activity log.
- Current status and active-work documents contain the latest point-in-time state.
- Daily metrics define what counts; they prevent inflated or inconsistent totals.
- Notification policy defines read/unread handling.
- Historical details remain in Git history. The pre-restructure 3,567-line contribution ledger is available at [commit 42a04b2](https://github.com/biswal-prem-5677/github-achievement-lab/blob/42a04b22da905fc03526a562f4ef23f01f55726b/CONTRIBUTION_STATUS.md).

## Update workflow

1. Verify the underlying GitHub item or test run.
2. Update the relevant focused document.
3. Update the current-status index only if the summary or blocker changed.
4. Update README only for material dashboard/highlight changes.
5. Keep old events in Git history rather than appending every event to the overview.
6. Check links, dates, counts and contradictory status claims before committing.

## Scope

This documentation describes the contribution tracker and repository workflow. It does not imply that every open PR is ready to merge or that maintainer-gated work can be completed by the contributor.
