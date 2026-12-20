# Supervisor meeting 5 · 18 December 2026

**Project** AI-Assisted Diagnostic and Treatment Management (ASD)
**Evidence** [Transcript excerpts](Transcript_Excerpts.md) supplied by the team through Google Gemini and [two handwritten sheets](Engineering_Sheets.pdf). The supervisor’s slide deck was unavailable. The transcript may contain recognition errors.

The supervisor’s directions govern the work that follows the midterm. The four [review drafts](../Review_Package/README.md) are the team’s interpretation. Confirm exact epic boundaries, the implementation measure and student assignments at the next meeting. The supervisor’s [first-meeting templates](../../01_Supervisor_and_Templates/README.md) remain references for document work.

## Clinical service and business context · 02:17–06:21

- The primary users are doctors and psychiatrists. The system should help them review evidence, make a clinical decision and produce a detailed report. Physicians retain responsibility for the diagnosis.
- Assess whether the service helps clinics reach families and work more efficiently. Verify Pakistan’s psychiatrist-to-population ratio before quoting it. The numbers discussed in the meeting were approximate.
- A free questionnaire offers general guidance, encourages professional assessment when appropriate and describes clinic services. A family can stop there or choose clinical care. Business-development staff would handle any separate lead-tracking process. Leave that process outside the current clinical work.
- Clinical intake may include caregiver and clinician questionnaires, exercises, observations and requested evidence. The clinician reviews any suggested findings. Confirm the instrument, thresholds and clinical interpretation before using real scores.

## Stakeholders, outputs and AI · 06:22–11:22

- Parents can use an internet-connected phone or computer. A child may have more than one authorized caregiver or therapist. The principal workflows belong to parents, therapists and physicians.
- Show four outputs in the design. These are clinical decision support, reviewable evidence, treatment-plan review, and follow-up schedules with progress reports.
- Early detection, personalized care, progress monitoring and user support are intended benefits. The team has yet to measure them.
- Map today’s process from concern through screening, referral, assessment, diagnosis, therapy and follow-up. Cover family engagement, assessment, therapies, coordination and governance.
- Restrict AI assistance to questionnaires, progress checks, clinical history and evidence review. Compare possible methods later. Cleaning, tokenization, classifiers, transformers and output layers were examples. Training data and medical records require separate authorization and evaluation.

## Proposed workflow and architecture · 11:23–15:25

Parents and therapists provide information. The system organizes the evidence and may offer assistance. A physician adds findings, corrects suggestions and approves the appropriate output. Keep the child and consent records explicit. Protect privacy, safety, security, accuracy, modifiability and performance.

Use the **4+1 model**. Describe the logical, development, process and physical views using shared use cases and scenarios. Include the parent, therapist, physician, hospital, scheduler and AI engine in the system context. Distinguish the parent, therapist, physician and administrator interfaces from business logic, role checks, AI services and persistence. Trace object messages and workflows before generating code.

Text, voice, video and physician parameters were discussed as inputs. The later instruction at 34:01 limits initial media work to file handling.

## Scrum and quality gates · 15:26–23:52

See [sheet 1](Engineering_Sheets.pdf). Prepare the business and solution architectures. The Product Owner or business analyst maintains the ordered epic backlog. The Scrum Master or project manager coordinates analysis, architecture and design, coding, testing and QA, and deployment.

1. Select an epic and break it into stories. Allow one to four weeks per epic.
2. Review the **To Do / In Progress / Done** board every 24 hours. Track dependencies and the next day’s work.
3. QA verifies the implementation. A failed check returns to coding and retesting.
4. A user validates the workflow after QA passes. A failed validation requires revision. Count a working increment only after both gates pass.

## Ownership, design and evidence · 23:53–34:00

Three students should each lead a complete workflow across interface, logic, data and tests. The proposed areas are Parent, Therapist and Physician/Admin. Use shared architecture, database contracts and coding conventions so the modules can be integrated. The supervisor evaluates each person’s contribution separately. Prepare a proposed division for the next meeting. The transcript mentions Tuesday without confirming a calendar date or final allocation.

For **each story** include the following work, in order.

1. Write the user story and measurable success criteria.
2. Discuss the interface and agree on its look and behavior.
3. Design multiple tests as one test group. Each case requires **name, test script, test data and expected results**.
4. Expand the detailed use case, domain objects and message sequence. Produce the activity diagram and class diagram.
5. Implement, review the code, test and integrate. Record evidence for the weekly demo.

## Schedule and communication · 34:01–39:15

- Support text, JPG, MP4 and MP3 as input files first. Defer media interpretation and model selection. Build the core workflows before NLP work.
- Each student should understand the project breakdown and prepare an individual PPT. The latest Haseeb deck covers the whole system. Implementation ownership is a separate decision. Bring working software and a presentation each week.
- Show the first working epic after week one. The five-week goal is 30% implementation and, if six epics are used, at least three working epics. Confirm how to measure the percentage. Epic counts alone cannot establish effort or completion.
- Attend called meetings and be prepared to explain individual work. Absence affects individual marks. Contact the supervisor in the morning or office hours and avoid messages after 5 pm.

## Four reusable interface patterns · 39:16–46:45

See [sheet 2](Engineering_Sheets.pdf). These are UI patterns to implement in the chosen technology. The Word templates serve a separate documentation purpose.

| Pattern | Required behavior |
| --- | --- |
| Dashboard | Splash, sign-in, top menu and quick menu. Open work such as patient or doctor information, appointments and history inside the workspace. |
| Base form | A small dialog with a message or field and one OK or Save action. |
| Data management | A single entity with an ID and fields. Provide first, previous, next and last navigation, plus create, edit, delete, save and cancel subject to permissions and retention rules. |
| Master-detail | Keep the selected master above a related grid. Changing the selected child loads the matching treatment plans or feedback. Preserve navigation and permitted actions. |

Map form fields to class attributes and database columns. A child form uses the Child object and table. A master-detail view uses a child record and its related treatment-plan rows. Doctor and therapist records need equivalent mappings.

## Deliverables for the next review · 46:46–50:46

The supervisor requested Business Architecture, Solution Architecture, Product Backlog and Software Development Plan. All four [version 0.1 drafts](../Review_Package/README.md) are available. Review the [outstanding decisions](../DECISIONS_AND_OPEN_ITEMS.md) at the next meeting before finalizing the work.

The public record excludes individual marks, health details and personal remarks. The scans preserve both diagrams. The attendance annotation on the second sheet has been removed.
