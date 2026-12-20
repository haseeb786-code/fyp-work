# Latest Midterm Test Case Catalog — 69 PLANNED Tests

**Authoritative source:** latest uploaded 35-slide midterm presentation, slides **6–23** and traceability matrix slide **25**, including input/action/expected-result tables and detailed speaker notes. **Execution status: Not run throughout the source.** Outputs below are **expected**, not observed. No PASS/FAIL claims are warranted. Case suffix numbering is deliberately preserved.

**Legend:** `+` positive/valid; `-` negative/invalid; `S` safety or permission. For every row, the action is attempted by the named actor with the stated setup. P-101/P-102/P-103 are synthetic sample child records; doctor1, parent1, parent2, physio1, speech1, pharm1, care1, counsel1, research1 are example accounts. **These are not real patients.**

## E1 — Diagnostic — 12 tests (slide 6–8)

| Test | Type | Actor; input / condition; action | Expected output |
| --- | --- | --- | --- |
| TC-001-01 | + | parent1: P-101 draft; routine-change history, communication answers, requested caregiver document, consent **Yes**; submit | Screening **Submitted** and queued for doctor1 |
| TC-001-02 | - | parent1: P-101 screening answers blank; other materials and consent present; submit | Required-response error; no completed submission |
| TC-001-03 | - | parent1: requested *Caregiver screening information* attachment absent; submit | Missing document named; completed submission blocked |
| TC-001-04 | S | parent1: complete draft; clinical consent **No**; submit | Blocked; draft incomplete; no clinical sharing |
| TC-002-01 | + | doctor1: submitted P-101, consent active; save findings, accept AI advice, reopen | Findings and AI decision saved **separately**; report unapproved |
| TC-002-02 | S | doctor1: pending advice; reject with reason *Source findings retained* | Rejection saved; clinical findings unchanged |
| TC-002-03 | - | doctor1: request *Previous assessment summary*; parent1 checks case | **Revision requested**; parent sees specifically named evidence request |
| TC-002-04 | S | doctor1: P-101 screening only **Draft**; attempt assessment | Final assessment blocked; no confirmed assessment |
| TC-003-01 | + | doctor1 lead: complete evidence and findings; approve saved report | Report **Approved**, available for treatment planning |
| TC-003-02 | - | doctor1: confirmed findings missing; attempt report approval | Approval blocked; report remains unapproved |
| TC-003-03 | S | physio1 non-lead: attempt pending diagnostic report approval | Denied/unavailable; report unchanged |
| TC-003-04 | S | doctor1: approve report only; no care plan approval | Report approved; **treatment inactive** and family summary unapproved |

## E2 — Treatment Plan — 11 tests (slides 9–11)

| Test | Type | Actor; input / condition; action | Expected output |
| --- | --- | --- | --- |
| TC-005-01 | + | doctor1: P-102 PT-1 active, PT-2 pending, ST-1 active; approve selected **PT-2** | PT-2 active; PT-1 superseded; **ST-1 unchanged** |
| TC-005-02 | S | doctor1: pending PT-2 AI suggestion; accept AI only (no clinical approval) | PT-2 pending; PT-1 remains active |
| TC-005-03 | - | doctor1: return pending PT-2 with *Clarify the home activity schedule* | PT-2 **Revision requested** with reason; PT-1 remains active |
| TC-005-04 | S | physio1: attempt self-approval of owned PT-2 | Approval denied; PT-2 remains pending |
| TC-006-01 | + | speech1: P-102 approved report; communication goal, practice activity, review date **2026-12-15**; submit | Independent speech-plan version owned by speech1; pending approval |
| TC-006-02 | S | speech1: attempt edit of physio1-owned PT-1 | Edit denied; PT-1 unchanged |
| TC-006-03 | + | speech1 then physio1: submit independent communication and movement plans | Two separate owners and version histories retained |
| TC-006-04 | - | speech1: P-102 **clinical consent revoked**; submit plan | Denied; no new plan version |
| TC-007-01 | + | pharm1: RX-1 present; record no-concern review of MC-2; submit | MC-2 pending lead approval; RX-1 unchanged |
| TC-007-02 | S | pharm1: RX-1 physician dose *One recorded unit*; attempt *Two recorded units* | Prescription editing denied; original dose unchanged |
| TC-007-03 | - | pharm1: concern *Confirm recorded timing with physician*; submit MC-2 | Lead sees concern; MC-2 stays inactive pending approval |

