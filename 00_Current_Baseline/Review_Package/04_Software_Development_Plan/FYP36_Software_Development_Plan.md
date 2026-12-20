# Software Development Plan (Small Project)

AI-Assisted Diagnostic and Treatment Management (ASD)

FYP 36 — Capital University of Science & Technology, Department of Software Engineering

Abdul Haseeb, Muhammad Taha, Raja Mustafa

Version 0.1 | 20 December 2026 | Draft for review

Basis: Meeting #5, 18 December 2026. No implementation or approval claimed.

## Revision History

| Date | Version | Description | Author |
| --- | --- | --- | --- |
| 20 Dec 2026 | 0.1 | First SDP aligned with Meeting #5, BA, SA and PB v0.1. | FYP 36 team |

## 1. Introduction


### 1.1. Purpose


This Software Development Plan (SDP) controls the five-week implementation and review cycle for FYP 36. It converts the current Business Architecture, Solution Architecture and Product Backlog into achievable increments, responsibilities, milestones, verification and integration work. The team uses it to plan and report individually; the supervisor uses it to review evidence and decide scope.


### 1.2. Scope


The plan covers development, testing, controlled demonstration and integration of the parent, therapist and physician/admin vertical modules, with a shared foundation. Initial scope is synthetic-data clinical workflow support, not autonomous diagnosis or deployment for real clinical practice. The six proposed epic boundaries are not yet approved. Treatment, follow-up and restricted AI work follow the core increment subject to capacity and review.


### 1.3. Definitions, Acronyms, and Abbreviations


| Term | Meaning |
| --- | --- |

| ASD / FYP | Autism Spectrum Disorder / Final Year Project |

| SDP / BA / SA / PB | Software Development Plan / Business Architecture / Solution Architecture / Product Backlog |

| PO / SM / QA | Product Owner (business analyst) / Scrum Master (project manager) / Quality Assurance |

| RBAC / HITL | Role-based access control / Human-in-the-loop |

| F0 / PB-E / PB-US / PB-T | Shared foundation / proposed epic / story / test-case identifiers |

| SRS / DoD / WBS | Software Requirements Specification / Definition of Done / Work Breakdown Structure |



### 1.4. References


R1. Supervisor Meeting #5 transcript, 18 December 2026 (Gemini transcription supplied by the team; original slides not available). R2. FYP36 Business Architecture v0.1, 19 December 2026. R3. FYP36 Solution Architecture v0.1, 19 December 2026. R4. FYP36 Product Backlog v0.1, 19 December 2026. R5. ASD Base Case and SRS and Development Case reference templates from the first meeting. R6. Delivered midterm baseline, GitHub haseeb786-code/fyp-work, 00_Current_Baseline/EPICS_AND_USE_CASES.md. R7. Supervisor’s first-meeting “3. Software Development Plan.docx” template. R1 takes precedence over conflicting historical assumptions.


### 1.5. Overview


Section 2 defines the project and deliverables; Section 3 defines organization and responsibilities; Section 4 sets estimates, iterations, releases, schedule, controls and quality gates; Section 5 contains actionable checklists, weekly PPT format and submission/review items.


## 2. Project Overview


### 2.1. Project Purpose, Scope, and Objectives


The system improves clinical service reach and efficiency by helping authorized parents and therapists submit evidence and physicians review clinical records. Four intended outcomes: clinical decision support, evidence, treatment-plan review, and follow-up schedules/progress reports. Physicians retain diagnosis and approval authority; the child is the beneficiary and has no login. Free screening provides general guidance and optional referral, not a diagnosis. [R1–R4]


| Objective | Evidence / acceptance target |
| --- | --- |

| O1 Parent engagement | Working registration, child link, consent, screening and submitted intake; PB-E01. |

| O2 Clinical assessment | Assigned therapist records questionnaires, exercises, observations and private evidence files; PB-E02. |

| O3 Clinical decision | Physician reviews findings, requests gaps, approves formal report and independently releases family result; PB-E03. |

| O4 Care continuity | Independent treatment-plan versions, approved activities, progress and follow-up; PB-E04/E05 after core. |

| O5 Bounded AI | Questionnaires, clinical history, evidence review, progress checking only; PB-E06 after evaluation readiness. |



