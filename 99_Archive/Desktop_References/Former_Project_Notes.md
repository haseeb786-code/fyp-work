> Historical reference only. See [the current project plan](../../00_Current_Baseline/README.md).

# FYP Project Context — AI-Assisted ASD Care & Management Platform

This file is automatically loaded by Antigravity whenever this `fyp` workspace is opened on any machine or Google account.

## 1. Project & Team Identity
- **Project Title:** AI-Assisted Autism Spectrum Disorder (ASD) Care & Management Platform (`FYP 36 - AI Assisted ASD`)
- **Institution:** Department of Software Engineering, Capital University of Science & Technology (CUST)
- **Supervisor:** Shahzad Rafiq
- **Team Members & Roles:**
  - **Abdul Haseeb (`BSE233195`, [email removed]) — Team Lead / AI Workflow & RAG Architect:** LangChain/LlamaIndex RAG pipeline, DSM-5/ABA protocol vector store, prompt safety firewall, AI evaluation metrics.
  - **Muhammad Taha (`BSE233186`) — Backend & Clinical Data Engineer:** FastAPI REST services, PostgreSQL clinical schema, RBAC, dynamic guardian consent engine, AES-256 encryption & HIPAA de-identification pipeline.
  - **Raja Mustafa (`BSE233193`) — Frontend & Mobile UI/UX Engineer:** Flutter caregiver cross-platform mobile app (intake, daily logs) and Next.js clinician web portal (approval desk, longitudinal timeline).

## 2. Core Architecture & Clinical Guardrails
- **Two-Tier AI Architecture:**
  1. **Tier 1 — Deterministic Behavioral Screening Classifier:** XGBoost / Random Forest trained on M-CHAT-R/F screening data (Low 0–2, Moderate 3–7, High 8–20 risk), prioritizing sensitivity/recall. *(Note: Slide 7 sMRI/FreeSurfer diagram in older decks is a literature review benchmark only—our novelty is non-invasive behavioral screening + HITL RAG.)*
  2. **Tier 2 — Supervised Clinical RAG Engine:** LangChain/LlamaIndex + vector DB (ChromaDB/Pinecone) grounded strictly in clinical protocols (DSM-5, ABA guidelines, pediatric milestones) at low temperature (`T = 0.1`) with mandatory citations.
- **Immutable AI Safety Firewall (HITL):** AI is strictly prohibited from diagnosing, prescribing medication, or altering therapy plans. Every AI-drafted summary or recommendation must be reviewed and signed off by a licensed clinician.
- **Privacy & Consent:** Zero-trust guardian OTP consent gating, AES-256 at rest / TLS 1.3 in transit, and automated de-identification stripping 18 HIPAA identifiers for donor/research analytics.

## 3. Repository & Document Map
- `01_Proposal_and_Requirements/` — Chapter 3 Requirements (`Chapter3_Requirements_AbdulHaseeb_BSE233195.docx`), `epics.docx`, and `archive/` (earlier drafts).
- `02_Vision_and_Business/` — `ASD_Business_Vision_v1.0.docx`, `vision_final.docx`, `last_vision_draft.docx`, `final_business_statement.png`.
- `03_Presentations_and_Defense/` — `AUTISM_FYP_MASTER_DEFENSE_PLAYBOOK.md`, defense PPTX decks, `ASD_BPMN_Presentation_Scripts_3Min.md`, `generate_ppt.py`, `presentation_slides_preview.html`.
- `04_Diagrams_and_Architecture/`
  - `Architecture_and_Context/` — System Architecture & Business Context diagrams (`.png`, `.svg`, `.html`).
  - `BPMN_Workflows/` — 7 enterprise BPMN 2.0 clinical & governance workflows (`7.1`–`7.7`), `ASD_Enterprise_Architect_Viewer.html`, `Clinical_Platform_OrgStructure_BPMN.docx`, `bpmn_diagrams.docx`, `org_structure.docx`, scripts, and `diagrams/`.
- `05_Images_and_Media/` — `Slide_Extracted_Images/` and `WhatsApp_Reference_Images/`.
- `06_Prototype_and_Jira/` — Interactive `prototype/` (`index.html` + `screenshots/`), `Jira_F3AAA_Haseeb_Created_Keys.md`, `Jira_Import_Haseeb_E1_E3.csv`, `prototype_verification_log.txt`, `README_Midterm_Checklist.md`.
- `07_Coursework_and_Labs/` — `mad_lab/` and `sem_projects/` reference guidelines.
- `08_Antigravity_Chats/` — Categorized quick-link index (`README.md`) pointing to `.agents/context/chats/`.

## 4. Jira & Confluence Workspace
- **Site:** `https://fyp-001.atlassian.net`
- **Jira Project:** `F3AAA` (`FYP 36 - AI Assisted ASD`, Board `37`)
- **Confluence Space:** `F3AAA`
- *(Security: No API tokens or credentials are stored in this repository. Re-authenticate `twg` / Jira on a new machine when needed.)*

## 5. Previous Antigravity Chat History
All 15 prior Antigravity conversations for this `fyp` workspace have been exported (with secrets redacted) to:
- **Master Index:** `.agents/context/INDEX.md`
- **Full Transcripts:** `.agents/context/chats/*.md`

When the user asks about prior discussions, decisions, Jira analyses, BPMN work, or defense prep, read `.agents/context/INDEX.md` first and open the relevant file in `.agents/context/chats/`.
