# Pilot traceability and demo acceptance
IDs FR/NFR/B below are the supervisor PDF IDs, not earlier FR numbers. CA-E workstreams are team planning identifiers. Status: target criteria, not claimed passed. The initial mockup is an incremental implementation; see evidence ledger and source/tests for what exists.

| FR | B | Role / screen and action | Acceptance (positive / negative) | Stream |
|---|---|---|---|---|
| FR-01 | B1 | Guardian / registration, child & relationship; verify | Verified link saved / reject missing link | E01 |
| FR-02 | B1 | Guardian / consent centre: care, media, research, revoke | Independent scopes and events / withdrawal blocks new processing | E01 |
| FR-03 | B1 | Coordinator/agent / documents and jobs | Consent permits queue / absent or revoked blocks processing and completion | E06 |
| FR-04 | B2 | Guardian / intake wizard, history, concerns, past reports, medications, allergies; save draft | Reload draft / missing required data rejects submission | E01 |
| FR-05 | B2 | Guardian / questionnaire: responses, submit | Demo answers saved / incomplete rejected; real licensed form/scoring **blocked pending licence** | E01 |
| FR-06 | B3 | Coordinator / missing/conflicting item queue | Source-linked gaps reviewed / do not invent unknown evidence; production precision & recall pending | E06 |
| FR-07 | B3–4 | Clinician / urgent inbox & record action | Seed urgent case routed before booking / non-clinician cannot resolve urgent flag | E02 |
| FR-08 | B5 | Coordinator / referrals, request info, book assessment | Complete case booked / unresolved urgent or missing items block booking | E02 |
| FR-09 | B6 | Clinician / source-linked brief and review | Each line resolves to source / reject unlinked output | E06 |
| FR-10 | B7 | Clinician / assessment, sign diagnosis or refer/discharge | Assigned clinician decides / AI, admin, therapist denied | E03 |
| FR-11 | B8 | Clinician / care plan draft options | Demo library references attached / no uncited option | E04 |
| FR-12 | B9 | Clinician / approve plan; guardian/patient / released plan | Approval releases matching version / draft remains hidden | E04 |
| FR-13 | B10–11 | Guardian/patient / tasks, reminders, observations; therapist / session note | Approved-plan activity logged / inactive plans reject logs | E04 |
| FR-14 | B12–13 | Therapist / progress and exception review | Compare observations and source / missing evidence flagged | E05 |
| FR-15 | B14 | Clinician / version history, approve revised plan | Previous version retained with author, time, reason / stale or unauthorized change blocked | E05 |
| FR-16 | All | Admin / audit; clinician / provenance | Actor, time, version, source, state logged / no delete/edit action | E06 |
| FR-17 | P1 | Caregiver / medication adherence/effects, clinician review | Defer medication module; no AI prescribing | E05 |
| FR-18 | P1 | Caregiver / behavior and emotion event, escalation | Defer expanded event library | E05 |
| FR-19 | P1 | Family and care team / messaging | Defer secure messaging | E02 |
| FR-20 | P1 | Council/data steward / research approval, de-id export | Defer; separate consent plus council and steward gate | E06 |
| FR-21 | P1 | Service/community directory, aggregate donor impact | Defer after P0 | E01 |
| FR-22 | P2 | FHIR hospital exchange | Future; planned mock export/import demonstration only | E06 |
| FR-23 | P2 | Validated diagnostic/predictive models | Excluded from pilot, validation and regulatory approval prerequisite | E06 |

## NFR targets (production, not established by browser mockup)
NFR-01 human review 100%; NFR-02 staff MFA and role + treating relationship checks; NFR-03 encryption at rest and transit; NFR-04 de-identify before model (leak threshold TBD); NFR-05 factual errors, unsupported lines, edits & overrides; NFR-06 fairness by age, sex, language, region; NFR-07 English launch, Urdu-ready; NFR-08 offline forms, media compression and 3G; NFR-09 scheduled backups and restore proof; NFR-10 usability testing. Demo must clearly mark simulated controls and synthetic data. All production NFR tests are outstanding.

## Test scenarios for Tuesday
- A01 FR01–05: link, complete consent, draft intake, submit, reload; negative missing link/field/consent, questionnaire incomplete. No copied medical instrument.
- A02 FR03/06/07/09: queue job, show asynchronous status, source-linked findings including negated statement, missing/conflicting info, urgent/nonurgent branch; revoke while queued → cancel. Failed job → manual review.
- A03 FR07/08: unresolved urgent blocked until clinician acknowledgement; coordinator requests missing item and books after resolution.
- A04 FR09/10: clinician reviews sources, records reason and signs; therapist/admin denied; incomplete evidence return; no-ASD referral/discharge excludes plan.
- A05 FR11/12: request draft options, review/reject or approve; switch to family showing only approved version; unsupported option rejection.
- A06 FR13–15: home task and observation, therapist session, trend review, clinician approves revision; preserve v1 and reason; stale/unauthorized approval denied.
- A07 FR16: investigate case chronology and review state. No audit edit control. Actual durable security later.
- A08: mobile/desktop, keyboard navigation, reload persistence; synthetic-only; no source-less AI content; negative form feedback.

## Demo screen inventory
Shared login/role switch and case journey; caregiver: registration, purpose consent, intake, queue status, appointments, released plan, progress; patient: accessible task cards/preferences; coordinator: referral/urgent queue, gaps/conflicts and appointment management; clinician: evidence source panel, urgent review, manual assessment/diagnosis, draft care plan and approval, version history; therapist: assigned case, session notes and trends; administrator: users, assignment configuration and audit. AI functions are job/workspace cards inside staff UI; not a clinical user role.
