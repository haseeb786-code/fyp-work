# Work for the next review

The team has drafted the [four requested documents](Review_Package/README.md) and [Haseeb’s individual presentation](../03_Presentations_and_Defense/2026-12-20_Abdul_Haseeb/README.md). The checklist below records planned work. Check an item only when the supporting evidence is available.

## Before the meeting

- [ ] Compare the four drafts with the [18 December notes](2026-12-18_Meeting_05/README.md) and note any disagreements.
- [ ] Prepare a suggested split across Parent, Therapist and Physician/Admin. All three students should be able to explain the full care workflow.
- [ ] Each student prepares a personal presentation and explains their own contribution. Only Haseeb’s updated deck is included here.
- [ ] Take the [open decisions](DECISIONS_AND_OPEN_ITEMS.md) to the meeting. Confirm original slide terms, acceptance criteria, the calendar and the 30% calculation.

## First working increment

- [ ] Agree on child and guardian identifiers, consent states, staff assignments, file access, audit fields, API messages and the queue contract. Use synthetic fixtures only.
- [ ] Implement the dashboard, base form, data management form and master-detail pattern. Review the screens before completing the story.
- [ ] Deliver PB-US01–04. Link a guardian and child, capture consent, offer free non-diagnostic screening and persist clinic intake with requested files.
- [ ] Demonstrate that incomplete data, revoked consent, missing evidence and another child’s identifier block the relevant action.
- [ ] Verify storage and queue delivery after reload. Record the nine intake test results, independent QA, user feedback, unresolved defects and the weekly demonstration.

## Proposed sequence after the first week

| Window | Working evidence |
| --- | --- |
| Weeks 2–3 | An assigned therapist submits an assessment. In parallel, a physician can inspect a synthetic case, request missing evidence and review report wording. |
| Week 4 | Demonstrate integrated intake, assessment, report approval and the separate release of a family result. |
| Week 5 | Repeat regression checks, resolve or disclose defects, and show the revision, evidence and each person’s progress. |

Read the [development plan](Review_Package/04_Software_Development_Plan/FYP36_Software_Development_Plan.md) for dependencies, schedules, review responsibilities and status reporting.
