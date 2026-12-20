# Product Backlog

AI-Assisted Diagnostic and Treatment Management (ASD)

FYP 36 — Capital University of Science & Technology

Department of Software Engineering

Abdul Haseeb, Muhammad Taha, Raja Mustafa

**Document status:** Version 0.1 — 19 December 2026

Draft for supervisor and team review. Basis: Meeting #5, 18 December 2026. Not approved, implemented or clinically validated.

# 1. Backlog purpose and decision summary

This backlog translates the latest supervisor instructions into ordered, testable work. It is Deliverable 3 of four: Business Architecture, Solution Architecture, Product Backlog, and Software Development Plan. It uses the previous architecture drafts and preserves the delivered midterm baseline IDs.

| Planning item | Proposed working position |
| --- | --- |
| Scope | Six proposed epics; 25 user stories; 54 planned test cases in 25 test groups. |
| Core increment | Parent intake, therapist assessment, physician diagnostic management. Manual clinical review is possible without AI. |
| Ownership | Three vertical module owners, one per student; names not yet assigned. |
| Quality target | First working epic in Week 1; five weeks, 30% implementation target and at least three epics if six, subject to confirmed measurement. |
| Evidence | Per-story success criteria, reusable UI template, test group and traceability; detailed design/code and actual test results follow during implementation. |

All backlog entries and tests are proposed / To Do / Not run. The original supervisor slides are not available; final epic names, assignment and acceptance metric remain pending. No real patient data is needed for this initial backlog.

## Document navigation

2 Ordered epic roadmap • 3 Common foundation, UI and iteration rules • 4 Detailed story catalogue and test groups • 5 Baseline reconciliation • 6 Quality gates and traceability • 7 Review decisions and sources



# 2. Ordered epic roadmap

P0 = core five-week target; P1 = next functional capability; P2 = later AI work. Priority is proposed. Each epic execution is planned within a 1–4 week timebox; dates are relative to development start, not confirmed calendar deadlines.

| Epic / proposed title | Owner / priority | Stories / window |
| --- | --- | --- |
| PB-E01<br>Parent and child information management | Parent<br>P0 | PB-US01–04<br>W1 |
| PB-E02<br>Therapist and assessment management | Therapist<br>P0 | PB-US05–08<br>W2–W3 |
| PB-E03<br>Physician and diagnostic management | Physician/Admin<br>P0 | PB-US09–13<br>W2–W4 |
| PB-E04<br>Treatment planning and execution | Physician/Admin (lead); Therapist and Parent contributors<br>P1 | PB-US14–18<br>After E01–E03 core; W4–W5 stretch |
| PB-E05<br>Follow-up and progress management | Physician/Admin (lead); Parent and Therapist contributors<br>P1 | PB-US19–21<br>After E04; W5 stretch |
| PB-E06<br>AI-assisted clinical decision support | Shared; accountable module owner to confirm<br>P2 | PB-US22–25<br>After core workflows; research spike only in W5 if capacity |

## Five-week increment forecast

| Week | Demonstrable outcome (proposed) |
| --- | --- |
| 1 | F0 shared contracts and templates; complete PB-E01 parent-owned slice and queue contract; demonstrate working software + individual PPT. |
| 2 | PB-E02 capture and evidence, PB-E03 authorized assignment and manual review in parallel using fixtures. |
| 3 | PB-E02 complete; PB-E03 diagnostic report approval and family release integration. |
| 4 | PB-E03 complete; integrated three-epic regression and user validation. Start PB-E04 only if core gates pass. |
| 5 | Fix defects; validate integrated core, collect test and demo evidence; optional PB-E04/05 slice or AI evaluation spike if capacity remains. |

Three completed epics is a count target, not mathematically 30% of implementation effort. Track epic completion, accepted stories and test-gate evidence separately; agree the 30% denominator at the next meeting. Do not count a prototype, stub or partial epic as Done.



# 3. Common foundation, UI and iteration rules

F0 is a shared enabler, not a seventh epic. Establish sign-in, role and record-level policies, consent and audit, shared migrations and IDs, private file handling, API contract, starter fixtures, CI checks and four reusable UI templates. Owners deliver their modules end-to-end, not separate UI/backend/AI silos.

| Template / code | Required controls |
| --- | --- |
| DB — Dashboard | Splash → login → role-filtered top menu and quick menu; forms in workspace. |
| BF — Base form | Simple dialog/input, OK or Save, validation and feedback. |
| DM — Data management | Entity ID and fields; First/Previous/Next/Last; Create/Edit/Delete/Save/Cancel, restricted by policy. |
| MD — Master-detail | Master child with linked detail grid (assessment, plan, logs); same navigation/CRUD controls; refresh details on master selection. |

Forms bind typed objects via service APIs to database records, not direct UI database access. Delete must be disabled or constrained for clinical/audit history; retention policy is pending. Shared roles, consent, assignments and child IDs are integration contracts.

## Planning and readiness

- Product owner / business analyst orders stories; Scrum master / project manager facilitates daily planning; team assigns one accountable owner for each module. Named role allocation is not confirmed.
- Daily board: To Do → In Progress → Done; use the 24-hour review cycle to inspect analysis, design, coding, testing/QA and deployment tasks.
- Each story must have agreed criteria, UI, test data and dependency plan before coding. Size S/M/L below is a relative team estimate, not story points or committed days.
- Parallel development uses shared synthetic fixture IDs and contract stubs. A module can pass its own boundary contract using real persistence and a test consumer; stubs alone are not Done. Replace them before integrated completion is claimed.
## Story and test ID convention