### 2.2. Assumptions and Constraints


- Three students each own a vertical module from analysis through deployment and weekly personal demonstration. Named module and PO/SM assignments remain unconfirmed.


- Five weeks remain per R1. First working epic after Week 1; at least three completed epics if six, plus a 30% implementation target. Denominator/acceptance measure remains to be confirmed; do not equate epic counts with effort.


- No original slides, approved clinical datasets, questionnaire scoring rules, retention policy, hosting/budget or validated clinical accuracy yet. No live patient records or identifiable evidence in demos, GitHub or external model calls.


- Text/JPG/MP3/MP4 are file inputs first; inference and NLP model choice deferred. Manual physician workflow must operate when AI is unavailable.


- Scope of pharmacy, caretaker, community, counselling, research, lead tracking, donations and multimedia inference is retained in PB deferred register D01–D08, not silently removed.


### 2.3. Project Deliverables


| Deliverable | Target / evidence |
| --- | --- |

| BA, SA, PB, SDP | Four review-ready v0.1 drafts for next meeting; supervisor review pending. |

| Individual PPT and working increment | Weekly, by module owner; Week 1 first functional parent epic target. |

| Per-story engineering artifacts | Success criteria, UI, test group, detailed UC, activity/class diagrams, code, review, QA, user validation, integration; traceable by PB-US ID. |

| Integration baseline | W4–W5 target: deployed synthetic-data core, test logs, demo script, defects, version tag, release notes. |



### 2.4. Evolution of the Software Development Plan


SDP v0.1 is a proposed plan. Update it before each weekly iteration and after supervisor decisions or material scope/schedule changes. Record version, rationale, affected PB IDs, impact, decision owner and date. Keep previous versions and never retrospectively label planned tests as passed.


| Version / trigger | Revision criteria |
| --- | --- |

| 0.1 - 20 Dec 2026 | Initial plan aligned with the current architecture/backlog; review pending. |

| 0.2 - after next meeting | Reflect confirmed module owner, epic boundaries, target metric, feedback and actual iteration dates. |

| Weekly / exceptional | Reforecast based on QA, user validation, blockers, capacity and approved change requests; update schedule, risks, and traceability. |



## 3. Project Organization


### 3.1. Organizational Structure


Supervisor Shahzad Rafiq reviews and grades individual work. Abdul Haseeb, Muhammad Taha and Raja Mustafa form the three-student delivery team. Individual mapping to the following vertical modules is deliberately left open until the team presents its proposal and the supervisor confirms. The Product Owner maintains ordered requirements and acceptance criteria; Scrum Master facilitates the daily cycle and tracks dependencies. These responsibilities may be combined with a student module lead, not assumed as extra staff.


| Vertical module (proposed) | Accountability / core stories |
| --- | --- |

| Parent module owner - name pending | PB-E01 PB-US01–04; parent UX, API/data and QA; PB-US12 family-result UI contributed to E03; later home logs, medication and follow-ups. |

| Therapist module owner - name pending | PB-E02 PB-US05–08; assigned caseload, assessment, evidence, submission; later specialty plans, therapy and progress. |

| Physician/Admin module owner - name pending | PB-E03 PB-US09–13 (US12 parent contributor); assignment, clinical review, report and release; later treatment approval and follow-up decision. |

| Shared foundation / integration | All three: domain IDs, policies, database migrations, UI templates, API contracts, synthetic fixtures, deployment and regression. AI accountable owner pending. |



### 3.2. External Interfaces


| Interface / group | Interaction and responsibility |
| --- | --- |

| Supervisor / academic reviewers | Review architecture/backlog and individual PPT/demo; approve changes and confirm grading/acceptance criteria. Contact through agreed office-hours channel only; no messages after 5 pm per R1. |

| Parent / therapist / physician | Intended users for representative validation. Team prepares role-based tasks and synthetic data; real representative availability/authorization pending. Physician signs clinical decisions only. |

| Hospital, scheduler, AI engine | Logical context interfaces in SA: authorized operations, follow-up scheduling and bounded advisory support. Integration contracts and provider choice pending. |

| CUST / project repository | Academic deliverables and controlled version history; no live patient data, secrets or external access without permission. |



