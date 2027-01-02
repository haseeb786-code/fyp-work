# Agent handoff — 31 Dec 2026

## Connected workspace release
Start with [the latest audit](CONNECTED_AUDIT.md) and [the Tuesday walkthrough](TUESDAY.md). The current code is under 10_Implementation/frontend. The React role views use app/tools.tsx for the TXT preview, NLP task panels and metrics. lib/demo.ts owns service checks and worker simulation. lib/storage.ts owns case selection and fixture creation. Preserve the supervisor's four-tier boundary and review gates. Use fictional records only. The team needs to confirm licensing, clinical rules and staff privileges before real integration.


## 2 January 2027 update
Read [the current audit](IMPLEMENTATION_STATUS.md) before the historical notes below. Start at [Tuesday rehearsal](TUESDAY.md), then use the first open item in NEXT_TASKS. The originals stay in the owner's private materials repository. Keep the public source map free of clinical data and document binaries. See app/page.tsx for the six screens, lib/demo.ts for rules, lib/storage.ts for case storage and tests/ for reproducible checks.

Read [root instructions](../AGENTS.md), [source summary](2026-12-31_Implementation_Baseline/README.md), [architecture](2026-12-31_Implementation_Baseline/ARCHITECTURE.md), [FR/B map](2026-12-31_Implementation_Baseline/REQUIREMENTS_TRACEABILITY.md) and [actual status](IMPLEMENTATION_STATUS.md). First priority is the interactive Tuesday P0 frontend with synthetic data, then real backends and clinical validation.

Latest reference is not the December 18 meeting. Earlier revised six PB epics and midterm IDs are preserved, not renumbered. Historical 54/69 tests are not this revision's QA. Current proposed owners are in [next tasks](NEXT_TASKS.md). Inspect actual source in [frontend](../10_Implementation/frontend/README.md) and execute tests/build before marking anything done. Continue from first unchecked item. If clinical source details are missing, ask for the original 28 Dec PDF or NLP presentation; don't infer clinical criteria. Update dated evidence and decisions after each contribution.
