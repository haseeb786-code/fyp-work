import { test } from "node:test";
import assert from "node:assert/strict";
import {
  dispatch,
  slots,
  homeToday,
  initialState,
  demoIntake,
  currentPlan,
} from "../lib/demo.ts";

function act(s, actor, command) {
  if (command.type.startsWith("worker-"))
    command = { job: s.jobNumber, ...command };
  const r = dispatch(s, actor, command);
  assert.equal(r.ok, true, r.message);
  return r.state;
}
function deny(s, actor, command) {
  if (command.type.startsWith("worker-"))
    command = { job: s.jobNumber, ...command };
  const r = dispatch(s, actor, command);
  assert.equal(r.ok, false, r.message);
  assert.strictEqual(r.state, s);
  return s;
}
function intake({ urgent = false, gaps = false } = {}) {
  let s = initialState();
  s = act(s, "guardian", {
    type: "register",
    child: "Demo",
    relationship: "Parent",
    verified: true,
  });
  s = act(s, "guardian", { type: "consent", scope: "care", value: true });
  s = act(s, "guardian", {
    type: "save-intake",
    value: { ...demoIntake, urgent, gaps },
  });
  return act(s, "guardian", { type: "submit-intake" });
}
function finish(s, fail = false) {
  if (s.job !== "queued") return s;
  return act(act(s, "coordinator", { type: "worker-start" }), "coordinator", {
    type: "worker-complete",
    fail,
  });
}
function label(s, e, result = "accept", text = "", reason = "") {
  return act(s, "clinician", {
    type: "finding",
    job: s.jobNumber,
    id: e.id,
    result,
    text,
    reason,
  });
}
function ready(s = intake()) {
  s = finish(s);
  s = act(finish(s), "coordinator", { type: "book", slot: slots[0] });
  for (const e of s.evidence) s = label(s, e);
  return act(s, "clinician", {
    type: "review",
    note: "Fictional source review",
  });
}
function diagnosed(s = ready()) {
  return act(s, "clinician", {
    type: "decide",
    outcome: "asd",
    reason: "Seeded fictional clinician decision",
  });
}
function draft(s = diagnosed()) {
  return act(s, "clinician", {
    type: "draft-plan",
    libraryId: "DEMO-LIB-01",
    reason: "Demonstrate plan",
  });
}
function approved(s = draft()) {
  return act(s, "clinician", {
    type: "approve-plan",
    draftId: s.draft.draftId,
    version: 1,
  });
}

