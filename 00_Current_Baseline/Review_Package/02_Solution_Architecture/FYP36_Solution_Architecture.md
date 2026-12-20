AI-Assisted Diagnostic and Treatment Management (ASD)

FYP 36 | Capital University of Science & Technology
Department of Software Engineering

Abdul Haseeb • Muhammad Taha • Raja Mustafa

Version 0.1 | 19 December 2026 | Prepared for supervisor review

# Document status and navigation

Proposed architecture, not implemented or approved. The first-meeting ZIP contains no dedicated solution architecture template; this document follows the 4+1 views requested on 18 December.

| Section | Content |

| --- | --- |

| 1 | Scope and decisions |

| 2 | Context and layers |

| 3 | Logical view |

| 4 | Data design |

| 5 | Development view |

| 6 | Process view |

| 7 | Physical view |

| 8 | Scenario view |

| 9 | UI templates |

| 10 | AI and quality attributes |

| 11 | Traceability and implementation |

# 1. Scope and architectural decisions

Sources: R1 Meeting #5 transcript, 18 December 2026; R2 ASD Base Case and SRS (first-meeting reference); R3 FYP36 Business Architecture v0.1; R4 delivered six-epic baseline (18 use cases, 69 planned tests, not run). R1 governs conflicts; R2 and R4 remain traceable.

| Decision | Proposed design / rationale |

| --- | --- |

| AD01 | Modular monolith with separate AI adapter: simpler integration for three students and five weeks. |

| AD02 | Responsive React web client, Node/TypeScript API, PostgreSQL; aligns with SRS web stack. Flutter and FastAPI remain alternatives, not mandated. |

| AD03 | Three vertical modules: Parent, Therapist, Physician/Admin; common contracts and schema. |

| AD04 | Private file storage and metadata; text/JPG/MP4/MP3 handling first. |

| AD05 | AI adapter disabled or clearly simulated until evaluated; physician retains authority. |

| AD06 | Preserve prior scope and identifiers; no silent removal or renumbering. |

Constraints: five weeks remaining, 30% target and three of six epics discussed; exact metric pending. No verified clinical dataset, infrastructure or implementation evidence.

# 2. System context and layered architecture

Figure 1 System context

```dot
digraph G { graph [bgcolor="white",rankdir=TB,pad=.12,nodesep=.25,ranksep=.35]; node [shape=box,style="rounded,filled",fillcolor="#EAF2F5",color="#537482",fontname="DejaVu Sans",fontsize=11]; edge [color="#537482",fontname="DejaVu Sans",fontsize=9]; s[label="ASD Care System",fillcolor="#CFE6EA"]; p[label="Parent"]; t[label="Therapist"]; d[label="Physician"]; h[label="Hospital / Admin"]; q[label="Scheduler"]; a[label="AI Engine"]; {rank=same;p;t;d;} p->s[label="Consent / input"]; t->s[label="Findings / logs"]; d->s[label="Review / approval"]; s->h[label="Authorized operations"]; s->q[label="Follow-up"]; s->a[label="Advisory request"]; }
```

Figure 2 Layered architecture

```dot
digraph G { graph [bgcolor="white",rankdir=TB,pad=.12,nodesep=.25,ranksep=.35]; node [shape=box,style="rounded,filled",fillcolor="#EAF2F5",color="#537482",fontname="DejaVu Sans",fontsize=11]; edge [color="#537482",fontname="DejaVu Sans",fontsize=9]; u[label="UI: Parent | Therapist | Physician | Admin"]; b[label="Business logic: RBAC | consent | workflow | approvals"]; v[label="Services: records | scheduling | files | audit"]; a[label="AI adapter: advisory only"]; db[label="PostgreSQL + private object storage"]; u->b->v->db; b->a; a->v[label="Scoped evidence"]; }
```

All clients use authenticated APIs; no direct database or AI-provider access. Scheduler and AI engine are logical context services, not necessarily external deployments.

