/**
 * Deterministic Tier-2 facade / simulated Tier-3 worker and Tier-4 store.
 * ONLY synthetic demo data. Client-side role checks do not constitute security.
 */
export type Role =
  "guardian" | "patient" | "coordinator" | "clinician" | "therapist" | "admin";
export const roles: Record<Role, string> = {
  guardian: "Parent / caregiver",
  patient: "Patient",
  coordinator: "Clinical coordinator",
  clinician: "Clinician",
  therapist: "Therapist / counselor",
  admin: "Administrator",
};
export type Scope = "care" | "media" | "research";
type Decision = "pending" | "asd" | "refer" | "discharge";
type Job = "idle" | "queued" | "processing" | "ready" | "failed" | "cancelled";
type Observation = {
  id: string;
  actor: Role;
  text: string;
  version: number;
  at: string;
};
type Plan = {
  observationCount: number;
  reviewId: number;
  draftId: string;
  version: number;
  goal: string;
  activity: string;
  libraryRef: string;
  approvedAt: string;
  approver: string;
  reason: string;
};
type Draft = Omit<Plan, "approvedAt" | "approver">;
type Evidence = {
  id: string;
  statement: string;
  sourceId: string;
  quote: string;
  status: "reported" | "absent" | "unknown";
  tag: string;
};
export type Feedback = {
  job: string;
  finding: string;
  original: string;
  quote: string;
  result: "accept" | "edit" | "reject";
  text: string;
  reason: string;
  by: string;
  at: string;
};
export type Audit = {
  detail: string;
  identity: string;
  id: number;
  at: string;
  actor: Role | "mock-worker";
  action: string;
  episode: string;
  version: number;
  source: string;
  approval: string;
};
export type Intake = {
  conflict?: boolean;
  setting?: string;
  support?: string;
  history: string;
  concerns: string;
  reports: string;
  medicines: string;
  allergies: string;
  questionnaire: string;
  urgent: boolean;
  gaps: boolean;
};
export type DemoState = {
  episode: string;
  jobNumber: number;
  feedback: Feedback[];
  draftNumber: number;
  reminder?: string;
  signedDecision?: { actor: string; at: string; reason: string };
  reviewId?: number;
  reviewNote?: string;
  correction?: string;
  schema: 1;
  child: string;
  relationship: string;
  linked: boolean;
  staffAssigned: boolean;
  consent: Record<Scope, boolean>;
  intake: Intake;
  submitted: boolean;
  job: Job;
  candidates: Evidence[];
  evidence: Evidence[];
  gap: boolean;
  urgent: boolean;
  urgentReviewed: boolean;
  request: string;
  appointment: string;
  reviewed: boolean;
  assessment: string;
  decision: Decision;
  draft: Draft | null;
  plans: Plan[];
  observations: Observation[];
  trendReviewed: boolean;
  preference: string;
  audit: Audit[];
};
export const demoIntake: Intake = {
  setting: "Home",
  support: "With a caregiver",
  history: "Sami started using picture cards at home last week.",
  concerns: "No toe walking or hand flapping.",
  reports: "Synthetic report DEMO-REPORT-01",
  medicines: "Not recorded in demo",
  allergies: "Not recorded in demo",
  questionnaire: "Illustrative intake completed",
  urgent: false,
  gaps: true,
};
export const library = [
  {
    id: "DEMO-LIB-01",
    title: "Choose a favourite picture",
    goal: "Record one picture choice at home.",
  },
  {
    id: "DEMO-LIB-02",
    title: "Share a picture choice",
    goal: "Log a shared choice at home and in the next session.",
  },
];
export const slots = [
  "2027-01-05 10:00 PKT (demo)",
  "2027-01-05 11:30 PKT (demo)",
  "2027-01-06 14:00 PKT (demo)",
];
export function initialState(episode = "DEMO-EP-001"): DemoState {
  return {
    episode,
    feedback: [],
    jobNumber: 0,
    draftNumber: 0,
    schema: 1,
    child: "Sami (fictional)",
    relationship: "",
    linked: false,
    staffAssigned: true,
    consent: { care: false, media: false, research: false },
    intake: {
      history: "",
      concerns: "",
      reports: "",
      medicines: "",
      allergies: "",
      questionnaire: "",
      urgent: false,
      gaps: false,
    },
    submitted: false,
    job: "idle",
    candidates: [],
    evidence: [],
    gap: false,
    urgent: false,
    urgentReviewed: false,
    request: "",
    appointment: "",
    reviewed: false,
    assessment: "",
    decision: "pending",
    draft: null,
    plans: [],
    observations: [],
    trendReviewed: false,
    preference: "",
    audit: [],
  };
}
export type Command =
  | { type: "register"; child: string; relationship: string; verified: boolean }
  | { type: "consent"; scope: Scope; value: boolean }
  | { type: "save-intake"; value: Intake }
  | { type: "submit-intake" }
  | { type: "queue" }
  | { type: "worker-start"; job: number }
  | { type: "worker-complete"; job: number; fail?: boolean }
  | { type: "urgent-review"; reason: string }
  | { type: "request-info"; reason: string }
  | { type: "resolve-info"; response: string }
  | { type: "book"; slot: string }
  | {
      type: "finding";
      id: string;
      job: number;
      result: Feedback["result"];
      text: string;
      reason: string;
    }
  | { type: "cancel-booking"; reason: string }
  | { type: "review"; manual?: boolean; note: string }
  | { type: "decide"; outcome: Exclude<Decision, "pending">; reason: string }
  | { type: "draft-plan"; libraryId: string; reason: string }
  | { type: "reject-plan"; reason: string }
  | { type: "approve-plan"; version: number; draftId: string }
  | { type: "log"; text: string }
  | { type: "review-trend"; note: string }
  | { type: "preference"; text: string }
  | { type: "remind" }
  | { type: "assign"; assigned: boolean };
