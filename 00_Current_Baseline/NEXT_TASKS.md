# Development plan — milestone Tuesday 5 Jan 2027 (PKT)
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
- [x] Read and reconcile supervisor documents; update agent entrypoints and preserve historical scope.
- [x] Install dependencies, run service tests, type-check and build final frontend source (see evidence status).
- [ ] Run frontend in a browser-capable environment; verify the exact revision in desktop and mobile browser.
- [ ] Complete any missing FR01–16 screen/action and role/record checks; test workflow from clean data and negative branches. Prioritize manual workflow with unavailable AI and incomplete evidence.
- [ ] Review visual polish, accessibility, Urdu-readiness and offline draft behavior; simple mobile interactions. Implement only P0 before stretch modules.
- [ ] Record test results with exact actual output, date/tester and commit. Collect screenshots, independent QA and walkthrough.
- [ ] Make Tuesday demo rehearsable: parent grants consent → intake → coordinator queues NLP → clinician handles urgent concern if any → coordinator requests gaps/books → clinician reviews source brief/signs → approves draft → patient and therapist log → trend → revision approval → admin audit.
- [ ] After supervisor review, select backend/hosting, validate clinical library and questionnaire licence, confirm model/data evaluation and FHIR profiles; only then implement production services.

## Team work
Haseeb: E01, E06, service/AI boundary, test/evidence and coordination. Mustafa: E02, role dashboards, E05 therapist/progress UI, responsive design. Taha: E03 clinical workflow, E04 plan service and E05 version approval, data contracts. All must understand project, use one state model, avoid duplicate API schemas, review another member's branch and record completed evidence.

Definition of ready: linked FR/B, screen, action, fixtures, success/failure criteria, owner. Definition of demo done: integrated clickable UI, no inert critical button, explicit errors, mock state persists, tests and known gaps documented. Production Done additionally requires real server auth, data/clinical validations, NFR QA and supervisor/user acceptance. Do not use mock demo as 30% completion measure.