### 3.3. Roles and Responsibilities


Every student completes the full engineering cycle for their module, rather than dividing the project into UI-only, API-only and AI-only specializations. Cross-module peer review prevents self-verification as the sole QA evidence.


| Role / person | Responsibilities |
| --- | --- |

| Supervisor (confirmed role) | Review scope, milestone evidence, individual reports and demo; confirm decisions and final evaluation. |

| Product Owner / Business Analyst - pending | Order PB; clarify acceptance, maintain change requests/traceability, record stakeholder feedback. |

| Scrum Master / Project Manager - pending | Facilitate daily To Do / In Progress / Done board, estimate capacity, unblock integration, report status/risks. |

| Three module owners - names pending | Analyze, design, implement, test, document and deploy own vertical increment. Contribute shared contracts; own personal PPT and live demo. |

| Peer QA / design reviewer (rotating) | Review criteria, UI, design, code and test evidence. Verify expected vs actual results; report defects and retest. |

| User validator (representative role; pending) | Assess realistic intended-user tasks and record acceptance/revision. A student demo is not clinical validation. |

| Integration / change coordinator (rotating) | Review common policies/migrations/API, resolve conflicts, maintain version tags, reproducible builds and rollback notes. |



#### Responsibility handoff


| Artifact / activity | Accountable | Review / evidence |
| --- | --- | --- |

| Requirement & success criteria | Module owner; PO orders | Peer + agreed validator, PB trace |

| UI and detailed analysis/design | Module owner | Peer; shared design standard |

| Code / schema / integration | Module owner; integration coordinator | Peer PR + automated checks |

| Test group and verification | Module owner executes; peer QA verifies | Test IDs, expected/actual, defect log |

| User validation and demo | Module owner coordinates | Representative validator; individual PPT |

| Release / scope changes | Team coordinator; PO/SM for plan | Supervisor review for decisions |



Assignment record to bring at the next meeting: student name → vertical module → PB stories → shared duties → weekly time availability → peer reviewer. Do not finalize names without team confirmation.


## 4. Management Process


### 4.1. Project Estimates


Planning baseline R4 contains 6 proposed epics, 25 stories and 54 test cases in 25 test groups. The three core epics contain 13 P0 stories and 29 planned story test cases; F0 enabling work and integration checks are additional. Baseline estimates are relative S/M/L sizes in PB, not validated hours. Five weeks × three students = 15 nominal student-weeks, before classes, absences and other coursework; actual available hours must be captured individually.


| Estimate control | Method / action |
| --- | --- |

| Capacity | At iteration start, each student declares available hours; subtract fixed commitments and reserve time for review, testing and integration. Plan only against actual capacity. |

| Effort | Break selected stories into analysis/design/coding/QA/deploy tasks; record estimated and actual hours. Re-estimate remaining work after each demo. |

| Cost | No approved budget or rates provided. Track any hosting, storage, tooling or data-access expense before approval; use local/staging and synthetic data initially. No invented monetary estimate. |

| Progress | Count accepted stories/epics and test execution separately. 13/25 stories = 52%; 3/6 epics = 50% by count, not equivalent to 30% effort. Confirm supervisor metric; no percentage claimed today. |



### 4.2. Project Plan


#### 4.2.1. Phase Plan


This plan adapts the supplied RUP SDP structure to the supervisor’s Scrum engineering cycle. Planning and architecture precede implementation; each epic timebox is 1–4 weeks with daily 24-hour review, a working increment and QA/user-validation gates. Week windows are relative from kickoff; exact calendar dates remain for confirmation.


| Work package | W1 | W2 | W3 | W4 | W5 |
| --- | --- | --- | --- | --- | --- |

| F0 shared foundation | Build | Prep | QA | QA | QA |

| E01 Parent (US01–04) | Gate | QA | QA | QA | QA |

| E02 Therapist (US05–08) | Prep | Build | Gate | QA | QA |

| E03 Physician/Admin (US09–13) | Prep | Build | Build | Gate | QA |

| Integrated core / defects | Prep | Prep | Build | Gate | Gate |

| E04 Treatment (US14–18) | — | — | — | Opt. | Opt. |

