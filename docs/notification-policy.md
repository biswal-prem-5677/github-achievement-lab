# Notification Reconciliation Policy

## Sources

1. Prefer the authenticated GitHub notification inbox for unread state, reason and repository context.
2. Use Gmail's GitHub notification mirror as a secondary source. It can contain duplicate, stale, delayed and historical messages, so its unread count is not the GitHub inbox count.
3. Verify the underlying issue, PR, discussion or workflow before changing notification state.

## Handling rules

- Mark read only when the underlying item is resolved, merged, closed, superseded, or clearly non-actionable and the state has been verified.
- Preserve unread state for maintainer requests, review feedback, new assignments, actionable mentions, unresolved CI failures and items requiring user decisions.
- A workflow saying “no jobs were run” is not a test failure. Check the actual run and jobs.
- Do not equate email delivery with a comment being posted. Confirm the comment appears on GitHub.
- Do not bulk-clear Gmail threads just because they mention GitHub. Keep application outcomes, authorization requests, deadlines and account notices visible.
- Record the source and timestamp of each reconciliation. A manual sweep is a snapshot, not continuous monitoring.

## Last known state — 28 December 2026

The authenticated GitHub feed showed five actionable unread items after the resolved Secure GraphRAG CI failure was cleared:
- OpenAI Evals discussion.
- PyTorch #211332.
- LangChain #42665.
- SpeechBrain #3174.
- PyTorch #211249.

Gmail had a much larger unread mirror containing stale SGLang workflow messages and non-GitHub mail. Bulk Gmail cleanup did not complete; do not claim the Gmail inbox is fully cleared.