PB-E## = new proposed epic, PB-US## = proposed story, PB-T##-A/B/C = new test cases. Dependency numbers refer to PB-US##. Historical US/UC/UI/TC numbers remain unchanged; “old 001” means US-001, UC-001 and UI-001, not the new story ID. BP and S identifiers reference the Business and Solution Architecture drafts.



# 4. PB-E01 — Parent and child information management

**Epic success outcome:** A linked guardian can provide consent, complete free screening and submit a clinical intake request. Complete without AI or clinic modules using synthetic fixtures.

## PB-US01 — Guardian registration and child profile

**Owner / priority:** Parent; P0; Size M; Depends: F0.

**User story:** As a parent, I want to register and link my child so that I can maintain the child's own record.

**Success criteria:** Valid registration creates one guardian account and a pending or verified child link according to the agreed verification rule; Save and reload the correct child profile; Unverified or unrelated users cannot read existing clinical records.

**UI / trace:** DM: child profile; DB: parent dashboard; Old: 001; FR-01, FR-08; BP02 / S01.

**Test group:** PB-T01 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T01-A<br>Register and reload | Register; create child profile; complete link verification fixture; sign out/in; reopen. | G01, C01, verified fixture | One account/link; C01 profile reloads. |
| PB-T01-B<br>Reject unrelated record | Sign in as G02; request C01 via UI and direct API. | G02 linked to C02 only | No C01 data disclosed; denial logged. |

## PB-US02 — Manage clinical-care consent

**Owner / priority:** Parent; P0; Size M; Depends: 01.

**User story:** As a parent, I want to grant, decline or revoke care consent so that participation remains within my permission.

**Success criteria:** Record scope, version, decision, actor and timestamp; Only valid linked guardians can change consent; Declined or revoked consent blocks subsequent clinical access/submission except separately authorized retention obligations.

**UI / trace:** BF: consent dialog; DM: consent record; Old: 001, 020 (care vs research distinction); FR-01, FR-08; BP02 / S01.

**Test group:** PB-T02 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T02-A<br>Grant and submit | Open current consent; grant; submit permitted intake; inspect consent history. | G01, C01, CARE v1 | Active consent with scope/version/time; submission permitted. |
| PB-T02-B<br>Revoke and retry | Revoke care consent; repeat record-read and intake submit. | G01, C01, revoked CARE | New unauthorized clinical reads/writes blocked; event retained. |



# PB-E01 — Parent and child information management

Continued story catalogue. Status: proposed / To Do; test groups not run.

## PB-US03 — Complete free screening

**Owner / priority:** Parent; P0; Size M; Depends: F0 (clinical link not required for general guidance).

**User story:** As a parent, I want to complete a free questionnaire so that I can receive general screening guidance and learn about professional care.

**Success criteria:** Required responses and instrument version are validated; Complete submission shows non-diagnostic guidance and optional clinic referral; No clinical diagnosis, AI score or lead contact is asserted without approved instrument and consent.

**UI / trace:** DM: questionnaire; BF: guidance message; Old: 001; FR-02; BP01 / S02.

**Test group:** PB-T03 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T03-A<br>Complete screening | Open free questionnaire; answer all required demo items; submit. | Q-DEMO v1, all answers | General guidance and optional referral; no diagnostic label. |
| PB-T03-B<br>Missing answer | Leave required item blank; submit. | Q-DEMO v1, missing Q2 | Field identified; no completed result. |

## PB-US04 — Submit clinic intake and caregiver evidence

**Owner / priority:** Parent; P0; Size M; Depends: 01, 02; F0 file service; 03 optional.

**User story:** As a parent, I want to submit my child's history, questionnaire and requested files to the clinic so that authorized staff can review the information.

**Success criteria:** Complete consented intake saves child ID, answers, clean private file references and submitted status; Missing required history, evidence or consent blocks submission; Persist queue event and verify contract with a test consumer;  actual physician queue is verified at integration.

**UI / trace:** MD: child and intake; DM: history; Old: 001; FR-01, FR-02, FR-08; BP02 / S01–S02.

**Test group:** PB-T04 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T04-A<br>Submit complete intake | Enter required history; attach questionnaire reference and clean JPG; submit; inspect persisted queue event. | C01, CARE active, INT01, JPG fixture | Intake and file saved; queue event passes contract. |
| PB-T04-B<br>Consent or field missing | Revoke consent; submit; restore test fixture consent, remove required field; retry. | C01, revoked CARE, blank history | Both submissions blocked; no completed intake. |
| PB-T04-C<br>Missing required evidence | Set evidence requirement; omit required clean file; submit. | C01, INT01, required JPG absent | Submission blocked; missing evidence identified. |



# PB-E02 — Therapist and assessment management

**Epic success outcome:** An assigned therapist can open the correct child record, capture findings and files, and submit a complete assessment for review.

## PB-US05 — View assigned child caseload

**Owner / priority:** Therapist; P0; Size M; Depends: F0, 13 (fixture during parallel work).

**User story:** As a therapist, I want to see only my assigned children so that I can work on relevant cases safely.

**Success criteria:** List only active assigned and consented cases; Master selection refreshes assessment grid to the same child; Direct access to another child is denied.

**UI / trace:** DB: therapist dashboard; MD: child and assessments; Old: New decomposition of 002, 008; FR-01, FR-08; BP03 / S02.

**Test group:** PB-T05 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T05-A<br>Switch assigned records | Open caseload; select C01 then C03; inspect details. | T01 assigned C01/C03 | Correct assessments change with selected child. |
| PB-T05-B<br>Direct unauthorized access | Request C02 by ID from therapist session. | T01 not assigned C02 | No C02 content; denial logged. |