| E05 Follow-up (US19–21) | — | — | — | — | Opt. |

| E06 AI research (US22–25) | — | — | — | — | Opt. |



Legend: Prep = contracts/design/fixtures; Build = implementation; Gate = intended verification, validation and demo milestone; QA = integration/regression/fixes; Opt. = optional stretch after core gates. A Gate cell is a planned target, not evidence of completion.


#### 4.2.2. Iteration Objectives


| Week | Parent module owner | Therapist module owner | Physician/Admin module owner |
| --- | --- | --- | --- |

| W1 | PB-US01–04: guardian/child, consent, free guidance, intake/file + queue contract. Deliver working E01. | F0 contracts, child assignment fixture, assessment form and evidence contract; demonstrate owned technical progress. | F0 authorization, shared DB/assignment contract, physician queue and report data model; demonstrate owned technical progress. |

| W2 | Connect submission/event to receiving module; address E01 defects; work on family result view contract. | US05–07: assigned caseload, findings, private files and validation. | US13 assignment, US09 manual review and missing-data handling using fixtures. |

| W3 | US12 result UI with approved-release contract; integration checks. | US08 submit complete assessment; E02 target gate; revision/evidence checks. | US10 formal report approval and US11 independent family release; integrate assigned queue. |

| W4 | Verify consent/result isolation with integrated workflow. | Verify submitted assessments and scoped files in physician module. | US09–13 E03 gate, ensure separate release, complete integrated core regression/validation. |

| W5 | Correct defects; evidence and individual demo; optional parent stories if core accepted. | Correct defects; evidence and individual demo; optional approved plan/session slice. | Release candidate, traceability and defect closure; optional E04/05 slice or AI evaluation spike, not clinical claims. |



All students present a personal PPT and live running work every week; an assigned module can demonstrate a real independently testable slice before its complete epic milestone. Mocks/fixtures are labeled. For the first week, a complete parent-boundary queue contract uses real persistence and a test consumer; actual physician consumption must be demonstrated in the integrated baseline.


#### 4.2.3. Releases


| Release / target | Release content and exit condition |
| --- | --- |

| R0 / W1 foundation | Reproducible isolated development environment, shared contracts, synthetic seed data and four UI templates; role/record policy checked. |

| R1 / W1 parent demo | E01 core parent stories accepted at module boundary, independently verified; real persistence and queue contract. |

| R2 / W3 assessment demo | E02 accepted, authorized therapist records and submits evidence; review queue test/contract verified. |

| R3 / W4 integrated demo | E03 accepted and E01–E03 end-to-end regression; physician report and family release remain distinct. |

| R4 / W5 review candidate | Re-run regression, close or disclose remaining defects, record user-validation status and release evidence. Synthetic-data academic demonstration only. |



#### 4.2.4. Project Schedule


The meeting established a five-week window, not exact calendar dates. W1–W5 are relative to implementation kickoff. At the next meeting, insert confirmed calendar dates into the approved iteration plan. The first four documents are due for the next supervisor review; weekly individual demos continue thereafter.


| Milestone | Target | Achievement criteria / evidence |
| --- | --- | --- |

| M0 documentation review | Next meeting | BA, SA, PB, SDP v0.1; proposed assignments and personal PPT outline; supervisor feedback logged. |

| M1 first running epic | End W1 | E01 four P0 stories; parent-boundary acceptance, actual test log, peer QA and validator status; personal demo. |

| M2 assessment increment | End W3 | E02 four stories + evidence handling; assigned record isolation and valid submission tested; personal demo. |

| M3 physician/integration | End W4 | E03 five stories accepted; parent intake, therapist findings, physician approval and family visibility integrated; evidence shows distinct approvals. |

| M4 review candidate | End W5 | Traceable core 13 stories if all gates met; regression, outstanding risks/defects, release notes and 3 personal PPTs. Stretch only after core acceptance. |



#### 4.2.5. Project Resourcing


| Resource | Allocation / readiness |
| --- | --- |

| Students (3) | One vertical owner each; team rotation for peer QA/SM/PO/change coordinator. Nominal 15 student-weeks; actual hours recorded weekly. |

| Training / W1 | All: shared 4+1 architecture, Git/PR, UI templates, API contracts, PostgreSQL schema/migrations, synthetic test data, RBAC/consent. Owners study their domain and demo script. |

