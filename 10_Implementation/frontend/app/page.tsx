"use client";
import { useEffect, useState, type ReactNode } from "react";
import {
  dispatch,
  slots,
  currentLabel,
  homeToday,
  pktDay,
  sourceValid,
  initialState,
  demoIntake,
  roles,
  library,
  currentPlan,
  type DemoState,
  type Command,
  type Role,
  type Intake,
  type Scope,
} from "../lib/demo";
import { loadDemo, saveDemo, episodes, seed } from "../lib/storage";

const roleOrder: Role[] = [
  "guardian",
  "patient",
  "coordinator",
  "clinician",
  "therapist",
  "admin",
];
const labels: Record<Role, string> = {
  guardian: "01",
  patient: "02",
  coordinator: "03",
  clinician: "04",
  therapist: "05",
  admin: "06",
};
const titles: Record<Role, string> = {
  guardian: "Your care journey",
  patient: "My activities",
  coordinator: "Referral and appointments",
  clinician: "Clinical workspace",
  therapist: "Therapy and progress",
  admin: "Administration and audit",
};
function Card({
  title,
  desc,
  children,
}: {
  title: string;
  desc?: string;
  children: ReactNode;
}) {
  return (
    <section className="card">
      <h2>{title}</h2>
      {desc && <p className="muted">{desc}</p>}
      {children}
    </section>
  );
}
function Field({
  label,
  value,
  onChange,
  area = false,
  placeholder = "",
}: {
  label: string;
  value: string;
  onChange: (v: string) => void;
  area?: boolean;
  placeholder?: string;
}) {
  return (
    <label className="field">
      <span>{label}</span>
      {area ? (
        <textarea
          rows={3}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          placeholder={placeholder}
        />
      ) : (
        <input
          value={value}
          onChange={(e) => onChange(e.target.value)}
          placeholder={placeholder}
        />
      )}
    </label>
  );
}
function Action({
  children,
  onClick,
  secondary = false,
  disabled = false,
}: {
  children: ReactNode;
  onClick: () => void;
  secondary?: boolean;
  disabled?: boolean;
}) {
  return (
    <button
      className={secondary ? "button secondary" : "button"}
      onClick={onClick}
      disabled={disabled}
    >
      {children}
    </button>
  );
}
function Status({ value, good = false }: { value: string; good?: boolean }) {
  return <span className={good ? "pill good" : "pill"}>{value}</span>;
}
function Empty({ children }: { children: ReactNode }) {
  return <div className="empty">{children}</div>;
}

