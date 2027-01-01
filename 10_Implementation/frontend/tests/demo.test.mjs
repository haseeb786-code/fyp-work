import { test } from "node:test";
import assert from "node:assert/strict";
import {
  dispatch,
  initialState,
  demoIntake,
  currentPlan,
} from "../lib/demo.ts";

function act(s, actor, command) {
  if (["worker-start","worker-complete"].includes(command.type) && !("jobId" in command)) command = {...command, jobId:s.jobId};
  if (command.type === "approve-plan" && !("draftId" in command)) command = {...command, draftId:s.draft?.id};
  const r = dispatch(s, actor, command);
  assert.equal(r.ok, true, r.message);
  return r.state;
}
function deny(s, actor, command) {
  if (["worker-start","worker-complete"].includes(command.type) && !("jobId" in command)) command = {...command, jobId:s.jobId};
  if (command.type === "approve-plan" && !("draftId" in command)) command = {...command, draftId:s.draft?.id};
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
function ready(s = intake()) {
  s = act(s, "coordinator", { type: "book", slot: "Demo 10:00" });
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
  return act(s, "clinician", { type: "approve-plan", version: 1 });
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
  s = act(s, "coordinator", { type: "queue" });
  s = act(s, "coordinator", { type: "worker-start" });
  s = act(s, "coordinator", { type: "worker-complete" });
  assert.equal(s.job, "ready");
  assert.equal(s.evidence.length, 3);
  assert.equal(s.evidence[1].status, "absent");
  assert.ok(s.evidence.every((e) => e.quote && e.sourceId));
  assert.equal(s.decision, "pending");
  assert.equal(s.plans.length, 0);
});
test("FR02/03: withdrawal cancels processing; unassigned staff denied", () => {
  let s = intake();
  s = act(s, "coordinator", { type: "queue" });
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
  deny(s, "coordinator", { type: "book", slot: "Demo" });
  deny(s, "coordinator", { type: "urgent-review", reason: "Action" });
  s = act(s, "clinician", {
    type: "urgent-review",
    reason: "Fictional action",
  });
  deny(s, "coordinator", { type: "book", slot: "Demo" });
  s = act(s, "coordinator", {
    type: "request-info",
    reason: "Missing synthetic report",
  });
  s = act(s, "guardian", { type: "resolve-info", response: "DEMO-REPORT-02" });
  s = act(s, "coordinator", { type: "book", slot: "Demo" });
  assert.equal(s.gap, false);
  assert.equal(s.urgentReviewed, true);
  assert.equal(s.appointment, "Demo");
});
test("FR09/10: failed NLP allows manual clinician review; non-clinicians denied", () => {
  let s = intake();
  s = act(s, "coordinator", { type: "queue" });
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
  s = act(s, "coordinator", { type: "queue" });
  s = act(s, "coordinator", { type: "worker-start" });
  s = act(s, "coordinator", { type: "worker-complete" });
  s = act(s, "coordinator", { type: "book", slot: "Demo" });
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
  deny(s, "guardian", { type: "approve-plan", version: 1 });
  deny(s, "clinician", { type: "approve-plan", version: 2 });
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
  s = act(s, "clinician", { type: "approve-plan", version: 2 });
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
  assert.equal(s.job, "idle");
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
  deny(s, "clinician", { type: "approve-plan", version: 2 });
});

test("Replaced draft cannot be approved using old draft identity", () => {
  let s = draft();
  const oldId = s.draft.id;
  s = act(s,"clinician",{type:"reject-plan",reason:"Demo correction"});
  s = draft(s);
  assert.equal(s.draft.version,1);
  assert.notEqual(s.draft.id,oldId);
  deny(s,"clinician",{type:"approve-plan",version:1,draftId:oldId});
  s = approved(s);
  assert.equal(s.plans[0].version,1);
});
test("Reject forged evidence and permit explicit manual review", () => {
  let s = intake();
  s = act(s,"coordinator",{type:"queue"});
  s = act(s,"coordinator",{type:"worker-start"});
  s = act(s,"coordinator",{type:"worker-complete"});
  s = act(s,"coordinator",{type:"book",slot:"Demo"});
  s.evidence[0].quote = "Invented statement";
  s.evidence[0].statement = "Invented statement";
  deny(s,"clinician",{type:"review",note:"Demo"});
  s = act(s,"clinician",{type:"review",manual:true,note:"Verified original intake manually"});
  assert.equal(s.reviewed,true);
});
test("Stale worker completion cannot process replacement job", () => {
  let s = intake();
  s = act(s,"coordinator",{type:"queue",mode:"automatic"});
  const oldId=s.jobId;
  s = act(s,"coordinator",{type:"worker-start"});
  s = act(s,"admin",{type:"assign",assigned:false});
  assert.equal(s.job,"cancelled");
  s = act(s,"admin",{type:"assign",assigned:true});
  s = act(s,"coordinator",{type:"queue"});
  s = act(s,"coordinator",{type:"worker-start"});
  deny(s,"coordinator",{type:"worker-complete",jobId:oldId});
  s = act(s,"coordinator",{type:"worker-complete"});
  assert.equal(s.job,"ready");
});
test("Appointment cancellation invalidates assessment review; coordinator can rebook", () => {
  let s=ready();
  deny(s,"therapist",{type:"cancel-booking",reason:"Demo"});
  s=act(s,"coordinator",{type:"cancel-booking",reason:"Demo change"});
  assert.equal(s.appointment,"");
  deny(s,"clinician",{type:"decide",outcome:"asd",reason:"Stale review"});
  s=ready(s);
  assert.equal(s.reviewed,true);
});
test("Repeat trend review cannot revalidate a stale draft", () => {
  let s=approved();
  s=act(s,"therapist",{type:"log",text:"Session"});
  s=act(s,"therapist",{type:"review-trend",note:"Progress"});
  s=draft(s);
  s=act(s,"guardian",{type:"log",text:"New home note"});
  s=act(s,"therapist",{type:"review-trend",note:"Updated progress"});
  deny(s,"clinician",{type:"approve-plan",version:2});
});
test("Plan approval rejects altered library content", () => {
  const s=draft();
  s.draft.goal="Unsupported goal";
  deny(s,"clinician",{type:"approve-plan",version:1});
});