| Tools / W1 | Proposed SA stack: React responsive client, Node/TypeScript API, PostgreSQL, private file adapter, optional bounded AI adapter; GitHub, Jira/board or agreed equivalent, unit/integration tools. Stack not mandated or approved. |

| Environments | Local development and isolated staging; synthetic-only fixtures; permissions, secrets, migration and restore checks. Avoid production claims. |

| Budget and staff | No additional staffing, subcontracting or paid services assumed. Review expense needs before acquisition; staff availability/clinical validator pending. |



No real dataset acquisition or model training commitment until permission and validation plan are agreed. Schedule resource constraints as blockers rather than relying on overtime or the work of one student.


### 4.3. Project Monitoring and Control


#### Requirements Management


The latest Meeting #5 instructions control conflicts. R4 uses PB-E01–06 and PB-US01–25 without renumbering historical US/UC/UI/TC identifiers. A proposed change record contains ID, source/date, reason, impacted requirements, UI/model/schema/tests, safety/scope/schedule impact, requested owner, decision and effective version. PO prioritizes; team reviews impact; supervisor confirms scope/clinical or milestone changes. Do not alter historical baseline or migrate Jira automatically.


#### Schedule and Budget Control


At the start of each day, select tasks for the next 24 hours and update To Do / In Progress / Done. At day end, capture completed evidence, current blockers and next action. SM updates weekly forecast and actual hours/expense; if scope slips, re-estimate, defer P1/P2, keep security and approval gates, record risk and bring material decisions to supervisor review.


| Board state | Entry / exit rule |
| --- | --- |

| To Do | Story criteria, UI/test group, owner and dependencies understood; unresolved decisions explicitly blocked. |

| In Progress | Analysis → architecture/design → coding → testing/QA → deployment. Record PRs, defects and evidence; split daily tasks but keep story identity. |

| Done | Only after peer QA verification AND user validation pass for agreed scope, release evidence and integrated/boundary tests. Reopen on failed regression or review. |



#### Quality Control


Per user story, follow the supervisor’s artifact chain: User Story + Success Criteria → UI → Test Group (test case name, test script, test data, expected results) → detailed use case → activity diagram → class diagram → code → code review/testing → integration. Sequence/message passing supports design as needed. Test groups use synthetic data; add actual result, pass/fail, execution date, tester, version and evidence when run.


| Gate | Pass / fail rule |
| --- | --- |

| QA verification | Peer checks against criteria, test scripts, access rules, review and integration. Fail → return to code, fix and retest; Pass → user validation. |

| User validation | Representative intended user checks agreed scenario and gives feedback; Fail → revision, code and repeat QA; Pass + QA pass → accepted working increment. If validator unavailable, record pending; do not claim acceptance. |

| Release control | No critical privacy, clinical approval, data-isolation or integrity defect open; tests evidence recorded; migration/rollback plan; incomplete story/epic not counted Done. |



#### Reporting and Measurement


SM consolidates project status at each weekly cycle; each student supplies own evidence. The supervisor receives a PPT and working demo, not just a percentage. Baseline is a proposal; all 54 PB test cases are planned, not run.


| Metric | Definition and use |
| --- | --- |

| Accepted stories | Accepted P0 stories / 13 and all accepted PB stories / 25; numerator only after both gates. Track core and overall separately. |

| Completed epics | Fully accepted epics / 6 proposed; milestone 3 if six, subject to supervisor confirmation. Not weighted effort. |

| Test execution / pass | Executed story cases / 54; passed / executed cases (N/A if zero). Keep planned, failed, blocked and retest separate; core cases 29. |

| Defects | Open/closed by severity, age and owner; critical safety/privacy defects block release; track regression and reopen. |

| Capacity / forecast | Estimated vs actual hours, remaining work, planned vs accepted stories; reforecast weekly; no invented earned value or monetary baseline. |

| Quality indicators | Access denials, approval/audit correctness, performance workload, usability and recovery outcomes. SRS reference targets measured only once load/test conditions defined. |

| Contribution | PB IDs, design/version/PR, QA evidence, demo, blockers and reviewer; no attendance/grading inference from planned work. |



