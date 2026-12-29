# Active Work Register

**Snapshot date:** 29 December 2026 (Asia/Kolkata)

This register tracks the highest-priority open items and their next action. Recheck each linked GitHub item before acting; a snapshot is not a live feed.

## External pull requests and issues

| Project | Item | State at last check | Next action / gate |
|---|---|---|---|
| PyTorch | [#211332](https://github.com/pytorch/pytorch/pull/211332) | Open, mergeable; corrected head `587f2e10c0c8a7871933361e5b701bff35eabe33). Local 10 focused cases and 16-test module pass. | Await hosted CI and human maintainer review. |
| PyTorch | [#211249](https://github.com/pytorch/pytorch/pull/211249) | Open; workflows `action_required`. | Maintainer authorization required; full tests were not run locally. |
| SpeechBrain | [#3174](https://github.com/speechbrain/speechbrain/pull/3174) | Open; workflows `action_required`. | Maintainer authorization required. |
| LangChain | [#42665](https://github.com/langchain-ai/langchain/issues/42665) | Open, unassigned. | Add NFC/NFD coverage for Japanese kana and accented Latin; wait for maintainer assignment before submission. |
| SGLang | [#61321](https://github.com/sgl-project/sglang/pull/61321) | Open; focused CI rerun needs maintainer action. | Wait for authorized rerun; don't infer tests passed. |
| Ray | [#69434](https://github.com/ray-project/ray/pull/69434) | Open; review/CI trigger confirmation pending. | Await maintainer response. |
| IndicVoiceBench | [#24](https://github.com/biswal-prem-5677/indicvoicebench/pull/24), [#46](https://github.com/biswal-prem-5677/indicvoicebench/pull/46) | Open owner PRs. | Await independent domain/maintainer review. |
| ForgeHand | [#24](https://github.com/BehaviorForge/forgehand/pull/24), [#25](https://github.com/BehaviorForge/forgehand/pull/25), [#26](https://github.com/BehaviorForge/forgehand/pull/26) | Previously recorded open; current state not freshly verified. | Recheck PR state and checks before action. |
| Freelancer Escrow DApp | [#4](https://github.com/biswal-prem-5677/freelancer-escrow-dapp/pull/4), [#5](https://github.com/biswal-prem-5677/freelancer-escrow-dapp/pull/5) | Draft security-hardening work. | Keep draft until end-to-end validation is complete. |

### New candidate reviewed — no PR opened

- [Predict-then-Compile #109](https://github.com/sudheervallandas/predict-then-compile/issues/109): expand `audit-mcp` broad-path detection for `$HOME`, `${HOME}`, `/root`, `%USERPROFILE%`, and Windows user-profile paths while keeping nested project directories unflagged.
- Inspected `predict_then_compile/audit_mcp.py`, `tests/test_audit_mcp.py`, `CHANGELOG.md`, `CONTRIBUTING.md`, and related PR #69.
- Attempted to create a feature branch against upstream `main`; GitHub returned HTTP 403 `Resource not accessible by integration`. No branch, commit, file update, or PR was created. Continue only after an authorized fork/branch path is available.

## Repository and CI work

### Secure GraphRAG
- Fixed CI environment mismatch by adding `SECRET_NEO4J_PASSWORD` alongside the service credential.
- Commit: `ad8d371b267539b39a474a16a92401d3de06fa2f`.
- Removed conflicting CodeQL Advanced workflow: `bf52bac6469420596ed14ed1bbe5d93a3c75f979`.
- Quality Gate [run #52347537755](https://github.com/biswal-prem-5677/secure-graphrag-intelligence-system/actions/runs/52347537755) passed frontend build, lint, Python 3.11/3.12/3.13 unit tests, security scan, live-stack integration and verifier quality gate.

### Agentest
- PRs [#1585](https://github.com/srpadmanabhuni/agentest/pull/1585), [#1600](https://github.com/srpadmanabhuni/agentest/pull/1600), [#1603](https://github.com/srpadmanabhuni/agentest/pull/1603) and [#1604](https://github.com/srpadmanabhuni/agentest/pull/1604) were confirmed merged.
- Issue [#1324](https://github.com/srpadmanabhuni/agentest/issues/1324) was completed by external contributor PR [#1620](https://github.com/srpadmanabhuni/agentest/pull/1620); don't count it as authored work.
- Authenticated GraphQL reported read-only access (`READ`); no maintainer role is confirmed.

## Recently resolved / do not reopen without new evidence

- [Open WebUI #37179](https://github.com/open-webui/open-webui/pull/37179): closed under repository contribution rules; do not reopen without satisfying those rules and an explicit invitation.
- [DeepSeek Harness #16754](https://github.com/deepseek-ai/deepseek-harness/discussions/16754): author identified stale custom preset references in `cordis.patch.yml` as root cause and reported the fix. Earlier cache hypothesis is superseded.
- [LlamaIndex #24954](https://github.com/run-llama/llama_index/discussions/24954#discussioncomment-20842571): direct GitHub reply successfully posted.
- [DeepSeek Harness #16747](https://github.com/deepseek-ai/deepseek-harness/discussions/16747#discussioncomment-20842571): direct GitHub technical reply successfully posted.

## 29 December sprint reconciliation

- Author search `author:biswal-prem-5677 created:2026-12-29` returned no newly authored PRs.
- The checked maintainer-gated PRs remain blocked on approval/CI/review; no duplicate comments or unauthorized workflow commands were sent.
- The connected desktop's GitHub CLI was used read-only for inbox retrieval and for four targeted discussion/issue replies; no AURA sessions were touched.
- Notification inbox reviewed. One unrelated unread notification (#16396) was marked read; three actionable/pending notifications remain unread: LangChain #42665, SpeechBrain #3174, and PyTorch #211249.

## Operating rule

No speculative duplicate PRs. Before opening new work, inspect the issue, existing PRs, ownership/assignment, current base/head and CI. If a maintainer gate blocks progress, record the dependency and move to an independently actionable task.


## 29 December notification follow-ups

- [EdgarTools #2265](https://github.com/dgunning/edgartools/discussions/2265): replied to the paper acknowledgement, supplied ORCID, and clarified that the acknowledgement is not a request for authorship.
- [LlamaIndex #24954](https://github.com/run-llama/llama_index/discussions/24954): answered how to reconcile gold evidence when one old chunk splits into multiple descendants.
- [LangChain #42665](https://github.com/langchain-ai/langchain/issues/42665): acknowledged the NFC/NFD regression and committed to include canonical-normalization tests in the held draft; awaiting maintainer assignment.
- [DeepSeek Harness #16747](https://github.com/deepseek-ai/deepseek-harness/discussions/16747): followed up on the fail-open risk when tombstone storage is unreadable; recommended explicit unavailable state and fail-closed retrieval/dispatch.
- [DeepEval #3943](https://github.com/confident-ai/deepeval/discussions/3943): author confirmed name credit in `DETAILS.md`, implementation of the suggested missing-verdict taxonomy, and updated release.
- [DeepSeek Harness #16748](https://github.com/deepseek-ai/deepseek-harness/discussions/16748): author confirmed the durable pause regression now preserves unrelated inbox messages; no further response needed.
- [Microsoft Agent Framework #10842](https://github.com/microsoft/agent-framework/discussions/10842), [LlamaIndex #25033](https://github.com/run-llama/llama_index/discussions/25033), [OpenAI Evals #1874](https://github.com/openai/evals/discussions/1874), [DeepAgents #8900](https://github.com/langchain-ai/deepagents/discussions/8900), [OpenAI Evals #1673/#1879](https://github.com/openai/evals/discussions/1673): read latest author/contributor replies; no additional reply required.
- [Langfuse #22178](https://github.com/orgs/langfuse/discussions/22178): author accepted the task-state/unknown/fallback recommendations for v0.2.
- [DeepEval #4337](https://github.com/confident-ai/deepeval/discussions/4337): reviewed follow-up scorer findings; no further response required.
- [DeepSeek Harness #16766](https://github.com/deepseek-ai/deepseek-harness/discussions/16766): our question about preserving native reasoning and limiting the guard to aborted turns remains pending.
- [SpeechBrain #3174](https://github.com/speechbrain/speechbrain/pull/3174) and [PyTorch #211249](https://github.com/pytorch/pytorch/pull/211249): no new human review; required hosted workflows remain `action_required`.


- [DeepSeek Harness #16629](https://github.com/deepseek-ai/deepseek-harness/discussions/16629#discussioncomment-20857260): replied to the author's new task-boundary question. Recommended explicit request/task/permanent scopes, stable task IDs across compactions and restarts, explicit completion/cancellation, and no expiry inferred from idle time or compaction.

## 29 December open-PR audit

- Rechecked all 13 open authored PRs; no new authored PR today.
- PyTorch #211332 is still open/mergeable. Automated review observations are advisory and need deliberate assessment; no new maintainer review was found.
- PyTorch #211177 and #211249, SpeechBrain #3174, and SGLang #61321 still need maintainer-side CI/review. SGLang #61321 currently reports non-mergeable.
- Ray #69434 remains mergeable with no actionable automated review comment; maintainer CI-trigger confirmation remains pending.
- IndicVoiceBench #46 awaits independent review after the domain-owner clarification. Other owner PRs and Forgehand PRs #24–#26 remain open; latest fetched timelines show no new human review.


## 29 December additional upstream work

- [Langfuse #23022](https://github.com/langfuse/langfuse/issues/23022): posted two evidence-backed comments identifying the `SHOW_NO_DATA` state-machine branch as the likely missing-recovery path and proposing transition-specific regression coverage.
- [PyTorch #211332](https://github.com/pytorch/pytorch/pull/211332): pushed four follow-up commits to the existing fork branch, addressing documentation, parameter naming, exact assertions and allocation feedback; added a summary comment. Latest head `b3294bea456edaa7a204b2d7f0003d7a815d6c54`. Hosted checks still require approval.
- Attempted a review on SpeechBrain #3131 for invalid `max_chunk_size` inputs; GitHub integration returned 403, so no review was posted.
