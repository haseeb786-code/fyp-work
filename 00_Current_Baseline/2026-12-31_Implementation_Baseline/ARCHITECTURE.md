# Architecture — 31 December implementation target
Source: supervisor Applied NLP deck slides 3–17, especially 16 (4+1 synthesis) and 17 (human review feedback); care requirements PDF pp5–12. Below is a proposed implementation interpretation, not a claim about installed systems.

## 4+1 logical / implementation views
```mermaid
flowchart TD
  A[React portals: six roles] --> B[REST application service]
  B --> C[(Clinical records / FHIR-shaped store)]
  B --> Q[Event-driven job queue]
  Q --> D[Async NLP pipe and filter]
  D --> D1[Consent recheck / de-identify]
  D1 --> D2[Normalize / BPE tokenize / embed]
  D2 --> D3[Contextual tag / extract / detect gaps]
  D3 --> D4[Retrieve verified chunks / draft cited brief]
  D4 --> B
  D4 --> V[(Vector index / embedding store)]
  B --> H[Authorized clinician review]
  H --> C
  H --> F[Restricted corrections / label store for evaluation]
```

| View | Design |
|---|---|
| Logical | Guardian, Patient, Practitioner/Role, Consent, Episode, Intake, Evidence, Job, QueueItem, Appointment, Assessment, CarePlanVersion, Goal, Activity, Session, Observation, Provenance, AuditEvent |
| Development | React/Next.js TypeScript presentation, shared typed mock-service adapter, later REST API, worker and storage modules. UI never calls model or database directly. |
| Process | Upload accepted only with valid consent; queue returns job ID immediately. Worker rechecks scope before processing, de-identifies, normalizes, tags/extracts, drafts, records provenance. Poll/event status queued → processing → review-ready or failed/cancelled. Manual workflow remains available. |
| Physical | Browser/mobile-responsive client → API over TLS → clinical record/private storage; API → queue → isolated NLP worker/vector store and embeddings. Actual infrastructure, hosting, encryption, identity service, worker runtime and model versions TBD. |
| +1 scenarios | B1–B14 plus consent revocation, urgent escalation B4, evidence short return B5, declined diagnosis/referral, no-AI/manual path and new approved plan version. |

## Tiers and replaceable contracts
- Tier 1: React UI, mobile and desktop role dashboards. Next.js/TypeScript is an agreed engineering choice, not a requirement specified in the deck.
- Tier 2: application services REST API, intake, authorization, scheduling, approval/versions and audit; no model privilege to write clinical state.
- Tier 3: asynchronous pipeline, queuing, consent and de-identification before inference; BPE subword and contextual transformers; T1 extraction (preserve present/absent/unknown); T2 taxonomy tagging, proposed RoBERTa; T3 cited summaries, proposed FLAN-T5 with verified retrieval/context-only synthesis; T4 missing/conflicting information. Clinical governance rules drive urgent flags, reminders and approved-library options. Deck's 579-sentence fine-tuning example is a proposed/illustrative dataset count, not evidence of dataset access, training or validated metrics. Evaluate negation, source support and bias by subgroup; no automated feedback retraining.
- Tier 4: clinical record, EHR-shaped data, vector database and embedding store; private uploads; append-only audit with version, actor, timestamp, source and approval. FHIR R4 proposed baseline; map Patient/RelatedPerson, Consent, EpisodeOfCare, QuestionnaireResponse, Observation, ClinicalImpression/Condition, ServiceRequest/Appointment, CarePlan/Goal/Task, Encounter, Provenance, AuditEvent. Mock record is FHIR-inspired, not certified or an actual FHIR server.
- Guardrails: BR1 valid purpose-specific consent before processing. BR2 every displayed evidence statement must link a source sentence. BR3 clinician approves before any plan is released; 100% review target not a measured result. Gate 2 signed clinician diagnosis; Gate 4 signed version changes. Research consent is separate; later council and data steward gate.

## Demo adapter / eventual REST seams
| Mock action | Eventual REST contract (proposed) |
|---|---|
| register, consent, intake | POST /guardians, /patients/:id/consents, /episodes/:id/intake |
| enqueue and process | POST /episodes/:id/jobs; GET /jobs/:id; worker emits draft-ready, no diagnosis |
| review gap, book visit, urgent review | PATCH /referrals/:id, POST /appointments, POST /concerns/:id/reviews |
| review evidence, assessment, sign decision | GET /episodes/:id/evidence; POST /assessments/:id/decision |
| draft and approve plan, log progress, approve change | POST /plans/drafts, POST /plans/:id/approvals, POST /observations, POST /plans/:id/versions |
| admin assignment/audit | PATCH /assignments/:id, GET /audit?episodeId= |
All event commands require actor, role, patient/episode ID, expected version where appropriate, structured payload; responses return resulting state or explicit rejection. Real backend adds server-side RBAC/MFA, idempotency, transactional state, encrypted storage, version locking, access logs, private file scan and validated de-identification. Mock role switching is only a demo control, not authentication. Browser local storage must never hold real patient data.