#### Risk Management


Review risk register weekly and on significant changes. High = threatens core milestone, safety or privacy; Medium = material but manageable. All risks below are open planning risks; actual occurrence is not claimed.


| Rank / risk | Impact | Mitigation / accountable role |
| --- | --- | --- |

| High R01 - time/capacity | Five-week deadline and unequal availability | Establish capacity per owner; core P0 first; split tasks, daily unblock, defer P1/P2; SM. |

| High R02 - integration divergence | Incompatible code/schema or roles | F0 shared contracts/migrations, fixtures and PR checks; integration coordinator. |

| High R03 - data/privacy | Unauthorized child record access or evidence leakage | RBAC plus child scope/consent, private file storage, synthetic data, audit and negative tests; all owners. |

| High R04 - AI/clinical safety | Unsupported advice or autonomous approval | Manual fallback, advisory-only AI, physician gate, approved datasets/evaluation; Physician/Admin lead. |

| High R05 - missing decisions/slides | Unconfirmed epic boundaries/30% metric or stakeholder scope | Preserve provisional scope and D01–D08, decision log and review package; PO. |

| Medium R06 - validation access | Representative user not available | Request approved validation at next meeting; report pending, no false completion; SM / owner. |

| Medium R07 - deployment/data loss | Broken migrations or unavailable demo | Staging seeds, version tags, backup/restore and rollback rehearsal; integration coordinator. |

| Medium R08 - evidence gaps | Individual contributions cannot be assessed | Daily issue/PR records, personal artifacts and weekly PPT/demo; each owner. |



#### Configuration Management


Proposed version control: keep existing GitHub baseline read-only as history; use feature branches per PB-US ID and review via pull requests on a shared integration branch. Review API/schema changes jointly; merge only tested compatible changes. Tag delivered demo builds and record commit, migration, fixture version, test log and release notes. Do not push credentials, identifiable patient data or private evidence to GitHub. No repository change/commit is claimed by this SDP.


| Artifact / change control | Naming and retention rule |
| --- | --- |

| Backlog / architecture / SDP | FYP36_<deliverable> v0.x; revision history + meeting date; retain historical IDs and deferred register. |

| Design / implementation | PB-US## linked detailed UC, activity/class/sequence where needed, UI and PR; shared API contract and migration versions. |

| Tests / results | PB-T##-A/B/C: expected script/data/result plus actual date/tester/version/outcome; regression and QA/validation records in controlled evidence folder. |

| Data / backups | Synthetic seed IDs, schema versions, private storage references; encrypted backups as appropriate; proposed staging snapshot before migrations, weekly backup/restore rehearsal. Real-data retention/disposal and recovery targets pending authorization. |

| Problems / changes | Issue ID → affected PB-ID → severity/owner → fix PR → review/test → resolution. Change coordinator tracks decision; scope/clinical changes need supervisor review. |



#### Problem Resolution


Owner logs issue and reproduction; peer reviewer confirms severity. Critical safety/privacy defect: stop affected release, isolate/fix, retest and document. Cross-module disagreement: compare BA/SA/contracts and latest meeting notes; select reversible safe approach and record options. Unresolved scope or schedule questions go to supervisor at the next scheduled meeting; respect no messages after 5 pm.


#### Project Close-out


At W5, archive the accepted version, architecture and SDP/PB revisions, individual artifacts, reproducible setup, synthetic fixtures, release notes, change/defect log, actual test and validation status. Demonstrate the integrated core and document unfinished items. Upstream project scope remains open beyond this five-week milestone.


#### Subcontractor Management


No subcontractors are planned. If a third-party service or paid dependency is proposed, assess permission, cost, data handling, licensing, safety, fallback and approval before use. Students remain accountable for their work.


#### Process Improvement Plan


After each iteration, review plan vs actual, defects, review bottlenecks, test coverage, integration problems and demo feedback. Choose one or two measurable process improvements for the next cycle and record owner, due week and outcome.


## 5. Annexes


#### Annex A - per-story engineering and weekly demo checklist


| Artifact | Required evidence before story acceptance |
| --- | --- |

| 1. Story + success criteria | PB-US ID, actor, value, criteria and linked historical/SRS IDs; owner and dependencies. |

