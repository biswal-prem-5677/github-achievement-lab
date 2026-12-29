# Active Work Register

**Snapshot date:** 29 December 2026 (Asia/Kolkata)

This register tracks the highest-priority open items and their next action. Recheck each linked GitHub item before acting; a snapshot is not a live feed.

## External pull requests and issues

| Project | Item | State at last check | Next action / gate |
|---|---|---|---|
| PyTorch | [#211332](https://github.com/pytorch/pytorch/pull/211332) | Open, mergeable; head `7bd2a26a1efa297fc1595e1af3a85e15b8673f6c`. `test_verification.py`: 16 passed; focused InputObserver regression: 1 passed (3 subcases). | Four hosted workflows `action_required`; full InputObserver module not run (pandas unavailable); await authorization and human review. |
| PyTorch | [#211249](https://github.com/pytorch/pytorch/pull/211249) | Open, currently non-mergeable; four hosted workflows `action_required`. | Resolve mergeability and await maintainer authorization; full tests were not run locally. |
| SpeechBrain | [#3174](https://github.com/speechbrain/speechbrain/pull/3174) | Open; three hosted workflows `action_required`. | Maintainer authorization required. |
| LangChain | [#42665](https://github.com/langchain-ai/langchain/issues/42665) | Open, unassigned. | Add NFC/NFD coverage for Japanese kana and accented Latin; wait for maintainer assignment before submission. |
| SGLang | [#61321](https://github.com/sgl-project/sglang/pull/61321) | Open; focused CI rerun needs maintainer action. | Wait for authorized rerun; don't infer tests passed. |
| Ray | [#69434](https://github.com/ray-project/ray/pull/69434) | Open; review/CI trigger confirmation pending. | Await maintainer response. |
| IndicVoiceBench | [#24](https://github.com/biswal-prem-5677/indicvoicebench/pull/24), [#46](https://github.com/biswal-prem-5677/indicvoicebench/pull/46) | Open owner PRs. | Await independent domain/maintainer review. |
| ForgeHand | [#24](https://github.com/BehaviorForge/forgehand/pull/24), [#25](https://github.com/BehaviorForge/forgehand/pull/25), [#26](https://github.com/BehaviorForge/forgehand/pull/26) | Previously recorded open; current state not freshly verified. | Recheck PR state and checks before action. |
| Freelancer Escrow DApp | [#4](https://github.com/biswal-prem-5677/freelancer-escrow-dapp/pull/4), [#5](https://github.com/biswal-prem-5677/freelancer-escrow-dapp/pull/5) | #4 closed unmerged; #5 open draft. | Keep #5 draft until end-to-end validation is complete; do not count #4 as open. |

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
- [PyTorch #211332](https://github.com/pytorch/pytorch/pull/211332): pushed the fifth follow-up commit, `7bd2a26a1efa297fc1595e1af3a85e15b8673f6c`, extending the integer-overflow fix to `InputObserver.check_discrepancies` and adding three regression subcases (int8, uint8, adjacent int64 above 2^53). `test_verification.py`: 16 passed; focused InputObserver regression: 1 passed (3 subcases). Ruff checks and `git diff --check` passed. The full InputObserver module was not run because pandas is unavailable. Four hosted workflows remain `action_required`; maintainer authorization and human review are pending.
- Attempted a review on SpeechBrain #3131 for invalid `max_chunk_size` inputs; GitHub integration returned 403, so no review was posted.


## 29 December notification reconciliation — latest sweep

- Re-fetched the authenticated GitHub notification feed. Five authored Agentest PR notifications (#1585, #1600, #1601, #1603, #1604) were confirmed merged; their merges were already included in the verified 44 authored-merged total. Agentest #1620 was an external merge and was excluded from authored totals.
- Cleared those six resolved Agentest notification threads and the self-generated PyTorch #211332 comment notification after checking their full PR timelines. One unread thread remains: LangChain #42665, where maintainer assignment is still pending.
- Corrected the malformed punctuation in the latest LangChain #42665 comment. No duplicate PR or repeated reply was created.
- PyTorch #211332 now points to `7bd2a26a1efa297fc1595e1af3a85e15b8673f6c`; its four required hosted workflows are `action_required`, not failed. No human maintainer review is present.
- Candidate screen: PyTorch #211556 duplicates #208949; LangChain #42689 has competing closed PRs #42690/#42691; Ray #69426 has competing open PRs #69427/#69473; Ray #69444 already has PR #69451. These were not duplicated.
- Ray #69452 (JSONL schema inference) and #69414 (Decimal standard-deviation precision) are held for source-level reproduction and a suitable Ray/PyArrow test environment. No claim or PR was opened.


### Ray #69414 — source-level reproduction

- [Issue #69414](https://github.com/ray-project/ray/issues/69414) has no matching open PR in the current search.
- Root cause confirmed: `TableBlockAccessor.sum_of_squared_diffs_from_mean` drops the supplied mean; Decimal Std also mixes float M2 values with Decimal means during combine.
- PyArrow-only reproduction confirms both the single-block precision error and the multi-block TypeError. Do not simply cast the Decimal mean to float: that passes the small reproduction but can erase small differences in high-magnitude 38-digit inputs. A correct design must retain adequate Decimal precision for block means/deltas and convert only the squared-difference accumulator to the public float64 result, with explicit precision-38 tests.
- No code change or PR was made: the device lacks the Ray package needed to run the relevant Ray tests. Existing `ray-69428` worktree was not touched.
- Ray's root `AGENTS.md` requires a human submitter to understand and defend every changed line, run relevant tests locally, and state in the PR description that AI assistance was used. Pure code-agent PRs are prohibited. No PR will be opened until these gates are met.
- Next gate: use a suitable Ray-enabled development environment, validate the high-precision Decimal algorithm (including scale-0 and precision-38 inputs), then implement and run `test_hash_shuffle_v2.py` plus Dataset aggregation tests.


## 29 December live recheck — 10:18 Asia/Kolkata

- PyTorch #211332: open, non-mergeable at head `7bd2a26a1efa297fc1595e1af3a85e15b8673f6c`; latest timeline contains the author's validation update and Copilot quota notices, not a maintainer review.
- PyTorch #211249: open, draft, non-mergeable; no new maintainer response.
- SpeechBrain #3174: open, mergeable; no new maintainer response.
- SGLang #61321: open, non-mergeable; the focused CI rerun remains maintainer-gated.
- Ray #69434: open, mergeable; no new maintainer response.
- IndicVoiceBench #46: open, mergeable; no new independent review found.
- Aegis Stack #2551 was inspected as a possible new test-only contribution. No matching PR exists, but CONTRIBUTING.md requires a claim comment before work and the test must run in a generated app. No claim or edit was made because a ready local test environment is unavailable.
- No new authored PRs or substantive replies were created in this recheck. The daily totals remain 0 new PRs and 9 verified substantive replies; meaningful activities are unverified.


## 29 December expanded repository sweep — 13:05 Asia/Kolkata

- Searched new projects across Python frameworks, AI agent libraries, ML tooling, data engineering, and developer infrastructure.
- Excluded candidate issues when a competing PR already existed, an author had declared intent to implement, an issue was assigned, or the repository's contribution policy required maintainer approval / restricted external PRs.
- Next candidate for independent investigation: [pallets/flask#6208](https://github.com/pallets/flask/issues/6208). No assignee, issue comments, or matching PR were found at the time of the check. It concerns a possible context leak when a view creates a `stream_with_context` generator and subsequently raises. Before coding, confirm the lifecycle behavior and design a regression test; this is not yet claimed or implemented.
- No GitHub mutation was made in this sweep. Existing PRs were left untouched.


## Flask #6208 — lifecycle analysis and execution gate (29 December)

- Compared `stream_with_context` on current `main` with `3.1.3`. The current implementation enters the combined `AppContext` before yielding its setup sentinel; `3.1.3` captured the contexts first and pushed them only after the sentinel when the response stream was iterated. This supports the issue's reported failure when a view creates the wrapper and aborts before returning it.
- Regression test design: reproduce the issue through `app.test_client().get('/')`; assert the 400 response, that teardown has already run, and that `has_request_context()` is false. Keep the existing successful streaming and session-preservation tests passing.
- No code or PR yet. Local Flask/Werkzeug dependencies are absent, network clone is blocked, the user has no Flask fork, and the available GitHub integration cannot create forks or push to upstream. Do not create an untested PR. Next gate is an authorized fork plus a test-capable environment.


## Pallets Flask #6208 — STOP: project AI policy

- The Pallets LLM/AI policy explicitly states that AI-generated contributions are closed on sight and obfuscation may result in account blocking; it covers code, tests, PR text, comments, and other interactions. Source: https://palletsprojects.com/contributing/llm-ai
- Before discovering this policy, a two-commit branch `fix-stream-with-context-aborted-view` was created in `biswal-prem-5677/flask` with a proposed lifecycle fix and regression test. No PR or issue comment was submitted and no tests were run. Do not submit, clean up, or reuse this AI-assisted branch for Pallets. Stop work on Flask #6208 and screen policies before any future code changes.
