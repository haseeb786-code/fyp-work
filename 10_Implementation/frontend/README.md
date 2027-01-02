# ASD CareAssist frontend

[Live site](https://haseeb786-code.github.io/fyp-work/) · [Acceptance audit](../../00_Current_Baseline/CONNECTED_AUDIT.md)

Run the Pages build with CAREASSIST_PAGES=1 npm run build. Serve the exported out directory under /fyp-work/ to test the same asset paths as GitHub Pages. Use a clean Chromium context for smoke tests. The in-app demo guide and case 004 show the plan workflow. The case selector supports up to 40 local profiles. Data stays in one browser profile. Use only the fictional TXT template or synthetic PDF references.

Interactive React / Next.js / TypeScript prototype for the **5 January 2027** supervisor demonstration. It is **not production software**. See [active requirements](../../00_Current_Baseline/2026-12-31_Implementation_Baseline/REQUIREMENTS_TRACEABILITY.md) and [architecture](../../00_Current_Baseline/2026-12-31_Implementation_Baseline/ARCHITECTURE.md).

## Local run
Requires Node 22.13+ (Node 24 recommended).
```sh
cd 10_Implementation/frontend
npm ci
npm run dev
# visit http://localhost:3000
npm test
npm run typecheck
npm run build
```
Use `npm ci` if the lockfile is present. Do not add real medical data. No account, server, model or API key required. Browser localStorage holds the fictional journey across roles/reloads. Reset Demo clears it. The role switch is not authentication. Mock job start/finish buttons simulate async queue transitions; no real processing, extraction, de-identification or inference. Input report field references a fictional file only.

## Demo walkthrough
1. Parent: register a fictional child, simulate link verification, grant care consent (media/research are independent).
2. Load sample, optionally seed urgency, save draft and submit. Sample has a missing item.
3. Coordinator: wait for the automated check. Request the missing report. As parent, submit DEMO-REPORT-02. Wait for the automatic recheck. For the failure route, turn on Pause worker for testing before submitting and use manual controls.
4. If urgent, clinician records fictional action before coordinator books appointment. Coordinator books.
5. Clinician: accept, correct or reject each linked finding with reasons for changes, or review raw sources manually; save assessment note and sign an explicitly fictional outcome. Refer/discharge prevents plan creation.
6. Clinician selects an example library option, enters a reason, prepares draft. Verify family cannot see it before actual clinician-demo approval of that version. Approve.
7. Patient or caregiver records the example activity; therapist records session and review note. Clinician prepares a revision and approves it. Previous approved versions remain listed.
8. Administrator reviews event history and toggles a mock staff assignment. Try role-gated actions and withdrawal; reset when finished.

## Folder contract
`app/` React presentation; `lib/demo.ts` typed service command/state boundary (tiers 2–4 represented as deterministic fake, not actual deployment); `lib/storage.ts` synthetic local persistence; `tests/` automated service boundary checks. Production frontend should use REST adapter and actual server authorization. Style is plain responsive CSS at this stage, not Tailwind/shadcn; avoid changing framework before review.

## Limitations
Four seeded fictional episodes, additional local profiles and simulated assignment/verification, no real staff login/MFA, local synthetic TXT import and PDF reference only, no actual approved screening instrument or score, no automated NLP models, no production privacy/security, no real scheduling/notifications, no robust offline service worker, no externally validated FHIR import/export, no P1/P2 implementation. Drafts and audit are local and editable through browser tooling. The source-linked NLP output is deterministic verbatim demonstration data, not inferred clinical facts. The full P0 specification is the target; further QA/feature completion is required before presentation. Read [actual status](../../00_Current_Baseline/IMPLEMENTATION_STATUS.md).

## Optional browser smoke test
With a working Python + Playwright Chromium installation and a running development server:
```sh
python -m pip install playwright
python -m playwright install chromium
python tests/browser_smoke.py
WIDTH=390 python tests/browser_smoke.py
python tests/exceptions_smoke.py
python tests/connected_smoke.py
```
Set CHROMIUM_PATH if using a separately installed browser, DEMO_URL if not localhost:3000, and DEMO_SCREENSHOT to save an optional local mobile screenshot. Set SHOTS to an existing output folder for screenshots. See [audit](../../00_Current_Baseline/IMPLEMENTATION_STATUS.md) for tested environments and limits.

## January 5 hardening
Submitting or correcting intake starts a simulated queue with short timers; manual worker controls remain for rehearsing failures. Each job and draft has a distinct identity. Use the raw source review action for manual fallback; reschedule or cancel an unsigned assessment with a reason. Storage failures are shown explicitly. These controls remain fictional and browser-only.
