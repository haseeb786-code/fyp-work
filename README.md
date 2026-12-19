# FYP 36 — AI Autism Assisted Care System

> **Latest direction — Meeting #5, 18 December 2026:** Read [current project context](CURRENT_PROJECT_CONTEXT.md) and [supervisor notes](SUPERVISOR_NOTES_2026-12-18.md) before acting. Explicit meeting instructions override conflicting older guidance below. The earlier delivered six-epic baseline remains preserved for traceability; revised scope and individual module assignments await approval. Follow [next deliverables](NEXT_DELIVERABLES.md), [decision log](DECISION_LOG.md) and [open questions](OPEN_QUESTIONS.md). No implementation or test execution is implied.


**CURRENT SOURCE OF TRUTH:** [00_Current_Baseline/README.md](00_Current_Baseline/README.md) — the last delivered **35-slide midterm presentation** and supervisor-aligned six-epic scope, reconstructed in text from the uploaded source.

**Current:** 6 epics · 18 user stories/use cases/UI mappings · **69 planned test cases (Not run)** · 9 stakeholder groups. AI assists, qualified lead physician approves all clinical decisions.

## For a new AI agent (Claude, Gemini, ChatGPT, Codex)

1. Read [AGENTS.md](AGENTS.md) (generic), [CLAUDE.md](CLAUDE.md) (Claude), or [GEMINI.md](GEMINI.md) (Gemini).
2. Read [Current Baseline](00_Current_Baseline/README.md) and its use-case, tests, privacy, evidence, status, decision and handoff files.
3. Treat earlier process models, presentations, Jira E1–E3, prototypes and old transcripts as **historical context**, not current six-epic requirements.

## Current clinical sequence

`E1 Diagnostic` → `E2 Separate Treatment Plans / Lead Approval` → `E3 Execution` → `E5 Follow-Ups` (revision loops back to E2). `E4 Diagnostic Results` branches after E1 and needs its own lead approval. `E6 Community / Counselling / Research` is independent and consent-controlled. **Patient/child has no login.**

## Repository navigation

| Path | Content and authority |
| --- | --- |
| [00_Current_Baseline/](00_Current_Baseline/README.md) | **Canonical 2026-12 six-epic requirements, 18 use cases, 69 test cases, UI status, permissions and agent handoff** |
| [02_Vision_and_Business/](02_Vision_and_Business/README.md) | Business context; old visions archived |
| [03_Presentations_and_Defense/](03_Presentations_and_Defense/README.md) | Presentation guidance; earlier slide decks archived |
| [04_Diagrams_and_Architecture/](04_Diagrams_and_Architecture/README.md) | Earlier architecture diagrams and 7 BPMN files, **legacy until aligned to six epics** |
| [05_Images_and_Media/](05_Images_and_Media/README.md) | Original reference media, images and diagram assets; not automatically test evidence |
| [06_Prototype_and_Jira/](06_Prototype_and_Jira/README.md) | Prototype/Jira history; legacy Jira E1–E3 labels conflict with new epic numbering |
| [07_Coursework_and_Labs/](07_Coursework_and_Labs/README.md) | Independent coursework reference (not FYP clinical requirements) |
| [08_Antigravity_Chats/](08_Antigravity_Chats/README.md) | Historical AI conversations (not live scope authority) |
| [99_Archive/](99_Archive/README.md) | **Preserved superseded presentations/visions/Jira snapshots and legacy context** |
| [.agents/context/](.agents/context/INDEX.md) | Historical chat index, previous guidance and dated context |

**Important evidence note:** Latest 35-slide PPTX was supplied to ChatGPT but not found on GitHub at the time of this update. The current requirements and evidence labels are documented in `00_Current_Baseline/`. Six screenshots in the deck are actual HTML captures, two are historical captures, ten are control references; the 69 current tests have **not** been run.

This repository is organized for non-destructive continuity. Older assets remain in archival paths or Git history. Changes to clinical workflow, privacy or scope require a dated decision.
