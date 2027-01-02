# Interactive frontend audit · 2 January 2027

## Connected workspace audit · supersedes earlier counts
[Current checks and boundaries](CONNECTED_AUDIT.md). 31 service tests passed. Both standalone and local Pages builds passed four browser runs each. Four seeded cases, individual team assignments, six library examples, report import and version-filtered charts are available. No clinical validation or sign-off is implied.


The Tuesday demonstration covers the six roles and B1–B14 using fictional cases. [Rehearsal](TUESDAY.md) · [Requirements](2026-12-31_Implementation_Baseline/REQUIREMENTS_TRACEABILITY.md). This update supersedes the 31 December test counts below.

## What changed

| Area | Observable result | Scope limit |
|---|---|---|
| B1–2 · FR01–05 | Care consent gates entry, with separate media and research choices. Three example answers and report references persist per case. | Verification, files and questionnaires are simulated. No scores. |
| B3–5 · FR06–08 | Intake starts a job. Noor has an urgent flag and Ali a conflict. A missing reference and a contradiction need separate responses. Cancel, reschedule and rebook before signing. | Active-case browser timer and local slot checks. No real notifications or concurrent server scheduling. |
| B6–7 · FR09–10 | After booking, inspect each source, correct or reject with a reason, or review raw intake. Clinician signs, refers or discharges. | Only the example negation is labelled. No model, RAG, de-identification or clinical validation. |
| B8–14 · FR11–15 | Draft identity, library content and review freshness gate approval. Home and session counts, seven-day trend and plan versions persist. | Counts show participation only. |
| FR16 | Search event history, inspect approvers and feedback, withdraw consent and remove assignments. | Browser state is editable. Access control and audit are simulations. |

## Verification

Tested the demo/jan-05-audit working tree based on b9b2899, with the source in the same commit as this ledger. Node 24, Chromium. Commands run in 10_Implementation/frontend.

- npm test — all 25 tests passed, including stale job, replaced draft, invalidated review, forged quote and dropped negation.
- npm run typecheck and CAREASSIST_PAGES=1 npm run build — passed.
- python tests/browser_smoke.py at 1440 and WIDTH=390, then python tests/exceptions_smoke.py at desktop width — passed for the standalone HTML and the locally served static export under /fyp-work/. Checks include cancellation, rebooking, feedback, appointments, access withdrawal, reload, two plan versions, audit filtering, failure and referral.

Pending team rehearsal, physical device and keyboard checks, hosted deployment confirmation and supervisor review. Authentication, protected storage, real queues, worker evaluation, FHIR, screening licences, clinical governance, production NFRs and FR17–23 remain separate work.

---

## Historical evidence

# Interactive frontend audit • 31 December 2026
**Tuesday 5 January review** — the six-role synthetic demo is ready for rehearsal. Supervisor acceptance and clinical use remain outside this result. [Run and rehearse](../10_Implementation/frontend/README.md) · [Source mapping](2026-12-31_Implementation_Baseline/REQUIREMENTS_TRACEABILITY.md) · [Next actions](NEXT_TASKS.md)

## What changed since 637f6c3
The frontend follows the supervisor's 28 December requirements and Applied NLP slides 16–17. It represents all B1–B14 steps in one shared fictional episode. The React client calls local TypeScript rules that stand in for the API, job worker and storage tiers. No user credentials or real records belong here.

| Scope | Actions available in this build | Limit |
|---|---|---|
| B1–2 / FR01–05 | Simulate guardian link, manage separate consents, save intake, capture sample answers and PDF/TXT metadata | No real identity, document upload, licensed screening or scoring |
| B3–5 / FR06–08 | Flag missing or contradictory inputs, request clarification, repeat processing, review urgency and schedule | Fixture-driven flags and appointment |
| B6–7 / FR09–10 | Inspect linked evidence and negation, simulate failure, review manually, sign or refer | No inference or real electronic signature |
| B8–11 / FR11–13 | Choose library content, draft, reject or approve, send local reminder and log activity | Synthetic content and in-app actions |
| B12–14 / FR14–15 | Record sessions, review counts and missing observations, approve version two while retaining version one | No validated trend analysis |
| All / FR16 | Inspect event history and test assigned access | Local storage can be modified, no production audit guarantees |

## Checks executed by Codex
Revision on demo/january-05-review based on 637f6c3. SHA-256 of the following six concatenated files in order: `af01bac2cb08adb6081694889e3970c1d13db8c47bca101d4260cb068fe5422a`.

- `10_Implementation/frontend/app/page.tsx`
- `10_Implementation/frontend/app/globals.css`
- `10_Implementation/frontend/lib/demo.ts`
- `10_Implementation/frontend/tests/demo.test.mjs`
- `10_Implementation/frontend/tests/browser_smoke.py`
- `10_Implementation/frontend/tests/exceptions_smoke.py`

| Check | Observed |
|---|---|
| npm test | 13 tests, 13 passed, 0 failed, including unsupported evidence, conflict and stale plan checks |
| npm run typecheck | Passed |
| npm run build | Next.js 15.5.31 produced static route / |
| python tests/browser_smoke.py | Passed at 1440 and WIDTH=390 on both the standalone bundle and the Next.js production server. All six roles, booking denial and recovery, draft privacy, observations, version history, administrator event, reload and withdrawal. No page errors. |
| python tests/exceptions_smoke.py | Passed on both desktop builds. Failed worker, urgent booking block, clinician action, booking, manual review and referral without a plan. |

Browser evidence is Chromium viewport testing, with one synthetic case. Physical devices, assistive technology, clinical accuracy, model evaluation, production security, real integrations and independent acceptance remain open. NFRs and FR17–23 are tracked separately. Earlier PB and Jira test counts do not apply.
