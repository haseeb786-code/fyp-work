# FYP 36 presentation baseline

This baseline follows the user-confirmed **26-slide presentation** `Midterm_FYP36_Interfaces_Alongside_User_Stories.pptx` from [Summarize FYP System](https://chatgpt.com/c/6b197c4e-6734-83e8-981a-7045ef05de7c). The presentation is the reference for individual user-story IDs, use cases, success criteria, screenshots, and test cases.

The presentation covers **6 epics, 18 user stories, and 69 test cases**. Each user-story slide includes its use case, success criteria, test cases, and matching HTML interface screenshot.

| Epic | Scope | Positive | Negative | Safety | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| E1 — Diagnostic | Screening, history, requested documents, consent, and clinician approval of the diagnostic report | 3 | 4 | 5 | 12 |
| E2 — Treatment Plan | Separate specialist plans with individual lead physician approval or return for revision | 4 | 3 | 4 | 11 |
| E3 — Treatment Execution | Deliver approved care and record sessions, medication schedules, and home activities | 4 | 5 | 6 | 15 |
| E4 — Diagnostic Results | Share approved diagnostic results with the family | 2 | 2 | 3 | 7 |
| E5 — Follow-ups | Review progress and reassess care | 5 | 2 | 1 | 8 |
| E6 — Community, Researchers & Feedback | Community interactions, counselling, feedback, and consent-based access for verified and authorized researchers | 6 | 3 | 7 | 16 |
| **Total** | **18 user stories** | **24** | **19** | **26** | **69** |

E4 follows E1 approval. E3 requires approval of the relevant E2 plan. When a revision is pending or returned, the previously approved version stays active. Approval of a new version affects only its corresponding plan. AI supplies feedback for clinician review. Accepting AI feedback and approving a clinical decision are separate actions.

The [December 9 five-epic advisory](archive/SUPERVISOR_ADVISORY_DEC09.md) is retained as project history.