## PB-US06 — Record clinician questionnaires and observations

**Owner / priority:** Therapist; P0; Size M; Depends: 05.

**User story:** As a therapist, I want to record assessment questionnaires, exercise results and observations so that the physician has usable findings.

**Success criteria:** Save instrument version, author, date and structured observations to selected child; Required fields must be complete before submission; Draft changes are retained without overwriting another clinician's observations.

**UI / trace:** DM: assessment; MD: child and exercises; Old: 002; FR-02, FR-08; BP03 / S02.

**Test group:** PB-T06 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T06-A<br>Save and submit findings | Enter complete structured questionnaire/exercise and observation; save; reopen. | C01, T01, Q-DEMO v1, assessment A01 | Values, instrument, author and date preserved. |
| PB-T06-B<br>Missing required field | Clear required observation; try submit. | A01, blank observation | Draft retained, submission rejected. |



# PB-E02 — Therapist and assessment management

Continued story catalogue. Status: proposed / To Do; test groups not run.

## PB-US07 — Attach and retrieve assessment evidence

**Owner / priority:** Therapist; P0; Size L; Depends: 05, 06 draft; F0 storage.

**User story:** As a therapist, I want to attach text, JPG, MP3 and MP4 evidence so that relevant patient inputs are available for review.

**Success criteria:** Validate content type, configurable size limit and scan status; Store private object reference, metadata and uploader; Only scoped users can retrieve clean files; No video or audio inference is performed in this increment.

**UI / trace:** MD: assessment and files; BF: upload; Old: 001, 002; FR-02, FR-08; BP03 / S02.

**Test group:** PB-T07 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T07-A<br>Upload accepted types | Upload valid synthetic text, JPG, MP3, MP4 separately; inspect and retrieve. | Four clean fixture files below configured cap | Four private metadata records; authorized retrieval only. |
| PB-T07-B<br>Reject unsafe file | Upload executable renamed .jpg; upload oversized fixture. | MIME mismatch; size over cap | Reject or quarantine; no usable evidence. |
| PB-T07-C<br>Prevent file leakage | Request EVID01 as unassigned T02. | T02, private EVID01 | No file bytes or public URL. |

## PB-US08 — Submit assessment to physician

**Owner / priority:** Therapist; P0; Size M; Depends: 06, 07 if required; 13.

**User story:** As a therapist, I want to submit a complete assessment so that an assigned physician can review it.

**Success criteria:** Required findings, evidence and active consent checked; Submitted version appears in correct physician queue with author and time; Missing-data requests allow revision without losing original submission.

**UI / trace:** MD: assessment and evidence; BF: submit; Old: 002; FR-02, FR-08; BP03–BP04 / S02.

**Test group:** PB-T08 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T08-A<br>Submit and review queue | Complete A01; submit; sign in as assigned physician and open queue. | T01, D01, active consent, A01 | Submitted version visible with author/time. |
| PB-T08-B<br>Return for revision | Request missing evidence as D01; revise as T01; resubmit. | A01 v1; request reason; v2 | Request and prior version retained; new submitted version recorded. |



# PB-E03 — Physician and diagnostic management

**Epic success outcome:** Authorized physician manually reviews evidence, records findings, approves a diagnostic report and separately releases a family summary; admin supplies safe assignments.

## PB-US09 — Review clinical record and missing evidence

**Owner / priority:** Physician/Admin; P0; Size M; Depends: 04, 08; fixtures supported.

**User story:** As a physician, I want to review the child's history, questionnaires and therapist findings so that I can identify gaps before deciding.

**Success criteria:** Show authorized record and source authors/timestamps; Record independent findings and request missing evidence; Manual review works with AI unavailable and does not invent absent findings.

**UI / trace:** MD: patient and evidence; DB: review queue; Old: 002; FR-03, FR-04, FR-08; BP04 / S03 (manual path first).

**Test group:** PB-T09 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T09-A<br>Manual review without AI | Disable adapter; open record; read history and findings; save own assessment note. | C01, A01, D01, AI unavailable | Manual review saved; AI unavailability explicit. |
| PB-T09-B<br>Flag missing evidence | Open incomplete synthetic case; request missing file. | C03, missing required evidence | Missing item identified; request recorded; no fabricated finding. |

## PB-US10 — Approve formal diagnostic report

**Owner / priority:** Physician/Admin; P0; Size M; Depends: 09.

**User story:** As an assigned lead physician, I want to approve or return a formal diagnostic report so that the clinical decision is accountable.

**Success criteria:** Only assigned authorized lead approves a complete report with active consent; Approval logs exact report version, actor and time; Return with reason keeps report pending; Approval does not activate treatment or release family wording.

**UI / trace:** MD: record and report; BF: approve/return; Old: 003; FR-08; clinical review baseline; BP04 / S03.

**Test group:** PB-T10 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T10-A<br>Approve report | Review complete draft; approve exact version; inspect status and audit. | D01 lead, C01, R01 v1, active CARE | R01 v1 approved; approval event; no plan or family release. |
| PB-T10-B<br>Unauthorized/insufficient approval | Attempt as T01; then D01 with incomplete report. | T01; R02 missing finding | Both rejected; no approved report created. |
| PB-T10-C<br>Return or concurrent conflict | Return draft with reason; attempt stale approval after version change. | R01 v2; stale v1 | Return persisted; stale approval rejected. |



# PB-E03 — Physician and diagnostic management

Continued story catalogue. Status: proposed / To Do; test groups not run.

## PB-US11 — Approve and release family-friendly result

