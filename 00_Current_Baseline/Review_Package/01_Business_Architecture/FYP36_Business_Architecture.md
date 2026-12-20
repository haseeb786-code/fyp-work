# FYP 36 — Business Architecture

## Business Architecture Document

AI-Assisted Diagnostic and Treatment Management (ASD)

FYP 36  |  Capital University of Science & Technology
Department of Software Engineering

Version 0.1 • 19 December 2026
Prepared for supervisor review

Abdul Haseeb • Muhammad Taha • Raja Mustafa

Basis: Meeting #5 (18 December 2026) and first-meeting reference template.

## Revision History

| Date | Version | Description | Author |
| --- | --- | --- | --- |
| 19 Dec 2026 | 0.1 | Initial architecture for review | FYP 36 team (draft) |

## Table of Contents

1. Introduction

2. Architectural Representation

3. Architectural Goals and Constraints

4. Business Process View

5. Organization Structure View

6. Cultural View

7. Human Resource Aspects View

8. Domain View (optional)

9. Size and Performance Goals

10. Quality Goals

Status: proposed architecture; not a record of supervisor approval, clinical validation or implemented software.

## 1. Introduction

### 1.1 Purpose

This document captures the significant business architecture decisions for an ASD clinical service support platform. The supervisor and student team use it to align scope, business processes, roles and outcomes before solution architecture, backlog and development planning.

### 1.2 Scope

The business boundary includes free pre-clinical screening guidance, clinical intake, assessment, physician-led diagnosis, treatment planning and execution, progress review and follow-ups. The primary operational actors are parents, therapists and physicians. Lead tracking is a separate business cycle not explored now. Earlier pharmacy, community, counselling and research requirements remain traceable, not silently removed or committed to the immediate increment.

### 1.3 Definitions, Acronyms, and Abbreviations

| Term | Meaning |
| --- | --- |
| ASD | Autism Spectrum Disorder |
| AI / HITL | Artificial intelligence / human-in-the-loop |
| AS-IS / TO-BE | Existing / proposed business process |
| RBAC | Role-based access control |
| SRS / FYP | Software Requirements Specification / Final Year Project |
| BPMN | Business Process Model and Notation |

### 1.4 References

[R1] Meeting #5 transcript, 18 Dec 2026, supplied by team; slides and audio not independently verified. [R2] Business Architecture Document, RUP reference template, supplied at first meeting (date unspecified). [R3] ASD Base Case and SRS, supervisor reference, date unspecified. [R4] ASD Project Charter, supervisor reference, date unspecified. [R5] Delivered 35-slide midterm baseline, repository 00_Current_Baseline (six epics, 18 use cases, 69 planned tests).

### 1.5 Overview

Sections 2–10 describe the architecture views, goals, business processes, organization, culture, people, domain, scale and quality.

## 2. Architectural Representation

The business architecture represents the clinical service, not the technical deployment. The solution architecture will separately use the requested 4+1 model.

| View | Model elements |
| --- | --- |
| Business Process | Capabilities, actors, inputs, outcomes, AS-IS and TO-BE flows |
| Organization Structure | Clinical organization, roles, accountability and realizations |
| Cultural | Clinical oversight, consent, collaboration and feedback |
| Human Resource Aspects | Skills, training, responsibilities and review |
| Domain (optional) | Business entities, relationships and lifecycle |

## 3. Architectural Goals and Constraints

| Goal | Business implication |
| --- | --- |
| G1 Clinical efficiency | Reduce repetitive collection and review; measure rather than assume gains. |
| G2 Clinical decision support | Provide evidence for physician review; never autonomous diagnosis. |
| G3 Service reach | Free screening guidance and referral to professional care. |
| G4 Continuity | Coordinate approved plans, progress and follow-ups. |
| G5 Safety and governance | Consent, access control, auditability and human approval. |

Constraints: five weeks remaining and 30% implementation target discussed in R1; three students own vertical modules using shared architecture. Initial multimedia scope is file handling (text, JPG, MP4, MP3); inference methods are deferred. AI is restricted to questionnaires, progress checking, clinical history and evidence review. No clinical dataset, capacity or accuracy claim is established.

## 4. Business Process View

### 4.1 Business capabilities

| Capability (R1) | Business services |
| --- | --- |
| Families’ engagement | Screening, consent, guardian input and home observations |
| Assessment | Intake, clinical history, questionnaires and evidence |
| Therapies | Approved plans, therapy activities and progress |
| Coordination | Referral, assignment, scheduling and follow-up |
| Governance | Clinical authority, privacy, audit and consent |

