# Supervisor Advisory & Re-Baseline (9 December 2026)

**Supervisor:** Mr. Shahzad Rafiq  
**Status:** Active baseline for all upcoming Chapter 2 / Presentation / Prototype work. Previous `E1–E11` stakeholder-grouped chapters and midterm slides were retired per supervisor review.

---

## 1. Core Clinical Workflow & Required 5 Epics
1. **Epic 1 — Patient Diagnostic Process:** Explicit diagnostic steps as User Stories (`US-001`, `US-002`, `US-003`...) → AI Assistance / Feedback → Human-in-the-Loop (Doctor Approval/Rejection) → Final Results.
2. **Epic 2 — Treatment Plan Creation:** Actor: Doctor / Physician. Doctor defines Hypothesis (`Hypothesis 01`, etc.) and creates Treatment Plan → AI Assistance (suggestions on top of the plan) → Human Approval (Doctor).
3. **Epic 3 — Treatment Execution Management:** Specialist record entry for Physiotherapy, Speech Therapy, Medicine / Medicine Scheduling, Parents' Supervision & Observation Management, and Follow-ups Management.
4. **Epic 4 (Cross-Cutting) — Ongoing AI Assistance for Scheduling & Execution:** Assists Parents, Doctors, and Therapists with scheduling and schedule execution based on incoming records/feedback.
5. **Epic 5 (Combined) — Community, Feedback & Researchers:** Combined into **one single concise Epic** (do not create separate bloated sections).

## 2. Critical Rules & Corrections
- **NEVER say `"AI Draft"`** or imply autonomous diagnosis/agents. Frame strictly as **AI Assistance / Feedback + Human-in-the-Loop (Doctor Approval/Rejection)**.
- **Remove irrelevant/copy-pasted items:** `Arabic login`, `Risk triangle progress chart`, `3-point allergy check`, `Sign-off`, `Goal link`, `Client-Server Architecture` slide, messy custom backlog diagram, and supervisor's own reference guideline diagrams.
- **Clarity in Context/Screening Diagram:** Do not use unlabeled `"Intake"` or `"Audit"`. Explicitly label `"Patient Screening"`, list incoming documents (`Document 1`, `Document 2`, patient history/forms), show screening steps, AI checking missing documents/suggesting, and Human Approval.

## 3. Required 10-Slide Presentation Order
1. Introduction
2. Problem Statement
3. Stakeholders Profile
4. Context Diagram & Screening Workflow
5. Epics & User Stories (5-Epic clinical workflow)
6. Scrum Model (optional — standard Product Backlog → Sprint Backlog → 1/2-week Sprint → Increment)
7. Use Cases & Use Case Descriptions (explicitly referencing `US-001`, etc.)
8. System Sequence Diagrams (SSDs)
9. User Interfaces (UI Mockups per User Story)
10. Test Cases (mapped to User Stories)
