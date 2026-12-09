# System Architecture Audit — AI-Assisted ASD Care & Management Platform (`FYP 36`)

> **Audit Scope:** End-to-end repository inspection of `c:/Users/haseeb/Desktop/fyp` (133 non-Git files across 9 top-level directories)  
> **Project / Jira Key:** `FYP 36 - AI Assisted ASD` (`F3AAA`, CUST Department of Software Engineering)  
> **Audit Classification:** Pre-Backend Midterm Baseline — Executable Vanilla JS Functional Prototype (`E1`–`E3`) + Camunda 8 BPMN 2.0 XML Process Specifications (`7.1`–`7.7`) + 4-Tier Target Clinical Architecture Blueprint

---

## 1. Executive Summary

The **AI-Assisted Autism Spectrum Disorder (ASD) Care & Management Platform** is a human-in-the-loop (HITL) clinical decision support and multi-stakeholder care-coordination ecosystem designed to unify pediatric ASD screening, longitudinal clinical records, personalized home therapy, peer community support, governed academic research, and philanthropic therapy sponsorship.

### Architectural Pattern & Current Repository Baseline

An exhaustive audit of every folder and file in this workspace establishes a strict distinction between the **specified target runtime architecture** and the **currently implemented executable artifacts**:

1. **Target Production Pattern — 4-Tier BPMN-Orchestrated Modular Service Architecture + Two-Tier AI/RAG Pipeline with HITL Firewall:**
   - **Tier 1 (Client Presentation & Offline Edge):** Cross-platform caregiver mobile app (Flutter with local SQLite offline queue) and role-scoped web portals (Next.js for Physicians, Therapists, Pharmacists, Partner Practices, Governance/Stewards, Researchers, and Donors).
   - **Tier 2 (API Gateway, RBAC & Zero-Trust Consent):** FastAPI REST gateway over TLS 1.3 enforcing JWT session authentication, least-privilege role isolation, break-glass emergency logging, and an OTP-verified Dynamic Guardian Consent Engine.
   - **Tier 3 (BPMN 2.0 Service Orchestration & Two-Tier AI Engine):** Seven multi-pool BPMN 2.0 clinical workflows (`7.1`–`7.7`) modeled for Camunda Cloud `8.10.0` (Zeebe), coordinating:
     - *AI Tier 1:* Deterministic tabular ML screening classifier (XGBoost / Random Forest on 20 M-CHAT-R/F behavioral features classifying Low `0–2`, Moderate `3–7`, and High `8–20` risk).
     - *AI Tier 2:* Supervised Clinical RAG engine (LangChain / LlamaIndex at `T = 0.1`) grounded in a read-only clinical protocol vector store (DSM-5, ICD-11, ABA guidelines, pediatric milestones), gated by an **Immutable HITL AI Safety Firewall** (zero autonomous diagnosis, prescribing, or plan alteration).
   - **Tier 4 (Data Persistence, De-Identification & Audit):** AES-256 encrypted PostgreSQL longitudinal clinical store, ChromaDB/Pinecone clinical protocol vector store, 18-identifier HIPAA de-identification and small-cell (`n < 5`) suppression engine, and an append-only tamper-evident audit ledger.

2. **Actual Implemented Workspace Baseline (Midterm Artifact & Prototype Monolith):**
   - **Zero backend, database, mobile, ML/RAG, or container runtime code exists in the repository today.** There are no `package.json`, `requirements.txt`, `pyproject.toml`, `pubspec.yaml`, `Dockerfile`, `docker-compose.yml`, `.env`, FastAPI routes, SQL schemas, Flutter files, or Next.js files.
   - **Executable Interactive Prototype (`06_Prototype_and_Jira/prototype/index.html`):** A self-contained, dependency-free 1,678-line HTML5/CSS3/ES6 JavaScript Single-Page Application (SPA) implementing Epics `E1` (Moderated Peer Community Space with clinical keyword firewall), `E2` (Consent-Scoped External Practice & Genetic/Marriage Counsellor Referrals, Goal-Linked Plans, and Session Outcome Logger), and `E3` (IRB Research Governance, De-Identified Aggregate Cohort Query Enclave with `n < 5` cell suppression, and Time-Bounded Access Audit). Verified by Playwright (`20/20` test cases passing in `06_Prototype_and_Jira/prototype_verification_log.txt`).
   - **Executable Process Models & Interactive Architecture Viewers:** Seven BPMN 2.0 XML definitions (`04_Diagrams_and_Architecture/BPMN_Workflows/7.1-*.bpmn` to `7.7-*.bpmn`) containing `21` Zeebe task definitions, two `bpmn-js` interactive workflow viewers (`ASD_Enterprise_Architect_Viewer.html` and `index.html`), two interactive SVG architecture/context explorers (`ASD_System_Architecture_Diagram.html` and `ASD_Business_Context_Diagram.html`), an HTML slide deck (`presentation_slides_preview.html`), and four Python build scripts (`generate_ppt.py`, `generate_midterm_v2.py`, `generate_word.py`, `render_diagrams.py`) that generate `.pptx`, `.docx`, and `.png` deliverables.

---

## 2. Phase 1 Audit Findings: Tech Stack, Layers, Data Flows & Risks