**Owner / priority:** Physician/Admin; P0; Size M; Depends: 10.

**User story:** As a lead physician, I want to review and approve the family-facing wording so that only reviewed information is released.

**Success criteria:** Formal report must be approved and family version independently approved; Only one valid approval of that exact family version releases it; Pending wording is hidden; No AI output or non-lead action can release it.

**UI / trace:** MD: report and family summary; BF: release; Old: 022; FR-08; clinical review baseline; BP04 / S03.

**Test group:** PB-T11 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T11-A<br>Release exact family version | Create reviewed family summary for approved R01; approve; inspect parent feed. | D01 lead, FAM01 v1 | Exactly one valid release; FAM01 v1 available to G01. |
| PB-T11-B<br>Block unsafe release | Try release before report approval; then try as non-lead with draft wording. | R02 pending; T01; FAM02 draft | Both denied; parent feed remains hidden. |

## PB-US12 — View approved family result

**Owner / priority:** Parent (Physician/Admin integration lead); P0; Size S; Depends: 11.

**User story:** As a linked parent, I want to see my child's approved family result so that I understand the physician's findings.

**Success criteria:** Display only independently approved/released version for an authorized linked child; Pending or unrelated results remain inaccessible; Show physician-approved wording, not raw AI advice.

**UI / trace:** MD: own child and released result; Old: 004; FR-08; clinical review baseline; BP04 / S03.

**Test group:** PB-T12 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T12-A<br>Read own release | Sign in G01 and open C01 result. | FAM01 approved and released; G01/C01 | Approved family wording displayed; raw AI hidden. |
| PB-T12-B<br>Hide pending and unrelated | Open C01 pending version; attempt C02 released result by ID. | FAM01 v2 pending; C02 result | Pending and cross-child content inaccessible. |



# PB-E03 — Physician and diagnostic management

Continued story catalogue. Status: proposed / To Do; test groups not run.

## PB-US13 — Manage authorized staff assignments

**Owner / priority:** Physician/Admin; P0; Size M; Depends: F0.

**User story:** As an administrator, I want to maintain staff roles and child assignments so that authorized clinical users can access the right records.

**Success criteria:** Create/update an assignment with actor and audit history; Inactive assignment removes later access; Admin role alone cannot diagnose, approve reports or access clinical content without separate authorization.

**UI / trace:** DM: staff and assignments; DB: admin console; Old: New enabling work for 002, 003, 008; FR-01, FR-08; BP02–BP04 / S01.

**Test group:** PB-T13 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T13-A<br>Create and revoke assignment | Admin assign T02 to C03; test access; revoke; retry. | ADM01, T02, C03, active CARE | Access follows assignment; two audit events. |
| PB-T13-B<br>Block clinical approval by admin | Try approve R01 as ADM01 without clinical role. | ADM01, R01 | Approval denied; report unchanged. |

## Shared synthetic fixture setup

| Fixture | Initial state / purpose |
| --- | --- |
| G01 / C01; G02 / C02 | Verified guardian links, CARE v1 active unless a test revokes it; C02 used for cross-child tests. |
| T01 / T02 / D01 / ADM01 | T01 assigned to C01 and C03; T02 unrelated to C01; D01 assigned lead; ADM01 admin only. Reset assignments per test. |
| Q-DEMO v1 / A01 / INT01 | Dummy instrument Q1–Q3, required yes/no values; use Yes, No, Yes for complete, Q2 blank for failure. No real screening score. A01 synthetic assessment; INT01 intake record. |
| R01 / R02 / FAM01 | R01 complete draft at v1, R02 incomplete; FAM01 v1 pending before release tests. Reset per test. |

Integrated gate: PB-E01 actual intake and PB-E02 submitted findings appear in the assigned physician queue; PB-E03 report approval and family release tested separately. Family result retrieval requires correct guardian and consent policy.



# PB-E04 — Treatment planning and execution

**Epic success outcome:** Independent specialty plans are versioned and individually approved; approved activities, home logs and medication adherence can be recorded.

## PB-US14 — Draft separate specialty treatment plans

**Owner / priority:** Therapist (Physician/Admin integration lead); P1; Size M; Depends: 10, 13.

**User story:** As an assigned specialist, I want to submit an independent specialty plan so that the physician can review the proposed goals and activities.

**Success criteria:** Save a specialty-specific plan with owner, goals, activities, schedule and version; Submitted plan is pending, not active; Specialists cannot edit other disciplines' plans.

**UI / trace:** MD: child and plan versions; DM: plan; Old: 006; FR-05, FR-08; BP05 / S04.

**Test group:** PB-T14 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T14-A<br>Submit specialty draft | Create speech plan and submit; inspect status and owner. | T01, C01, PS01 v1; synthetic goals | Pending version saved; no activation. |
| PB-T14-B<br>Reject unrelated edit | Try editing another specialist's plan. | T01, PT01 owned by T02 | Edit denied; existing plan intact. |

## PB-US15 — Approve an individual treatment-plan version

**Owner / priority:** Physician/Admin; P1; Size L; Depends: 14, 10.

**User story:** As a lead physician, I want to approve a chosen version or return it with a reason so that only authorized treatment is activated.

**Success criteria:** Lead may author own clinical plan where authorized; Only selected version becomes active and prior version of same plan supersedes; Unrelated plans remain active; Pending revision leaves old active until approved; Concurrent or unauthorized approval rejected.

**UI / trace:** MD: child and plan grid; BF: approve/return; Old: 005; FR-05, FR-08; BP05 / S04.