export type Outcome =
  | { ok: true; state: DemoState; message: string }
  | { ok: false; state: DemoState; message: string };
export const pktDay = (date: string) =>
  new Date(Date.parse(date) + 5 * 3600000).toISOString().slice(0, 10);
export function homeToday(s: DemoState, at = new Date().toISOString()) {
  return s.observations.filter(
    (o) =>
      o.version === activeVersion(s) &&
      o.actor !== "therapist" &&
      pktDay(o.at) === pktDay(at),
  ).length;
}
export function sourceValid(s: DemoState, e: Evidence) {
  const key = e.sourceId.split(" / ")[1];
  const value =
    key === "history"
      ? s.intake.history
      : key === "concerns"
        ? s.intake.concerns
        : key === "report reference"
          ? s.intake.reports
          : "";
  return (
    !!value &&
    e.sourceId === "INTAKE-001 / " + key &&
    !!e.quote.trim() &&
    (key === "report reference"
      ? value === e.quote
      : (value.match(/[^.!?]+[.!?]*/g) ?? []).some(
          (line) => line.trim() === e.quote,
        )) &&
    e.statement === e.quote
  );
}
export const currentLabel = (s: DemoState, id: string) =>
  s.feedback.findLast(
    (f) => f.job === "JOB-" + s.jobNumber && f.finding === id,
  );
const now = () => new Date().toISOString();
const required = (v: string) => v.trim().length > 0;
const activeVersion = (s: DemoState) => s.plans.at(-1)?.version ?? 0;
export const currentPlan = (s: DemoState) =>
  s.linked && s.decision === "asd" && s.consent.care
    ? (s.plans.at(-1) ?? null)
    : null;