### 2.1 Tech Stack & Infrastructure Verification

| Category | Implemented in Workspace (Verified Files) | Target Architecture (Specified in Docs / BPMN, Unimplemented) |
| :--- | :--- | :--- |
| **Languages** | HTML5, CSS3, Vanilla JavaScript (ES6+), BPMN 2.0 XML, FEEL expressions (`=consentComplete = true`), Python 3 | Python 3.11+ (FastAPI / ML / RAG), TypeScript (Next.js), Dart (Flutter), SQL (PostgreSQL) |
| **Frontend / UI** | Single-file SPA (`06_Prototype_and_Jira/prototype/index.html`), SVG interactive diagrams, `bpmn-js@17` / `17.11.1` via `unpkg.com`, Tailwind CSS via `gstatic.com` | Flutter caregiver mobile app (offline SQLite queue), Next.js clinician & stakeholder web portals |
| **Backend & Workflow** | None (client-side in-memory JS controller); declarative Zeebe XML definitions targeting `Camunda Cloud 8.10.0` | FastAPI REST API Gateway, Camunda 8 / Zeebe workflow engine + 21 job workers |
| **AI / ML Pipelines** | Client-side 12-term keyword array (`CLINICAL_TERMS` substring guard in `prototype/index.html`) | Tier 1: XGBoost / Random Forest (UCI/Kaggle M-CHAT-R/F, 1,054 cases); Tier 2: LangChain / LlamaIndex RAG (`T = 0.1`) |
| **Databases & Storage** | Ephemeral JS object `state = initialState()` (50 synthetic cohort rows, 3 posts, 2 referrals, 2 IRB requests) | PostgreSQL (AES-256 at rest), ChromaDB / Pinecone (read-only DSM-5/ABA vector corpus) |
| **Auth & Privacy** | UI state toggles (`btnToggleConsent`, `btnToggleExpiry`) + client-side `consented < 5` masking | JWT session auth over TLS 1.3, RBAC, OTP SMS 2FA consent tickets, 18-ID HIPAA cryptographic hashing |
| **Build & Tooling** | Python scripts importing `python-pptx`, `python-docx`, `lxml`, `Pillow`, `matplotlib` (no manifest file) | Docker / containers, CI/CD pipelines, Playwright automated E2E runner (referenced by log output only) |
| **External Integrations** | CDN scripts (`unpkg.com`, `gstatic.com`, `fonts.googleapis.com`), Jira/Confluence metadata (`fyp-001.atlassian.net`, project `F3AAA`) | SMS OTP Gateway (2FA consent), Payment Gateway (restricted donor escrow & 5% fee metering) |

### 2.2 Core Modules & Logical Boundaries

1. **Interactive Stakeholder Functional Prototype Layer (`06_Prototype_and_Jira/prototype/`):**
   - Encapsulates UI rendering, input validation, privacy/moderation guardrails, and in-memory audit tables for three stakeholder domains (`E1` Community, `E2` Other Practices & Counsellors, `E3` Researchers).
   - Enforces three hard domain boundaries in code: (a) clinical keyword quarantine (`CLINICAL_TERMS`), (b) dynamic guardian consent gating (`ref.consentActive`), and (c) small-cell research cohort suppression (`r.consented < 5`) with disabled raw record export.
2. **BPMN 2.0 Clinical Orchestration & Viewer Layer (`04_Diagrams_and_Architecture/BPMN_Workflows/`):**
   - Defines 7 multi-pool collaboration processes (`7.1` Intake, `7.2` Screening-to-Assessment, `7.3` Personalized Therapy, `7.4` Behavioral Regulation, `7.5` Medication Tracking, `7.6` Research Data Access, `7.7` Donation Campaigns) separating human clinical lanes (`isExecutable="false"`) from automated `System` and `AI Assistant` lanes (`isExecutable="true"`).
   - Packaged into two browser viewers: `ASD_Enterprise_Architect_Viewer.html` (offline-capable with embedded BPMN XML, n8n JSON previews, step-by-step auto-player, and 3-minute viva scripts) and `index.html` (HTTP-fetched `bpmn-js` viewer).
3. **Architecture & Context Blueprint Layer (`04_Diagrams_and_Architecture/Architecture_and_Context/`):**
   - Interactive SVG applications (`ASD_System_Architecture_Diagram.html` and `ASD_Business_Context_Diagram.html`) with stakeholder focus isolation and client-side SVG/HD-PNG canvas exporters.
4. **Document & Slide Automation Layer (`03_Presentations_and_Defense/` & `04_Diagrams_and_Architecture/BPMN_Workflows/`):**
   - Standalone Python generators producing `.pptx` defense/midterm decks (`generate_ppt.py`, `generate_midterm_v2.py`), Matplotlib PNG charts (`render_diagrams.py`), and the 5-section organizational & BPMN Word specification (`generate_word.py`).
5. **Requirements, Governance & Context Memory Layer (`01_`, `02_`, `06_`, `08_`, `.agents/context/`, `GEMINI.md`):**
   - Houses Chapter 3 SRS `.docx` specifications, Business Vision v1.0/v2.0 documents, Jira CSV/key mappings (`F3AAA-11`..`F3AAA-128`), and 15 secret-redacted Antigravity engineering transcripts.

