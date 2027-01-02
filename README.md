# FYP 36 — ASD CareAssist

**Connected workspace release · 2 January 2027** — [Live demo](https://haseeb786-code.github.io/fyp-work/) · [FR01–16 audit](00_Current_Baseline/CONNECTED_AUDIT.md) · [Rehearsal](00_Current_Baseline/TUESDAY.md). The six roles share a fictional record in the current browser. Choose case 004 to start with an approved plan.


**2 January 2027 review build** · [Start the walkthrough](00_Current_Baseline/TUESDAY.md) · [Test evidence and limitations](00_Current_Baseline/IMPLEMENTATION_STATUS.md) · [Agent handoff](00_Current_Baseline/AGENT_HANDOFF.md). Use fictional data only.

AI-Assisted Autism Spectrum Disorder (ASD) Care & Management Platform · CUST Software Engineering  
Team: Abdul Haseeb, Raja Mustafa, Muhammad Taha · Supervisor: Shahzad Rafiq

**Active baseline: 31 December 2026 — interactive demo ready for rehearsal. Next review: Tuesday, 5 January 2027 (PKT).** The supervisor's new care-process requirements (28 Dec) and Applied NLP architecture deck supersede conflicting older plans.

## Start here
- [Current baseline](00_Current_Baseline/README.md): authoritative scope, decisions and handoff.
- [Architecture and NLP](00_Current_Baseline/2026-12-31_Implementation_Baseline/ARCHITECTURE.md): four-tier React/API/async NLP/data design, T1–T4 and 4+1 views.
- [Requirements and screen/action map](00_Current_Baseline/2026-12-31_Implementation_Baseline/REQUIREMENTS_TRACEABILITY.md): all FR-01–23, B1–B14, NFRs and planned tests.
- [Development plan](00_Current_Baseline/NEXT_TASKS.md): Tuesday milestone, six epic workstreams, individual assignments and testing.
- [Implementation evidence](00_Current_Baseline/IMPLEMENTATION_STATUS.md): what exists versus what is unverified.
- [Frontend](10_Implementation/frontend/README.md): runnable React/Next.js mockup, mock service and tests.

## Product
A consent-governed longitudinal record links caregivers, patients, clinical coordinators, clinicians, therapists and administrators. The single clinical AI agent organizes evidence, identifies gaps and drafts options; it does not diagnose, prescribe or approve. P0 is a safe registration-to-follow-up pilot, not a validated clinical product.

## Repository map
| Path | Status |
|---|---|
| `00_Current_Baseline/` | Active scope and implementation ledger; dated prior materials retained |
| `10_Implementation/` | Active development |
| `01_Supervisor_and_Templates/` | Reference index and earlier templates |
| `02_Vision_and_Business/`, `03_Presentations_and_Defense/`, `04_Diagrams_and_Architecture/`, `05_Images_and_Media/`, `06_Prototype_and_Jira/`, `08_Antigravity_Chats/` | Historical or supporting materials, not an active spec |
| `07_Coursework_and_Labs/` | Separate coursework |
| `99_Archive/` | Preserved prior baseline and delivery evidence |

**Agent onboarding:** [AGENTS.md](AGENTS.md) is the single instruction entrypoint for Codex, Claude, Gemini, Antigravity and other contributors. Do not treat old test plans or mockups as evidence of production completion. No real patient information, secrets, or privately shared supervisor originals should be committed to this public repository.
