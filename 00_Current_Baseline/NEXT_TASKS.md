# Development plan — milestone Tuesday 5 Jan 2027 (PKT)

## Connected workspace handoff
- [x] Redesign role workspaces and verify cross-case workflows, consent, clinician review and mobile navigation. See [evidence](CONNECTED_AUDIT.md).
- [ ] Haseeb — rehearse the complete flow and case 004 on the presentation laptop. Check projector contrast, keyboard navigation and mobile touch interaction.
- [ ] Team — record review feedback, confirm the licensed instrument, approved activities, urgent rules, labelling protocol and infrastructure before real integration.


## 2 January checkpoint
- [x] Reconcile supervisor workflow, queue timing, clinician labels, approvals and role actions with January Pages changes.
- [ ] Haseeb and team — [rehearse](TUESDAY.md) on the actual laptop. Check projection, keyboard focus, live hosting and backup. Record supervisor feedback on 5 January.
- [ ] Confirm proposed E04–06 ownership, clinical gates, screening licence and deployment approach before moving to real data.

The user approved continuation in the existing repository, latest architecture precedence, responsive web, all six human roles, simulated backend/AI for Tuesday, and workstream restructuring as needed. The team split below is a proposed implementation assignment preserving Haseeb/ Mustafa/ Taha E01/E02/E03 ownership intent; supervisor confirmation still pending.

| Date | Goal | Owner(s) | Proof |
|---|---|---|---|
| 31 Dec | Dated baseline, source mapping, shared contract, frontend startup | Haseeb + all | commit, requirements and runnable source |
| 1 Jan | Navigation, responsive role UX, guardian link/consent/intake, queue | Haseeb + Mustafa | click path, negative cases |
| 2 Jan | Coordinator appointments/gaps/urgent, clinician evidence/assessment, async mock NLP | Mustafa + Taha + Haseeb | connected state and role gate checks |
| 3 Jan | Plan draft/approval, family/patient activities, therapist session and versioned follow-up | Taha + Mustafa | complete B1–14 flow |
| 4 Jan | End-to-end browser QA, FR mapping, missing controls, responsive evidence, rehearsal | All; cross-review | test results with revision, defects, demo walkthrough |
| 5 Jan | Show integrated mockup in supervisor review | All | live demo, feedback and new decisions |

## Immediate backlog
- [x] Implement the B1–B14 synthetic frontend and map FR01–16. [Audit and limitations](IMPLEMENTATION_STATUS.md).
- [x] Run both browser journeys, desktop and phone-width main flow, service tests, typecheck and build. Capture screens.
- [ ] Haseeb and team — rehearse the README walkthrough on the presentation laptop, check projector readability and keyboard navigation, and reset before presenting. Keep the manual referral path as backup.
- [ ] Confirm proposed ownership and clinical review gates with the supervisor. Record feedback and decisions with dates.
- [ ] Select the backend and hosting, validate licences, data governance and NLP evaluation. Check Urdu, accessibility, connectivity, recovery and FHIR requirements before pilot release.

## Team work
Haseeb: E01, E06, service/AI boundary, test/evidence and coordination. Mustafa: E02, role dashboards, E05 therapist/progress UI, responsive design. Taha: E03 clinical workflow, E04 plan service and E05 version approval, data contracts. All must understand project, use one state model, avoid duplicate API schemas, review another member's branch and record completed evidence.

Definition of ready: linked FR/B, screen, action, fixtures, success/failure criteria, owner. Definition of demo done: integrated clickable UI, no inert critical button, explicit errors, mock state persists, tests and known gaps documented. Production Done additionally requires real server auth, data/clinical validations, NFR QA and supervisor/user acceptance. Do not use mock demo as 30% completion measure.