### 2.3 End-to-End Data Flows (Verified in Code & Process Specs)

#### A. Implemented Prototype Flows (`06_Prototype_and_Jira/prototype/index.html`)
1. **Flow E1 — Community Post Submission, Clinical Keyword Quarantine & Moderation Audit (`lines 841–1241`):**
   - **Entry:** User submits `#newPostForm` (`postAlias`, `postTopic`, `postTitle`, `postBody`).
   - **Validation:** Rejects `alias < 3` chars, `title` outside `5–100` chars, or `body` outside `10–1000` chars via `#postErrorBox`.
   - **Transformation & Guardrail:** Concatenates `(title + " " + body).toLowerCase()` and filters against `CLINICAL_TERMS` (`12` tokens including `"risperidone"`, `"mg"`, `"dsm-5"`, `"cnic"`).
   - **Persistence & Response:**
     - *Zero hits:* Prepends post with `status: "Published"` to `state.posts`; `renderE1()` immediately renders it in `#communityFeedList` with display alias and topic only (zero child PHI).
     - *1+ hits:* Prepends post with `status: "Pending Review"` and `flagReason` to `state.posts`, prepends an immutable `"System Guardrail"` entry to `state.modAudit`, reveals `#postHeldBanner`, hides post from public feed, and routes it to `#moderationQueueList`. Moderator invocation of `moderatePost(postId, decision)` blocks empty or `< 5`-char reasons before updating `p.status` (`"Published"` or `"Removed"`) and logging to `state.modAudit`.
2. **Flow E2 — Consent-Scoped Referral, Linked Plan & Counselling Outcome Escalation (`lines 884–918, 1244–1437`):**
   - **Entry:** External provider selects referral `REF-2026-104` via `selectReferral(id)`.
   - **Consent Gate:** `renderE2()` checks `ref.consentActive`. If `false`, renders `"Consent Required"` banner and strips clinical fields; if `true`, renders `sharedGoals` and `consentedSummary` while masking out-of-scope Rx/billing (`restrictedInfo`).
   - **Plan & Outcome Persistence:** Accepting referral unlocks `#linkedPlanForm` (enforcing non-empty shared care-plan goal `G1`/`G2`/`G3` -> writes `LP-*` to `state.linkedPlans`) and `#sessionOutcomeForm` (validating `date <= "2026-12-03"` and `notes >= 10` chars -> writes `TL-*` with optional hereditary/consanguinity `cause` and physician `escalate` alert badge to `state.timeline`).
3. **Flow E3 — IRB Governance Gate & De-Identified Cohort Query with Small-Cell Suppression (`lines 847–852, 919–940, 1440–1667`):**
   - **Entry:** Researcher submits `#irbForm`; validated for non-empty `irbRef`, `expiry > "2026-12-03"`, and `months` in `1..12`, inserting `REQ-2026-*` as `"Pending Governance Review"`.
   - **Governance Decision:** `decideGov(reqId, decision)` requires a valid future `endDate` for approval or a mandatory `reason` for rejection, writing to `state.govAudit`.
   - **Enclave Query & Suppression:** `runCohortQuery()` first checks `state.enclaveExpired`; if `true`, aborts query, displays `#queryExpiredBanner`, and logs `"Blocked (Access Expired)"` to `state.researchAudit`. Otherwise, filters `COHORT_DATA` (50 synthetic records, 40 research-consented), masks any cell or aggregate where `0 < consented < 5` as `"Suppressed (<5)"` / `"Masked"`, keeps raw record export disabled, and writes `AUD-*` to `state.researchAudit`.

#### B. Specified Target Clinical Lifecycle (`04_Diagrams_and_Architecture/BPMN_Workflows/7.1`–`7.7`)
- **Onboarding & Screening (`7.1` -> `7.2`):** Caregiver registers and signs separate privacy/clinical/research/media consents (`GW_ConsentComplete`) -> submits intake (`ai-triage-intake` flags urgent red flags at `GW_Urgent`) -> submits M-CHAT-R/F screening & videos -> AI validates completeness (`ai-validate-screening`), computes approved scores (`ai-calculate-screening-score`), and drafts evidence summary (`ai-summarize-evidence`) -> Coordinator books specialist -> Clinical Expert conducts evaluation (`GW_SufficientEvidence`) -> System drafts report (`generate-report-draft`) -> Clinician edits/approves (`Task_ClinicianApproveReport`) -> System shares encrypted report (`share-report`) and opens Care-Plan episode (`7.3`).

### 2.4 Architectural Gaps, Code Defects & Risks

