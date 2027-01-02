import {
  initialState,
  demoIntake,
  dispatch,
  type DemoState,
  type Command,
  type Role,
} from "./demo";
export const episodes = ["DEMO-EP-001", "DEMO-EP-002", "DEMO-EP-003"];
const key = (id: string) => "careassist-review-v2-" + id;
export function seed(id: string) {
  let s = initialState(id);
  if (id === episodes[0]) return s;
  function apply(actor: Role, cmd: Command) {
    const r = dispatch(s, actor, cmd);
    if (!r.ok) throw Error(r.message);
    s = r.state;
  }
  const urgent = id === episodes[1],
    name = urgent ? "Noor" : "Ali";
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
      conflict: !urgent,
    },
  });
  apply("guardian", { type: "submit-intake" });
  apply("coordinator", { type: "worker-start", job: s.jobNumber });
  apply("coordinator", { type: "worker-complete", job: s.jobNumber });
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
