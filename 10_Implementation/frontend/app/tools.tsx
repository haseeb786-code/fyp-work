import { useState } from "react";
import {
  type DemoState,
  type Intake,
  parseReport,
  sampleReport,
  sourceValid,
  currentLabel,
} from "../lib/demo";
import { Icon } from "./visuals";

export function Report({
  value,
  update,
}: {
  value: Intake;
  update: (i: Intake) => void;
}) {
  const [msg, set] = useState("");
  const [draft, preview] = useState<Partial<Intake> | null>(null);
  return (
    <div className="upload">
      <strong>Import a fictional report</strong>
      <p>
        Use the TXT template to fill history, concerns and flags. PDF files
        supply a reference only. Files stay on this device.
      </p>
      <a
        download="DEMO-REPORT-11.txt"
        href={
          "data:text/plain;charset=utf-8," + encodeURIComponent(sampleReport)
        }
      >
        Download sample TXT ↓
      </a>
      <input
        aria-label="Fictional report file"
        type="file"
        accept=".txt,.pdf"
        onChange={async (e) => {
          const file = e.currentTarget.files?.[0];
          e.currentTarget.value = "";
          if (!file) return;
          preview(null);
          set("");
          try {
            if (!file.size) throw Error("Choose a nonempty file.");
            if (
              /\.pdf$/i.test(file.name) &&
              file.size <= 5000000 &&
              (await file.slice(0, 5).text()) === "%PDF-"
            ) {
              if (!/^DEMO-REPORT-\d{2,8}\.pdf$/i.test(file.name))
                throw Error("Use a fictional PDF named DEMO-REPORT-11.pdf.");
              preview({ reports: file.name + " (" + file.size + " bytes)" });
              return;
            }
            if (!/\.txt$/i.test(file.name) || file.size > 8192)
              throw Error(
                "Use a sample TXT under 8 KB or a fictional PDF under 5 MB.",
              );
            preview(parseReport(await file.text()));
          } catch (err) {
            set((err as Error).message);
          }
        }}
      />
      {draft && (
        <div className="preview">
          <strong>{draft.reports}</strong>
          {draft.history && (
            <>
              <p>{draft.history}</p>
              <p>{draft.concerns}</p>
              <small>
                Missing report {draft.gaps ? "yes" : "no"} · Conflict{" "}
                {draft.conflict ? "yes" : "no"} · Urgent{" "}
                {draft.urgent ? "yes" : "no"}
              </small>
            </>
          )}
          <button
            className="button"
            onClick={() => {
              update({ ...value, ...draft });
              preview(null);
              set("Imported into draft. Check fields before submitting.");
            }}
          >
            Apply to intake
          </button>
          <button className="button secondary" onClick={() => preview(null)}>
            Discard
          </button>
        </div>
      )}
      <div aria-live="polite">{msg}</div>
    </div>
  );
}
export function Pipeline({ s, review }: { s: DemoState; review: boolean }) {
  const [i, pick] = useState(0);
  const ready = s.job === "ready";
  const list = s.candidates.filter((e) => sourceValid(s, e));
  const tags = Array.from(
    new Set(
      list.map((e) =>
        /picture cards|spoken instructions/i.test(e.quote)
          ? "Communication"
          : /toe walking|hand flapping/i.test(e.quote)
            ? "Movement"
            : e.id === "EV-report"
              ? "Report reference"
              : "Unclassified",
      ),
    ),
  );
  const body = [
    list.length +
      " source sentences and references matched to the submitted intake.",
    "Example tags · " + tags.join(", ") + ". Confirm against each source.",
    s.appointment
      ? "Open each source in the clinician view before signing."
      : "The brief unlocks for the clinician after booking.",
    [
      s.intake.gaps && "Missing follow-up report",
      s.intake.conflict && "Inconsistent reports",
      s.request && "Family reply requested",
      s.urgent && !s.urgentReviewed && "Urgent review required",
    ]
      .filter(Boolean)
      .join(" · ") || "No outstanding checklist items.",
  ];
  return (
    <div className="pipeline">
      <small>Consent check → Mock de-identification → Preprocessing</small>
      <div>
        {["Extract", "Tag", "Cite", "Check gaps"].map((x, j) => (
          <button key={x} aria-pressed={i === j} onClick={() => pick(j)}>
            <small>T{j + 1}</small>
            {x}
          </button>
        ))}
      </div>
      <p aria-live="polite">
        {ready
          ? body[i]
          : s.job === "failed"
            ? "Processing failed. Review the intake manually."
            : s.job === "cancelled"
              ? "Job cancelled. Check access before retrying."
              : s.job === "processing"
                ? "Checking the fictional report…"
                : s.job === "queued"
                  ? "Waiting for the simulated worker…"
                  : "Waiting for a new submission."}
      </p>
      {review && s.appointment && ready && (i === 0 || i === 2) && (
        <div className="citations">
          {list
            .filter(
              (e) =>
                e.id !== "EV-report" &&
                currentLabel(s, e.id)?.result !== "reject",
            )
            .map((e) => (
              <details key={e.id}>
                <summary>{currentLabel(s, e.id)?.text || e.quote}</summary>
                <small>Original · {e.sourceId}</small>
                <blockquote>{e.quote}</blockquote>
              </details>
            ))}
        </div>
      )}
      {review && s.appointment && ready && i === 2 && (
        <strong>
          {s.evidence.filter((e) => currentLabel(s, e.id)).length} of{" "}
          {s.evidence.length} findings reviewed
        </strong>
      )}
    </div>
  );
}
export function Guide() {
  return (
    <details className="guide">
      <summary>
        <Icon name="file" />
        Demo guide
      </summary>
      <ol>
        <li>Register a fictional profile. Grant Care and load the sample.</li>
        <li>Submit intake. The coordinator requests the missing report.</li>
        <li>
          Reply as parent with DEMO-REPORT-02. Wait and book as coordinator.
        </li>
        <li>
          Review each source as clinician. Record review, sign the demo outcome
          and approve a plan.
        </li>
        <li>
          Log a home task and a therapy session. Review progress, revise and
          check the audit.
        </li>
      </ol>
    </details>
  );
}

export function Summary({ rows }: { rows: [string, number][] }) {
  return (
    <aside className="summary" aria-label="Workspace summary">
      {rows.map(([name, value]) => (
        <div key={name}>
          <strong>{value}</strong>
          <small>{name}</small>
        </div>
      ))}
    </aside>
  );
}
