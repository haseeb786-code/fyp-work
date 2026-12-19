# AI Agent Handoff / Safe Update Playbook

> **Latest direction — Meeting #5, 18 December 2026:** Read [current project context](../CURRENT_PROJECT_CONTEXT.md) and [supervisor notes](../SUPERVISOR_NOTES_2026-12-18.md) before acting. Explicit meeting instructions override conflicting older guidance below. The earlier delivered six-epic baseline remains preserved for traceability; revised scope and individual module assignments await approval. Follow [next deliverables](../NEXT_DELIVERABLES.md), [decision log](../DECISION_LOG.md) and [open questions](../OPEN_QUESTIONS.md). No implementation or test execution is implied.


**Recommended initial prompt for Claude / Codex / ChatGPT / Gemini:**

> You are joining FYP 36. Start with `00_Current_Baseline/README.md`, then read every file in that folder, and `AGENTS.md`. Treat the user's last delivered 35-slide midterm presentation as canonical. Six epics and 18 use cases use the supplied IDs; the 69 source test cases are planned and not executed. Distinguish source facts from assumptions, and architecture targets from working code. Read old Jira/BPMN/Antigravity only as explicitly labeled historical context. Preserve older artifacts in archive. Do not alter clinical authority or privacy rules without review.

## Agent startup sequence
1. Verify repository and git branch; never assume workspace contents match GitHub remote.
2. Read current baseline documents in the order in `README.md`.
3. Use `EPICS_AND_USE_CASES.md` as the only current functional index and `TEST_CASE_CATALOG.md` for exact expected tests.
4. Inspect `IMPLEMENTATION_STATUS.md` before claiming implemented/deployed/passed.
5. If user asks for legacy details, consult `99_Archive/README.md` and historical chat index, mark them **historical**.
6. Identify required change and related US/UC/UI/TC identifiers; scope impact across all relevant documents.
7. Edit on feature branch; preserve prior artifacts and document changes in `CHANGELOG_CONTEXT.md`.
8. Do not transform a demo, mockup, HTML capture, or prior unrelated 20/20 tests into new current 69-test evidence.
9. Medical and privacy decisions remain with authorized humans; request supervisory review for changes to clinical protocol, consent, data disclosure or test expectations.
10. Leave a brief handoff note with modified paths, outstanding questions and source evidence.

## Stable terms
`E1` **Diagnostic**; `E2` **Treatment Plan**; `E3` **Execution**; `E4` **Diagnostic Results**; `E5` **Follow-ups**; `E6` **Community / Researchers / Feedback**.

`US`: user story; `UC`: use case; `UI`: interface route; `TC`: planned acceptance test; `P-101` etc: synthetic patient record IDs. These are *not* independent deployed modules by themselves.

## Non-negotiable constraints
- No autonomous AI diagnosis, prescription, release or plan activation.
- Every selected clinical plan version is independently signed off by the assigned lead.
- Family results require their own one-time lead approval after report.
- Research must pass verified researcher + approved scope + active parent consent, no child identifying fields.
- Clinical consent and research consent are separate.
- Donation payments/funding workflows are outside current six-epic scope.
- Preserve provenance and original assets; never silently overwrite archival evidence.
