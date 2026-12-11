# Six Current Epics — 18 User Stories / Use Cases

**Authoritative source:** latest supplied 35-slide midterm evaluation, especially feature slides 6–23, whole-system sequence on slide 24 and traceability matrix on slide 25. Epic numbering is **not** the full temporal order. Preserve all original use-case IDs.

## Clinical flow and independent branches

~~~mermaid
flowchart TD
 A["E1 Diagnostic: consent + screening + clinical review + approved diagnostic report"] --> B["E2 Treatment Plan: each independent specialty / medicine plan approved by lead"]
 B --> C["E3 Treatment Execution: sessions + medicine schedules + home/caretaker records"]
 C --> D["E5 Follow-Ups: appointment + outcomes; continue or revise"]
 D -->|"selected plan revision, pending approval"| B
 A --> E["E4 Diagnostic Results: family summary reviewed and approved by lead; visible to own parent"]
 F["E6 Community / Counselling / Research: independent permissioned services"]
~~~

### E1 — Diagnostic (3 stories; 12 tests)

- **US-001 → UC-001 → UI-001 — Parent/guardian: Submit consent and screening.** Own registered child; enter history, screening responses and requested documents; grant clinical consent; submit. **Output:** complete, consented submission appears in assigned physician's queue. Blank answers, missing requested evidence, wrong ownership or declined consent block a completed submission.
- **US-002 → UC-002 → UI-002 — Assigned physician/psychologist: Assess findings and review AI advice.** Submitted screening and active consent; examine evidence, record independent clinical findings, optionally request AI assistance, accept/reject advice. **Output:** clinician findings and AI decision saved separately; accepting AI advice **does not** approve a report. Missing evidence can be requested.
- **US-003 → UC-003 → UI-003 — Assigned lead physician: Approve diagnostic report.** Completed evidence and findings, active consent; review and approve formal report. **Output:** approved diagnostic report supports E2 planning. Report approval does **not** itself activate treatment or approve family wording.

### E2 — Treatment Plan (3 stories; 11 tests)

- **US-005 → UC-005 → UI-005 — Lead physician: Approve each clinical plan separately.** Approved diagnostic report and active consent; physician may author own clinical plan when applicable; review selected plan version, optional AI/medicine feedback; approve or return with reason. **Output:** only the approved *selected* version activates; previous version of that same plan becomes superseded; unrelated active specialty plans remain unchanged. AI acceptance is not approval.
- **US-006 → UC-006 → UI-006 — Assigned specialist: Submit separate specialty plan.** Create goals, activities, schedule for own discipline (speech/physical/behavioral); submit independently with owner, version and pending approval. Cannot edit another specialist's plan or self-activate.
- **US-007 → UC-007 → UI-007 — Assigned pharmacist: Review medicine-care plan.** Use existing physician instructions; document review and concerns, submit separate medicine-care plan for lead approval. **Never** change prescribed dose/instructions; pending plan stays inactive.

### E3 — Treatment Execution (4 stories; 15 tests)

- **US-008 → UC-008 → UI-008 — Assigned specialist: Record session.** Use *active approved* plan, selected activity, valid date/duration, outcome and observations. **Output:** record linked to correct child, specialist and plan. Missing/negative fields or pending plan are blocked.
- **US-009 → UC-009 → UI-009 — Assigned pharmacist: Share approved medicine schedule.** Schedule an active medicine-care plan, preserve physician prescription, save date range/time. **Output:** authorized caregivers view approved schedule; invalid ranges, unapproved plans and Rx edits are rejected.
- **US-010 → UC-010 → UI-010 — Parent/guardian: Record home observations.** Own child, consent and assigned approved home activity; log outcome and required observations. **Output:** authorized care history updated. Blank observations and other-child access rejected.
- **US-011 → UC-011 → UI-011 — Assigned caretaker: Record care and medicine status.** Assigned child, approved activity and (for medication status) active approved schedule; log routine observation and Taken/Missed status. **Output:** care history updated with unchanged prescription; unassigned access, blank status or revoked assignment blocked.

### E4 — Diagnostic Results (2 stories; 7 tests)