### 4.2 AS-IS process

Figure 1. Existing process sequence stated in R1.

```dot
digraph G { graph [bgcolor="white",pad="0.12",rankdir=TB,nodesep=.25,ranksep=.32]; node [shape=box,style="rounded,filled",fillcolor="#EDF3F5",color="#537482",fontname="DejaVu Sans",fontsize=12,margin=".15,.10"]; edge [color="#537482",arrowsize=.65,fontname="DejaVu Sans",fontsize=10]; rankdir=LR; a[label="Concern"]; b[label="Screening"]; c[label="Referral"]; d[label="Assessment"]; e[label="Diagnosis"]; f[label="Therapy"]; g[label="Follow-ups"]; a->b->c->d->e->f->g; }
```

### 4.3 TO-BE process

Figure 2. Proposed clinical flow; screening is not a diagnosis.

```dot
digraph G { graph [bgcolor="white",pad="0.12",rankdir=TB,nodesep=.25,ranksep=.32]; node [shape=box,style="rounded,filled",fillcolor="#EDF3F5",color="#537482",fontname="DejaVu Sans",fontsize=12,margin=".15,.10"]; edge [color="#537482",arrowsize=.65,fontname="DejaVu Sans",fontsize=10]; a[label="Parent: free screening"]; b[label="Guidance / referral"]; c[label="Clinical intake + consent"]; d[label="Parent / therapist inputs"]; e[label="AI-assisted evidence"]; f[label="Physician review + own findings"]; g[label="Clinical decision / approved plan"]; h[label="Therapy + progress + follow-ups"]; a->b->c->d->e->f->g->h; f->d[label="Missing evidence",constraint=false]; h->f[label="Reassessment",constraint=false]; }
```

### 4.4 Business process catalogue

| Process | Input / activity | Output / owner |
| --- | --- | --- |
| BP01 Screening | Parent questionnaire | Guidance / parent |
| BP02 Intake | Guardian link, consent, child data | Patient record / authorized staff |
| BP03 Assessment | Questionnaires, observations, files | Findings / therapist and physician |
| BP04 Diagnostic review | History, findings, AI evidence | Clinical decision / physician |
| BP05 Plan review | Clinical findings and proposed plan | Approved version / physician |
| BP06 Execution | Approved plan, therapy and home logs | Activity records / therapist and parent |
| BP07 Follow-up | Progress and clinical review | Schedule and report / clinical team |

### 4.5 Required business outcomes

R1 specifies four outputs: Clinical Decision Support; Evidence; Review Treatment Plans; Follow-up Schedules & Progress Reports. Intended benefits are early accurate detection, personalized treatment, progress monitoring and user support; these are goals, not proven results.

### 4.6 Business rules

BR01: physician retains diagnosis and approval authority. BR02: screening is guidance only. BR03: guardian consent and authorization govern record access. BR04: execute only the relevant approved plan version. BR05: record provenance and clinical changes. BR06: AI evidence is advisory and missing data must be surfaced. BR07: research consent is separate from care consent (R5). BR08: child is the subject of care, not a login actor (R5).

## 5. Organization Structure View

Figure 3. Proposed role relationships; not a verified clinic reporting hierarchy.

```dot
digraph G { graph [bgcolor="white",pad="0.12",rankdir=TB,nodesep=.25,ranksep=.32]; node [shape=box,style="rounded,filled",fillcolor="#EDF3F5",color="#537482",fontname="DejaVu Sans",fontsize=12,margin=".15,.10"]; edge [color="#537482",arrowsize=.65,fontname="DejaVu Sans",fontsize=10]; o[label="Clinical organization / hospital"]; p[label="Physician
Clinical authority"]; t[label="Therapist
Assessment and therapy"]; a[label="Parent / guardian
Consent and observations"]; c[label="Coordinator / admin
Operational support"]; x[label="Child
Beneficiary",fillcolor="#FFFFFF"]; o->p; o->t; o->c; a->p[label="Evidence"]; t->p[label="Findings"]; p->x[label="Care decision"]; a->x[label="Support"]; }
```

| Role | Responsibility |
| --- | --- |
| Physician | Review findings, decide diagnosis, approve plans and review progress |
| Therapist | Assess, record findings, deliver approved therapy and report progress |
| Parent / guardian | Provide consent, questionnaires, home observations and follow-up input |
| Coordinator / admin | Support authorized scheduling and administration; exact rights pending |
| AI engine / scheduler | Supporting system services, not independent clinical decision-makers |