## E3 — Treatment Execution — 15 tests (slides 12–15)

| Test | Type | Actor; input / condition; action | Expected output |
| --- | --- | --- | --- |
| TC-008-01 | + | physio1: PT-1 active; ACT-1; date **2026-12-09**, **20 min**, Completed, guided movement note; save | Session attached to PT-1 and physio1 |
| TC-008-02 | - | physio1: duration **-10 minutes**; save | Duration error; no session |
| TC-008-03 | S | physio1: attempt session under **pending PT-2** | Execution blocked; no session |
| TC-008-04 | - | physio1: session date blank; save | Required-date error; no session |
| TC-009-01 | + | pharm1: active MC-1/RX-1; **19:00**, **2026-12-10 → 2026-12-20**; care1 views | Schedule visible to assigned caretaker; Rx unchanged |
| TC-009-02 | - | pharm1: start **2026-12-20**, end **2026-12-10**; save | Date-range error; existing schedule unchanged |
| TC-009-03 | S | pharm1: MC-2 pending; attempt 19:00 schedule activation | No active schedule |
| TC-009-04 | S | pharm1: attempt edit physician prescription during schedule | Read-only/rejected; Rx unchanged |
| TC-010-01 | + | parent1: own P-102, approved ACT-3; **2026-12-09**, Completed, observation note; save | Authorized history contains observation and completion |
| TC-010-02 | - | parent1: required home observation notes blank; save | Required-note error; no completed entry |
| TC-010-03 | S | parent1: attempt observation on P-103 belonging to parent2 | Denied; no observation |
| TC-011-01 | + | care1: assigned P-102, ACT-3/SCH-1 active; routine Completed, medicine Taken, **2026-12-10**; save | Both routine and medicine status saved; Rx unchanged |
| TC-011-02 | S | care1: attempt care entry on unassigned P-103 | Denied; no record |
| TC-011-03 | - | care1: scheduled medicine status dropdown left blank; save | Required-status error; no administration record |
| TC-011-04 | S | care1: assignment to P-102 withdrawn; attempt new record | Denied; prior approved schedule unaffected |

## E4 — Diagnostic Results — 7 tests (slides 16–17)

| Test | Type | Actor; input / condition; action | Expected output |
| --- | --- | --- | --- |
| TC-022-01 | + | doctor1: P-102 report approved; review/approve simple family wording; parent1 opens UI-004 | Reviewed result visible to parent1 after **one family approval** |
| TC-022-02 | - | parent1: own P-101, report approved but family summary unapproved; open Results | Pending review notice; wording hidden |
| TC-022-03 | S | doctor1: accept AI assessment advice and separately approve report, **not** family summary; parent1 opens | Family summary still hidden; AI advice is not family-result approval |
| TC-022-04 | S | physio1 non-lead: attempt approve family result | Denied; result unchanged |
| TC-004-01 | + | parent1: own P-102 family result approved; open Results | Own approved plain-language and visual result shown |
| TC-004-02 | - | parent1: own P-101 family result pending; open Results | Pending review notice; findings hidden |
| TC-004-03 | S | parent1: open P-103 results owned by parent2 | Denied; no other child's results |

## E5 — Follow-Ups — 8 tests (slides 18–19)

