# Gemini / Antigravity Agent Instructions — FYP 36

> **Latest direction — Meeting #5, 18 December 2026:** Read [current project context](CURRENT_PROJECT_CONTEXT.md) and [supervisor notes](SUPERVISOR_NOTES_2026-12-18.md) before acting. Explicit meeting instructions override conflicting older guidance below. The earlier delivered six-epic baseline remains preserved for traceability; revised scope and individual module assignments await approval. Follow [next deliverables](NEXT_DELIVERABLES.md), [decision log](DECISION_LOG.md) and [open questions](OPEN_QUESTIONS.md). No implementation or test execution is implied.


**Read [00_Current_Baseline/README.md](00_Current_Baseline/README.md) first; it supersedes this project's older 26-slide baseline and the five-epic advisory.** Follow [AGENTS.md](AGENTS.md) and [00_Current_Baseline/AGENT_HANDOFF.md](00_Current_Baseline/AGENT_HANDOFF.md).

## Current project
**AI Autism Assisted Care System / AI-Assisted ASD Care & Management Platform**. Capital University of Science & Technology (CUST), Department of Software Engineering. Supervisor: **Mr. Shahzad Rafiq**.

| Member | Responsibility (planned) |
| --- | --- |
| Abdul Haseeb (Team Lead) | AI workflow and RAG/safety design, integration, evaluation |
| Muhammad Taha | Backend, clinical records, consent, RBAC and data design |
| Raja Mustafa | Frontend/mobile UI and clinical portal design |

## Current delivered presentation = six epics

- **E1 Diagnostic:** UC-001 parent evidence and consent; UC-002 clinician findings/AI review; UC-003 lead diagnostic report approval.
- **E2 Treatment Plan:** UC-005 lead approves selected plan individually; UC-006 specialist separate plan; UC-007 pharmacist medicine plan review.
- **E3 Treatment Execution:** UC-008 therapy sessions; UC-009 approved medicine schedule; UC-010 parent home observations; UC-011 caretaker logs.
- **E4 Diagnostic Results:** UC-022 lead approves family result; UC-004 parent reads own approved result.
- **E5 Follow-Ups:** UC-012 appointments/reminders; UC-013 lead progress review, continue or propose revision.
- **E6 Community / Researchers / Feedback:** UC-014 community; UC-015 scoped counselling; UC-016 verified authorized research; UC-020 parent research consent.

**18 user stories / 18 UCs / 18 UI routes / 69 planned tests, all Not run in last delivered deck.** Preserve exact US/UC/UI/TC ID map: [traceability](00_Current_Baseline/EPICS_AND_USE_CASES.md) and [test catalog](00_Current_Baseline/TEST_CASE_CATALOG.md).

Main sequence **E1 → E2 → E3 → E5**; E4 branches off after E1; E6 independent. Patient is subject of care **without login**. Each plan version gets its own lead approval. AI is advisory; no AI diagnosis or independent plan activation. Pharmacist cannot alter prescription. Family result approval is separate from diagnostic report approval. Research access = verification + authorized scope + active parent consent, non-identifying fields only. Research consent revocation does not change clinical consent. Donation workflows are future-only.

## Architecture distinction

Earlier local design documents propose Flutter, Next.js, FastAPI, PostgreSQL, LangChain/LlamaIndex RAG, XGBoost/Random Forest and encrypted clinical storage. They are **target specifications**, not verified implementation in this GitHub repo. Older JS community/referral/research prototype and Jira E1–E3 use **legacy, conflicting** epic labels. Do not transform historical 20/20 prototype tests into current 69-test passes. Old BPMN 7.7 donor workflows are out of current delivered scope, and old `n<5` research masking does not replace latest no-arbitrary-minimum source requirement.

## Context navigation
- [Current baseline](00_Current_Baseline/README.md)
- [Agent handoff](00_Current_Baseline/AGENT_HANDOFF.md)
- [Implementation status](00_Current_Baseline/IMPLEMENTATION_STATUS.md)
- [Decisions](00_Current_Baseline/DECISIONS_AND_OPEN_ITEMS.md)
- [Archive](99_Archive/README.md)
- [Antigravity chat history](.agents/context/INDEX.md) — historical only
- Jira: `https://fyp-001.atlassian.net`, project `F3AAA`. Prior Jira IDs are historical and **not migrated or renamed** in live Jira through this repository-only change.

Do not fabricate functional code, deployed ML models, clinical outcomes, security validations or test execution evidence. Document any new supervisor decision in the dated context change log.