# 3. Logical view

Figure 3 Domain class relationships

```dot
digraph G { graph [bgcolor="white",rankdir=TB,pad=.12,nodesep=.25,ranksep=.35]; node [shape=box,style="rounded,filled",fillcolor="#EAF2F5",color="#537482",fontname="DejaVu Sans",fontsize=11]; edge [color="#537482",fontname="DejaVu Sans",fontsize=9]; g[label="GuardianLink
userId, childId"]; c[label="Child
id, demographics"]; co[label="Consent
scope, status"]; a[label="Assessment
status, author"]; e[label="EvidenceFile
objectKey, type"]; r[label="ClinicalDecision
author, status"]; pl[label="PlanVersion
version, approval"]; l[label="ActivityLog
completedAt"]; f[label="FollowUp
dueAt, status"]; g->c[label="0..* links"]; c->co[label="1 to many"]; c->a[label="1 to many"]; a->e; a->r; r->pl; pl->l; c->f; }
```

| Domain service | Responsibilities |

| --- | --- |

| IntakeService | Link guardian, validate consent, record questionnaire and evidence. |

| ClinicalService | Review assessment, record decision and authorize release. |

| PlanService | Create independent specialty versions; approve exact version. |

| ProgressService | Record authorized activities and follow-ups. |

| AccessPolicy / AuditService | Check role, relationship, consent and log sensitive actions. |

Class relationships are conceptual; every child-scoped operation must enforce record-level access. A child has no login.

# 4. Persistence and data design

| Entity / key | Foreign keys and important fields |

| --- | --- |

| User / user_id | role, account_status; credential hash or identity-provider subject |

| Child / child_id | demographics, record_status |

| GuardianLink / link_id | user_id, child_id, verification_status; unique pair |

| Consent / consent_id | child_id, guardian_id, scope, version, status, timestamp |

| Assignment / assignment_id | child_id, clinician_id, role, active |

| Assessment / assessment_id | child_id, author_id, instrument_version, status |

| Evidence / evidence_id | assessment_id, uploader_id, object_key, MIME, checksum, scan_status |

| AIResult / result_id | assessment_id, model_version, input_refs, output, review_status |

| ClinicalDecision / decision_id | assessment_id, physician_id, decision, timestamp |

| PlanVersion / version_id | child_id, specialty, plan_id, version_no, approval_status, approver_id |

| ActivityLog / log_id | version_id, author_id, completion, observation |

| MedicationLog / log_id | version_id, prescribed_item_ref, adherence, effects |

| FollowUp / followup_id | child_id, assigned_user_id, due_at, status |

| AuditEvent / event_id | actor_id, action, entity_ref, timestamp, correlation_id |

Use foreign keys, unique version constraints, transactions for approval and audit, UTC timestamps and stable IDs. Approved versions are immutable; revision creates a new version. Clinical deletion is restricted; retention and legal policy pending.

# 5. Development view

Figure 4 Component dependencies

```dot
digraph G { graph [bgcolor="white",rankdir=TB,pad=.12,nodesep=.25,ranksep=.35]; node [shape=box,style="rounded,filled",fillcolor="#EAF2F5",color="#537482",fontname="DejaVu Sans",fontsize=11]; edge [color="#537482",fontname="DejaVu Sans",fontsize=9]; ui[label="Shared UI components"]; api[label="API controllers + authentication"]; p[label="Parent module"]; t[label="Therapist module"]; d[label="Physician / Admin module"]; core[label="Shared domain policies + repositories"]; ai[label="AI adapter"]; db[label="Database / file adapters"]; ui->api; api->p;api->t;api->d; {rank=same;p;t;d;} p->core;t->core;d->core;d->ai;core->db;ai->core; }
```

| Interface (proposed) | Contract / access |

| --- | --- |

| POST /children/{id}/assessments | Guardian or assigned clinician; validate consent and schema. |

