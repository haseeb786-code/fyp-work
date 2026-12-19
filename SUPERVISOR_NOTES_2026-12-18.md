# Meeting #5 — 18 December 2026
Status: latest supervisor direction; technical summary reconstructed from supplied Gemini transcript analysis and handwritten sketches. Original slides/audio not independently verified. Private remarks and attendance details intentionally excluded.

## Business and scope
- Focus on improving clinical services through AI-assisted diagnostic and treatment management for ASD; clinician/clinical organization is primary customer.
- Free pre-clinical screening provides guidance and may generate clinic leads; separate business-development/CRM cycle is not being explored now.
- In-clinic flow collects parent and clinician questionnaires, caregiver observations, exercises and multimedia; preprocess inputs, generate AI-assisted evidence, obtain physician review and approval.
- AS-IS: concern, screening, referral, assessment, diagnosis, therapy, follow-ups.
- Outputs: clinical decision support, evidence, treatment-plan review, follow-up schedules and progress reports.
- Primary operational stakeholders: physician, therapist, parent. Admin console, hospital, scheduler and AI engine also mentioned. Do not infer removal of prior stakeholder groups.
- AI is advisory; physician retains clinical authority. AI areas: questionnaires, progress checking, clinical history, evidence review.
- Initially handle text/JPG/MP4/MP3 files; advanced multimedia inference is not an immediate requirement.
- AI internals may initially be a black box; investigate cleaning, preprocessing, tokenization, classifiers, transformers and alternative methods as appropriate. No unvalidated medical claims.

## Architecture and development
- Prepare Business Architecture and Solution Architecture using 4+1 views (logical, development, process, physical, scenarios).
- Layered UI, business logic, services/AI and persistence; quality attributes privacy, safety/security, accuracy, modifiability, performance.
- Four reusable UI templates: Dashboard (top menu, quick menu, workspace), Base Form (simple input/dialog), Data Management Form (single entity, first/previous/next/last, create/edit/delete/save/cancel), Master-Detail Form (e.g. child and related treatment plans).
- Splash/login/dashboard/form navigation; connect forms to domain objects/classes and database records through controlled logic. Model relationships and message passing. Deletion must respect clinical authorization and retention.
- Each member owns an end-to-end module, not only frontend/backend/AI. Individual analysis, design, coding, testing, deployment and demonstration; common architecture and standards for integration.
- Product backlog maintained through product ownership/business analysis; development coordinated through project management/Scrum. Select epics/stories, plan daily, analyze, design, code, test, deploy, verify with QA and validate with users; correct failures before accepting increment.
- Per story: user story, success criteria, UI, test group, detailed use case, activity diagram, class diagram, code, review/testing, integration; sequence/message-passing design where applicable.
- Test group contains multiple cases. Required fields: Test Case Name, Test Script, Test Data, Expected Results. Actual results/status/evidence recommended separately; never claim unexecuted tests passed.

## Deliverables and timing
- Four immediate deliverables: Business Architecture, Solution Architecture, Product Backlog, Software Development Plan.
- Five weeks remaining; 30% implementation target; at least three epics if six, as discussed. Clarify measurement and whether first-week demo requires entire epic. Epic duration discussed as 1–4 weeks.
- Weekly working demonstrations, first after week one; individual PPTs and grading. Individual assignments expected Tuesday.
- Preserve historical requirements and traceability; no destructive changes. Original slides pending.