This is a **separate branch after E1**, not a gate for E2. Formal diagnostic report approval and family-summary approval are distinct.

- **US-022 → UC-022 → UI-022 — Lead physician: Approve reviewed family results.** Approved E1 report, consented family-friendly wording; review findings and optional AI advice, approve the family version. **Output:** *one* physician approval makes the reviewed family result visible to the authorized parent. Unapproved family wording stays hidden; AI acceptance and non-lead access never approve it.
- **US-004 → UC-004 → UI-004 — Own registered parent: View approved family results.** System checks ownership plus approval before displaying understandable visual/plain-language results. Pending results or results of another child are hidden.

### E5 — Follow-Ups (2 stories; 8 tests)

- **US-012 → UC-012 → UI-012 — Parent or authorized clinician: Manage follow-up appointments.** Book available slot; confirm and see reminder; reschedule/cancel. **Output:** latest appointment/reminder state is stored; occupied slot cannot double-book.
- **US-013 → UC-013 → UI-013 — Assigned lead physician: Review outcomes and revise plans.** Inspect sessions, home observations and AI feedback; decide **Continue** or **Revise**. **Output:** continue keeps current active plan; revise creates a pending version that returns to individual E2 approval, leaving old approved care active. Missing records are displayed as missing, not fabricated progress.

### E6 — Community, Researchers & Feedback (4 stories; 16 tests)

- **US-014 → UC-014 → UI-014 — Permitted community user: Share post/reply under alias.** No private child record in posts. Block blanks, reject private contacts, hold unsafe dosage advice from publication.
- **US-015 → UC-015 → UI-015 — Authorized genetic/marriage counsellor: Record consented referral feedback.** Only scoped, assigned referral and summary; save feedback for authorized professionals. Revoked consent, unrelated referrals and blanks block writes.
- **US-016 → UC-016 → UI-016 — Verified, authorized researcher: Access permitted research data.** All three gates: **verification + purpose/scope authorization + current parent research consent**; return only non-identifying approved fields (example: month, discipline, duration, outcome). No child names, contacts, record IDs or profiles. Latest deck explicitly says **no arbitrary minimum group size**.
- **US-020 → UC-020 → UI-020 — Parent: Manage research consent.** Own child's permission is purpose/scope-specific; grant, decline or revoke. Revocation excludes child from *later* researcher results and **does not** revoke separate clinical-care consent.

## Complete traceability index

| Epic | User story | Use case | UI | Test case IDs |
| --- | --- | --- | --- | --- |
| E1 | US-001 | UC-001 | UI-001 | TC-001-01..04 |
| E1 | US-002 | UC-002 | UI-002 | TC-002-01..04 |
| E1 | US-003 | UC-003 | UI-003 | TC-003-01..04 |
| E2 | US-005 | UC-005 | UI-005 | TC-005-01..04 |
| E2 | US-006 | UC-006 | UI-006 | TC-006-01..04 |
| E2 | US-007 | UC-007 | UI-007 | TC-007-01..03 |
| E3 | US-008 | UC-008 | UI-008 | TC-008-01..04 |
| E3 | US-009 | UC-009 | UI-009 | TC-009-01..04 |
| E3 | US-010 | UC-010 | UI-010 | TC-010-01..03 |
| E3 | US-011 | UC-011 | UI-011 | TC-011-01..04 |
| E4 | US-022 | UC-022 | UI-022 | TC-022-01..04 |
| E4 | US-004 | UC-004 | UI-004 | TC-004-01..03 |
| E5 | US-012 | UC-012 | UI-012 | TC-012-01..04 |
| E5 | US-013 | UC-013 | UI-013 | TC-013-01..04 |
| E6 | US-014 | UC-014 | UI-014 | TC-014-01..04 |
| E6 | US-015 | UC-015 | UI-015 | TC-015-01..04 |
| E6 | US-016 | UC-016 | UI-016 | TC-016-01..04 |
| E6 | US-020 | UC-020 | UI-020 | TC-020-01..04 |

**Critical difference from older sources:** legacy Jira calls Community "E1", External Practices "E2" and Researchers "E3". That **is not** this current E1/E2/E3. Preserve historical IDs only as legacy labels; do not migrate automatically.