| Test | Type | Actor; input / condition; action | Expected output |
| --- | --- | --- | --- |
| TC-012-01 | + | parent1: doctor1 **2026-12-15 11:00** free; reason Progress review; book | One appointment and corresponding reminder |
| TC-012-02 | - | parent1: doctor1 **2026-12-15 10:00** already booked; book same slot | Booking conflict; no duplicate |
| TC-012-03 | + | parent1: confirmed **10:00**; reschedule to free **11:00** | Appointment and reminder show 11:00; 10:00 reminder replaced |
| TC-012-04 | + | parent1: cancel confirmed future booking | Status Cancelled; no active reminder |
| TC-013-01 | + | doctor1: PT-1 active; review progress, choose **Revise**, note improved movement plan | Revision v2 pending separate approval; PT-1 still active |
| TC-013-02 | S | doctor1: reject follow-up AI suggestion with reason | Rejection saved; active plans unchanged |
| TC-013-03 | + | doctor1: choose **Continue** with supporting note | Decision saved; same plan active |
| TC-013-04 | - | doctor1: no therapy or home logs; inspect progress | Empty/insufficient-records state; **no invented trend** |

## E6 — Community, Research & Feedback — 16 tests (slides 20–23)

| Test | Type | Actor; input / condition; action | Expected output |
| --- | --- | --- | --- |
| TC-014-01 | + | parent1 posts *Daily routines / Visual routines helped us*; care1 replies *Thank you* | Post/reply visible without private clinical linkage |
| TC-014-02 | + | pharm1: permitted reply to POST-1 | Supportive reply visible; no patient profile |
| TC-014-03 | S | **Two independent variants**: A private child contact `child@example.test`; B unsafe advice *Double the dose* | A rejected/not saved. B **Held for review**; neither public |
| TC-014-04 | - | parent1: blank community post body; submit | Required-content error; nothing published |
| TC-015-01 | + | counsel1: assigned consented REF-1; enter in-scope family feedback | Saved only to REF-1, authorized viewers only |
| TC-015-02 | S | counsel1: REF-1 referral consent revoked; save feedback | Denied; existing referral unchanged |
| TC-015-03 | S | counsel1: attempt access REF-2 assigned to someone else | No private/unrelated record displayed |
| TC-015-04 | - | counsel1: blank required referral feedback | Validation error; no blank record |
| TC-016-01 | + | research1 verified + authorized + consent active; purpose Care pathway study; de-identified sessions/all period | Only **month, discipline, duration, outcome**; no identity or profile |
| TC-016-02 | S | **Two independent variants**: A verified=false/authorized=true; B verified=true/authorized=false | Both denied with corresponding verification/authorization error; no data |
| TC-016-03 | S | research1: request child names/profiles beyond permitted scope | Identifying data unavailable/denied |
| TC-016-04 | S | parent1 revokes P-102 research consent; research1 repeats allowed query | P-102 excluded from later results |
| TC-020-01 | + | parent1: P-102, purpose Care pathway study; scope de-identified sessions; **Grant** | Research consent active for that scope; clinical consent unchanged |
| TC-020-02 | + | parent1: **Revoke** existing research consent; researcher repeats | P-102 excluded later; clinical consent still active |
| TC-020-03 | S | parent2: attempt change research consent for parent1-owned P-102 | Denied; consent unchanged |
| TC-020-04 | - | parent1: **Decline** research consent; otherwise authorized researcher queries | No P-102 research data |

**Counts:** E1 12 + E2 11 + E3 15 + E4 7 + E5 8 + E6 16 = **69 parent test cases**. Some parent tests contain independent A/B variants; **do not silently recount them as extra official test IDs.** Actual outputs and screenshots of executed runs remain **not recorded** in the latest supplied presentation.

## Execution evidence required before marking any test Passed

For every test: record version/commit, environment, date, named tester, synthetic starting fixture, exact input, ordered steps, actual response and screenshot/log evidence, expected-vs-actual, PASS/FAIL/BLOCKED, issue link. **Never turn a UI mockup or a described expectation into test evidence.**
