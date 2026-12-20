# Last Delivered Midterm Presentation and UI Evidence

## Source and precedence

Latest presentation provided to this work: **`mid term pptx(1).pptx`**, **35 slides** (midterm evaluation, Summer 2026, content corrected around 9–10 December 2026). This is the **last delivered presentation** identified by the project owner, superseding the earlier 26-slide baseline cited in legacy docs. The complete binary PPTX is *not currently in the linked GitHub tree*; the consolidated grounded text is in the other files of `00_Current_Baseline/`. **Do not assert the new binary deck is checked in.**

### Slide-by-slide index (actual 35-slide source)

| Slide | Contents |
| ---: | --- |
| 1 | Title, supervisor, three presenters |
| 2 | Fragmented care, awareness/stigma, 2019 Rawalpindi local study |
| 3 | Nine stakeholder groups (child non-user) |
| 4 | Business context — authorized inputs/outputs |
| 5 | Six-epic workflow, E4/E6 branches |
| 6–8 | E1 stories UC-001, UC-002, UC-003, mapped tests |
| 9–11 | E2 UC-005, UC-006, UC-007, mapped tests |
| 12–15 | E3 UC-008, UC-009, UC-010, UC-011, mapped tests |
| 16–17 | E4 UC-022, UC-004, mapped tests |
| 18–19 | E5 UC-012, UC-013, mapped tests |
| 20–23 | E6 UC-014, UC-015, UC-016, UC-020, mapped tests |
| 24 | Whole-system SSD: 21 visible messages, six epic frames |
| 25 | Requirements traceability matrix: 18 stories/UCs/UI routes, 69 parent test IDs |
| 26–34 | Eighteen UI mappings, two per slide |
| 35 | Thank-you / question and evaluation |

**Important correction:** A diagnostic report is **E1 output**; E3 is **execution only**, not report preparation. E4 is family release after E1 and does not gate E2. Parent only sees approved family results. E6 is independent.

## What the UI images actually demonstrate

The presentation identifies the nature of each UI evidence item. **An actual HTML capture is a capture of a web UI**, not proof of a production backend, real clinical users or successful test execution.

| UI | Presentation slide | Exact source label | Evidence classification |
| --- | ---: | --- | --- |
| UI-001 | 26 | `UI-001.jpg` | **Actual HTML screen** |
| UI-002 | 26 | `UI-002.jpg` | **Actual HTML screen**, AI panel says **Simulated** |
| UI-003 | 27 | `UI-003.jpg` | **Actual HTML screen** |
| UI-005 | 27 | `UI-005.jpg` | **Actual HTML screen**, simulated AI |
| UI-006 | 28 | `UI-006.jpg` | **Actual HTML screen** |
| UI-007 | 28 | `UI-007.jpg` | **Actual HTML screen** |
| UI-008 | 29 | — | **UI control reference**, not a current screenshot |
| UI-009 | 29 | — | **UI control reference**, not a current screenshot |
| UI-010 | 30 | — | **UI control reference** |
| UI-011 | 30 | — | **UI control reference** |
| UI-022 | 31 | — | **UI control reference** |
| UI-004 | 31 | — | **UI control reference** |
| UI-012 | 32 | `US-012-legacy.png` | **Historical HTML capture** |
| UI-013 | 32 | — | **UI control reference** |
| UI-014 | 33 | — | **UI control reference** |
| UI-015 | 33 | `US-015-legacy.png` | **Historical HTML capture** |
| UI-016 | 34 | — | **UI control reference** |
| UI-020 | 34 | — | **UI control reference** |

**Counts:** 6 current actual HTML captures, 2 historical captures, 10 control references. Some earlier slide notes loosely discuss interfaces; rely on exact labels above when making evidence claims. Demo fixtures are synthetic. The presentation does not establish any executed current-test PASS results; the 69 test acceptance statuses remain **Not run**.

## Source documents / repository limitation

- Current delivered presentation content: uploaded by project owner in this conversation and reflected in current Markdown baseline; **binary upload to GitHub outstanding**.
- Old PPTX assets remain preserved in GitHub legacy archive (see `99_Archive/` after reorganization), and must not be mistaken for current deck.
- Earlier 26-slide presentation baseline was superseded; earlier claimed test-breakdowns should be ignored when they conflict with latest tables.
- HTML screenshot files may be embedded in the delivered presentation but are **not equivalent to screenshots of successful test runs**.
