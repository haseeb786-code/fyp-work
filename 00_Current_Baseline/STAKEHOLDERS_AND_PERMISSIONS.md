# Active actors and authority
Source: 28 Dec PDF pp1–2, 6–7. Six human pilot roles plus one patient-care agent. Role switch in frontend is a demo only.
| Actor | Allowed | Not allowed |
|---|---|---|
| Parent/guardian | Verify link, independent consent scopes, intake, view approved family plan, task/observation, withdrawal | Other child records, approve diagnosis or plan |
| Patient | Accessible approved tasks/preferences, own observations where suitable | Staff functions or consent outside authority |
| Clinical Coordinator | Queue, missing info request, routing and booking | Clinical decision or urgent clearance |
| Clinician | Assigned evidence review, diagnosis, discharge/referral, plan and change approvals, urgent action | Work on unrelated cases |
| Therapist/counselor | Assigned session, record progress, request clinical review | Change plan or prescribe |
| Admin | Accounts/roles/organizations/assignments and audit | Clinical content editing or clinical sign-off |
| AI Clinical Coordinator | Prepare T1–T4 drafts, reminders, approved library options, governed flags | Diagnose, prescribe, release or close care plans, declare safe, bypass consent or audit |
Clinical Governance Council approves protocols and AI uses; future research gate needs separate consent and de-identified release by data steward. Real auth, treating relationship checks, MFA and role policies belong server-side. No identifying case data in Git.