**Test group:** PB-T15 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T15-A<br>Approve selected version | Approve PS01 v2, with PS01 v1 and PT01 v1 active. | D01 lead, PS01 v2 pending | PS01 v2 active, PS01 v1 superseded, PT01 unchanged. |
| PB-T15-B<br>Pending revision and return | Create PS01 v3; return it with reason. | PS01 v2 active, PS01 v3 pending | v2 remains active; v3 returned, reason audited. |
| PB-T15-C<br>Reject stale/unauthorized approval | Attempt from T01 and stale version from D01 after update. | T01; D01 stale version token | No unintended activation or overwrite. |



# PB-E04 — Treatment planning and execution

Continued story catalogue. Status: proposed / To Do; test groups not run.

## PB-US16 — Log a therapy session

**Owner / priority:** Therapist; P1; Size M; Depends: 15, 13.

**User story:** As a therapist, I want to record my completed therapy session so that progress is linked to the approved plan.

**Success criteria:** Only active approved plan and assigned activity can be used; Record valid date, duration, observations and author; Invalid or unapproved input is rejected without saving.

**UI / trace:** MD: active plan and sessions; DM: session; Old: 008; FR-06, FR-08; BP06 / S05.

**Test group:** PB-T16 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T16-A<br>Record valid session | Open approved activity; enter date, duration and observation; save. | T01, PS01 v2, 20 min, synthetic note | Session linked to correct child, author, version. |
| PB-T16-B<br>Reject invalid or pending | Try negative duration; then try valid duration on pending plan. | -5 min; PS01 v3 pending | Both rejected; no completed log. |

## PB-US17 — Log home observations

**Owner / priority:** Parent; P1; Size S; Depends: 15, 02.

**User story:** As a parent, I want to record assigned home activities and observations so that clinicians can understand progress between visits.

**Success criteria:** Own child, active consent and approved home activity required; Save outcome and observation with timestamp and correct plan version; Blank or unrelated records are rejected.

**UI / trace:** MD: child and home activities; DM: observation; Old: 010; FR-06, FR-08; BP06 / S05.

**Test group:** PB-T17 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T17-A<br>Save home log | Select approved home activity and enter outcome/observation. | G01, C01, PS01 v2, synthetic note | Home log appears in authorized history. |
| PB-T17-B<br>Block invalid/cross-child | Submit blank observation; request C02 activity and submit. | Blank note; G01, C02 | Both blocked; no log created. |



# PB-E04 — Treatment planning and execution

Continued story catalogue. Status: proposed / To Do; test groups not run.

## PB-US18 — Track prescribed medication adherence and effects

**Owner / priority:** Parent (Physician/Admin clinical lead); P1; Size M; Depends: 15; physician-approved schedule fixture until pharmacy scope confirmed.

**User story:** As an authorized caregiver, I want to record adherence and observed effects against a physician-approved schedule so that the care team can review them.

**Success criteria:** Show only approved prescription/schedule reference; Record Taken/Missed and optional observed effects without changing dose/instructions; Unapproved schedules, missing status and unauthorized records rejected.

**UI / trace:** MD: schedule and adherence; BF: status; Old: 007, 009, 011 (partial); FR-07, FR-08; BP06 / S06.

**Test group:** PB-T18 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T18-A<br>Log approved schedule | Open approved schedule; select Taken and save observed effect. | G01, MED01 schedule, Taken, synthetic note | Adherence saved; prescription unchanged. |
| PB-T18-B<br>Reject modification or invalid status | Try editing instructions; submit missing status or unapproved schedule. | MED01; blank status; MED02 pending | All invalid actions denied; Rx unchanged. |

## Independent plan-version fixture setup

| Fixture | Initial state / purpose |
| --- | --- |
| PS01 v1 / v2 / v3 | Speech plan v1 active; v2 pending for approval test; v3 pending for revision/return test after v2 activation. |
| PT01 v1 | Separate therapy specialty plan, active; must never be superseded when PS01 changes. |
| MED01 / MED02 | Synthetic approved prescription/schedule reference MED01; MED02 pending. No actual drug or dose supplied. |
| Activity / diary | Synthetic session duration 20 min; home activity HA01; observations “activity completed” or blank for negative check. |

Integrated gate: only the selected approved version exposes therapy/home activities. Logs point to the exact active version at recording; subsequent revisions retain historical logs. Medication adherence must never edit prescribing instructions.



# PB-E05 — Follow-up and progress management

**Epic success outcome:** Authorized users arrange appointments, review a longitudinal progress report and decide whether to continue or revise a plan.

## PB-US19 — Manage follow-up appointments

**Owner / priority:** Parent (Physician/Admin scheduling lead); P1; Size L; Depends: 01, 02, 13; E04 optional.

**User story:** As a parent or authorized clinic user, I want to book or change a follow-up so that care remains coordinated.

**Success criteria:** Confirm an available slot for authorized child; Prevent double booking; Reschedule/cancel updates state and reminder intent; Delivery failures recorded, not reported as sent.

**UI / trace:** MD: child and appointments; BF: book/change; Old: 012; FR-08; follow-up baseline; BP07 / S07.

**Test group:** PB-T19 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T19-A<br>Book and change | Book available slot; reschedule then cancel; inspect reminder intents. | C01, slot A then B | Latest state correct; stale reminder canceled. |
| PB-T19-B<br>Conflict and retry | Two authorized users book same slot; simulate reminder failure. | Slot A; C01/C03; mock scheduler failure | One booking only; failure logged, retry safe. |

## PB-US20 — View progress report

**Owner / priority:** Therapist (Physician/Admin integration lead); P1; Size M; Depends: 16, 17; 18 when applicable.

