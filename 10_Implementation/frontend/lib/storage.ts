import {
  slots,
  initialState,
  demoIntake,
  dispatch,
  type DemoState,
  type Command,
  type Role,
} from "./demo";
export const episodes = [
  "DEMO-EP-001",
  "DEMO-EP-002",
  "DEMO-EP-003",
  "DEMO-EP-004",
];
const key = (id: string) => "careassist-review-v2-" + id;
export function seed(id: string) {
  let s = initialState(id);
  if (!episodes.slice(1).includes(id)) {
    if (id !== episodes[0]) s.child = "";
    return s;
  }
  function apply(actor: Role, cmd: Command) {
    const r = dispatch(s, actor, cmd);
    if (!r.ok) throw Error(r.message);
    s = r.state;
  }
  const urgent = id === episodes[1],
    name = urgent ? "Noor" : id === episodes[3] ? "Zara" : "Ali";
  apply("guardian", {
    type: "register",
    child: name + " (fictional)",
    relationship: "Parent",
    verified: true,
  });
  apply("guardian", { type: "consent", scope: "care", value: true });
  apply("guardian", {
    type: "save-intake",
    value: {
      ...demoIntake,
      history: name + " uses spoken instructions.",
      questionnaire: "Spoken instructions",
      urgent,
      gaps: false,
      conflict: id === episodes[2],
    },
  });
  apply("guardian", { type: "submit-intake" });
  apply("coordinator", { type: "worker-start", job: s.jobNumber });
  apply("coordinator", { type: "worker-complete", job: s.jobNumber });
  if (id === episodes[3]) {
    apply("coordinator", { type: "book", slot: slots[2] });
    for (const e of s.evidence)
      apply("clinician", {
        type: "finding",
        job: s.jobNumber,
        id: e.id,
        result: "accept",
        reason: "",
        text: "",
      });
    apply("clinician", {
      type: "review",
      note: "Reviewed fictional intake and linked excerpts.",
    });
    apply("clinician", {
      type: "decide",
      outcome: "asd",
      reason: "Fictional care pathway for the progress walkthrough.",
    });
    apply("clinician", {
      type: "draft-plan",
      libraryId: "DEMO-LIB-04",
      reason: "Practise sharing a turn.",
    });
    apply("clinician", {
      type: "approve-plan",
      draftId: s.draft!.draftId,
      version: 1,
    });
    const past = (d: number) =>
      new Date(Date.now() - d * 86400000).toISOString();
    for (const a of s.audit) a.at = past(8);
    for (const a of s.feedback) a.at = past(8);
    s.plans[0].approvedAt = past(8);
    if (s.signedDecision) s.signedDecision.at = past(8);
    for (const [d, count] of [1, 2, 0, 1, 2, 1, 0].entries()) {
      for (let n = 0; n < count + Number([1, 4].includes(d)); n++) {
        const home = n < count;
        apply(home ? "guardian" : "therapist", {
          type: "log",
          text: home
            ? "Shared drawing turn " + (n + 1)
            : "Practised drawing together in the sample session.",
        });
        s.observations.at(-1)!.at = past(6 - d);
        s.audit.at(-1)!.at = past(6 - d);
      }
    }
  }
  return s;
}
export function loadDemo(id = episodes[0]): DemoState {
  try {
    const v = JSON.parse(localStorage.getItem(key(id)) || "null");
    if (
      v?.episode === id &&
      v.schema === 1 &&
      Array.isArray(v.audit) &&
      Array.isArray(v.feedback) &&
      Array.isArray(v.plans)
    )
      return v;
  } catch {}
  return seed(id);
}
export function saveDemo(s: DemoState) {
  try {
    localStorage.setItem(key(s.episode), JSON.stringify(s));
    return true;
  } catch {
    return false;
  }
}

const indexKey = "careassist-profiles-v1";
export function profileIds() {
  try {
    const ids = JSON.parse(localStorage.getItem(indexKey) || "[]");
    if (Array.isArray(ids))
      return Array.from(
        new Set([
          ...episodes,
          ...ids.filter(
            (x) => typeof x === "string" && /^DEMO-EP-[0-9]{3}$/.test(x),
          ),
        ]),
      );
  } catch {}
  return [...episodes];
}
export function createProfile() {
  const ids = profileIds();
  if (ids.length >= 40) throw Error("The local demo supports 40 profiles.");
  const id = "DEMO-EP-" + String(ids.length + 1).padStart(3, "0");
  localStorage.setItem(indexKey, JSON.stringify([...ids, id]));
  return id;
}
