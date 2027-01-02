# Connected CareAssist acceptance review · 2 January 2027

Scope is the Tuesday interactive P0 frontend. The 28 December PDF defines the process and acceptance criteria on pages 5–10. Applied NLP slides 16–17 define the four tiers and human review. The review covers the source in this commit on demo/connected-workspaces based on 307a13e.

## What was tested

Run from 10_Implementation/frontend with Node 24 and Python Playwright Chromium. The local Pages export used the /fyp-work/ base path. Each browser run started in a clean context.

| Check | Observed |
|---|---|
| npm test | 31 passed, 0 failed |
| npm run typecheck | Passed |
| CAREASSIST_PAGES=1 npm run build | Passed |
| python tests/browser_smoke.py and WIDTH=390 python tests/browser_smoke.py | Passed at desktop and phone widths in both standalone and static export builds |
| python tests/exceptions_smoke.py | Passed on both builds, including urgent block, job failure, manual review and referral |
| python tests/connected_smoke.py | Passed on both builds. Navigation bounds at 320, 390, 768, 1024 and 1440 px, keyboard registration, TXT preview and import, reassignment, chart, help, T3/T4 and profile isolation |

## Requirements evidence and remaining work

| ID | Demonstrated | Boundary |
|---|---|---|
| FR01 | Reject an unverified link. Create a new profile and register by keyboard. | A local blank workspace is not a verified identity. |
| FR02 | Separate consents, withdrawal cancels work and locks staff access. | No server-backed consent registry. |
| FR03 | Consent gates upload controls, intake and worker commands. Recheck at completion. | Local synthetic TXT only. PDF supplies metadata. No real document service. |
| FR04 | Local drafts, history, reports, medicine and allergy fields, reload. | Browser persistence depends on storage. No cross-device sync. |
| FR05 | Three unscored fictional answers. | Licensed questionnaire and score-key validation outstanding. |
| FR06 | Missing and conflicting cases, separate responses and reprocessing. | Flags are fixtures. Labelled-set precision and recall unmeasured. |
| FR07 | Case 002 routes to clinician review and blocks scheduling until action. | Illustrative flags require governance approval. |
| FR08 | Booking, cancellation, rebooking and slot checks. | Local schedule. No concurrent reservations or real reminders. |
| FR09 | T1 extraction, T2 illustrative tags, T3 cited excerpts, T4 checklist. Forged or shortened quotes rejected. Corrections retain their source. | Fixed rules with manual fallback. No model inference or embedding service. |
| FR10 | Assigned clinician review, signed decisions, referral and discharge gates. | Role switch is a demo, without authentication. |
| FR11 | All six example activities retain source IDs. Reject unsupported or altered options. | Clinical content approval outstanding. |
| FR12 | Reject stale versions and changed drafts. Family sees only released plans. | Browser state is mutable outside the demo. |
| FR13 | Reminder, home activity, help and therapist session. Help does not count as completion. | In-app actions only. Physical low-cost phone testing outstanding. |
| FR14 | 7, 14 and 30 day counts, version selection, source records, missing input alerts and therapist review. | Counts reflect participation, not clinical improvement. |
| FR15 | Retain earlier plan, reason, source, time and approver. Stale review prevents further release. | Local version history. |
| FR16 | Filter audit by identity, action, source or version. Role changes logged. | No durable append-only server log or independent reconstruction certification. |

## Architecture and handoff

React calls a typed service dispatcher. The dispatcher checks consent, assignment and scope. A queued job advances by timer in the open case and pauses if the case is closed. Candidate excerpts are separated from the booked clinician brief. Clinician labels remain linked to the job. Only a named clinician can release a plan. Storage, worker and REST boundaries are simulated in the browser. The planned production design still requires protected records, vector storage, an isolated worker, server authorization and independent evaluation.

The main walkthrough uses Sami. Noor exercises urgency, Ali exercises conflict and Zara has an approved plan with fictional participation history. Keep real data out of this public site. Haseeb owns presentation rehearsal. Obtain supervisor review before recording acceptance. P1, P2 and formal NFR evaluation remain outside the mockup.