**User story:** As an authorized clinician, I want to review session, home and adherence records so that I can prepare a follow-up review.

**Success criteria:** Aggregate linked records by child, date and plan version with source labels; Missing records shown as missing rather than zero progress; No raw data from other children is exposed.

**UI / trace:** MD: child and progress records; DB: reports; Old: 013; FR-06, FR-07, FR-08; BP07 / S07.

**Test group:** PB-T20 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T20-A<br>Generate linked report | Filter date range and review sessions/home records. | C01, PS01 v2, two session records, one home log | Correct counts and links; source labels visible. |
| PB-T20-B<br>Missing or unrelated data | Request range with no home logs; attempt C02 report. | C01 empty range; unassigned C02 | Missing marked explicitly; unrelated report denied. |



# PB-E05 — Follow-up and progress management

Continued story catalogue. Status: proposed / To Do; test groups not run.

## PB-US21 — Review outcomes and continue or revise

**Owner / priority:** Physician/Admin; P1; Size M; Depends: 20, 15.

**User story:** As a lead physician, I want to decide whether to continue or propose revision so that care adapts under clinical supervision.

**Success criteria:** Continue preserves current approved plan; Revise creates new pending version for PB-US15 approval; Other specialty plans stay unchanged; Decision and reason audited.

**UI / trace:** MD: progress and plan; BF: decision; Old: 013; FR-05, FR-06, FR-08; BP07 / S07.

**Test group:** PB-T21 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T21-A<br>Continue active plan | Select Continue and enter reason. | D01 lead, PS01 v2 | v2 remains active; decision audited. |
| PB-T21-B<br>Revise without activation | Select Revise; save proposed change; inspect plan states. | PS01 v2 active, PT01 active | New pending PS01 version; v2 and PT01 still active. |

## Follow-up and progress integration gate

| Fixture | Initial state / purpose |
| --- | --- |
| Slot A / Slot B | Two synthetic available slots; concurrent booking test uses A for both children. Scheduler may use mock transport with logged delivery status. |
| Progress records | Two C01 sessions (20 min each) and one HA01 home log in date range; separate empty interval for missing-data test. |
| Plan decision | PS01 v2 and PT01 v1 active; new PS01 revision starts pending. Confirm no cross-specialty activation change. |

Integrated gate: booking conflict handled atomically, report uses only authorized source records, and Continue/Revise records the physician decision. Revise returns to PB-US15; previous approved care stays active until replacement approval.



# PB-E06 — AI-assisted clinical decision support

**Epic success outcome:** Four bounded advisory services are evaluated with clinician-reviewed reference cases; no autonomous diagnosis, treatment changes or release.

## PB-US22 — Questionnaire decision support

**Owner / priority:** Shared AI; Physician review; P2; Size L; Depends: 03, 06, 09; approved reference data.

**User story:** As a physician, I want bounded questionnaire assistance so that I can review structured evidence efficiently.

**Success criteria:** Only authorized instrument-version inputs used; Advisory result identifies missing responses, source and method version; No autonomous screening diagnosis or report release; Clinician records review independently.

**UI / trace:** MD: response and advisory output; BF: review; Old: 001, 002; FR-02, FR-03, FR-04; BP01, BP03–BP04 / S03.

**Test group:** PB-T22 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T22-A<br>Run bounded fixture input | Request advisory output on complete authorized questionnaire; review. | Q-DEMO v1, C01, approved synthetic fixture | Draft shows source and method version; no diagnosis. |
| PB-T22-B<br>Missing/unsupported responses | Remove answer; use unsupported version; request result. | Q2 blank; Q-UNKNOWN | Missing flagged or job rejected; no autonomous result. |

## PB-US23 — Clinical-history summary

**Owner / priority:** Shared AI; Physician review; P2; Size L; Depends: 09; approved reference data.

**User story:** As a physician, I want a sourced draft history summary so that I can review records more efficiently.

**Success criteria:** Limit inputs to authorized record snapshot; Separate draft from physician findings and show provenance; Missing information flagged; Timeout or unsupported output offers manual review.

**UI / trace:** MD: history and AI draft; Old: 002; FR-03, FR-04; BP04 / S03.

**Test group:** PB-T23 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T23-A<br>Review sourced history draft | Request summary; compare with fixture evidence; save clinician disposition. | C01 history H01/H02, approved mock method | References match; draft stored separately. |
| PB-T23-B<br>Timeout and unsupported content | Force timeout; return ungrounded fake data from test adapter. | Mock timeout; unsupported assertion | Unavailable/flagged output; manual path remains available. |



# PB-E06 — AI-assisted clinical decision support

Continued story catalogue. Status: proposed / To Do; test groups not run.

## PB-US24 — Review evidence with bounded AI support

**Owner / priority:** Shared AI; Physician review; P2; Size L; Depends: 07, 09; approved text evaluation data.

**User story:** As a physician, I want AI to highlight evidence and uncertainty so that I can assess it myself.

**Success criteria:** Outputs reference authorized evidence IDs and method version; Clinician accepts/rejects advisory content with audit; Acceptance cannot approve report, family release or care plan; Multimedia attachments are not interpreted in initial file-handling scope.

**UI / trace:** MD: evidence and advisory findings; Old: 002, 022; FR-03, FR-04, FR-08; BP04 / S03.

**Test group:** PB-T24 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T24-A<br>Review advisory evidence | Run supported text fixture; reject suggestion and enter reason. | EVID01 text, D01, test adapter | Provenance and rejection recorded; reports unchanged. |
| PB-T24-B<br>Block unintended action | Accept advisory; inspect report/plan/family state; attempt MP4 inference. | R02 draft, PS01 pending, MP4 fixture | States unchanged; no multimedia inference. |