function Finding({
  s,
  id,
  run,
}: {
  s: DemoState;
  id: string;
  run: (cmd: Command) => boolean;
}) {
  const [text, setText] = useState(""),
    [reason, setReason] = useState("");
  const f = currentLabel(s, id);
  return (
    <div className="finding">
      {f && (
        <p className="task">
          {f.result === "reject"
            ? "Excluded"
            : f.result === "edit"
              ? "Corrected"
              : "Accepted"}{" "}
          {f.text} · {f.by}
        </p>
      )}
      <Action
        secondary
        onClick={() =>
          run({
            type: "finding",
            job: s.jobNumber,
            id,
            result: "accept",
            text: "",
            reason: "",
          })
        }
      >
        Accept finding
      </Action>
      <details>
        <summary>Edit or reject</summary>
        <Field label="Revised finding" value={text} onChange={setText} />
        <Field label="Correction reason" value={reason} onChange={setReason} />
        <div className="actions">
          {(["edit", "reject"] as const).map((result) => (
            <Action
              key={result}
              secondary
              onClick={() => {
                if (
                  run({
                    type: "finding",
                    job: s.jobNumber,
                    id,
                    result,
                    text,
                    reason,
                  })
                ) {
                  setText("");
                  setReason("");
                }
              }}
            >
              {result === "edit" ? "Save correction" : "Reject finding"}
            </Action>
          ))}
        </div>
      </details>
    </div>
  );
}
function Trends({ s }: { s: DemoState }) {
  const version = currentPlan(s)?.version;
  const records = s.observations.filter((o) => o.version === version);
  const days = Array.from({ length: 7 }, (_, i) =>
    pktDay(new Date(Date.now() - (6 - i) * 86400000).toISOString()),
  );
  const data = days.map((day) => {
    let items = records.filter((o) => pktDay(o.at) === day);
    return [
      items.filter((o) => o.actor !== "therapist").length,
      items.filter((o) => o.actor === "therapist").length,
    ];
  });
  const max = Math.max(1, ...data.flat());
  return (
    <figure className="trend">
      <figcaption>Last 7 days in Pakistan · activity logs</figcaption>
      <div className="bars">
        {data.map(([a, b], i) => (
          <div
            key={i}
            aria-label={
              days[i] + ": " + a + " home and " + b + " session records"
            }
          >
            <small>
              {a} / {b}
            </small>
            <div>
              <i style={{ height: (76 * a) / max }} />
              <i style={{ height: (76 * b) / max }} />
            </div>
            <small>{days[i].slice(5)}</small>
          </div>
        ))}
      </div>
      <small>Home (teal) / session (blue) · 0 means no log</small>
    </figure>
  );
}
export default function Home() {
  const [episode, select] = useState(episodes[0]);
  const [startRole, setStart] = useState<Role>("guardian");
  return (
    <Workspace
      key={episode}
      episode={episode}
      startRole={startRole}
      select={(id, r) => {
        setStart(r);
        select(id);
      }}
    />
  );
}
function Workspace({
  episode,
  select,
  startRole,
}: {
  episode: string;
  startRole: Role;
  select: (id: string, r: Role) => void;
}) {
  const [paused, setPaused] = useState(false);
  const [stored, setStored] = useState(true);
  const [clock, tick] = useState(() => new Date().toISOString());
  useEffect(() => {
    const timer = setInterval(() => tick(new Date().toISOString()), 30000);
    return () => clearInterval(timer);
  }, []);

  const [s, setS] = useState<DemoState>(initialState);
  const [role, setRole] = useState<Role>(startRole);
  const [loaded, setLoaded] = useState(false);
  const [notice, setNotice] = useState<{ ok: boolean; text: string } | null>(
    null,
  );
  useEffect(() => {
    if (notice) {
      const id = setTimeout(() => setNotice(null), 5500);
      return () => clearTimeout(id);
    }
  }, [notice]);
  const [child, setChild] = useState("Sami (fictional)");
  const [relationship, setRelationship] = useState("Parent");
  const [verify, setVerify] = useState(false);
  const [intake, setIntake] = useState<Intake>(initialState().intake);
  const [response, setResponse] = useState("");
  const [request, setRequest] = useState(
    "Please provide the missing synthetic report reference.",
  );
  const [slot, setSlot] = useState("2027-01-05 10:00 PKT (demo)");
  const [urgentReason, setUrgentReason] = useState("");
  const [assessment, setAssessment] = useState("");
  const [decisionReason, setDecisionReason] = useState("");
  const [libraryId, setLibraryId] = useState(library[0].id);
  const [planReason, setPlanReason] = useState("");
  const [cancelReason, setCancelReason] = useState(""),
    [auditFilter, setAuditFilter] = useState("");
  const [log, setLog] = useState("");
  const [trend, setTrend] = useState("");
  const [preference, setPreference] = useState("");
  useEffect(() => {
    const value = loadDemo(episode);
    setS(value);
    if (value.intake.conflict && !value.intake.gaps)
      setRequest("Please clarify the different activity reports.");
    setChild(value.child);
    setRelationship(value.relationship || "Parent");
    setIntake(value.intake);
    setLoaded(true);
  }, []);
  useEffect(() => {
    if (loaded) setStored(saveDemo(s));
  }, [s, loaded]);
  useEffect(() => {
    if (
      !loaded ||
      paused ||
      !s.consent.care ||
      !s.staffAssigned ||
      !["queued", "processing"].includes(s.job)
    )
      return;
    const timer = setTimeout(
      () =>
        setS((prev) => {
          if (prev.job !== s.job || s.jobNumber !== prev.jobNumber) return prev;
          return dispatch(
            prev,
            "coordinator",
            prev.job === "queued"
              ? { type: "worker-start", job: s.jobNumber }
              : { type: "worker-complete", job: s.jobNumber },
          ).state;
        }),
      s.job === "queued" ? 800 : 1200,
    );
    return () => clearTimeout(timer);
  }, [loaded, paused, s.job, s.jobNumber, s.consent.care, s.staffAssigned]);
  function run(cmd: Command) {
    if (
      cmd.type === "book" &&
      episodes.some((id) => {
        if (id === episode) return false;
        const x = loadDemo(id);
        return x.appointment === cmd.slot && x.decision === "pending";
      })
    ) {
      setNotice({ ok: false, text: "Another case has this slot." });
      return false;
    }
    const result = dispatch(s, role, cmd);
    if (result.ok) setS(result.state);
    setNotice({ ok: result.ok, text: result.message.replaceAll("-", " ") });
    return result.ok;
  }
  function saveSubmit() {
    const saved = dispatch(s, role, { type: "save-intake", value: intake });
    if (!saved.ok) {
      setNotice({ ok: false, text: saved.message });
      return;
    }
    const submitted = dispatch(saved.state, role, { type: "submit-intake" });
    setS(submitted.state);
    setNotice({ ok: submitted.ok, text: submitted.message });
  }
  const selectRole = (next: Role) => {
    window.scrollTo(0, 0);
    setRole(next);
    setPreference(s.preference);
    setCancelReason("");
    setAuditFilter("");
    if (s.intake.conflict && !s.intake.gaps)
      setRequest("Please clarify the different activity reports.");
    setNotice(null);
    setLog("");
  };
  const scope = (key: Scope) =>
    run({ type: "consent", scope: key, value: !s.consent[key] });
  const update = (key: keyof Intake, value: string | boolean) =>
    setIntake((old) => ({ ...old, [key]: value }));
  const plan = currentPlan(s);
  const today = homeToday(s, clock);
  const others = loaded
    ? episodes.map((id) => (id === episode ? s : loadDemo(id)))
    : [s];
  const occupied = others
    .filter((x) => x.episode !== episode && x.decision === "pending")
    .map((x) => x.appointment);
  const isStaff = ["coordinator", "clinician", "therapist"].includes(role);
  const access = s.linked && s.consent.care && (!isStaff || s.staffAssigned);
  const records = s.observations.filter((o) => o.version === plan?.version);
  const home = records.filter((o) => o.actor !== "therapist").length;
  const sessions = records.length - home;
  const next = !s.linked
    ? "Verify the guardian link"
    : !access
      ? "Check consent and staff access"
      : !s.submitted
        ? "Complete the intake"
        : s.urgent && !s.urgentReviewed
          ? "Clinician review required"
          : s.gap
            ? s.request
              ? "Waiting for the family response"
              : "Request the missing report"
            : ["queued", "processing"].includes(s.job)
              ? "Checking intake in the background"
              : !s.appointment
                ? "Schedule the assessment"
                : s.decision === "pending"
                  ? "Review evidence and sign the assessment"
                  : s.decision !== "asd"
                    ? "Episode closed"
                    : s.draft && role === "clinician"
                      ? "Review the proposed plan"
                      : !plan
                        ? "Awaiting the first approved plan"
                        : s.trendReviewed
                          ? "Follow-up review complete"
                          : "Record home and session activities";
  const gates = [
    ["Guardian consent", s.linked && s.consent.care],
    ["Clinician decision", access && s.decision !== "pending"],
    ["Care plan release", access && s.plans.length > 0],
    ["Plan change", access && s.plans.length > 1],
  ] as const;
  function planView() {
    return plan ? (
      <>
        {s.reminder && role !== "therapist" && (
          <p className="warning">{s.reminder}</p>
        )}
        <div className="plan-head">
          <Status value={"Approved · v" + plan.version} good />
          <span>{plan.approver}</span>
        </div>
        <h3>{plan.activity}</h3>
        <p>{plan.goal}</p>
        <small>Example library · {plan.libraryRef}</small>
        {role !== "therapist" && (
          <p className="task">
            {today ? "Completed today" : "Due today"} · {today} today · {home}{" "}
            this plan
          </p>
        )}
        <hr />
        {role === "patient" && (
          <div className="patient-choices" aria-label="Quick activity response">
            <Action
              onClick={() =>
                run({ type: "log", text: "Fictional activity completed" })
              }
            >
              I completed it
            </Action>
            <Action
              secondary
              onClick={() =>
                run({ type: "log", text: "Fictional activity: help requested" })
              }
            >
              I need help
            </Action>
          </div>
        )}
        <Field
          label={
            role === "therapist"
              ? "Session observation"
              : "Activity observation"
          }
          value={log}
          onChange={setLog}
          area
          placeholder="Enter a fictional observation"
        />
        <Action
          onClick={() => {
            if (run({ type: "log", text: log })) setLog("");
          }}
        >
          Record {role === "therapist" ? "session" : "activity"}
        </Action>
      </>
    ) : (
      <Empty>
        No approved care plan is available. Drafts are never shown to the
        family.
      </Empty>
    );
  }
  function observationList() {
    const visible =
      role === "guardian" || role === "patient"
        ? s.observations.filter(
            (o) => o.actor === "guardian" || o.actor === "patient",
          )
        : s.observations;
    return visible.length ? (
      <div className="records">
        {visible.map((o) => (
          <article key={o.id}>
            <div>
              <strong>{roles[o.actor]}</strong>
              <small>
                Version {o.version} · {new Date(o.at).toLocaleString()}
              </small>
            </div>
            <p>{o.text}</p>
          </article>
        ))}
      </div>
    ) : (
      <Empty>No observations recorded yet.</Empty>
    );
  }
  function nlp() {
    return (
      <Card
        title="AI Clinical Coordinator"
        desc="Simulated document processing. Open a source to verify each statement."
      >
        <div className="job">
          <small>
            JOB-{s.jobNumber} ·{" "}
            {s.appointment ? "B6 evidence review" : "B3 intake check"}
          </small>
          <Status value={s.job} good={s.job === "ready"} />
          <div className="pipeline">
            {[
              "Consent check",
              "De-identify (mock)",
              "Normalize / tokenize",
              "T1 extract / T2 tag",
              "T3 cited draft",
              "T4 gaps / conflicts",
            ].map((p, i) => (
              <span
                key={p}
                className={
                  s.job === "ready"
                    ? "complete"
                    : s.job === "processing" && i < 2
                      ? "complete"
                      : ""
                }
              >
                {p}
              </span>
            ))}
          </div>
        </div>
        <div className="actions">
          <Action
            onClick={() => run({ type: "queue" })}
            disabled={["queued", "processing", "ready"].includes(s.job)}
          >
            Retry document job
          </Action>
          <Action
            secondary
            onClick={() => run({ type: "worker-start", job: s.jobNumber })}
            disabled={s.job !== "queued"}
          >
            Start mock worker
          </Action>
          <Action
            secondary
            onClick={() => run({ type: "worker-complete", job: s.jobNumber })}
            disabled={s.job !== "processing"}
          >
            Finish simulation
          </Action>
          <Action
            secondary
            onClick={() =>
              run({ type: "worker-complete", job: s.jobNumber, fail: true })
            }
            disabled={s.job !== "processing"}
          >
            Simulate failure
          </Action>
        </div>
        {s.job === "ready" && !s.appointment && (
          <p>
            Intake check complete. Book the assessment to prepare the
            clinician’s brief.
          </p>
        )}
        {role === "clinician" && s.feedback.length > 0 && (
          <details className="feedback">
            <summary>Feedback history ({s.feedback.length})</summary>
            <p>Demo label store only. No training takes place.</p>
            {s.feedback.map((f, i) => (
              <article key={i}>
                <strong>
                  {f.job} / {f.finding} · {f.result}
                </strong>
                <p>Source: {f.original}</p>
                <p>
                  {f.text || "Excluded"} {f.reason}
                </p>
                <small>
                  {f.by} · {new Date(f.at).toLocaleString()}
                </small>
              </article>
            ))}
          </details>
        )}
        {s.job === "failed" && (
          <p className="warning">
            Simulated service unavailable. The clinician can continue with
            manual source review.
          </p>
        )}
        {s.job === "ready" && s.appointment && role === "clinician" && (
          <div className="records">
            {s.evidence.some((e) => !sourceValid(s, e)) && (
              <p className="warning">
                Unsupported evidence withheld. Review raw sources manually.
              </p>
            )}
            {s.evidence
              .filter((e) => sourceValid(s, e))
              .map((e) => (
                <article key={e.id}>
                  <div className="evidence-top">
                    <strong>{e.tag}</strong>
                    <Status value={e.status} />
                  </div>
                  <p>{e.statement}</p>
                  <details>
                    <summary>View source · {e.sourceId}</summary>
                    <blockquote>{e.quote}</blockquote>
                    <small>Original field</small>
                    <p>
                      {e.tag === "Report reference (not content)"
                        ? s.intake.reports
                        : e.sourceId.endsWith("history")
                          ? s.intake.history
                          : s.intake.concerns}
                    </p>
                  </details>
                  <Finding
                    key={s.jobNumber + "-" + e.id}
                    s={s}
                    id={e.id}
                    run={run}
                  />
                </article>
              ))}
          </div>
        )}
      </Card>
    );
  }
  return (
    <div className="shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="logo" aria-hidden>
            +
          </div>
          <div>
            <strong>CareAssist</strong>
            <small>ASD care coordination</small>
          </div>
        </div>
        <div className="sidebar-label">Demo workspaces</div>
        <nav aria-label="Demo role switch">
          {roleOrder.map((r) => (
            <button
              key={r}
              aria-current={role === r ? "page" : undefined}
              className={role === r ? "nav active" : "nav"}
              onClick={() => selectRole(r)}
            >
              <span className="nav-num">{labels[r]}</span>
              {roles[r]}
            </button>
          ))}
        </nav>
        <div className="sidefoot">
          <span className="live-dot" /> FYP 36 · Fictional data
          <br />
          <small>Supervisor demo · 5 Jan 2027</small>
          <button
            className="reset"
            onClick={() => {
              if (window.confirm("Reset the fictional demonstration record?")) {
                const start = seed(episode);
                setPaused(false);
                setS(start);
                setIntake(start.intake);
                setChild(start.child);
                setRelationship("Parent");
                setVerify(false);
                setAssessment("");
                setResponse("");
                setPlanReason("");
                setPreference("");
                setTrend("");
                setDecisionReason("");
                setUrgentReason("");
                setRequest(
                  "Please provide the missing synthetic report reference.",
                );
                setSlot("2027-01-05 10:00 PKT (demo)");
                setLibraryId(library[0].id);
                selectRole("guardian");
              }
            }}
          >
            Reset demo data
          </button>
        </div>
      </aside>
      <main>
        <header className="topbar">
          <div>
            <span className="eyebrow">
              CAREASSIST / {roles[role].toUpperCase()}
            </span>
            <h1>{titles[role]}</h1>
          </div>
          <div className="profile">
            <span className="avatar">{roles[role].slice(0, 1)}</span>
            <div>
              <strong>Demo {roles[role]}</strong>
              <small>Simulated session</small>
            </div>
          </div>
        </header>
        <div className="demo-banner">
          <strong>Demonstration mode</strong>
          <span>
            Fictional records. All AI and workflow services are simulated; not
            for clinical use.
          </span>
        </div>
        <div className="casebar">
          <label>
            Demo case{" "}
            <select
              aria-label="Demo case"
              value={episode}
              onChange={(e) => select(e.target.value, role)}
            >
              {episodes.map((id, i) => (
                <option key={id} value={id}>
                  {id} · {["Intake", "Urgent review", "Conflicting notes"][i]}
                </option>
              ))}
            </select>
          </label>
          {s.consent.care && s.submitted && s.decision === "pending" && (
            <Status value={"Intake job " + s.job} good={s.job === "ready"} />
          )}
          <label className="check">
            <input
              type="checkbox"
              checked={paused}
              onChange={(e) => setPaused(e.target.checked)}
            />
            Pause worker for testing
          </label>
        </div>
        {!stored && (
          <p className="warning">
            Storage unavailable. Keep this case open to retain changes.
          </p>
        )}
        {role === "coordinator" && (
          <Card title="Referral worklist">
            <div className="worklist">
              {others.map((x) => (
                <button
                  key={x.episode}
                  aria-current={episode === x.episode}
                  onClick={() => select(x.episode, role)}
                >
                  <strong>{x.episode}</strong>
                  <small>
                    {!x.consent.care || !x.staffAssigned
                      ? "Restricted"
                      : !x.submitted
                        ? "Intake"
                        : x.decision !== "pending"
                          ? "Assessed"
                          : x.urgent && !x.urgentReviewed
                            ? "Urgent review"
                            : x.gap
                              ? "Information needed"
                              : x.appointment || "Awaiting visit"}
                  </small>
                </button>
              ))}
            </div>
          </Card>
        )}
        <section
          className="journey"
          hidden={role === "admin" || (!access && role !== "guardian")}
          aria-label="Approval gates"
        >
          <div className="journey-header">
            <div>
              <span className="eyebrow">CASE {episode}</span>
              <h2>Care pathway</h2>
              <p className="step">
                {role === "admin" ? "Review access and events" : next}
              </p>
            </div>
            <Status
              value={
                s.consent.care ? "Care consent active" : "Consent not active"
              }
              good={s.consent.care}
            />
          </div>
          <div className="gates">
            {gates.map(([label, finished], i) => (
              <div key={label} className={finished ? "gate done" : "gate"}>
                <span className="gate-icon">{finished ? "✓" : i + 1}</span>
                <span>
                  <strong>{label}</strong>
                  <small>{finished ? "Completed" : "Pending"}</small>
                </span>
              </div>
            ))}
          </div>
        </section>
        {notice && (
          <div
            className={notice.ok ? "notice ok" : "notice error"}
            role="status"
          >
            {notice.ok ? "✓ " : "! "}
            {notice.text}
          </div>
        )}
        {role === "guardian" && (
          <div className="cards">
            <Card
              title="Child & guardian"
              desc="Register and verify a fictional child–guardian link."
            >
              {s.linked ? (
                <div className="plan-head">
                  <strong>
                    {s.child} · {s.relationship}
                  </strong>
                  <Status value="Verified link" good />
                </div>
              ) : (
                <>
                  <Field
                    label="Demo child name"
                    value={child}
                    onChange={setChild}
                  />
                  <Field
                    label="Guardian relationship"
                    value={relationship}
                    onChange={setRelationship}
                  />
                  <label className="check">
                    <input
                      type="checkbox"
                      checked={verify}
                      onChange={(e) => setVerify(e.target.checked)}
                    />{" "}
                    Simulate guardian link verification
                  </label>
                  <Action
                    onClick={() =>
                      run({
                        type: "register",
                        child,
                        relationship,
                        verified: verify,
                      })
                    }
                  >
                    Register child
                  </Action>
                </>
              )}
            </Card>
            <Card
              title="Consent centre"
              desc="Gate 1 · Consent is purpose-specific and can be withdrawn."
            >
              {(["care", "media", "research"] as Scope[]).map((k) => (
                <div className="consent" key={k}>
                  <div>
                    <strong>{k[0].toUpperCase() + k.slice(1)}</strong>
                    <small>
                      {k === "care"
                        ? "Process intake and care data"
                        : k === "media"
                          ? "Separate permission for media"
                          : "Separate permission, no research release"}
                    </small>
                  </div>
                  <Action
                    secondary
                    disabled={!s.linked}
                    onClick={() => scope(k)}
                  >
                    {s.consent[k] ? "Withdraw" : "Grant"}
                  </Action>
                  <Status
                    value={s.consent[k] ? "Granted" : "Not granted"}
                    good={s.consent[k]}
                  />
                </div>
              ))}
            </Card>
            <Card
              title="Intake & illustrative questionnaire"
              desc="B2 · Not an approved screening instrument; no clinical score is generated."
            >
              {!access ? (
                <Empty>
                  Verify a guardian and grant care consent to unlock intake.
                </Empty>
              ) : s.submitted ? (
                <>
                  <Status value="Submitted" good />
                  <p>{s.intake.history}</p>
                  <small>Report reference: {s.intake.reports}</small>
                </>
              ) : (
                <>
                  <Action
                    secondary
                    onClick={() => setIntake({ ...demoIntake })}
                  >
                    Load fictional sample
                  </Action>
                  <Field
                    label="Caregiver history"
                    value={intake.history}
                    onChange={(v) => update("history", v)}
                    area
                  />
                  <Field
                    label="Reported concerns"
                    value={intake.concerns}
                    onChange={(v) => update("concerns", v)}
                    area
                  />
                  <label className="field">
                    <span>Attach a fictional report (metadata only)</span>
                    <input
                      type="file"
                      accept=".txt,.pdf"
                      onChange={(e) => {
                        const f = e.target.files?.[0];
                        if (!f) return;
                        if (
                          !/\.(pdf|txt)$/i.test(f.name) ||
                          f.size > 5000000 ||
                          !f.size
                        ) {
                          e.target.value = "";
                          update("reports", "");
                          setNotice({
                            ok: false,
                            text: "Use a nonempty demo PDF or TXT under 5 MB.",
                          });
                          return;
                        }
                        update("reports", f.name + " (" + f.size + " bytes)");
                      }}
                    />
                  </label>
                  <Field
                    label="Report reference"
                    value={intake.reports}
                    onChange={(v) => update("reports", v)}
                  />
                  <div className="two">
                    <Field
                      label="Medicine history"
                      value={intake.medicines}
                      onChange={(v) => update("medicines", v)}
                    />
                    <Field
                      label="Allergies"
                      value={intake.allergies}
                      onChange={(v) => update("allergies", v)}
                    />
                  </div>
                  <label className="field">
                    <span>
                      Which format does the family prefer for activities?
                      (Practice form)
                    </span>
                    <select
                      value={intake.questionnaire}
                      onChange={(e) => update("questionnaire", e.target.value)}
                    >
                      <option value="">Select</option>
                      <option value="Illustrative intake completed">
                        Picture cards
                      </option>
                      <option>Spoken instructions</option>
                      <option>Unsure</option>
                    </select>
                  </label>
                  <fieldset className="practice">
                    <legend>Screening walkthrough · unscored</legend>
                    <small>
                      Fictional practice questions only. Licensed screening is
                      pending.
                    </small>
                    {(["setting", "support"] as const).map((k) => (
                      <label key={k} className="field">
                        <span>
                          {k === "setting"
                            ? "Where does the child practise?"
                            : "Who helps with the activity?"}
                        </span>
                        <select
                          value={intake[k] || ""}
                          onChange={(e) => update(k, e.target.value)}
                        >
                          <option value="">Select</option>
                          {(k === "setting"
                            ? ["Home", "Clinic", "Both"]
                            : [
                                "With a caregiver",
                                "With a therapist",
                                "Independently",
                              ]
                          ).map((a) => (
                            <option key={a}>{a}</option>
                          ))}
                        </select>
                      </label>
                    ))}
                    <small>
                      {
                        [
                          intake.setting,
                          intake.support,
                          intake.questionnaire,
                        ].filter(Boolean).length
                      }{" "}
                      of 3 answered
                    </small>
                  </fieldset>
                  <label className="check">
                    <input
                      type="checkbox"
                      checked={intake.gaps}
                      onChange={(e) => update("gaps", e.target.checked)}
                    />{" "}
                    Follow-up report missing
                  </label>
                  <label className="check">
                    <input
                      type="checkbox"
                      checked={!!intake.conflict}
                      onChange={(e) => update("conflict", e.target.checked)}
                    />{" "}
                    Include conflicting caregiver and session reports
                  </label>
                  <label className="check">
                    <input
                      type="checkbox"
                      checked={intake.urgent}
                      onChange={(e) => update("urgent", e.target.checked)}
                    />{" "}
                    Flag for urgent review (simulation)
                  </label>
                  <div className="actions">
                    <Action
                      secondary
                      onClick={() =>
                        run({ type: "save-intake", value: intake })
                      }
                    >
                      Save draft
                    </Action>
                    <Action onClick={saveSubmit}>Submit intake</Action>
                  </div>
                </>
              )}
            </Card>
            <Card title="Appointments and requests">
              {access && s.request ? (
                <>
                  <p>{s.request}</p>
                  <small>
                    {s.intake.gaps
                      ? "Use a new reference such as DEMO-REPORT-02."
                      : "Explain the discrepancy in at least three words and 12 characters."}
                  </small>
                  <Field
                    label="Missing item response"
                    value={response}
                    onChange={setResponse}
                  />
                  <Action
                    onClick={() => {
                      if (run({ type: "resolve-info", response }))
                        setResponse("");
                    }}
                  >
                    Submit response
                  </Action>
                </>
              ) : (
                <Empty>
                  {access ? "No pending request." : "Care access unavailable."}
                </Empty>
              )}
              {access && s.appointment && (
                <p className="success-text">
                  Booked assessment: {s.appointment}
                </p>
              )}
              {access && s.decision !== "pending" && (
                <p>
                  Clinician-signed demo outcome:{" "}
                  {s.decision === "asd"
                    ? "Care planning pathway"
                    : s.decision === "refer"
                      ? "Referred onward"
                      : "Episode discharged"}
                </p>
              )}
            </Card>
            <Card title="Approved care plan">
              {access ? planView() : <Empty>Care consent is required.</Empty>}
            </Card>
            <Card title="My activity history">
              {access ? (
                observationList()
              ) : (
                <Empty>Care consent is required.</Empty>
              )}
            </Card>
          </div>
        )}
        {role === "patient" && (
          <div className="cards">
            <Card
              title="My approved activity"
              desc="Simple task experience for a fictional patient."
            >
              {access ? planView() : <Empty>Care consent is required.</Empty>}
            </Card>
            <Card title="My preferences">
              {access ? (
                <>
                  <Field
                    label="My preference"
                    value={preference}
                    onChange={setPreference}
                    placeholder="Example: prefer simple instructions"
                  />
                  <Action
                    onClick={() =>
                      run({ type: "preference", text: preference })
                    }
                  >
                    Save preference
                  </Action>
                  {s.preference && <p>Saved: {s.preference}</p>}
                </>
              ) : (
                <Empty>Care consent is required.</Empty>
              )}
            </Card>
            <Card title="My history">
              {access ? (
                observationList()
              ) : (
                <Empty>Care consent is required.</Empty>
              )}
            </Card>
          </div>
        )}
        {isStaff && !access && (
          <Card title="Case unavailable">
            <Empty>
              Care consent and an assigned staff relationship are needed. Switch
              to the caregiver or administrator to demonstrate the prerequisite.
            </Empty>
          </Card>
        )}
        {isStaff && access && role === "coordinator" && (
          <div className="cards">
            <Card
              title="Referral queue"
              desc="B3–B5 · Review missing items and route cases before booking."
            >
              {!s.submitted ? (
                <Empty>Waiting for submitted intake.</Empty>
              ) : (
                <>
                  <div className="plan-head">
                    <strong>{s.child}</strong>
                    <Status
                      value={
                        s.urgent && !s.urgentReviewed
                          ? "Urgent · clinician action"
                          : s.gap
                            ? "Missing item"
                            : s.decision !== "pending"
                              ? "Assessed"
                              : s.appointment
                                ? "Booked"
                                : s.job === "ready" || s.job === "failed"
                                  ? "Ready to schedule"
                                  : "Checking intake"
                      }
                      good={!s.gap && (!s.urgent || s.urgentReviewed)}
                    />
                  </div>
                  <p>Submitted report: {s.intake.reports}</p>
                  {s.gap && (
                    <p className="warning">
                      {s.intake.conflict && !s.intake.gaps
                        ? "Conflict · Family log says completed. Session note says incomplete. Ask the family to clarify."
                        : "Intake checklist · Follow-up report missing"}
                    </p>
                  )}
                  {plan && (
                    <Action onClick={() => run({ type: "remind" })}>
                      Send task reminder
                    </Action>
                  )}
                  {s.decision === "pending" && (
                    <>
                      <Field
                        label="Missing item request"
                        value={request}
                        onChange={setRequest}
                      />
                      <Action
                        secondary
                        onClick={() =>
                          run({ type: "request-info", reason: request })
                        }
                      >
                        Request information
                      </Action>
                      {s.request && (
                        <p className="warning">Sent to guardian: {s.request}</p>
                      )}
                      <label className="field">
                        <span>Assessment appointment slot</span>
                        <select
                          value={slot}
                          onChange={(e) => setSlot(e.target.value)}
                        >
                          {slots.map((v) => (
                            <option
                              key={v}
                              disabled={occupied.includes(v)}
                              value={v}
                            >
                              {v}
                              {occupied.includes(v) ? " · Taken" : ""}
                            </option>
                          ))}
                        </select>
                      </label>
                      <Action onClick={() => run({ type: "book", slot })}>
                        {s.appointment
                          ? "Reschedule assessment"
                          : "Book assessment"}
                      </Action>
                      {s.appointment && (
                        <>
                          <Field
                            label="Cancellation reason"
                            value={cancelReason}
                            onChange={setCancelReason}
                          />
                          <Action
                            secondary
                            onClick={() => {
                              if (
                                run({
                                  type: "cancel-booking",
                                  reason: cancelReason,
                                })
                              )
                                setCancelReason("");
                            }}
                          >
                            Cancel appointment
                          </Action>
                        </>
                      )}
                    </>
                  )}{" "}
                  {s.appointment && (
                    <p className="success-text">Booked: {s.appointment}</p>
                  )}
                </>
              )}
            </Card>
            {s.submitted && s.decision === "pending" && nlp()}
          </div>
        )}
        {isStaff && access && role === "clinician" && (
          <div className="cards">
            {s.urgent && !s.urgentReviewed && (
              <Card
                title="Urgent concern review"
                desc="B4 · Human, documented response; mock only."
              >
                <Field
                  label="Action taken (fictional)"
                  value={urgentReason}
                  onChange={setUrgentReason}
                  area
                />
                <Action
                  onClick={() =>
                    run({ type: "urgent-review", reason: urgentReason })
                  }
                >
                  Record clinician action
                </Action>
              </Card>
            )}
            {s.submitted && s.decision === "pending" && nlp()}
            <Card
              title="Clinical assessment & decision"
              desc="Gate 2 · Only the assigned clinician may sign. No AI-generated diagnosis."
            >
              {s.submitted ? (
                <>
                  <div className="records">
                    <article>
                      <strong>Manual source record</strong>
                      <p>{s.intake.history}</p>
                      <p>{s.intake.concerns}</p>
                      <small>
                        INTAKE-001 · {s.intake.reports} · Format:{" "}
                        {s.intake.questionnaire ===
                        "Illustrative intake completed"
                          ? "Picture cards"
                          : s.intake.questionnaire}{" "}
                        · Medicines: {s.intake.medicines} · Allergies:{" "}
                        {s.intake.allergies}
                      </small>
                    </article>
                  </div>
                  {s.appointment ? (
                    <p>Assessment booked: {s.appointment}</p>
                  ) : (
                    <p className="warning">
                      Awaiting completed referral and appointment.
                    </p>
                  )}
                  {s.decision === "pending" ? (
                    <>
                      <Field
                        label="Clinician assessment / source review"
                        value={assessment}
                        onChange={setAssessment}
                        area
                        placeholder="Fictional clinician review note"
                      />
                      <Action
                        secondary
                        onClick={() =>
                          run({ type: "review", note: assessment })
                        }
                      >
                        Record evidence review
                      </Action>
                      <Action
                        secondary
                        onClick={() =>
                          run({
                            type: "review",
                            note: assessment,
                            manual: true,
                          })
                        }
                      >
                        Review raw sources manually
                      </Action>
                      {s.reviewed && <Status value="Reviewed" good />}
                      <Field
                        label="Reason / signed demo outcome"
                        value={decisionReason}
                        onChange={setDecisionReason}
                        area
                      />
                      <div className="actions">
                        <Action
                          onClick={() =>
                            run({
                              type: "decide",
                              outcome: "asd",
                              reason: decisionReason,
                            })
                          }
                        >
                          Sign fictional ASD outcome
                        </Action>
                        <Action
                          secondary
                          onClick={() =>
                            run({
                              type: "decide",
                              outcome: "refer",
                              reason: decisionReason,
                            })
                          }
                        >
                          Refer onward
                        </Action>
                        <Action
                          secondary
                          onClick={() =>
                            run({
                              type: "decide",
                              outcome: "discharge",
                              reason: decisionReason,
                            })
                          }
                        >
                          Discharge episode
                        </Action>
                      </div>
                      <hr />
                      <Field
                        label="Return for missing evidence"
                        value={request}
                        onChange={setRequest}
                      />
                      <Action
                        secondary
                        onClick={() =>
                          run({ type: "request-info", reason: request })
                        }
                      >
                        Return to coordinator queue
                      </Action>
                    </>
                  ) : (
                    <>
                      <Status value={"Signed · " + s.decision} good />
                      <p>{s.assessment}</p>
                      {s.signedDecision && (
                        <small>
                          {s.signedDecision.actor} ·{" "}
                          {new Date(s.signedDecision.at).toLocaleString()} ·{" "}
                          {s.signedDecision.reason}
                        </small>
                      )}
                    </>
                  )}
                </>
              ) : (
                <Empty>Waiting for intake.</Empty>
              )}
            </Card>
            <Card
              title="Care planning & revision"
              desc="Gates 3 and 4 · Example library only. Release requires named clinical approval."
            >
              {s.decision !== "asd" ? (
                <Empty>
                  A signed fictional care-pathway outcome is required.
                </Empty>
              ) : (
                <>
                  <label className="field">
                    <span>Example content library</span>
                    <select
                      value={libraryId}
                      onChange={(e) => setLibraryId(e.target.value)}
                    >
                      {library.map((item) => (
                        <option key={item.id} value={item.id}>
                          {item.title}
                        </option>
                      ))}
                    </select>
                  </label>
                  <Field
                    label="Draft or revision reason"
                    value={planReason}
                    onChange={setPlanReason}
                    area
                  />
                  <Action
                    disabled={!!s.draft}
                    onClick={() =>
                      run({ type: "draft-plan", libraryId, reason: planReason })
                    }
                  >
                    Prepare simulated draft
                  </Action>
                  {s.draft && (
                    <div className="draft">
                      <Status value={"Draft v" + s.draft.version} />
                      <h3>{s.draft.activity}</h3>
                      <p>{s.draft.goal}</p>
                      <small>
                        Source: {s.draft.libraryRef} · {s.draft.draftId} ·{" "}
                        {s.draft.reason}
                      </small>
                      <div className="actions">
                        <Action
                          onClick={() =>
                            run({
                              type: "approve-plan",
                              version: s.draft!.version,
                              draftId: s.draft!.draftId,
                            })
                          }
                        >
                          Approve and release v{s.draft.version}
                        </Action>
                        <Action
                          secondary
                          onClick={() =>
                            run({ type: "reject-plan", reason: planReason })
                          }
                        >
                          Reject draft
                        </Action>
                      </div>
                    </div>
                  )}
                  {s.plans.length > 0 && (
                    <div className="records">
                      <h3>Approved version history</h3>
                      {s.plans.map((p) => (
                        <article key={p.version}>
                          <strong>
                            v{p.version} · {p.activity}
                          </strong>
                          <p>{p.goal}</p>
                          <p>{p.reason}</p>
                          <small>
                            {p.approver} ·{" "}
                            {new Date(p.approvedAt).toLocaleString()} ·{" "}
                            {p.libraryRef}
                          </small>
                        </article>
                      ))}
                    </div>
                  )}
                  <div>
                    <Status
                      value={
                        s.trendReviewed
                          ? "Therapist trend reviewed"
                          : "Awaiting current-plan trend review"
                      }
                      good={s.trendReviewed}
                    />
                  </div>
                </>
              )}
            </Card>
            <Card title="Progress observations">
              {s.feedback.length > 0 && s.decision !== "pending" && (
                <details>
                  <summary>Feedback history</summary>
                  {s.feedback.map((f, i) => (
                    <p key={i}>
                      {f.by} · {f.original} · {f.result} · {f.text} {f.reason}
                    </p>
                  ))}
                </details>
              )}
              {s.reviewNote && (
                <p className="task">Therapist review · {s.reviewNote}</p>
              )}
              {observationList()}
            </Card>
          </div>
        )}
        {isStaff && access && role === "therapist" && (
          <div className="cards">
            <Card title="Assigned case">
              <div className="plan-head">
                <strong>{s.child}</strong>
                <Status value="Assigned" good />
              </div>
              <p>Episode DEMO-EP-001</p>
            </Card>
            <Card
              title="Session delivery"
              desc="B11 · Record an observation against the approved plan."
            >
              {planView()}
            </Card>
            <Card
              title="Progress review"
              desc="Records for this plan version, compared with the demo goal."
            >
              <div className="metrics">
                <div>
                  <strong>
                    {
                      s.observations.filter(
                        (o) =>
                          o.version === plan?.version &&
                          o.actor !== "therapist",
                      ).length
                    }
                  </strong>
                  <small>Home records</small>
                </div>
                <div>
                  <strong>
                    {
                      s.observations.filter(
                        (o) =>
                          o.version === plan?.version &&
                          o.actor === "therapist",
                      ).length
                    }
                  </strong>
                  <small>Session records</small>
                </div>
              </div>
              {plan && (
                <>
                  <Trends s={s} />
                  <p className="task">
                    Home activity baseline 0 · Goal 1 · Recorded {home}
                  </p>
                  <p
                    className={!home || !sessions ? "warning" : "success-text"}
                  >
                    {!home
                      ? "Missing home observation"
                      : !sessions
                        ? "Missing session note"
                        : "Both sources available for review"}
                  </p>
                </>
              )}
              {observationList()}
              <Field
                label="Progress and exception review note"
                value={trend}
                onChange={setTrend}
                area
              />
              <Action
                onClick={() => run({ type: "review-trend", note: trend })}
              >
                Record trend review
              </Action>
              {s.trendReviewed && <Status value="Review recorded" good />}
            </Card>
          </div>
        )}
        {role === "admin" && (
          <div className="cards">
            <Card
              title="Role & assignment configuration"
              desc="Illustrative accounts and one demo staff assignment. No clinical sign-off rights."
            >
              <div className="records">
                {roleOrder.map((r) => (
                  <article key={r}>
                    <strong>{roles[r]}</strong>
                    <small>Demo account · {r}</small>
                  </article>
                ))}
              </div>
              <div className="actions">
                <Action
                  secondary
                  onClick={() =>
                    run({ type: "assign", assigned: !s.staffAssigned })
                  }
                >
                  {s.staffAssigned
                    ? "Remove staff assignment"
                    : "Restore staff assignment"}
                </Action>
                <Status
                  value={s.staffAssigned ? "Assigned" : "Not assigned"}
                  good={s.staffAssigned}
                />
              </div>
            </Card>
            <Card
              title="Audit history"
              desc="Append-only in the demo service. Browser persistence is not tamper-proof or a real audit system."
            >
              <Field
                label="Filter audit events"
                value={auditFilter}
                onChange={setAuditFilter}
              />
              {s.audit.length ? (
                <div className="records audit">
                  {[...s.audit]
                    .reverse()
                    .filter((a) =>
                      [
                        a.actor,
                        a.identity,
                        a.action,
                        a.source,
                        a.approval,
                        String(a.version),
                      ]
                        .join(" ")
                        .toLowerCase()
                        .includes(auditFilter.toLowerCase().trim()),
                    )
                    .map((a) => (
                      <article key={a.id}>
                        <strong>
                          {a.actor} · {a.action}
                        </strong>
                        <p>
                          #{a.id} · {a.episode} · version {a.version} ·{" "}
                          {a.approval}
                        </p>
                        <small>
                          {a.identity} · {a.source} · {a.detail} ·{" "}
                          {new Date(a.at).toLocaleString()}
                        </small>
                      </article>
                    ))}
                </div>
              ) : (
                <Empty>No audit events yet.</Empty>
              )}
            </Card>
          </div>
        )}
        <footer>
          FYP 36 · ASD CareAssist · Local synthetic demonstration, not a
          clinical product
        </footer>
      </main>
    </div>
  );
}