### 5.1 Business Use-Case Realizations

| Scenario | Realization and exception |
| --- | --- |
| BUC01 Free screening | Parent submits questionnaire; system checks completeness and returns general guidance. Missing data prompts completion; referral remains optional. |
| BUC02 Clinical assessment | Guardian links child and consents; therapist adds observations; physician reviews clinical record. Missing consent or access blocks disclosure. |
| BUC03 Diagnostic decision | AI prepares advisory evidence; physician adds findings and decides. Uncertain evidence triggers further assessment, not automated diagnosis. |
| BUC04 Treatment review | Clinical team drafts plan; physician reviews and approves specific version. Rejected plan returns for revision; no execution before approval. |
| BUC05 Progress and follow-up | Therapist and parent record activities; physician reviews progress; clinical team schedules follow-up or revises plan. |

## 6. Cultural View

The proposed operating culture emphasizes clinician accountability, respectful family engagement, privacy, evidence-based review and multidisciplinary coordination. Mechanisms include consent explanations, visible AI provenance, clinician approval gates, clear escalation of incomplete information and regular feedback. These are proposed practices, not observed clinic culture.

## 7. Human Resource Aspects View

Clinical personnel require role-specific onboarding on consent, record entry, AI limitations and escalation. Parents require accessible instructions for screening and home logs. Administrators require training on authorized access and audit review. Student team members each own an end-to-end module (Parent, Therapist, Physician/Admin); names remain unassigned pending the meeting. Shared design standards, peer review, QA verification and user validation support integration.

## 8. Domain View (optional)

Figure 4. Conceptual business entities; cardinalities and physical schema belong to solution architecture.

```dot
digraph G { graph [bgcolor="white",pad="0.12",rankdir=TB,nodesep=.25,ranksep=.32]; node [shape=box,style="rounded,filled",fillcolor="#EDF3F5",color="#537482",fontname="DejaVu Sans",fontsize=12,margin=".15,.10"]; edge [color="#537482",arrowsize=.65,fontname="DejaVu Sans",fontsize=10]; g[label="Guardian"]; c[label="Child"]; co[label="Consent"]; a[label="Assessment"]; e[label="Evidence / file"]; d[label="Clinical decision"]; p[label="Treatment plan version"]; l[label="Activity / progress log"]; f[label="Follow-up"]; g->c[label="linked to"]; c->co; c->a; a->e; a->d; d->p; p->l; c->f; l->f[label="informs"]; }
```

Supporting entities include clinician, therapist, medication record, appointment and audit event. Consent and record access are distinct; plan versions retain approval history.

## 9. Size and Performance Goals

No verified clinic size, concurrent-user count, case volume or storage volume is available. Establish workload and representative test data before claiming capacity. The first-meeting SRS specifies the following targets; they are retained as reference targets, not measured results.

| Metric | Reference target (R3) |
| --- | --- |
| Standard API response | Below 200 ms |
| AI summary generation | Below 3.5 seconds |
| Prototype uptime | 99.5% |
| Usability (SUS) | Above 75 |

## 10. Quality Goals

| Quality goal | Business mechanism / verification |
| --- | --- |
| Privacy | Consent, minimum necessary access, role isolation; access and consent tests. |
| Safety & security | Human approval, audit trail, RBAC; SRS targets AES-256 at rest and TLS 1.3 in transit. |
| Accuracy | Review evidence against clinician-approved reference cases; no unsupported accuracy target. |
| Modifiability | Shared business rules and modular responsibilities; review change impact. |
| Performance | Measure response times and workflow completion against agreed workloads. |
| Reliability | Track uptime and recovery; preserve clinical record integrity. |
| Usability | Accessible role-specific workflows; evaluate SUS and task completion. |

### 10.1 Traceability and review

| SRS requirement | Business coverage |
| --- | --- |
| FR-01 / FR-02 | BP01–BP02; BUC01–02 |
| FR-03 / FR-04 | BP03–BP04; BUC02–03 |
| FR-05 | BP05; BUC04 |
| FR-06 / FR-07 | BP06–BP07; BUC05 (medication tracking retained) |
| FR-08 | Governance across all processes |

Review items for next meeting: confirm scope of earlier supporting stakeholders, screening interpretation, module ownership, implementation measurement, and clinical validation approach. Preserve the delivered epic IDs until a revised backlog is agreed. This document is ready for student review, not yet supervisor-approved.
