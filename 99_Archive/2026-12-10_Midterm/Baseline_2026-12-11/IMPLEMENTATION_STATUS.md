# What Is Actually Implemented? — Evidence Register

**Baseline date:** 11 December 2026. Distinguish `specified`, `demo/HTML implemented`, `verified tested`, and `production deployed`. They are not interchangeable.

| Component | Evidence currently available | Status / warning |
| --- | --- | --- |
| Current six-epic requirements | Uploaded final 35-slide midterm, faithfully transcribed in this folder | **Documented**, not equivalent to delivered code |
| E1–E6 use cases and UI mappings | 18 stories/UCs/UI routes and 69 synthetic expected tests | **Designed; current 69 tests marked Not run** |
| Six HTML interface captures | UI-001, UI-002, UI-003, UI-005, UI-006, UI-007 in supplied presentation | **Actual HTML UI captures**, not production test results |
| Two historical interface captures | UI-012 and UI-015 | **Historical screenshots**, not current verified interface captures |
| Ten additional interface mappings | UI control references | **Controls referenced, no current capture** |
| AI workflow panels in screenshots | Captures visibly say **Simulated**, offline demonstration | **No diagnostic or prescribing AI demonstrated** |
| Older community/referral/research prototype | Earlier architecture audit describes JS prototype with synthetic state and historical 20/20 tests | **Different legacy epics/IDs**; must not claim covers current six epics |
| GitHub repo `06_Prototype_and_Jira/` | Jira import CSV and Markdown key mapping; standalone executable prototype not visible in this connected repo snapshot | **No new clinical app implementation verified here** |
| BPMN 7.1–7.7 | XML specification files and viewer, earlier drafts with additional donations/research policy | **Legacy process specification**; some flows conflict with current scope |
| Target Flutter/Next.js/FastAPI/PostgreSQL/ML/RAG | Older GEMINI.md and system architecture design | **Target architecture**, not established code implementation in connected repo |
| Encryption, consent enforcement, deployed RBAC | Requirements and proposed architecture diagrams | **Not verified production controls** |

## Older audit caveat

A local `ARCHITECTURE.md` audit supplied with the project notes says there was a separate 1,678-line JavaScript prototype covering old **E1 Community / E2 External Practices / E3 Researchers** and historical `20/20` Playwright passes. That numbering does not match current delivered midterm **E1 Diagnostic / E2 Treatment Plan / E3 Execution**. The older audit also proposes small-cell suppression `n<5`, while the latest presentation explicitly refuses arbitrary group size. **Archive older implementation evidence by its original IDs rather than recasting it as current test evidence.**

## How to prove each current use case implemented

Link exact source path/commit; run the matching synthetic fixture; attach actual output, logs and UI capture; mark each `TC-...` PASS/FAIL only after execution. Also show ownership/auth, role/lead checks and consent restrictions in code, not only as screenshots. Never invent missing code paths or falsely say clinical model is active.