test("FR01–05: verification, independent consent and required intake", () => {
  let s = initialState();
  deny(s, "guardian", {
    type: "register",
    child: "Demo",
    relationship: "",
    verified: false,
  });
  deny(s, "guardian", { type: "consent", scope: "care", value: true });
  s = act(s, "guardian", {
    type: "register",
    child: "Demo",
    relationship: "Parent",
    verified: true,
  });
  s = act(s, "guardian", { type: "consent", scope: "media", value: true });
  deny(s, "guardian", { type: "save-intake", value: demoIntake });
  s = act(s, "guardian", { type: "consent", scope: "care", value: true });
  deny(s, "guardian", { type: "submit-intake" });
  s = act(s, "guardian", { type: "save-intake", value: demoIntake });
  s = act(s, "guardian", { type: "submit-intake" });
  assert.equal(s.submitted, true);
  assert.equal(s.consent.research, false);
});
test("FR03/06/09: consented queue and linked evidence, negation preserved for sample", () => {
  let s = intake();
  assert.equal(s.job, "queued");
  s = act(s, "coordinator", { type: "worker-start" });
  s = act(s, "coordinator", { type: "worker-complete" });
  assert.equal(s.job, "ready");
  assert.equal(s.evidence.length, 0);
  assert.equal(s.candidates.length, 3);
  s = act(s, "coordinator", { type: "book", slot: slots[0] });
  assert.equal(s.evidence.length, 3);
  assert.equal(s.evidence[1].status, "absent");
  assert.ok(s.evidence.every((e) => e.quote && e.sourceId));
  assert.equal(s.decision, "pending");
  assert.equal(s.plans.length, 0);
});
test("FR02/03: withdrawal cancels processing; unassigned staff denied", () => {
  let s = intake();
  assert.equal(s.job, "queued");
  s = act(s, "coordinator", { type: "worker-start" });
  s = act(s, "guardian", { type: "consent", scope: "care", value: false });
  assert.equal(s.job, "cancelled");
  deny(s, "coordinator", { type: "worker-complete" });
  s = act(s, "guardian", { type: "consent", scope: "care", value: true });
  s = act(s, "admin", { type: "assign", assigned: false });
  deny(s, "coordinator", { type: "queue" });
});
test("FR07/08: missing item and urgent review block scheduling", () => {
  let s = intake({ urgent: true, gaps: true });
  deny(s, "coordinator", { type: "book", slot: slots[0] });
  deny(s, "coordinator", { type: "urgent-review", reason: "Action" });
  s = act(s, "clinician", {
    type: "urgent-review",
    reason: "Fictional action",
  });
  deny(s, "coordinator", { type: "book", slot: slots[0] });
  s = act(s, "coordinator", {
    type: "request-info",
    reason: "Missing synthetic report",
  });
  s = act(s, "guardian", { type: "resolve-info", response: "DEMO-REPORT-02" });
  s = act(finish(s), "coordinator", { type: "book", slot: slots[0] });
  assert.equal(s.gap, false);
  assert.equal(s.urgentReviewed, true);
  assert.equal(s.appointment, slots[0]);
});
test("FR09/10: failed NLP allows manual clinician review; non-clinicians denied", () => {
  let s = intake();
  assert.equal(s.job, "queued");
  s = act(s, "coordinator", { type: "worker-start" });
  s = act(s, "coordinator", { type: "worker-complete", fail: true });
  s = ready(s);
  deny(s, "therapist", { type: "decide", outcome: "asd", reason: "Demo" });
  deny(s, "admin", { type: "decide", outcome: "asd", reason: "Demo" });
  s = diagnosed(s);
  assert.equal(s.decision, "asd");
});
test("FR10: referral or discharge cannot create plan", () => {
  for (const outcome of ["refer", "discharge"]) {
    let s = act(ready(), "clinician", {
      type: "decide",
      outcome,
      reason: "Fictional route",
    });
    deny(s, "clinician", {
      type: "draft-plan",
      libraryId: "DEMO-LIB-01",
      reason: "Demo",
    });
  }
});
test("FR09: unsupported source is rejected", () => {
  let s = intake();
  assert.equal(s.job, "queued");
  s = act(s, "coordinator", { type: "worker-start" });
  s = act(s, "coordinator", { type: "worker-complete" });
  s = act(finish(s), "coordinator", { type: "book", slot: slots[0] });
  s.evidence[0].sourceId = "";
  deny(s, "clinician", { type: "review", note: "Demo" });
});
test("FR11/12: restricted library, unapproved drafts hidden, role and stale version checks", () => {
  let s = diagnosed();
  deny(s, "clinician", {
    type: "draft-plan",
    libraryId: "NOT-APPROVED",
    reason: "Demo",
  });
  s = draft(s);
  assert.equal(currentPlan(s), null);
  deny(s, "guardian", {
    type: "approve-plan",
    draftId: s.draft.draftId,
    version: 1,
  });
  deny(s, "clinician", {
    type: "approve-plan",
    draftId: s.draft.draftId,
    version: 2,
  });
  s = act(s, "clinician", {
    type: "reject-plan",
    reason: "Fictional correction",
  });
  assert.equal(currentPlan(s), null);
  s = approved(draft(s));
  assert.equal(currentPlan(s).version, 1);
});
test("FR13–15: activity, session, review and versioned plan change", () => {
  let s = draft();
  deny(s, "patient", { type: "log", text: "Demo activity" });
  s = approved(s);
  deny(s, "clinician", {
    type: "draft-plan",
    libraryId: "DEMO-LIB-02",
    reason: "Too early",
  });
  s = act(s, "patient", { type: "log", text: "Fictional activity completed" });
  s = act(s, "therapist", { type: "log", text: "Fictional session" });
  s = act(s, "therapist", {
    type: "review-trend",
    note: "Fictional trend and exception review",
  });
  s = act(s, "clinician", {
    type: "draft-plan",
    libraryId: "DEMO-LIB-02",
    reason: "Fictional revision",
  });
  assert.equal(currentPlan(s).version, 1);
  s = act(s, "clinician", {
    type: "approve-plan",
    draftId: s.draft.draftId,
    version: 2,
  });
  assert.equal(currentPlan(s).version, 2);
  assert.deepEqual(
    s.plans.map((p) => p.version),
    [1, 2],
  );
  assert.equal(s.observations[0].version, 1);
});
test("FR16: event history append-only through service; withdrawal hides approved plan", () => {
  let s = approved();
  const before = structuredClone(s.audit);
  s = act(s, "guardian", { type: "consent", scope: "care", value: false });
  assert.deepEqual(s.audit.slice(0, -1), before);
  assert.equal(currentPlan(s), null);
  assert.ok(s.audit.every((x) => x.actor && x.at && x.source && x.approval));
  deny(s, "therapist", { type: "assign", assigned: false });
});
test("Conflict requires clarification and invalidates the previous brief", () => {
  let s = intake();
  s.intake.conflict = true;
  s.submitted = false;
  s = act(s, "guardian", { type: "submit-intake" });
  deny(s, "coordinator", { type: "book", slot: "Tue" });
  s = act(s, "coordinator", {
    type: "request-info",
    reason: "Clarify conflicting reports",
  });
  s = act(s, "guardian", {
    type: "resolve-info",
    response: "Activity completed at home only",
  });
  assert.equal(s.gap, false);
  assert.equal(s.job, "queued");
});
test("Assignment, reminder and consent withdrawal limit task access", () => {
  let s = approved();
  deny(s, "patient", { type: "remind" });
  s = act(s, "coordinator", { type: "remind" });
  assert.ok(s.reminder);
  s = act(s, "guardian", { type: "consent", scope: "care", value: false });
  deny(s, "patient", { type: "log", text: "hidden" });
  deny(s, "coordinator", { type: "remind" });
});
test("A new observation invalidates review for a pending revision", () => {
  let s = approved();
  s = act(s, "therapist", { type: "log", text: "Session" });
  s = act(s, "therapist", { type: "review-trend", note: "Progress" });
  s = draft(s);
  s = act(s, "guardian", { type: "log", text: "Updated observation" });
  deny(s, "clinician", {
    type: "approve-plan",
    draftId: s.draft.draftId,
    version: 2,
  });
});

