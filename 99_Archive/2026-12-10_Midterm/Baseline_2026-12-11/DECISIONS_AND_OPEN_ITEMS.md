# Decisions, Reconciliation & Open Items

**Date of re-baseline:** 11 December 2026. **Scope authority:** project owner's latest delivered 35-slide midterm presentation, incorporating recent supervisor corrections. Historical discussion and older proposed architecture are context, not equal authority.

## Adopted decisions

1. **Six canonical epics**: E1 Diagnostic; E2 Treatment Plan; E3 Treatment Execution; E4 Diagnostic Results; E5 Follow-ups; E6 Community, Researchers & Feedback. This replaces the archived 9 December **five-epic advisory** for active planning.
2. **18 canonical use cases / 69 planned test cases** with existing case numbering, not renumbered by epic.
3. **Patient is not an application user.** Nine stakeholder groups, varying role permissions.
4. **E1 diagnostic report → E2 separate plan approval → E3 execution → E5 review.** E4 approved family results is a side branch after E1. E6 services independent and permission-controlled.
5. **Independent specialist plan ownership and versioning.** A lead's approval of PT-2 only supersedes PT-1; ST-1 and other active plans continue untouched. Unapproved revisions are inert.
6. **Human-in-the-loop is mandatory.** Clinician may accept/reject AI advice; accepting advice is not clinical approval. Pharmacists cannot prescribe or change physician dose. One lead physician review/approval is sufficient for reviewed family result visibility; do not introduce an invented second release gate.
7. **Research requires verified researcher + authorized scope + current consent; only de-identified/non-identifying permitted fields.** The latest presentation explicitly says **no arbitrary minimum group size**. Prior architecture and prototype's `n < 5` suppression are **historical design/implementation behavior**, not the current baseline policy.
8. **Donor/funder activities are future extension only.** No donor payments, escrow, donation receipts, payment gateway or donation approval workflow is part of current six-epic delivered scope.
9. **Test results unexecuted.** Current deck has expected outputs and negative/safety cases, but status **Not run**. Real UI screenshots cannot be cited as passed execution tests.
10. **No unwarranted technology promises.** Backend, production ML/RAG, role security, Flutter/Next.js, deployment and storage must be separately verified before claiming implemented.

## Conflicts identified in older GitHub assets

| Legacy source | Conflict with current baseline | Treatment |
| --- | --- | --- |
| `GEMINI.md` old architecture description | Suggests target ML/RAG / security implementation without distinguishing feasibility | Keep as aspirational design only; current guide links here |
| `Jira_F3AAA_Haseeb_Created_Keys.md` | Old "E1 Community / E2 Other Practices / E3 Researchers" naming | Preserve legacy Jira mapping; **do not** conflate with new canonical E1/E2/E3 |
| `Jira_Import_Haseeb_E1_E3.csv` | Same obsolete epic numbering | Archive as historical import CSV; do not reimport |
| `ASD_BPMN_Presentation_Scripts_3Min.md`, BPMN 7.1–7.7, 7.7 donations | Longer legacy workflows, donation in current-out-of-scope | Retain as historical references; any BPMN adaptation needs a new six-epic version |
| 9 Dec supervisor five-epic advisory | Five epics instead of six | Already archived, expressly superseded |
| Earlier presentation `PRESENTATION_BASELINE.md` | Names a 26-slide deck, not final 35-slide one | Replace active summary with link to current baseline; retain old text as historical snapshot |
| Previous architecture audit | Ambitious production components and small-cell suppression | Audit is historical, separate from current UI/clinical scope |
| Old vision drafts, older slides | Superseded in presentation | Preserve under dated archive, labeled prior/reference |
| Root `08_Antigravity_Chats/` and `.agents/context/chats/` | Historical brainstorming may contradict current scope | Keep for audit/tracing only, not an instructions authority |

## Open items: do not invent answers

- Confirm exact diagnostic forms/instruments, requested document checklist, assessment protocol and clinical safety procedures with supervisor. The slides explicitly say finalize samples/protocol.
- Confirm responsible community moderation reviewer and researcher verification/authorization reviewer (governance roles).
- Upload the actual latest **35-slide PPTX** and original UI-001…007 JPEG evidence to this GitHub repository if reproducible binary source-of-truth is needed. Existing 35-slide content is captured here in Markdown.
- Confirm which requirements have *working code* against this new scope. The older standalone community/referral/research prototype has prior test logs for **different** legacy IDs; this does not turn the 69 new cases into Passed.
- For any retrospective change in medical/security policy or test expectation, get supervisor sign-off and record dated decision rather than silently rewriting the delivered slides.

## Change protocol

Future agent changes must: read this directory first; cite affected UC/US/TC IDs; make explicit changes to current docs and traceability; add an entry in change log; keep original artifacts in `99_Archive/` or Git history; obtain review for scope/clinical changes; avoid silently editing source screenshots or altering historical Jira identity.