| 2. UI | One of four template types: dashboard, base form, data management, master-detail; look and feel reviewed, controls role-filtered. |

| 3. Test group | Multiple tests: name, script, data, expected results; actual results and evidence when executed. |

| 4. Detailed use case | Actor, preconditions, trigger, main path, alternates, postconditions and access/approval failure paths. |

| 5. Activity/class diagrams | Flow decisions and objects; typed classes mapped to data/store. Sequence diagram for message passing when helpful. |

| 6. Code / review | Working UI/API/service/persistence; peer PR, shared policies and migration. |

| 7. QA + user validation | Actual test log and defect/retest; representative acceptance recorded; fail returns to revision. |

| 8. Integration / deployment | Shared contracts and real persistence; reproducible staging demo, release tag, rollback notes and traceable acceptance. |



#### Annex B - individual weekly PPT (proposed outline)


| Slide(s) | Content / evidence |
| --- | --- |

| 1. Personal module / week | Name, module role (once confirmed), sprint goal, PB IDs and scope. |

| 2. User story + success criteria | What the user needs, measurable completion and priority. |

| 3. UI and domain design | Role-specific UI template, detailed UC, activity/class diagrams, key data/sequence. |

| 4. Implementation and live demo | Actual running workflow, module contribution, commit/release and synthetic demo steps. |

| 5. Test group and quality gates | Test cases, expected vs actual, verification/validation status and defects; no invented pass count. |

| 6. Progress, blockers, next week | Accepted stories vs plan, integration status, risks, next actions and review decisions. |



#### Annex C - initial demo scenario


W1 target: sign in as synthetic G01; create/verify C01 guardian link; grant care consent; complete dummy questionnaire; see non-diagnostic guidance; submit intake with clean private file; reload record and verify persisted queue contract. Negative tests: blank item, revoked consent, missing requested evidence and unrelated G02/C02 access. Later integrated scenario: T01 submits authorized assessment; D01 reviews manually, approves formal report, separately approves family release; G01 reads only released own result. Demonstrate only implemented steps.


#### Annex D - review and acceptance decisions


| Pending decision | Working approach / evidence for next meeting |
| --- | --- |

| Original slides and exact terminology | Bring BA/SA/PB/SDP review package and mapping to meeting transcript. Verify when slides received. |

| Three student module allocations | Bring proposed division and capacity; supervisor assigns/confirms. Do not present provisional names as decided. |

| 30% metric and six epic boundaries | Show three core epic plan, story/test counts and capacity; confirm denominator/criteria. |

| Questionnaire and clinical validation | Use Q-DEMO fixtures; agree instrument rules, clinical reviewer and evaluation measures before real clinical scoring. |

| AI methods and multimedia | Only four advisory areas; file handling first; evaluate candidate methods with approved reference cases, not real-data training without approval. |

| Supporting scope, tech, retention | Confirm pharmacy/caretaker/community/counselling/research, stack, hosting, access/retention, backup and user validation ownership. |



#### Annex E - applicable technical and quality guidelines


Follow the shared Business and Solution Architecture: layered UI/business logic/services/persistence and 4+1 views; role/record-level policies plus consent; audit events; approved plan versions immutable; clinical deletion restricted. Follow the R4 quality reference targets (API <200 ms, AI summary <3.5 s, prototype uptime 99.5%, SUS >75, encryption and TLS targets) as unmeasured targets with workload/measurement conditions pending. Do not claim HIPAA, clinical validation or production readiness.


The first-meeting Development Case and AI-assisted software engineering white paper are reference material. Retain prompts, AI-generated drafts, student review and final artifact as applicable; students verify and take responsibility for the output. No student review or supervisor approval is asserted in this draft.


#### Immediate team actions


- Review this SDP together with BA, SA and PB. Prepare each student’s proposed role and individual PPT outline; confirm capacity and peer reviewer.


- Start reversible F0 work: shared repository conventions, UI templates, API/schema contracts, synthetic fixtures and authorized access checks. Prepare PB-E01 Week 1 real vertical slice.


- Bring decision register and four review-ready documents to the next meeting. Record supervisor changes, update v0.2 and only then finalize scope and ownership.