| ID | Severity | Finding | Exact Location & Evidence | Architectural Impact & Remediation |
| :--- | :--- | :--- | :--- | :--- |
| **GAP-01** | **Critical** | **No Production Backend, Database, Mobile App, AI/RAG Pipeline, or Dependency/Container Configs** | Workspace-wide scan (`0` `.py` API modules, `0` `.sql`, `0` `.dart`/`.tsx`, `0` `package.json` / `requirements.txt` / `Dockerfile`) | System is currently at the SRS/BPMN + browser-prototype stage. Epics `E4`–`E9` (Caretaker, Pharmacist, Therapist, Patient, Parent, Physician) have no UI or backend implementation yet. Scaffold monorepo (`backend/`, `web/`, `mobile/`, `infra/docker-compose.yml`). |
| **GAP-02** | **High** | **Cross-Pool `sequenceFlow` Schema Violation in BPMN 7.1** | `04_Diagrams_and_Architecture/BPMN_Workflows/7.1-patient-registration-intake.bpmn` (`line 127`: `SF_UrgentYes`) | `SF_UrgentYes` in `Proc_System_Reg` (Pool 2) directly references `Task_EscalateClinician` in `Proc_Clinical_Reg` (Pool 3). OMG BPMN 2.0 forbids cross-pool sequence flows; Camunda 8 Zeebe will reject deployment. Replace with a message throw event/task in Pool 2 connected via `MF_04` to `MsgCatch_TriageClinical`. |
| **GAP-03** | **High** | **Untyped `<bpmn:task>` with Zeebe Extensions & Missing `messageRef` Correlation Across All 7 BPMN Files** | `04_Diagrams_and_Architecture/BPMN_Workflows/7.1-*.bpmn` through `7.7-*.bpmn` (`21` Zeebe tasks, `33` message events) | All `21` tasks carrying `<zeebe:taskDefinition>` use generic `<bpmn:task>` instead of `<bpmn:serviceTask>`, and all `33` `<bpmn:messageEventDefinition>` nodes omit `messageRef` and `<zeebe:subscription correlationKey="..."/>`. Convert automated tasks to `<bpmn:serviceTask>` and declare `<bpmn:message>` elements. |
| **GAP-04** | **High** | **Prototype Reply Bypass, Substring False-Positives & Client-Side-Only Guardrails** | `06_Prototype_and_Jira/prototype/index.html` (`lines 841–844, 1099–1113, 1215–1216`) | (1) `addReply()` never checks `CLINICAL_TERMS`, allowing unmoderated drug/dosage strings in post replies. (2) `combined.includes("mg")` matches substrings inside unrelated words (e.g., `"img"`), while unlisted drugs (`"melatonin"`) or minor typos bypass quarantine. (3) Ephemeral in-memory `state` has no server-side RBAC or persistence. Use word-boundary regex + server-side NER/LLM guardrail in FastAPI. |
| **GAP-05** | **Medium** | **Hardcoded Date Literal (`"2026-12-03"`) Freezes Validation & Audit Timestamps** | `06_Prototype_and_Jira/prototype/index.html` (`lines 537, 955, 1425, 1537, 1580`) | Date comparisons (`date > "2026-12-03"`, `endDate <= "2026-12-03"`) and `nowStamp()` (`" · 03 Dec 2026"`) are hardcoded to Dec 3, 2026 instead of dynamic `new Date().toISOString().slice(0, 10)`. |
| **GAP-06** | **Medium** | **Broken Legacy Hardcoded Absolute Paths in Python Generators & EA Viewer** | `generate_ppt.py` (`L502`), `render_diagrams.py` (`L6, L122, L256`), `generate_word.py` (`L213, L968`), `ASD_Enterprise_Architect_Viewer.html` (`L1073, L1092`) | `generate_word.py` crashes with `FileNotFoundError` looking for `C:\Users\haseeb\Desktop\fyp\bpmn\diagrams\org_structure.png` (legacy pre-reorg folder); `generate_ppt.py` writes to typo directory `finalized ausitm fyp project`; EA viewer cites missing `C:\Users\haseeb\Downloads\ASD_BPMN_pack\...`. Refactor all scripts to `pathlib.Path(__file__).resolve().parent`. |
| **GAP-07** | **Medium** | **BPMN Spec vs. Narrative Drift (`7.6` & `7.7` Missing Gateways/Timers + Reversed DI Coordinates)** | `7.6-research-data-access.bpmn`, `7.7-donation-support-campaign.bpmn`, `ASD_BPMN_Presentation_Scripts_3Min.md` (`L221, L231, L256`) | Scripts describe `GW Approved?`, `Timer N_7_6_t`, and `GW N_7_7_g`, but `7.6` and `7.7` `.bpmn` XML files contain `0` gateways and `0` timer events; additionally `7.2`, `7.4`, `7.5`, `7.6`, and `7.7` contain right-to-left DI edges. |
| **GAP-08** | **Low** | **Cross-Document Stakeholder/Stack Drift & Office Lock Files on Disk** | `generate_word.py` (`L397–400`), `generate_midterm_v2.py` (`L281, L320`), `~$hoolFee_OS_FYP_Proposal.docx`, `03_Presentations_and_Defense/~$FYP_Midterm_Presentation.pptx` | `generate_word.py` cites Firebase/Node.js/BigQuery/FAISS vs. FastAPI/PostgreSQL/ChromaDB in `GEMINI.md`; stakeholder count alternates between `9` (no Admin role in Midterm v2/SRS) and `10` (with Admin & Donor in System Architecture SVG). Zero hardcoded secrets found (`0` token leaks). Clean up `~$*` lock files and empty `finalized ausitm fyp project/` folder. |

---

## 3. End-to-End System Architecture Diagram (Mermaid.js & HD PNG)

