# FYP 36 — CURRENT APPROVED WORKING BASELINE

> **Latest direction — Meeting #5, 18 December 2026:** Read [current project context](../CURRENT_PROJECT_CONTEXT.md) and [supervisor notes](../SUPERVISOR_NOTES_2026-12-18.md) before acting. Explicit meeting instructions override conflicting older guidance below. The earlier delivered six-epic baseline remains preserved for traceability; revised scope and individual module assignments await approval. Follow [next deliverables](../NEXT_DELIVERABLES.md), [decision log](../DECISION_LOG.md) and [open questions](../OPEN_QUESTIONS.md). No implementation or test execution is implied.


**Effective reference:** latest delivered midterm presentation uploaded as `mid term pptx(1).pptx` (35 slides, supplied 10 December 2026; reviewed 11 December 2026). **Project:** AI Autism Assisted Care System / AI-Assisted ASD Care & Management Platform. **Supervisor:** Mr. Shahzad Rafiq. **Team:** Abdul Haseeb, Muhammad Taha, Raja Mustafa.

> Start here. This directory is the **single current text baseline** for all assistants, documentation, use cases and implementation planning. The binary 35-slide presentation was supplied in the ChatGPT project but was **not present on GitHub during this re-baseline**. Its verified slide content is transcribed here. Do not claim the original PPTX is stored here until it has actually been uploaded.

## Required reading order for any new AI agent

1. [EPICS_AND_USE_CASES.md](EPICS_AND_USE_CASES.md) — six epics, 18 canonical US/UC/UI mappings, actors, success conditions, and actual workflow order.
2. [TEST_CASE_CATALOG.md](TEST_CASE_CATALOG.md) — 69 **planned** positive/negative/safety test cases with inputs and expected outputs; none marked executed.
3. [STAKEHOLDERS_AND_PERMISSIONS.md](STAKEHOLDERS_AND_PERMISSIONS.md) — nine stakeholder groups, ownership, consent, clinical boundaries.
4. [PRESENTATION_AND_UI_EVIDENCE.md](PRESENTATION_AND_UI_EVIDENCE.md) — slide map, actual-vs-historical screenshots, references, source limitations.
5. [DECISIONS_AND_OPEN_ITEMS.md](DECISIONS_AND_OPEN_ITEMS.md) — supervisor reconciliation, non-negotiable rules and unresolved questions.
6. [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) — aspirational architecture versus observed GitHub implementation.
7. [AGENT_HANDOFF.md](AGENT_HANDOFF.md) — maintenance and handoff checklist.

## Current verified counts

| Domain | Current scope |
| --- | --- |
| Epics | **6**: E1 Diagnostic; E2 Treatment Plan; E3 Treatment Execution; E4 Diagnostic Results; E5 Follow-ups; E6 Community, Researchers & Feedback |
| User stories / use cases / primary UI routes | **18 / 18 / 18**; keep supplied IDs, including gaps and UC-022 |
| Planned test cases | **69** with explicit inputs/actions/expected outputs; **Not run** in uploaded deck |
| Stakeholder groups | **9**; child is a care subject, **not** a system user |
| AI clinical authority | **None**; assigned lead physician reviews and approves clinical outputs |
| Current screenshots | Six labeled actual HTML captures, two historical HTML captures, and ten UI-control references — not 18 verified live screenshots |

## Exact workflow

**E1 approved diagnostic report → E2 independent, lead-approved plans → E3 execution → E5 follow-up review (revision returns selected plan to E2).** E4 is a separate family-result branch available after E1 report approval; one family-summary approval makes the reviewed result visible. E6 contains independent permissioned community, counselling and research interactions.

**Source precedence:** this 35-slide delivered presentation + its speaker notes > newer documented supervisor corrections explicitly adopted here > earlier six-epic 26-slide reference > pre-baseline prototype/Jira/BPMN/legacy vision > old Antigravity transcripts. Conflicts must be explicitly logged, not silently blended.

**No fabricated implementation claims.** This is a design/requirements baseline. Planned AI, security and mobile/web/backend architecture must not be described as deployed. This repo's older Jira labels E1/E2/E3 refer to different epics and must never be silently mapped to current E1/E2/E3.