test("One reply cannot clear two problems", () => {
  let s = intake({ gaps: true });
  s.intake.conflict = true;
  s = act(s, "coordinator", { type: "request-info", reason: "Report" });
  deny(s, "guardian", { type: "resolve-info", response: "ok" });
  s = act(s, "guardian", { type: "resolve-info", response: "DEMO-REPORT-03" });
  assert.ok(s.gap && s.intake.conflict && !s.intake.gaps);
  deny(finish(s), "coordinator", { type: "book", slot: slots[0] });
  s = act(s, "coordinator", { type: "request-info", reason: "Explain" });
  deny(s, "guardian", { type: "resolve-info", response: "ok" });
  s = act(s, "guardian", {
    type: "resolve-info",
    response: "Activity completed at home only",
  });
  assert.ok(!s.gap);
});
test("Worker success and failure are distinguishable", () => {
  const s = intake();
  assert.notEqual(
    finish(s).audit.at(-1).action,
    finish(s, true).audit.at(-1).action,
  );
});
test("Appointments require an offered slot", () =>
  deny(finish(intake()), "coordinator", { type: "book", slot: "abc" }));
test("A replacement draft invalidates previous approval even for same version", () => {
  let s = draft();
  let draftId = s.draft.draftId;
  s = draft(act(s, "clinician", { type: "reject-plan", reason: "Revise" }));
  deny(s, "clinician", { type: "approve-plan", draftId, version: 1 });
  assert.equal(approved(s).plans[0].approver, "Demo clinician D01");
});
test("Count today's records at midnight Pakistan time", () => {
  let s = approved();
  s = act(s, "guardian", { type: "log", text: "Test" });
  s.observations[0].at = "2027-01-02T18:59:50Z";
  assert.equal(homeToday(s, "2027-01-02T18:59:59Z"), 1);
  assert.equal(homeToday(s, "2027-01-02T19:00:00Z"), 0);
});
test("Only clinician can label a finding and every label is required", () => {
  let s = act(finish(intake()), "coordinator", {
    type: "book",
    slot: slots[0],
  });
  const c = {
    type: "finding",
    job: s.jobNumber,
    id: s.evidence[0].id,
    result: "edit",
    text: "Change",
    reason: "",
  };
  deny(s, "clinician", c);
  deny(s, "guardian", { ...c, reason: "test" });
  s = label(s, s.evidence[0], "edit", "Change", "Clarified");
  s = label(s, s.evidence[1], "reject", "", "Unverified");
  deny(s, "clinician", { type: "review", note: "Missing one label" });
  s = label(s, s.evidence[2]);
  assert.equal(s.feedback[0].original, s.intake.history);
  assert.equal(s.feedback[1].text, "");
  s = act(s, "clinician", { type: "review", note: "Complete" });
  assert.equal(s.reviewed, true);
  s = label(s, s.evidence[0]);
  assert.equal(s.reviewed, false);
});

