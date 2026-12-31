# Supervisor update and delivery goal
**Received in team group: 31 December 2026.** Students were directed to read the shared documents, plan the system especially the PPTX architecture, begin implementation, and present a complete frontend mockup with actions on Tuesday. No meeting that day. Tuesday = 5 January 2027 (PKT).

## Reference documents (read original copies before clinical implementation)
| Original source | Relevant sections | Authority |
|---|---|---|
| ASD CareAssist care process and requirements.pdf (28 Dec 2026, Shahzad; 15 pages) | pp1–2 roles; p5 TO-BE swimlane; p6 gates; p7 T1–T4 and limits; pp8–11 FR/NFR; pp11–12 FHIR; pp13–14 deferred prediction, licensing and confirmations | Current business process and requirements |
| Applied_NLP_in_ASD_CareAssist.pptx (17 slides, Shahzad Rafiq) | slides 3–10 language pipeline, context/negation/transformers; 11–12 model families and proposed applied models; 13 evidence-grounded RAG; 14 safeguards; 15 pipeline synthesis; 16 four-tier architecture and job queue; 17 physician feedback | Current tech architecture |
| 31 Dec group request | Development planning, active mockup with actions and Tuesday demo | Milestone |

Original files were reviewed from the supplied attachments. This public repository stores engineering summaries only; ask user for original files if additional reading needed. No publication rights for raw group-shared files assumed.

## Adopted pilot scope
One governed care record; six human roles (guardian/caregiver, patient, clinician, therapist/counselor, clinical coordinator, administrator) and one patient-care AI Clinical Coordinator. Clinical governance council defines approved protocols and later reviews research requests; donors, researchers, pharmacists and community partners are not core pilot portals.

P0 = FR-01–16, B1–B14. P1 = FR-17–21 (medication tracking, behavior/event logs, secure messaging, research and community resources). P2 = FR-22–23 (live FHIR exchange, validated predictive/diagnostic models subject to authorization). Only a FHIR export/import demonstrator is proposed for pilot. No AI diagnostic scoring, risk likelihood, or autonomous prescribing. Screening uses approved licensed instruments in the future; mock uses explicitly illustrative intake questions, no risk score.

## Target Tuesday demonstration
Use a fictional child and seeded roles. Demonstrate registration/link, scoped consent grant/withdrawal, intake and simulated screening, async document processing/gaps/urgent flag, referral and booking, evidence-linked brief and human clinical decision, AI plan draft from demo library, clinician approval, home/patient activities and therapist session, trend review and clinician-approved change with plan versions and audit. Show negative paths: consent missing, missing items, urgent case, unauthorized role, draft hidden, AI unavailable, no-ASD referral/discharge. Provide one integrated local app with mock data and actions; actual backend, ML inference, privacy guarantees and clinical validation are later work.

## Differences from previous plan
| Previous reference | New baseline |
|---|---|
| Older broad stakeholder ecosystem (9/10 roles); child no login | Six pilot human roles; age/ability-appropriate patient experience; extended roles later |
| Prior two-tier ML ASD risk classifier + RAG | Clinical NLP evidence extraction/tagging/synthesis/gaps; no diagnostic prediction in pilot |
| Pb six epics / 25 stories / 54 planned tests | Preserve these historical IDs; CA-E01–06 workstreams trace the new PDF's FR numbers and B steps |
| Week-one intake only; later treatment | Tuesday show full mockup across core care journey (mock actions, not full product) |
| Four 18–20 Dec draft documents | Superseded where inconsistent; retained for provenance and academic template work |