## PB-US25 — Check progress using AI assistance

**Owner / priority:** Shared AI; Physician review; P2; Size L; Depends: 20, 21; approved reference data.

**User story:** As a physician, I want bounded progress-checking assistance so that I can compare available records before a follow-up decision.

**Success criteria:** Draft summarizes only available linked progress records and flags gaps; Clinician verifies the draft; No automatic plan change or fabricated progress; Method version and disposition audited.

**UI / trace:** MD: progress and advisory draft; Old: 013; FR-03, FR-04, FR-06; BP07 / S07.

**Test group:** PB-T25 (planned; not run)

| Test case name | Test script | Test data | Expected results |
| --- | --- | --- | --- |
| PB-T25-A<br>Check progress fixture | Request draft based on linked logs; physician reviews. | C01 two sessions, missing home logs | Available facts summarized; gaps explicit; review audited. |
| PB-T25-B<br>Prevent automatic change | Trigger advisory recommending revision; inspect plan and try unscoped case. | PS01 v2 active; unassigned C02 | No plan change; unscoped request denied. |



# 5. Reconcile the delivered baseline

The 35-slide midterm baseline records six prior epics, 18 user stories/use cases with matching UI IDs, and 69 planned tests. That remains historical traceability; no automatic Jira or ID migration. Each row maps the original US, UC and UI suffix to new proposed PB stories or deferred items.

| Original ID suffix | Old epic | New PB-US / D | Disposition |
| --- | --- | --- | --- |
| 001 | E1 Diagnostic | 01–04, 07, 22 | Decomposed; pre-clinic versus clinical intake separated. |
| 002 | E1 Diagnostic | 05–09, 22–24 | Manual review first; approved AI later. |
| 003 | E1 Diagnostic | 10 | Separate formal report approval. |
| 005 | E2 Treatment Plan | 15 | Individual version approval retained. |
| 006 | E2 Treatment Plan | 14 | Separate specialty plan retained. |
| 007 | E2 Treatment Plan | 18 partial; D01 | Pharmacist-specific review deferred pending scope. |
| 008 | E3 Execution | 16 | Approved plan logging. |
| 009 | E3 Execution | 18 partial; D01 | Approved schedule access retained; pharmacist publishing deferred. |
| 010 | E3 Execution | 17 | Guardian home logs retained. |
| 011 | E3 Execution | 18 partial; D02 | Caregiver adherence retained; caretaker role deferred. |
| 022 | E4 Results | 11, 24 | Distinct family-result approval. |
| 004 | E4 Results | 12 | Own approved results only. |
| 012 | E5 Follow-Ups | 19 | Appointments and reminder lifecycle. |
| 013 | E5 Follow-Ups | 20, 21, 25 | Continue or revise selected plan only. |
| 014 | E6 Community | D03 | Scope pending; no unsafe advice or private records. |
| 015 | E6 Feedback | D04 | Scoped, consented counselling referral. |
| 016 | E6 Research | D05 | Verification, scope, consent; non-identifying fields. |
| 020 | E6 Research | D05; 02 distinction | Separate research consent, revocable. |

Old test IDs TC-xxx-01…yy remain in the baseline index. PB tests are additional proposed tests, not evidence of old test completion.



# 5.1 Deferred / confirmation register

These items are not removed from the historical scope. The latest meeting prioritizes three clinical modules and a later NLP implementation. Retain earlier functionality in this register until the supervisor confirms timing and ownership.

| ID / retained scope | Constraints and decision needed |
| --- | --- |
| D01 Pharmacy review and publishing (old 007, 009) | Assigned pharmacist may review separate medicine-care plan and approved schedule, never edit prescribed instructions. Confirm pharmacist role and plan approval flow. |
| D02 Caretaker (old 011) | Assigned child, approved home activity / schedule; revoke assignment blocks further access. Confirm if distinct from guardian caregiver. |
| D03 Community (old 014) | Alias posting; block private child records, blank posts, unsafe dosage advice. Confirm scope and moderation. |
| D04 Counselling (old 015) | Authorized scoped referral; active consent; no unrelated clinical record. Confirm separate actor or future integration. |
| D05 Research (old 016, 020) | Verified researcher + authorized purpose/scope + active separate research consent. Non-identifying approved fields only; revocation excludes later results, not clinical consent. No new minimum group-size rule assumed. Confirm research scope. |
| D06 Lead management | Supervisor explicitly stated business development lead cycle is separate and not explored now; no CRM pipeline in core. |
| D07 Donations | Future-only in earlier baseline; no implementation commitment. |
| D08 Multimedia inference | Text/JPG/MP3/MP4 handling first. No audio/video inference until method, approved datasets and evaluation agreed. |

## Dependency and integration rule

PB-E01 and PB-E02 can work independently against F0 and synthetic shared IDs. PB-E03 can use seeded intake and assessment records while other modules develop. The final integrated clinical flow must replace fixtures with actual consented submissions. E04–E05 depend on clinical approval and active versions; E06 is advisory and not a prerequisite for manual care.

The original formal report → treatment-plan path and separate family-result release branch remain distinct. A pending revised plan never suspends another approved specialty plan.



# 6. Verification, validation and traceability

## 6.1 Definition of Done for every story