test("Reject forged evidence and permit explicit manual review", () => {
  let s = intake();

  s = act(s, "coordinator", { type: "worker-start" });
  s = act(s, "coordinator", { type: "worker-complete" });
  s = act(s, "coordinator", { type: "book", slot: slots[0] });
  s.evidence[0].quote = "Invented statement";
  s.evidence[0].statement = "Invented statement";
  deny(s, "clinician", { type: "review", note: "Demo" });
  s = act(s, "clinician", {
    type: "review",
    manual: true,
    note: "Verified original intake manually",
  });
  assert.equal(s.reviewed, true);
});
test("Stale worker completion cannot process replacement job", () => {
  let s = intake();

  const oldId = s.jobNumber;
  s = act(s, "coordinator", { type: "worker-start" });
  s = act(s, "admin", { type: "assign", assigned: false });
  assert.equal(s.job, "cancelled");
  s = act(s, "admin", { type: "assign", assigned: true });
  s = act(s, "coordinator", { type: "queue" });
  s = act(s, "coordinator", { type: "worker-start" });
  deny(s, "coordinator", { type: "worker-complete", job: oldId });
  s = act(s, "coordinator", { type: "worker-complete" });
  assert.equal(s.job, "ready");
});
test("Appointment cancellation invalidates assessment review; coordinator can rebook", () => {
  let s = ready();
  deny(s, "therapist", { type: "cancel-booking", reason: "Demo" });
  s = act(s, "coordinator", { type: "cancel-booking", reason: "Demo change" });
  assert.equal(s.appointment, "");
  deny(s, "clinician", {
    type: "decide",
    outcome: "asd",
    reason: "Stale review",
  });
  s = ready(s);
  assert.equal(s.reviewed, true);
});
test("Repeat trend review cannot revalidate a stale draft", () => {
  let s = approved();
  s = act(s, "therapist", { type: "log", text: "Session" });
  s = act(s, "therapist", { type: "review-trend", note: "Progress" });
  s = draft(s);
  s = act(s, "guardian", { type: "log", text: "New home note" });
  s = act(s, "therapist", { type: "review-trend", note: "Updated progress" });
  deny(s, "clinician", {
    type: "approve-plan",
    version: 2,
    draftId: s.draft.draftId,
  });
});
test("Plan approval rejects altered library content", () => {
  const s = draft();
  s.draft.goal = "Unsupported goal";
  deny(s, "clinician", {
    type: "approve-plan",
    version: 1,
    draftId: s.draft.draftId,
  });
});
test("A shortened source cannot remove a negation", () => {
  let s = ready();
  const e = s.evidence[1];
  e.quote = e.statement = e.quote.slice(3);
  deny(s, "clinician", { type: "review", note: "Missing negation" });
});

import {
  parseReport,
  sampleReport,
  teams,
  helpText,
  library,
} from "../lib/demo.ts";
test("FR03 structured TXT content sets intake flags and preserves negation", () => {
  const d = parseReport(sampleReport.replace("Urgent: no", "Urgent: yes"));
  assert.equal(d.urgent, true);
  assert.equal(d.concerns, demoIntake.concerns);
  assert.throws(() => parseReport(sampleReport.slice(8)));
  assert.throws(() =>
    parseReport(sampleReport.replace("Conflict: no", "Conflict: unknown")),
  );
});
test("FR16 individual staffing preserves other roles and locks removed clinician", () => {
  let s = ready();
  const cmd = { type: "member", role: "clinician", name: "" };
  deny(s, "coordinator", cmd);
  deny(s, "admin", { ...cmd, name: "Unknown" });
  s = act(s, "admin", cmd);
  deny(s, "clinician", { type: "review", note: "Denied" });
  s = act(s, "coordinator", { type: "book", slot: slots[1] });
  s = act(s, "admin", { ...cmd, name: teams.clinician[1] });
  s = act(s, "clinician", {
    type: "review",
    manual: true,
    note: "Read original record",
  });
  s = approved(draft(diagnosed(s)));
  assert.equal(s.plans[0].approver, teams.clinician[1]);
  assert.equal(s.audit.at(-1).identity, teams.clinician[1]);
});
test("FR03 coordinator removal cancels a pending job and replacement restarts it", () => {
  let s = intake();
  const job = s.jobNumber;
  s = act(s, "admin", { type: "member", role: "coordinator", name: "" });
  assert.equal(s.job, "cancelled");
  s = act(s, "admin", {
    type: "member",
    role: "coordinator",
    name: teams.coordinator[1],
  });
  assert.equal(s.job, "queued");
  assert.ok(s.jobNumber > job);
  deny(s, "coordinator", { type: "worker-start", job });
});
test("FR11 every example option retains its source after approval", () => {
  for (const l of library) {
    let s = act(diagnosed(), "clinician", {
      type: "draft-plan",
      libraryId: l.id,
      reason: "Example",
    });
    assert.equal(currentPlan(approved(s)).libraryRef, l.id);
  }
});
test("FR13 asking for help preserves the reminder and never counts as completion", () => {
  let s = act(approved(), "coordinator", { type: "remind" });
  s = act(s, "patient", { type: "log", text: helpText });
  assert.ok(s.reminder);
  assert.equal(homeToday(s), 0);
});
test("FR15 clinician reassignment invalidates the draft", () => {
  let s = draft();
  const id = s.draft.draftId;
  s = act(s, "admin", {
    type: "member",
    role: "clinician",
    name: teams.clinician[1],
  });
  deny(s, "clinician", { type: "approve-plan", draftId: id, version: 1 });
});
