# Stakeholders, Scope & Security Boundaries

Based on current midterm slides 3–4, 6–23, and 24. **Nine stakeholder groups** describe impact and participation; they do **not** mean nine login roles.

| # | Group | Identity and authorized work |
| --- | --- | --- |
| 1 | **Patient / child** | Subject of care. **No user account, login, or SSD lifeline.** |
| 2 | **Parents & family / guardian** | Own child; clinical screening consent; screening/history/documents; released family results; home logs; follow-up and research consent. |
| 3 | **Caretakers** | Assigned children only; approved routine and administration-status observations; never prescribe or change care. |
| 4 | **Doctors / psychologists** | Assigned clinicians assess and record findings. **Only assigned lead physician** can approve formal report, selected treatment plan versions, and family results. |
| 5 | **Therapists** | Physical, speech and behavioral specialties; separate assigned plans, sessions and outcomes; no self-approval or cross-specialty editing. |
| 6 | **Pharmacists** | Physician-instructed medication-care review, concerns and approved scheduling; **no dose or prescription authority**. |
| 7 | **Community participants** | Permitted parents/caretakers/pharmacists/community members share alias-only experience and awareness; no child record disclosure or unsafe drug advice. |
| 8 | **Other practices & donors** | Consent-scoped external/genetic/marriage counselling feedback. Donor/funder voluntary support is a **future extension** only, not a payment or escrow workflow. |
| 9 | **Researchers** | Verification + authorization + active parent study consent; non-identifying, scope-limited datasets; no profiles or identifiers. |

## Gates (must validate at backend before any clinical production use)

1. **Ownership / assignment / role:** Parent sees only linked own child; clinician/specialist/caretaker is currently assigned; lead-only actions are explicit.
2. **Separate clinical and research consent:** Research revocation excludes subsequent research requests **without** disabling clinical consent. Clinical consent revocation blocks relevant clinical submissions.
3. **Explicit human sign-off:** AI may assist assessment, plan review and follow-up decisions; it does not diagnose, prescribe, release family results, approve plans or change dosage.
4. **Independent version approvals:** Approving PT v2 supersedes PT v1 only, leaves speech v1 unaffected. Returning or waiting keeps prior approved version active.
5. **Family results:** Approved diagnostic report is necessary but insufficient. Reviewed family wording requires its own lead approval and then is visible to authorized parent.
6. **Community / referrals / research:** Public alias-only discussion; consented referral summaries; verified authorized non-identifying study access. Latest presentation specifies no blanket cohort-minimum threshold.
7. **No deployed-security claim from a mockup:** UI labels and design requirements alone do not evidence authentication, encryption, auditing, or successful enforcement in a production runtime.

## Architecture *target*, not proof of implementation

Earlier planning documents propose a Flutter caregiver app, Next.js role-scoped web portals, FastAPI services, PostgreSQL, role-based authorization, encryption and a two-tier screening/RAG advisory engine. Treat these as **design targets pending verification**, not shipped capabilities. The displayed HTML AI-assistance panels explicitly say *Simulated* and *offline demonstration*.

For implementation evidence and current repo gaps see [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md).