| POST /assessments/{id}/evidence | Authorized uploader; type/size/scan checks. |

| POST /assessments/{id}/ai-jobs | Authorized clinical role; return job ID. |

| POST /plans/{versionId}/approve | Authorized physician; version check and audit. |

| POST /plans/{versionId}/activities | Assigned therapist or linked guardian; approved version only. |

| GET /children/{id}/followups | Authorized record access; paginated response. |

Shared OpenAPI contracts, migrations, error codes, coding standards and test fixtures; module owners remain unassigned. Use 401/403/404/409/422 consistently; never leak unauthorized record existence.

# 6. Process view

Figure 5 Clinical review sequence

```dot
digraph G { graph [bgcolor="white",rankdir=TB,pad=.12,nodesep=.25,ranksep=.35]; node [shape=box,style="rounded,filled",fillcolor="#EAF2F5",color="#537482",fontname="DejaVu Sans",fontsize=11]; edge [color="#537482",fontname="DejaVu Sans",fontsize=9]; a[label="1 Parent / therapist submits input"]; b[label="2 API validates identity, consent, assignment"]; c[label="3 Save record + audit"]; e[label="4 Optional AI job (scoped data)"]; f[label="5 Physician reviews evidence + own findings"]; g[label="6 Physician records decision / approval"]; x[label="Reject / request more information"]; a->b->c->e->f->g; b->x[label="Invalid"]; f->x[label="Insufficient"]; x->a[label="Correct / resubmit",constraint=false]; }
```

Runtime sequence: API returns a job identifier for asynchronous AI work; worker reads authorized input snapshot, writes result and provenance; clinician can proceed manually if AI fails. Approval uses transaction and optimistic version checking.

| Failure | Handling |

| --- | --- |

| Missing consent / role | Reject before data access; audit denied action. |

| Unsupported file / malware | Reject or quarantine; never expose unscanned file. |

| AI timeout / missing evidence | Mark unavailable or incomplete; manual review remains possible. |

| Concurrent approval | Return conflict; reload current version. |

| Reminder failure | Retry with idempotency key; log failure. |

# 7. Physical view

Figure 6 Deployment topology

```dot
digraph G { graph [bgcolor="white",rankdir=TB,pad=.12,nodesep=.25,ranksep=.35]; node [shape=box,style="rounded,filled",fillcolor="#EAF2F5",color="#537482",fontname="DejaVu Sans",fontsize=11]; edge [color="#537482",fontname="DejaVu Sans",fontsize=9]; c[label="Parent / clinician browser"]; g[label="HTTPS reverse proxy"]; app[label="Application container
API + web assets"]; w[label="Background worker
AI jobs / scheduler"]; db[label="Private PostgreSQL"]; st[label="Private object storage"]; a[label="Approved AI provider / local model"]; c->g->app; app->db; app->st; app->w[label="Job queue"]; w->db; w->st; w->a[label="Minimized authorized input"]; }
```

Proposed development deployment: local containers with synthetic data; staging uses isolated database, secrets and private storage. Production hosting and clinical data use require approval. TLS terminates at trusted proxy; database and storage are not publicly reachable.

| Operational control | Design |

| --- | --- |

| Configuration | Environment-specific secrets; no credentials in Git. |

| Backup / recovery | Encrypted backups; test restore and define recovery targets. |

| Observability | Correlation IDs, health checks, redacted logs, job status. |

| Release | CI lint/unit/integration tests, migration review, staging demo and rollback plan. |

# 8. Scenario view (+1)

| Scenario / actor | Success path and linked views |

| --- | --- |

| S01 Guardian registration | Guardian links child and consents; IntakeService, Parent module, API/database. |

| S02 Screening intake | Questionnaire completeness checked; guidance only; Assessment, Parent module, review sequence. |

| S03 AI record summary | Authorized request produces sourced draft; AIResult, adapter, worker. |

| S04 Clinical plan approval | Physician reviews exact version; PlanService, Physician module, transaction. |

