# Context and scope change log

## 2027-01-02 · Connected workspaces
Built on 307a13e. Added responsive role navigation, assignment checks, four fictional scenarios, local template import, source inspection, activity charts and audit metadata. A help request no longer counts as completion. [Verification and limitations](CONNECTED_AUDIT.md). Next owner is Haseeb for rehearsal and supervisor review.


## 2027-01-02 · Tuesday rehearsal
Integrated the January Pages baseline b9b2899 with the multi-case demo. Aligned B3 screening and B6 source review, added clinician corrections, version checks, worklist and progress chart. See [QA evidence](IMPLEMENTATION_STATUS.md). Haseeb leads the next rehearsal. No clinical approval is implied.


## 2026-12-31 · Interactive review build
- Added report metadata, conflict clarification, approval safeguards, reminder, activity and review feedback, responsive layout and repeatable browser tests. [Audit](IMPLEMENTATION_STATUS.md) supersedes initial test notes below.
- Haseeb and team should rehearse from a clean case, then record supervisor feedback. Proposed work assignments remain provisional.

## 2026-12-31 · Implementation baseline adopted
- Supervisor group instruction: development starts, interactive frontend actions due 5 Jan 2027. Reviewed the 28 Dec care-process PDF and 17-slide NLP architecture deck, including slide 16 queue-based topology and slide 17 physician feedback. User approved the recommended working approach.
- Replaced active scope with six pilot human roles, one clinical coordinator agent, FR01–16 P0, B1–B14, four clinical gates, P1/P2 deferment. No ASD prediction in pilot. Source-specific constraints and planning choices recorded separately.
- Added React/Next.js mockup starter, deterministic service boundary, six workspaces, synthetic local storage and initial tests; see current implementation status for measured results and gaps. No verified real AI/clinical backend claimed.
- Preserved the exact 20 Dec commit on archive branch (and older materials); no prior file purged. Old PB/UC/Jira IDs retain historical meanings. No Jira mutations.
- Next: browser QA and remaining P0 work, then supervisor demo. Maintain status per revision.


## 2026-12-20 · Review package synchronized

- Adopted the 18 December supervisor instructions as the planning reference. Linked the [meeting record](2026-12-18_Meeting_05/README.md), transcript excerpts and scanned engineering sheets. Kept individual assessment details private.
- Added the four review drafts dated 19–20 December, the individual whole-project presentation, its Python builder and the supervisor’s original templates and reference files.
- Updated the handoff and task list. The new PB numbering describes 25 stories and 54 planned tests. Individual module assignments and the 30% calculation remain open.
- Preserved the [11 December baseline](../99_Archive/2026-12-10_Midterm/Baseline_2026-12-11/README.md), the 35-slide source and related historical work. This update adds documentation and historical artifacts. It records no new implementation, acceptance result or change to Jira.

## 2026-12-11 — Superseding six-epic midterm baseline
- **Source:** user's latest delivered `mid term pptx(1).pptx` (35 slides); reference evidence transcribed from slides 1–35 and detailed speaker notes.
- **Scope:** E1 Diagnostic, E2 Treatment Plan, E3 Treatment Execution, E4 Diagnostic Results, E5 Follow-Ups, E6 Community, Researchers & Feedback.
- **Traceability:** 18 US/UC/UI mappings; 69 parent test IDs; all acceptance statuses **Not run**.
- **Supervisor-derived constraints:** human clinical approval; separate specialty plans/versions; physician medication authority; complete evidence; branch-specific result approval; consent-scoped research. Earlier five-epic advisory remains historical.
- **Archival action:** retain earlier decks, planning documents, duplicate graphics and old Jira imports as prior references; keep process XML and scripts accessible but explicitly historical until revalidated.
- **Evidence limits:** last delivered PPTX itself not in linked GitHub at initial audit; canonical Markdown captures its verified content. UI evidence mixes actual, historical, and control references; no 69-test execution record.
- **Ownership:** FYP team with supervisor review for medical scope decisions.

## 2026-12-11 — Repository documentation reorganization
- Created `00_Current_Baseline/` canonical Markdown index, current use cases, test matrix, permissions, evidence, decision register, implementation status and handoff.
- Updated root entrypoints `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and .agents context entrypoint for consistent agent onboarding.
- Archived superseded content non-destructively; no application feature or clinical data altered.

