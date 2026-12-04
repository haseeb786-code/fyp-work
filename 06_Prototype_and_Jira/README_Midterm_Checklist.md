# Abdul Haseeb (BSE233195) — Mid-Term Package (Epics E1–E3)

**Project:** AI-Assisted ASD Care & Management Platform (FYP 36, Jira `F3AAA`)  
**Owned Stakeholders:** Community (`E1`), Other Practices & Support Services incl. Genetic/Marriage Counsellors (`E2`), Researchers (`E3`)

## Contents of This Desktop Folder
1. `Chapter3_Requirements_AbdulHaseeb_BSE233195.docx` — Complete template-formatted Chapter 3 (`3.1 Epics`, `3.2 User-stories`, `3.3 Test-cases`, `3.4 User Interface Design`, `3.5 Traceability Matrix`), containing 3 Epics, 10 User Stories, 20 Test Cases (`Tables 3-2` to `3-21`), Role Mapping (`Table 3-1`), UI Spec Tables (`Tables 3-22` to `3-24`), Traceability Matrix (`Table 3-25`), and 11 real prototype screenshots (`Figures 3-1` to `3-11`).
2. `prototype/index.html` — Live interactive functional UI prototype (open directly in Edge/Chrome—no server required).
3. `prototype/screenshots/` — All 11 verified PNG screenshots (`fig_3_1` to `fig_3_11`).
4. `Jira_Import_Haseeb_E1_E3.csv` — Jira CSV mapping all 3 Epics, 10 Stories, and 20 Test Case subtasks (`Assignee: Abdul Haseeb`, `2026-11-16` to `2026-12-03`).
5. `prototype_verification_log.txt` — Raw Playwright automated verification log (`20 / 20` test cases passed, `0` console/page errors).

## Quick Demo Script for Thursday Meeting
1. Open `prototype/index.html` in Edge/Chrome.
2. **E1 Community:** Click `Sample: Clean (TC1)` -> Submit (publishes) -> Click `Sample: "therapist"` -> Submit (publishes) -> Click `Sample: Rx Dose` -> Submit (held in Pending Review) -> Open Moderation tab -> show blank reason fails, then remove with reason.
3. **E2 Other Practices:** Show `REF-2026-104` (Genetic/Marriage Counsellor) -> click `Toggle Guardian Consent` (`Consent Required`) -> restore -> show `Decline` requires reason -> click `Accept` -> save Linked Plan bound to Goal `G1` -> log Counselling outcome with consanguinity explanation & Escalation alert.
4. **E3 Researchers:** Click `Sample: Missing IRB` -> Submit (blocked) -> Click `Sample: Valid IRB` -> Submit -> open `Governance Review Panel` -> Reject empty reason fails, Approve sets End Date -> open `Cohort Query View` -> show `40` consented aggregates + `Test Small Group n=2` (`Suppressed (<5)`) + disabled Raw Export -> open `Access Status & Audit Log` -> toggle `Expired` and show query blocked + logged.