| S05 Therapy logging | Authorized actor records activity against approved version; ProgressService, Therapist/Parent modules. |

| S06 Medication tracking | Record adherence/effects against prescribed item; no prescription modification. |

| S07 Follow-up | Clinical team schedules review; scheduler, FollowUp, progress reports. |

Scenario S01–S06 correspond to first-meeting SRS UC-01–06, not replacement IDs for the delivered 18-UC baseline. S07 reflects the latest meeting.

# 9. Reusable UI templates

| Template | Required controls and binding |

| --- | --- |

| Dashboard | Splash → login → role dashboard; top menu, quick menu, workspace; role-filtered navigation. |

| Base form | Label/input or message, OK/Save; validation and feedback. |

| Data management | ID and fields; first/previous/next/last; Create/Edit/Delete/Save/Cancel; permission-aware record navigation. |

| Master-detail | Master child record and related plan grid; refresh details on master selection; same CRUD controls. |

UI binds to typed view models and service APIs, not directly to database tables. Delete control disabled where clinical retention or authorization prohibits it.

# 10. AI architecture and quality attributes

Figure 7 AI pipeline

```dot
digraph G { graph [bgcolor="white",rankdir=TB,pad=.12,nodesep=.25,ranksep=.35]; node [shape=box,style="rounded,filled",fillcolor="#EAF2F5",color="#537482",fontname="DejaVu Sans",fontsize=11]; edge [color="#537482",fontname="DejaVu Sans",fontsize=9]; i[label="Questionnaires / clinical text / progress
Files stored for later processing"]; p[label="Validate, minimize, clean, tokenize"]; m[label="Candidate methods
Rules / classifiers / retrieval + LLM"]; o[label="Structured evidence + missing-data flags
Provenance / uncertainty"]; h[label="Physician review and decision"]; i->p->m->o->h; }
```

Only four AI areas: questionnaires, progress checking, clinical history, evidence review. Compare methods on approved reference cases; no automatic diagnosis, plan activation or medication advice. No multimedia inference in initial scope.

| Quality | Design / verification target |

| --- | --- |

| Privacy / security | RBAC, record scope, consent, AES-256 at rest and TLS 1.3 target; access tests. |

| Safety / accuracy | Human review, provenance, uncertainty, missing-data flags; clinician evaluation. |

| Performance | SRS targets API <200 ms, AI summary <3.5 s; benchmark defined workload. |

| Reliability | 99.5% prototype uptime target; monitor and test recovery. |

| Usability | SUS >75 target; representative task testing. |

| Modifiability | Module interfaces, shared contracts, automated regression tests. |

# 11. Traceability and implementation

| SRS | Architecture coverage |

| --- | --- |

| FR-01 / FR-02 | Parent module, GuardianLink, Consent, Assessment, S01–02 |

| FR-03 / FR-04 | AI adapter, AIResult, worker, S03 |

| FR-05 | PlanService, PlanVersion, S04 |

| FR-06 / FR-07 | ProgressService, ActivityLog, MedicationLog, S05–06 |

| FR-08 | AuditService, AuditEvent, transactional writes |

First increment proposal: guardian registration, child record and consent, questionnaire submission, authorized clinician review using synthetic data. Shared UI templates and database migrations first; expand vertical modules and integrate before advanced AI.

Per story: success criteria, UI, test group (name, script, data, expected result), detailed use case, activity/class diagrams, code, review, QA verification, user validation and integration. Record actual results only after execution.

Pending review: exact epic boundaries, individual ownership, supporting stakeholder scope, screening interpretation, dataset permissions, technology choice, retention, deployment and target measurement. No live patient data or claimed clinical accuracy.

References: R1 supplied Gemini transcript (18 Dec 2026); R2 ASD_Base_Case_and_SRS.docx; R3 FYP36_Business_Architecture.md; R4 delivered baseline as recorded in repository context. Original supervisor slides not available for verification.