- **High-Resolution Audited Architecture PNG (3200×1840 Clean 16:9):** [ARCHITECTURE.png](file:///c:/Users/haseeb/Desktop/fyp/ARCHITECTURE.png)
- **Existing 4-Tier Clinical Architecture PNG (3280×2160):** [ASD_System_Architecture_Diagram.png](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/Architecture_and_Context/ASD_System_Architecture_Diagram.png)

![Complete End-to-End System Architecture](ARCHITECTURE.png)

> **Legend:** Solid nodes (`[...]`) with `[IMPLEMENTED]` denote executable browser prototypes, BPMN XML specifications, or build tooling verified in this workspace. Dashed-style / tagged `[TARGET SPEC]` nodes denote target production components specified in `ASD_System_Architecture_Diagram.html`, `GEMINI.md`, and `7.1`–`7.7` BPMN definitions that are not yet scaffolded in code.

```mermaid
flowchart LR
  subgraph Frontend["Frontend & Client Layer"]
    ProtoSPA["Prototype SPA E1-E3 (IMPLEMENTED: prototype/index.html)"]
    BPMNViewers["BPMN & Arch Viewers (IMPLEMENTED: EA Viewer + SVG HTMLs)"]
    FlutterApp["Caregiver Mobile App + SQLite Queue (TARGET SPEC: Flutter)"]
    NextPortal["Clinician, Pharmacy & Donor Portals (TARGET SPEC: Next.js)"]
  end

  subgraph Backend["Backend Services, Consent & AI Orchestration Layer"]
    ProtoState["In-Memory State & Guardrails (IMPLEMENTED: JS CLINICAL_TERMS + Masking)"]
    FastAPIGW["API Gateway & RBAC Guard (TARGET SPEC: FastAPI)"]
    ConsentEng["Dynamic Guardian Consent Engine (TARGET SPEC: Zero-Trust OTP)"]
    ZeebeEngine["BPMN 2.0 Orchestrator 7.1-7.7 (XML IMPLEMENTED / Runtime TARGET: Camunda 8)"]
    Tier1ML["AI Tier 1 Screening Classifier (TARGET SPEC: XGBoost / Random Forest)"]
    Tier2RAG["AI Tier 2 Clinical RAG Engine T=0.1 (TARGET SPEC: LangChain / LlamaIndex)"]
    HITLGate["Immutable HITL Safety Firewall (TARGET SPEC: Mandatory Clinician Sign-Off)"]
  end

  subgraph External["External Integrations & Build Tooling"]
    CDNLibs["unpkg bpmn-js v17 & gstatic Tailwind (IMPLEMENTED: Browser HTTPS)"]
    DocScripts["Artifact Generators (IMPLEMENTED: Python pptx / docx / matplotlib)"]
    JiraCloud["Atlassian Jira & Confluence F3AAA (IMPLEMENTED: CSV / Backlog Sync)"]
    SMSPayGW["OTP SMS & Micro-Donation Payment Rails (TARGET SPEC: External APIs)"]
  end

  subgraph DataLayer["Data, Vector, Privacy & Audit Layer"]
    SyntheticStore["Synthetic In-Memory Datasets (IMPLEMENTED: 50 Cohort Rows + Audit Arrays)"]
    PostgresDB[("Clinical Longitudinal DB (TARGET SPEC: PostgreSQL AES-256)")]
    VectorDB[("Clinical Protocol Vector Store (TARGET SPEC: ChromaDB / Pinecone)")]
    DeIDEngine["HIPAA 18-ID De-Identification & Sub-5 Suppression (TARGET SPEC / Proto Masked)"]
    AuditLedger[("Immutable Append-Only Audit Ledger (TARGET SPEC: Tamper-Evident Log)")]
  end

  %% Implemented Workspace Flows
  CDNLibs -->|"HTTPS GET JS/CSS Bundles"| BPMNViewers
  ProtoSPA -->|"DOM Submit / Form Validation"| ProtoState
  ProtoState -->|"Read/Write JS Objects & Sub-5 Masking"| SyntheticStore
  SyntheticStore -->|"Zero-PHI Render & Audit Rows"| ProtoSPA
  ZeebeEngine -->|"BPMN 2.0 XML Import / Fetch"| BPMNViewers
  DocScripts -->|"File I/O Generate .pptx .docx .png"| BPMNViewers
  ProtoSPA -.->|"CSV Export / Story Traceability"| JiraCloud

  %% Specified Target Runtime Flows
  FlutterApp -->|"HTTPS TLS 1.3 REST/JSON + JWT"| FastAPIGW
  NextPortal -->|"HTTPS TLS 1.3 REST/JSON + JWT"| FastAPIGW
  FastAPIGW -->|"Scope & Episode Relationship Check"| ConsentEng
  ConsentEng -->|"HTTPS REST 2FA OTP Dispatch"| SMSPayGW
  FastAPIGW -->|"HTTPS Payment Webhook / Escrow"| SMSPayGW
  FastAPIGW -->|"gRPC / Zeebe Job Activation JSON"| ZeebeEngine
  ZeebeEngine -->|"JSON 20 M-CHAT-R/F Features"| Tier1ML
  Tier1ML -->|"Risk Score (Low/Mod/High) JSON"| HITLGate
  ZeebeEngine -->|"Longitudinal Context + Task Prompt"| Tier2RAG
  Tier2RAG <-->|"Cosine Similarity Top-K DSM-5/ABA Chunks"| VectorDB
  Tier2RAG -->|"Cited Non-Binding Draft JSON"| HITLGate
  HITLGate -->|"REST/JSON Pending Clinician Approval"| NextPortal
  NextPortal -->|"HTTPS POST Signed Clinical Decision"| HITLGate
  ZeebeEngine <-->|"SQL over TLS / Encrypted PHI"| PostgresDB
  PostgresDB -->|"Consented Records Batch Read"| DeIDEngine
  DeIDEngine -->|"18-ID Stripped & k-Anon Aggregates"| FastAPIGW
  HITLGate -->|"Append Actor, Model Hash & Sign-Off"| AuditLedger
  ConsentEng -->|"Append OTP Grant / Revocation Event"| AuditLedger
```

---

## 4. Component Breakdown Table

Every file path in the table below has been verified against the physical workspace (`c:/Users/haseeb/Desktop/fyp`).

| Module / Component | Exact Workspace File Path | Status | Primary Responsibility | Key Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| **Project Context & Guardrail Rules** | [GEMINI.md](file:///c:/Users/haseeb/Desktop/fyp/GEMINI.md) | Implemented | Master architectural rules, team role split, Two-Tier AI & HITL guardrails, and repo map | Antigravity rule loader |
| **Workspace Index** | [README.md](file:///c:/Users/haseeb/Desktop/fyp/README.md) | Implemented | Top-level directory guide across folders `01_` through `08_` | Markdown |
| **Git Ignore Configuration** | [.gitignore](file:///c:/Users/haseeb/Desktop/fyp/.gitignore) | Implemented | Excludes Office temp locks (`~$*`), `.venv/`, `__pycache__/`, and secrets (`.env*`, `*.pem`, `*.key`) | Git |
| **Functional Stakeholder Prototype (E1–E3)** | [index.html](file:///c:/Users/haseeb/Desktop/fyp/06_Prototype_and_Jira/prototype/index.html) | Implemented (Executable SPA) | Interactive prototype for Community (`E1`), Other Practices & Genetic/Marriage Counsellors (`E2`), and Researchers Enclave (`E3`) | Vanilla ES6 JS, HTML5, CSS3 (zero external deps) |
| **Playwright Verification Log** | [prototype_verification_log.txt](file:///c:/Users/haseeb/Desktop/fyp/06_Prototype_and_Jira/prototype_verification_log.txt) | Implemented | Automated E2E verification output confirming `20/20` passing test cases (`E1-US1-TC1`..`E3-US4-TC2`) | Playwright test run output |
| **Jira Backlog CSV Import** | [Jira_Import_Haseeb_E1_E3.csv](file:///c:/Users/haseeb/Desktop/fyp/06_Prototype_and_Jira/Jira_Import_Haseeb_E1_E3.csv) | Implemented | Structured backlog specification for `3` Epics, `10` Stories, and `20` Test Case subtasks | Jira `F3AAA` importer |
| **Jira Live Issue Mapping** | [Jira_F3AAA_Haseeb_Created_Keys.md](file:///c:/Users/haseeb/Desktop/fyp/06_Prototype_and_Jira/Jira_F3AAA_Haseeb_Created_Keys.md) | Implemented | Maps Business Analysis stories (`F3AAA-11`..`17`) and Sprint 3 prototype issues (`F3AAA-96`..`128`) | Atlassian Jira Cloud (`F3AAA`) |
| **Midterm Demo Checklist** | [README_Midterm_Checklist.md](file:///c:/Users/haseeb/Desktop/fyp/06_Prototype_and_Jira/README_Midterm_Checklist.md) | Implemented | Step-by-step live walkthrough script for demonstrating Epics `E1`–`E3` | `prototype/index.html` |
| **4-Tier System Architecture Explorer** | [ASD_System_Architecture_Diagram.html](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/Architecture_and_Context/ASD_System_Architecture_Diagram.html) | Implemented (Interactive SVG) | Interactive 4-tier architecture diagram across 10 stakeholders with SVG & HD PNG export | Browser SVG + HTML5 Canvas API |
| **Business Context Explorer** | [ASD_Business_Context_Diagram.html](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/Architecture_and_Context/ASD_Business_Context_Diagram.html) | Implemented (Interactive SVG) | Interactive orbital stakeholder boundary diagram with actor isolation and SVG/PNG export | Browser SVG + HTML5 Canvas API |
| **Enterprise Architect BPMN Suite** | [ASD_Enterprise_Architect_Viewer.html](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/ASD_Enterprise_Architect_Viewer.html) | Implemented (Interactive SPA) | Offline-capable BPMN 2.0 inspector with embedded XML, n8n JSON, step player, and viva scripts | `bpmn-js@17.11.1` (`unpkg.com` CDN) |
| **Lightweight BPMN Web Viewer** | [index.html](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/index.html) | Implemented (Requires HTTP) | Tabbed Camunda 8 BPMN viewer fetching `.bpmn` files dynamically over HTTP | `bpmn-js@17` (`unpkg.com` CDN), local HTTP server |
| **BPMN 7.1 — Registration & Intake** | [7.1-patient-registration-intake.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.1-patient-registration-intake.bpmn) | Implemented (XML Spec) | 3-pool registration, granular consent gateway, AI intake triage (`ai-triage-intake`), urgent escalation | BPMN 2.0, Camunda Cloud `8.10.0` / Zeebe |
| **BPMN 7.2 — Screening to Assessment** | [7.2-early-screening-clinical-assessment.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.2-early-screening-clinical-assessment.bpmn) | Implemented (XML Spec) | 5-pool screening validation, approved scoring, evidence summary, booking, diagnosis, HITL report | BPMN 2.0, Camunda Cloud `8.10.0` / Zeebe |
| **BPMN 7.3 — Personalized Therapy** | [7.3-personalized-therapy-skill-building.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.3-personalized-therapy-skill-building.bpmn) | Implemented (XML Spec) | 5-pool goal definition, AI activity options, therapist sign-off, caregiver execution, plan versioning | BPMN 2.0, Camunda Cloud `8.10.0` / Zeebe |
| **BPMN 7.4 — Behavioral Regulation** | [7.4-behavioral-emotional-regulation.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.4-behavioral-emotional-regulation.bpmn) | Implemented (XML Spec) | 5-pool meltdown logging, AI trigger/pattern detection, escalation gateway, goal linkage | BPMN 2.0, Camunda Cloud `8.10.0` / Zeebe |
| **BPMN 7.5 — Medication Effectiveness** | [7.5-medication-treatment-effectiveness.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.5-medication-treatment-effectiveness.bpmn) | Implemented (XML Spec) | 4-pool Rx creation, adherence/side-effect logging, AI trend summary (zero dose authority), versioning | BPMN 2.0, Camunda Cloud `8.10.0` / Zeebe |
| **BPMN 7.6 — Research Data Access** | [7.6-research-data-access.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.6-research-data-access.bpmn) | Implemented (XML Spec) | 4-pool IRB protocol submission, ethics review, de-identified cohort creation, steward release & audit | BPMN 2.0, Camunda Cloud `8.10.0` / Zeebe |
| **BPMN 7.7 — Donation Campaign** | [7.7-donation-support-campaign.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.7-donation-support-campaign.bpmn) | Implemented (XML Spec) | 5-pool verified service need, disclosure validation, restricted donor funds, delivery, impact view | BPMN 2.0, Camunda Cloud `8.10.0` / Zeebe |
| **Org & BPMN Word Spec Generator** | [generate_word.py](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/generate_word.py) | Implemented (Python Script) | Builds `Clinical_Platform_OrgStructure_BPMN.docx` with governance tables & 21 Zeebe job specs | Python 3, `python-docx` |
| **Org & Swimlane PNG Renderer** | [render_diagrams.py](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/render_diagrams.py) | Implemented (Python Script) | Renders `org_structure.png` and `bpmn_screening_flow.png` at 300 DPI | Python 3, `matplotlib` |
| **Defense Deck Generator (5-Slide)** | [generate_ppt.py](file:///c:/Users/haseeb/Desktop/fyp/03_Presentations_and_Defense/generate_ppt.py) | Implemented (Python Script) | Generates `AI_Autism_Care_Platform_FYP_Defense.pptx` | Python 3, `python-pptx` |
| **Midterm Deck v2 Generator (16-Slide)** | [generate_midterm_v2.py](file:///c:/Users/haseeb/Desktop/fyp/03_Presentations_and_Defense/generate_midterm_v2.py) | Implemented (Python Script) | Generates `FYP_Midterm_Presentation_v2.pptx` embedding architecture PNGs & Scrum backlog | Python 3, `python-pptx`, `lxml`, `Pillow` |
| **HTML Defense Deck Preview** | [presentation_slides_preview.html](file:///c:/Users/haseeb/Desktop/fyp/03_Presentations_and_Defense/presentation_slides_preview.html) | Implemented (Interactive HTML) | Browser-based 5-slide 16:9 presentation viewer with keyboard arrow navigation | Tailwind CSS (`gstatic.com`), Google Fonts |
| **Master Defense & Viva Playbook** | [AUTISM_FYP_MASTER_DEFENSE_PLAYBOOK.md](file:///c:/Users/haseeb/Desktop/fyp/03_Presentations_and_Defense/AUTISM_FYP_MASTER_DEFENSE_PLAYBOOK.md) | Implemented | Technical Q&A defense specification covering Two-Tier AI, HIPAA privacy, liability, and GTM | Markdown |
| **BPMN 3-Minute Viva Scripts** | [ASD_BPMN_Presentation_Scripts_3Min.md](file:///c:/Users/haseeb/Desktop/fyp/03_Presentations_and_Defense/ASD_BPMN_Presentation_Scripts_3Min.md) | Implemented | Timed spoken scripts and visual cues for presenting workflows `7.1`–`7.7` | Markdown |
| **Chapter 3 SRS Specification** | [Chapter3_Requirements_AbdulHaseeb_BSE233195.docx](file:///c:/Users/haseeb/Desktop/fyp/01_Proposal_and_Requirements/Chapter3_Requirements_AbdulHaseeb_BSE233195.docx) | Implemented (Specification) | Formal SRS Chapter 3 (`Epics`, `User Stories`, `Test Cases`, `UI Design`, `Traceability Matrix`) | MS Word `.docx`, 11 prototype screenshots |
| **Business Vision Specification** | [vision_final.docx](file:///c:/Users/haseeb/Desktop/fyp/02_Vision_and_Business/vision_final.docx) | Implemented (Specification) | Business Vision v2.0 defining AS-IS/TO-BE problem statement and stakeholder impact analysis | MS Word `.docx` |
| **Antigravity Chat History Archive** | [INDEX.md](file:///c:/Users/haseeb/Desktop/fyp/.agents/context/INDEX.md) | Implemented | Master index linking 15 redacted engineering transcripts in `.agents/context/chats/` | Markdown |

---

## 5. Critical Workflow Sequence Diagram

The sequence diagram below traces the platform's flagship clinical pathway — **Early Screening to HITL-Approved Clinical Assessment & Care-Plan Activation** — grounded directly in the exact participant pools, task IDs, Zeebe job types, and Exclusive Gateway conditions defined in [7.1-patient-registration-intake.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.1-patient-registration-intake.bpmn) and [7.2-early-screening-clinical-assessment.bpmn](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/BPMN_Workflows/7.2-early-screening-clinical-assessment.bpmn), alongside the target persistence/AI tiers specified in [ASD_System_Architecture_Diagram.html](file:///c:/Users/haseeb/Desktop/fyp/04_Diagrams_and_Architecture/Architecture_and_Context/ASD_System_Architecture_Diagram.html).

```mermaid
sequenceDiagram
  autonumber
  actor Parent as Parent / Guardian (Mobile Client)
  participant Sys as System & Consent Engine (FastAPI / Zeebe)
  participant AI as AI Assistant (Tier 1 XGBoost + Tier 2 RAG)
  participant Vec as Clinical Vector DB (DSM-5 / ABA Corpus)
  actor Coord as Clinical Coordinator (Admin Desk)
  actor Expert as Clinical Expert / Physician (Next.js Portal)
  participant DB as PostgreSQL & Immutable Audit Ledger

  Note over Parent,DB: Phase A — Granular Guardian Consent Gate (BPMN 7.1)
  Parent->>Sys: Task_Register (HTTPS POST account & guardian link)
  Sys->>Parent: job:present-consent-forms (Separate Clinical, Research & Media flags)
  Parent->>Sys: Task_ConsentSign (OTP-verified granular consent payload)
  alt consentComplete == false (GW_ConsentComplete)
    Sys->>DB: job:restrict-account-reminder (Persist restricted sandbox state)
    Sys-->>Parent: Account restricted + automated consent reminder
  else consentComplete == true
    Parent->>Sys: Task_Intake (Demographics, milestones, concerns, allergies)
    Sys->>AI: job:ai-triage-intake (Scan chief concern & acute red flags)
    AI-->>Sys: Intake summary + urgentConcern boolean

    Note over Parent,DB: Phase B — Standardized M-CHAT-R/F Screening & Two-Tier AI Prep (BPMN 7.2)
    Parent->>Sys: Task_SubmitScreening (20 M-CHAT-R/F answers + home video clips)
    Sys->>AI: job:ai-validate-screening (Verify instrument completeness)
    AI->>AI: job:ai-calculate-screening-score (Tier 1 ML: Low 0-2 / Mod 3-7 / High 8-20)
    AI->>Vec: Semantic retrieval (Top-K DSM-5 & pediatric milestone references)
    Vec-->>AI: Grounded protocol chunks + citation IDs
    AI->>Sys: job:ai-summarize-evidence (1-page non-binding draft + contradiction flags, T=0.1)
    Sys->>DB: Append AI invocation (model version, prompt hash, draft state)

    Note over Coord,Expert: Phase C — Coordinator Triage & Mandatory HITL Clinical Assessment
    Sys->>Coord: MFS_02 Route AI dossier to coordination queue
    Coord->>Coord: Task_CheckQueue (Request any missing items)
    Coord->>Expert: Task_BookAssessment (MFS_03 Schedule specialist evaluation)
    Expert->>DB: Read consented longitudinal history, M-CHAT score & videos
    Expert->>Expert: Task_ConductAssessment (Clinical / ADOS evaluation)

    alt sufficientEvidence == false (GW_SufficientEvidence)
      Expert->>Sys: Task_RequestAdditional (Trigger audiology / genetic counsellor referral E2)
    else sufficientEvidence == true
      Expert->>Sys: Task_RecordConclusion (MFS_04 Authoritative human diagnosis)
    end

    Note over Expert,DB: Phase D — HITL Report Sign-Off Firewall & Care-Plan Activation
    Sys->>Expert: job:generate-report-draft (Draft formal report from findings)
    Expert->>Sys: Task_ClinicianApproveReport (Edit & digitally sign off HITL gate)
    Sys->>DB: Persist AES-256 diagnostic report + append HITL sign-off audit row
    Sys->>Parent: job:share-report (TLS 1.3 encrypted report + open Care-Plan Episode 7.3)
  end
```