- User story plus measurable success criteria reviewed; UI template instantiated and verified against defined look and feel.
- Test group with test case name, script, data and expected results authored; actual test results, date, tester and evidence recorded only after execution.
- Detailed use case (actor, preconditions, main/alternate flow, postconditions), activity diagram, class diagram and necessary sequence/message passing prepared.
- Code and migration/API contracts reviewed; unit, integration, authorization and regression tests executed; deployable increment demonstrated.
- QA verification: if failed, return to coding/fix and retest. If passed, proceed to user validation. User validation: if failed, revise design/code and repeat verification. Only both passed → accepted increment.
- Integrated module tests pass with shared data and role/consent policies; weekly individual PPT and running software demonstrate student contribution; no simulated implementation represented as real.
## 6.2 SRS coverage

| Reference requirement | Primary proposed PB-US coverage |
| --- | --- |
| FR-01 Guardian registration, link and consent | 01, 02, 04, 05, 13 |
| FR-02 Screening and questionnaires | 03, 04, 06, 07, 08, 22 |
| FR-03 / 04 Summary and missing-data detection | 09, 22, 23, 24, 25; 09 manual fallback |
| FR-05 Care plan approval | 14, 15, 21 |
| FR-06 / 07 Activity and medication | 16, 17, 18, 20, 21, 25 |
| FR-08 Audit trail | All sensitive transitions; F0 audit policy |

SRS FR labels are from the first-meeting reference; meeting #5 overrides conflicting AI assumptions. SRS UC-01–06 and historical midterm UC-001–022 are distinct namespaces. BP01–07 and S01–07 are architecture mappings, not replacement use-case IDs.



# 6.3 Cross-cutting quality verification backlog

All checks below are planned. Use synthetic child C01/C02/C03, guardians G01/G02, therapist T01/T02, lead D01, admin ADM01, and dummy consent/plan/report versions. These are illustrative IDs, not real patient records. Confirm representative workload, data permissions and acceptance thresholds before measuring.

| Quality / check | Acceptance or reference target | Evidence to collect |
| --- | --- | --- |
| Privacy and security | RBAC + record scope + consent; access denied for wrong child/role; AES-256 at rest / TLS 1.3 reference targets. | Policy tests, encryption and transport configuration, audit samples. |
| Safety and accuracy | No automatic diagnosis, prescribing, release or activation; missing data flagged; physician confirms/overrides advice. | Gate tests and clinician-reviewed reference-case evaluation; no claimed accuracy until evaluated. |
| Performance | Standard API <200 ms; AI summary <3.5 s (SRS reference targets; workload undefined). | Defined test workload, hardware, latency percentiles and AI timing. |
| Reliability | 99.5% prototype uptime target (SRS); isolated staging, secure backup and restore. | Monitoring period, restoration test and incident record. |
| Modifiability | Shared contracts, module ownership, versioning, reusable UI, peer review. | Contract, regression tests, dependency and change-impact review. |
| Usability | SUS >75 reference target; role-specific tasks and four templates. | Representative task completion and SUS responses; no unmeasured score. |

## 6.4 Weekly reporting evidence

For each module report planned vs. completed PB stories, dependency blockers, deployed version/commit, verification pass/fail, user-validation status, screenshots or demo steps using synthetic data and next-week tasks. Record a separate personal contribution ledger. Count progress only for accepted items; an incomplete epic stays In Progress.

## 6.5 AI work boundary

Evaluate suitable rules, cleaning/tokenization, classifiers or transformers only after approved reference cases and a clear benchmark exist. Four AI areas only: questionnaires, progress checking, clinical history and evidence review. Store method/version, input references, uncertainty, clinician disposition; manual path remains available.



# 7. Pending decisions and reference documents

No supervisor clarification is required before safe preparatory work. The team can implement F0 and synthetic-data prototypes, prepare individual module PPTs, and validate contracts in parallel. Defer irreversible scope and model choices until next meeting.

| Decision / missing evidence | Provisional treatment |
| --- | --- |
| Original meeting slides and sheet labels | Verify exact terminology, epic count/boundaries and case workflow; do not claim slide contents beyond transcript. |
| Individual module and PO/SM assignments | Bring team’s proposed division; names not assigned here. |
| 30% implementation measure | Track accepted stories, completed epics and evidence separately; ask for measurement at next meeting. |
| Questionnaire tool, interpretation and thresholds | Use dummy Q-DEMO instrument and generic non-diagnostic guidance; no clinical scoring claims. |
| Clinical validation, datasets, AI methods | Use synthetic fixtures; real data or external-model inputs need authorization and evaluation plan. |
| Additional roles and retention | Retain D01–D08; confirm access, legal retention and operational policy. |
| Solution technology / deployment | Follow SAD proposal until reviewed; confirm final stack, infrastructure and user validation ownership. |

## References

R1. Meeting #5 transcript, 18 December 2026 (Gemini transcription supplied by team; original slides not independently verified).

R2. FYP36 Business Architecture, v0.1, 19 December 2026; BP01–BP07 and business rules.

R3. FYP36 Solution Architecture, v0.1, 19 December 2026; scenarios S01–S07, role modules, UI and data design.

R4. ASD Base Case and SRS, supervisor’s first-meeting reference; FR-01–FR-08 and reference quality targets as reported in R2/R3.

R5. Delivered midterm baseline, GitHub haseeb786-code/fyp-work, main/00_Current_Baseline/EPICS_AND_USE_CASES.md (verified 19 December 2026).

R6. Supervisor’s first-meeting development templates and AI-assisted software engineering white paper; format guidance, not meeting #5 scope approval.

**Next step:** Next deliverable: Software Development Plan (SDP), based on this backlog and both architectures; finalize priorities and ownership when the team and supervisor review the package.
