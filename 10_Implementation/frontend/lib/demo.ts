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
  version: number;
  goal: string;
  activity: string;
  libraryRef: string;
  approvedAt: string;
  approver: string;
  reason: string;
};
type Draft = Omit<Plan, "approvedAt" | "approver"> & { id: string; observationCount: number; reviewId: number };
type Evidence = {
  id: string;
  statement: string;
  sourceId: string;
  quote: string;
  status: "reported" | "absent" | "unknown";
  tag: string;
};
export type Audit = {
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
  reminder?: string;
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
  jobId?: string;
  jobMode?: "automatic" | "manual";
  signedDecision?: { actor: string; at: string; reason: string };
  reviewId?: number;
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
export function initialState(): DemoState {
  return {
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
  | { type: "queue"; mode?: "automatic" | "manual" }
  | { type: "worker-start"; jobId: string }
  | { type: "worker-complete"; jobId: string; fail?: boolean }
  | { type: "urgent-review"; reason: string }
  | { type: "request-info"; reason: string }
  | { type: "resolve-info"; response: string }
  | { type: "book"; slot: string }
  | { type: "cancel-booking"; reason: string }
  | { type: "review"; note: string; manual?: boolean }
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
const now = () => new Date().toISOString();
const required = (v: string) => v.trim().length > 0;
export const sourceMatches = (s: DemoState, e: Evidence) => {
  const sources: Record<string, string> = { "INTAKE-001 / history": s.intake.history, "INTAKE-001 / concerns": s.intake.concerns, "INTAKE-001 / report reference": s.intake.reports };
  return required(e.quote) && sources[e.sourceId] === e.quote && e.statement === e.quote;
};
const activeVersion = (s: DemoState) => s.plans.at(-1)?.version ?? 0;
export const currentPlan = (s: DemoState) =>
  s.linked && s.consent.care && s.decision === "asd" ? (s.plans.at(-1) ?? null) : null;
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
  let source = "DEMO-EP-001";
  let eventVersion: number | undefined;
  let eventApproval: string | undefined;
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
        s.draft = null;
        s.trendReviewed = false;
        s.reminder = "";
        s.reviewNote = "";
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
        ].every(required)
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
      s.job = "queued";
      s.jobId = "JOB-" + (s.audit.length + 1);
      s.jobMode = cmd.mode ?? "manual";
      s.evidence = [];
      s.reviewed = false;
      source = s.jobId;
      break;
    case "worker-start":
      if (
        !authorized("coordinator", "clinician") ||
        !assigned() ||
        s.decision !== "pending" ||
        s.job !== "queued" || !s.jobId || cmd.jobId !== s.jobId
      )
        return reject("Queued job and active consent required.");
      s.job = "processing";
      auditActor = "mock-worker";
      source = s.jobId!;
      break;
    case "worker-complete":
      if (
        !authorized("coordinator", "clinician") ||
        !assigned() ||
        s.decision !== "pending" ||
        s.job !== "processing" || !s.jobId || cmd.jobId !== s.jobId
      )
        return reject("Job is not processing or consent is unavailable.");
      s.job = cmd.fail ? "failed" : "ready";
      auditActor = "mock-worker";
      source = s.jobId!;
      if (!cmd.fail) {
        // No inference: re-use exact input strings with explicit source references.
        s.evidence = [
          {
            id: "EV-01",
            statement: s.intake.history,
            sourceId: "INTAKE-001 / history",
            quote: s.intake.history,
            status: "reported",
            tag: "Caregiver history",
          },
          {
            id: "EV-02",
            statement: s.intake.concerns,
            sourceId: "INTAKE-001 / concerns",
            quote: s.intake.concerns,
            status:
              s.intake.concerns.trim() === demoIntake.concerns
                ? "absent"
                : "unknown",
            tag: "Caregiver concern / context",
          },
        ].filter((e) => required(e.quote)) as Evidence[];
        s.evidence.push({
          id: "EV-03",
          statement: s.intake.reports,
          sourceId: "INTAKE-001 / report reference",
          quote: s.intake.reports,
          status: "reported",
          tag: "Report reference (not content)",
        });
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
      s.job = "idle";
      s.evidence = [];
      source = "INTAKE-001 / clarification";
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
      s.gap = false;
      s.intake.conflict = false;
      s.intake.gaps = false;
      s.intake.reports += " | Response: " + cmd.response;
      s.request = "";
      s.job = "idle";
      s.evidence = [];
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
      s.reviewed = false;
      action = s.appointment ? "Assessment rescheduled" : "Assessment booked";
      s.appointment = cmd.slot.trim();
      source = "APPOINTMENT-001";
      break;
    case "cancel-booking":
      if (!authorized("coordinator") || !assigned() || !s.appointment || s.decision !== "pending" || !required(cmd.reason))
        return reject("Assigned coordinator, pending appointment and cancellation reason required.");
      s.appointment = "";
      s.reviewed = false;
      action = "Assessment cancelled: " + cmd.reason.trim();
      source = "APPOINTMENT-001";
      break;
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
        !cmd.manual && s.job === "ready" &&
        (!s.evidence.length ||
          s.evidence.some((e) => !sourceMatches(s, e)))
      )
        return reject("Reject source-less evidence; use manual review.");
      s.reviewed = true;
      s.assessment = cmd.note;
      s.correction = cmd.note;
      action = "Clinician evidence/assessment review";
      source = !cmd.manual && s.job === "ready" ? (s.jobId ?? "JOB-001") : "INTAKE-001 (manual review)";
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
      s.signedDecision = { actor: "Demo clinician D01", at: now(), reason: cmd.reason.trim() };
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
        version: activeVersion(s) + 1,
        id: "DRAFT-" + (s.audit.length + 1),
        observationCount: s.observations.length,
        reviewId: s.reviewId ?? 0,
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
      source = s.draft.libraryRef + " / " + s.draft.id;
      eventVersion = s.draft.version;
      eventApproval = "rejected draft";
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
        s.draft.version !== cmd.version ||
        !s.draft.id || cmd.draftId !== s.draft.id ||
        s.draft.observationCount !== s.observations.length ||
        s.draft.reviewId !== (s.reviewId ?? 0) ||
        s.decision !== "asd" ||
        !library.some((x) => x.id === s.draft?.libraryRef && x.title === s.draft.activity && x.goal === s.draft.goal)
      )
        return reject(
          "Authorized clinician must approve the exact existing draft version.",
        );
      source = s.draft.libraryRef + " / " + s.draft.id;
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
      s.reviewNote = cmd.note;
      s.trendReviewed = true;
      s.reviewId = s.audit.length + 1;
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
        if (s.job === "queued" || s.job === "processing") s.job = "cancelled";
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
  s.audit.push({
    id: s.audit.length + 1,
    at: now(),
    actor: auditActor,
    action,
    episode: "DEMO-EP-001",
    version: eventVersion ?? s.draft?.version ?? activeVersion(s),
    source,
    approval: eventApproval ?? (s.draft ? "draft" : s.plans.length ? "approved version " + activeVersion(s) : s.decision),
  });
  return { ok: true, state: s, message: action };
}