export function dispatch(
  previous: DemoState,
  actor: Role,
  cmd: Command,
): Outcome {
  const reject = (message: string): Outcome => ({
    ok: false,
    state: previous,
    message,
  });
  const s: DemoState = structuredClone(previous);
  let action: string = cmd.type;
  let source = s.episode;
  const authorized = (...r: Role[]) => r.includes(actor);
  const care = () => s.linked && s.consent.care;
  const assigned = () => s.staffAssigned && care();
  const staff = () =>
    assigned() && authorized("coordinator", "clinician", "therapist");
  let auditActor: Role | "mock-worker" = actor;
  switch (cmd.type) {
    case "register":
      if (
        !authorized("guardian") ||
        !required(cmd.child) ||
        !required(cmd.relationship) ||
        !cmd.verified ||
        s.linked
      )
        return reject(
          "A new verified guardian link and relationship are required.",
        );
      s.child = cmd.child.trim();
      s.relationship = cmd.relationship;
      s.linked = true;
      break;
    case "consent":
      if (!authorized("guardian") || !s.linked)
        return reject("Verified guardian required.");
      s.consent[cmd.scope] = cmd.value;
      if (cmd.scope === "care" && !cmd.value) {
        s.reviewed = false;
        s.reminder = "";
        s.reviewNote = "";
        s.draft = null;
        s.trendReviewed = false;
      }
      if (
        cmd.scope === "care" &&
        !cmd.value &&
        ["queued", "processing"].includes(s.job)
      )
        s.job = "cancelled";
      action = cmd.scope + " consent " + (cmd.value ? "granted" : "withdrawn");
      source = "CONSENT-" + cmd.scope;
      break;
    case "save-intake":
      if (!authorized("guardian") || !care() || s.submitted)
        return reject("Consent and an unsubmitted intake are required.");
      s.intake = structuredClone(cmd.value);
      action = "Intake draft saved";
      break;
    case "submit-intake":
      if (!authorized("guardian") || !care() || s.submitted)
        return reject("Active consent and an unsubmitted intake are required.");
      if (
        ![
          s.intake.history,
          s.intake.concerns,
          s.intake.reports,
          s.intake.medicines,
          s.intake.allergies,
          s.intake.questionnaire,
        ].every(required) ||
        !s.intake.setting?.trim() ||
        !s.intake.support?.trim()
      )
        return reject(
          "Complete the history, concerns, report reference, medicines, allergies and demo questionnaire.",
        );
      s.submitted = true;
      s.gap = !!(s.intake.gaps || s.intake.conflict);
      s.urgent = s.intake.urgent;
      source = "INTAKE-001";
      break;
    case "queue":
      if (
        !authorized("coordinator", "clinician") ||
        !assigned() ||
        !s.submitted ||
        s.decision !== "pending" ||
        ["queued", "processing", "ready"].includes(s.job)
      )
        return reject(
          "Active consent, submitted intake and assigned staff are required; no duplicate jobs.",
        );
      s.jobNumber++;
      s.job = "queued";
      s.reviewed = false;
      source = "JOB-" + s.jobNumber;
      break;
    case "worker-start":
      if (
        !authorized("coordinator", "clinician") ||
        !assigned() ||
        s.decision !== "pending" ||
        cmd.job !== s.jobNumber ||
        s.job !== "queued"
      )
        return reject("Queued job and active consent required.");
      s.job = "processing";
      auditActor = "mock-worker";
      source = "JOB-" + s.jobNumber;
      break;
    case "worker-complete":
      if (
        !authorized("coordinator", "clinician") ||
        !assigned() ||
        s.decision !== "pending" ||
        cmd.job !== s.jobNumber ||
        s.job !== "processing"
      )
        return reject("Job is not processing or consent is unavailable.");
      s.job = cmd.fail ? "failed" : "ready";
      action = cmd.fail
        ? "Worker failed, manual review available"
        : "Worker succeeded";
      auditActor = "mock-worker";
      source = "JOB-" + s.jobNumber;
      if (!cmd.fail) {
        // No inference: re-use exact input strings with explicit source references.
        s.evidence = [];
        for (const key of ["history", "concerns"] as const) {
          const sentences = s.intake[key].match(/[^.!?]+[.!?]*/g) ?? [];
          for (const sentence of sentences) {
            const quote = sentence.trim();
            if (!quote) continue;
            s.evidence.push({
              id: "EV-" + (s.evidence.length + 1),
              statement: quote,
              sourceId: "INTAKE-001 / " + key,
              quote,
              status:
                quote === demoIntake.concerns
                  ? "absent"
                  : key === "history"
                    ? "reported"
                    : "unknown",
              tag:
                key === "history"
                  ? "Caregiver history"
                  : "Caregiver concern / context",
            });
          }
        }
        s.evidence.push({
          id: "EV-report",
          statement: s.intake.reports,
          sourceId: "INTAKE-001 / report reference",
          quote: s.intake.reports,
          status: "reported",
          tag: "Report reference (not content)",
        });
        s.candidates = s.evidence;
        if (!s.appointment) s.evidence = [];
      }
      break;
    case "urgent-review":
      if (
        !authorized("clinician") ||
        !assigned() ||
        !s.urgent ||
        s.urgentReviewed ||
        !required(cmd.reason)
      )
        return reject("Assigned clinician and documented action required.");
      s.urgentReviewed = true;
      action = "Urgent concern reviewed";
      s.correction = cmd.reason;
      break;
    case "request-info":
      if (
        !authorized("coordinator", "clinician") ||
        !assigned() ||
        !s.submitted ||
        s.decision !== "pending" ||
        !required(cmd.reason)
      )
        return reject(
          "Assigned staff, pending assessment and reason required.",
        );
      s.gap = true;
      s.request = cmd.reason;
      s.reviewed = false;
      s.appointment = "";
      s.evidence = [];
      break;
    case "resolve-info":
      if (
        !authorized("guardian") ||
        !care() ||
        !s.gap ||
        !s.request ||
        !required(cmd.response)
      )
        return reject(
          "A requested missing item and guardian response are required.",
        );
      if (s.intake.gaps) {
        if (
          !/^DEMO-REPORT-[0-9]{2,8}$/.test(cmd.response.trim()) ||
          s.intake.reports.includes(cmd.response.trim())
        )
          return reject(
            "Provide a new fictional reference such as DEMO-REPORT-02.",
          );
        s.intake.gaps = false;
      } else {
        if (
          cmd.response.trim().length < 12 ||
          cmd.response.trim().split(/\s+/).length < 3
        )
          return reject(
            "Explain the difference in at least three words and 12 characters.",
          );
        s.intake.conflict = false;
      }
      s.gap = !!s.intake.conflict;
      s.intake.reports += " | Response: " + cmd.response;
      s.request = "";
      s.job = "idle";
      s.evidence = [];
      s.candidates = [];
      s.reviewed = false;
      break;
    case "book":
      if (
        !authorized("coordinator") ||
        !assigned() ||
        !s.submitted ||
        s.decision !== "pending" ||
        s.gap ||
        (s.urgent && !s.urgentReviewed) ||
        !required(cmd.slot)
      )
        return reject(
          "Resolve missing items and urgent review before booking.",
        );
      if (!slots.includes(cmd.slot))
        return reject("Choose an available appointment.");
      if (["queued", "processing"].includes(s.job))
        return reject(
          "Wait for the intake check or use the failed-job fallback.",
        );
      s.reviewed = false;
      action = s.appointment ? "Assessment rescheduled" : "Assessment booked";
      source = "APPOINTMENT-001";
      s.appointment = cmd.slot;
      if (s.job === "ready") s.evidence = structuredClone(s.candidates);
      break;
    case "cancel-booking":
      if (
        !authorized("coordinator") ||
        !assigned() ||
        !s.appointment ||
        s.decision !== "pending" ||
        !required(cmd.reason)
      )
        return reject("Assigned coordinator and cancellation reason required.");
      s.appointment = "";
      s.evidence = [];
      s.reviewed = false;
      action = "Assessment cancelled: " + cmd.reason.trim();
      source = "APPOINTMENT-001";
      break;
    case "finding": {
      const e = s.evidence.find((x) => x.id === cmd.id);
      if (
        !authorized("clinician") ||
        !assigned() ||
        s.decision !== "pending" ||
        !s.appointment ||
        s.job !== "ready" ||
        s.jobNumber !== cmd.job ||
        !e ||
        !sourceValid(s, e) ||
        !["accept", "edit", "reject"].includes(cmd.result)
      )
        return reject(
          "A current, sourced finding and assigned clinician are required.",
        );
      if (cmd.result !== "accept" && !required(cmd.reason))
        return reject("Give a correction reason.");
      if (
        cmd.result === "edit" &&
        (!required(cmd.text) || cmd.text.trim() === e.statement)
      )
        return reject("Enter a revised finding.");
      source = "JOB-" + s.jobNumber + "/" + e.id;
      s.feedback.push({
        finding: e.id,
        job: "JOB-" + s.jobNumber,
        original: e.statement,
        quote: e.quote,
        result: cmd.result,
        text:
          cmd.result === "accept"
            ? e.statement
            : cmd.result === "edit"
              ? cmd.text.trim()
              : "",
        reason: cmd.reason,
        by: "Demo clinician D01",
        at: now(),
      });
      s.reviewed = false;
      action = "Finding " + cmd.result + " recorded";
      break;
    }
    case "review":
      if (
        !authorized("clinician") ||
        !assigned() ||
        !s.appointment ||
        s.gap ||
        (s.urgent && !s.urgentReviewed) ||
        !required(cmd.note) ||
        s.decision !== "pending" ||
        ["queued", "processing"].includes(s.job)
      )
        return reject(
          "Booked, complete case and clinician assessment note required. Finish or fail pending NLP first.",
        );
      if (
        !cmd.manual &&
        s.job === "ready" &&
        (!s.evidence.length || s.evidence.some((e) => !sourceValid(s, e)))
      )
        return reject("Reject source-less evidence; use manual review.");
      if (
        !cmd.manual &&
        s.job === "ready" &&
        s.evidence.some((e) => !currentLabel(s, e.id))
      )
        return reject("Accept, edit or reject every finding before review.");
      if (!["ready", "failed"].includes(s.job))
        return reject("Complete the simulated job first.");
      s.reviewed = true;
      s.assessment = cmd.note;
      s.correction = cmd.note;
      action = "Clinician evidence/assessment review";
      source =
        !cmd.manual && s.job === "ready"
          ? "JOB-" + s.jobNumber
          : "INTAKE-001 (manual review)";
      break;
    case "decide":
      if (
        !authorized("clinician") ||
        !assigned() ||
        !s.reviewed ||
        s.gap ||
        s.decision !== "pending" ||
        !required(cmd.reason)
      )
        return reject(
          "Only the assigned clinician can sign a reviewed, complete assessment.",
        );
      s.decision = cmd.outcome;
      s.signedDecision = {
        actor: "Demo clinician D01",
        at: now(),
        reason: cmd.reason.trim(),
      };
      s.assessment += " | Signed decision reason: " + cmd.reason;
      action = "Clinician signed demo outcome: " + cmd.outcome;
      source = "ASSESSMENT-001";
      break;
    case "draft-plan": {
      if (
        !authorized("clinician") ||
        !assigned() ||
        s.decision !== "asd" ||
        s.draft ||
        !required(cmd.reason)
      )
        return reject(
          "Signed ASD demo outcome, named clinician and reason required.",
        );
      if (s.plans.length && !s.trendReviewed)
        return reject("Therapist review is required before a revision.");
      const item = library.find((x) => x.id === cmd.libraryId);
      if (!item) return reject("Option must come from the example library.");
      s.draft = {
        reviewId: s.reviewId ?? 0,
        observationCount: s.observations.length,
        draftId: s.episode + "-D" + ++s.draftNumber,
        version: activeVersion(s) + 1,
        goal: item.goal,
        activity: item.title,
        libraryRef: item.id,
        reason: cmd.reason,
      };
      source = item.id;
      action = "Simulated draft prepared; awaiting clinician approval";
      auditActor = "mock-worker";
      break;
    }
    case "reject-plan":
      if (
        !authorized("clinician") ||
        !assigned() ||
        !s.draft ||
        !required(cmd.reason)
      )
        return reject("Clinician and rejection reason required.");
      source = s.draft.libraryRef;
      s.draft = null;
      action = "Clinician rejected draft";
      s.correction = cmd.reason;
      break;
    case "approve-plan":
      if (
        !authorized("clinician") ||
        !assigned() ||
        !s.draft ||
        (s.plans.length && !s.trendReviewed) ||
        s.draft.observationCount !== s.observations.length ||
        s.draft.reviewId !== (s.reviewId ?? 0) ||
        s.draft.draftId !== cmd.draftId ||
        s.draft.version !== cmd.version ||
        s.decision !== "asd" ||
        !library.some(
          (x) =>
            x.id === s.draft?.libraryRef &&
            x.title === s.draft.activity &&
            x.goal === s.draft.goal,
        )
      )
        return reject(
          "Authorized clinician must approve the exact existing draft version.",
        );
      source = s.draft.libraryRef;
      s.reminder = "";
      s.reviewNote = "";
      s.plans.push({
        ...s.draft,
        approvedAt: now(),
        approver: "Demo clinician D01",
      });
      s.draft = null;
      s.trendReviewed = false;
      action = "Clinician approved plan v" + cmd.version;
      break;
    case "log":
      if (
        !authorized("guardian", "patient", "therapist") ||
        !care() ||
        (actor === "therapist" && !staff()) ||
        !currentPlan(s) ||
        !required(cmd.text)
      )
        return reject(
          "Active approved care plan and observation text required.",
        );
      if (actor !== "therapist") s.reminder = "";
      s.observations.push({
        id: "OBS-" + (s.observations.length + 1),
        actor,
        text: cmd.text,
        version: activeVersion(s),
        at: now(),
      });
      source = s.observations.at(-1)!.id;
      action = "Observation recorded";
      s.trendReviewed = false;
      break;
    case "review-trend":
      if (
        !authorized("therapist") ||
        !assigned() ||
        !currentPlan(s) ||
        !s.observations.some(
          (x) => x.actor === "therapist" && x.version === activeVersion(s),
        ) ||
        !required(cmd.note)
      )
        return reject(
          "Current-plan therapist session and review note required.",
        );
      s.reviewId = s.audit.length + 1;
      s.reviewNote = cmd.note;
      s.trendReviewed = true;
      action = "Therapist reviewed progress";
      source = "OBSERVATIONS v" + activeVersion(s);
      break;
    case "preference":
      if (!authorized("patient") || !care() || !required(cmd.text))
        return reject("Linked patient with active consent required.");
      s.preference = cmd.text;
      break;
    case "remind":
      if (!authorized("coordinator") || !assigned() || !currentPlan(s))
        return reject("An approved plan is required.");
      s.reminder =
        "Your activity for plan v" + activeVersion(s) + " is due today.";
      source = "TASK-" + activeVersion(s);
      action = "Sent in-app reminder";
      break;
    case "assign":
      if (!authorized("admin"))
        return reject(
          "Only the administrator can update demo staff assignments.",
        );
      s.staffAssigned = cmd.assigned;
      if (!cmd.assigned) {
        if (["queued", "processing"].includes(s.job)) s.job = "cancelled";
        s.reviewed = false;
        s.trendReviewed = false;
        s.draft = null;
      }
      action = "Staff assignment " + (cmd.assigned ? "enabled" : "disabled");
      break;
    default:
      return reject("Unknown action.");
  }
  // Never allow model / worker to publish a diagnosis or plan.
  if (
    auditActor === "mock-worker" &&
    (s.decision !== previous.decision ||
      s.plans.length !== previous.plans.length)
  )
    return reject("Clinical authority required.");
  const identity =
    auditActor === "clinician"
      ? "Demo clinician D01"
      : auditActor === "mock-worker"
        ? "Worker W01"
        : roles[auditActor] + " 01";
  const detail =
    cmd.type === "book"
      ? cmd.slot
      : cmd.type === "approve-plan"
        ? cmd.draftId
        : cmd.type === "reject-plan"
          ? previous.draft?.draftId || ""
          : cmd.type === "draft-plan"
            ? s.draft!.draftId
            : cmd.type === "resolve-info"
              ? s.gap
                ? "Clarification pending"
                : "Request answered"
              : cmd.type === "worker-complete"
                ? s.job
                : cmd.type === "request-info"
                  ? "Information requested"
                  : cmd.type === "consent"
                    ? cmd.scope
                    : "";
  s.audit.push({
    identity,
    detail,
    id: s.audit.length + 1,
    at: now(),
    actor: auditActor,
    action,
    episode: s.episode,
    version: previous.draft?.version ?? s.draft?.version ?? activeVersion(s),
    source,
    approval:
      cmd.type === "reject-plan"
        ? "rejected draft"
        : s.draft
          ? "draft"
          : s.plans.length
            ? "approved version " + activeVersion(s)
            : s.decision,
  });
  if (
    (cmd.type === "submit-intake" ||
      cmd.type === "resolve-info" ||
      (cmd.type === "consent" &&
        cmd.scope === "care" &&
        cmd.value &&
        s.job === "cancelled")) &&
    s.staffAssigned
  ) {
    const queued = dispatch(s, "coordinator", { type: "queue" });
    if (queued.ok) {
      queued.state.audit.at(-1)!.identity = "App service";
      queued.state.audit.at(-1)!.actor = "mock-worker";
      return { ...queued, message: "Intake check queued" };
    }
  }
  return { ok: true, state: s, message: action };
}
