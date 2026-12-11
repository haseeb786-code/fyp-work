# Diagrams and Architecture — Historical Models, Current Clinical Rules

**Current six-epic flow:** [live requirements](../00_Current_Baseline/EPICS_AND_USE_CASES.md). Current delivered deck includes business context on slide 4, six-epic workflow slide 5 and whole-system SSD slide 24.

This folder retains architecture/business-context HTML/SVG/PNG artifacts and BPMN 7.1–7.7 files, viewers and generators. **They predate or differ from the last delivered six-epic scope** and are historical/reference designs, not authoritative six-epic workflows. Do **not** remove or silently rewrite originals.

Notable mismatches to consider before reuse:
- Old BPMN `7.7` donation-campaign/payment scope; current donors/funders are future extension only.
- Older research minimum-count suppression; latest delivered UC-016 explicitly says **no arbitrary minimum group size** (verification/authorization/consent and non-identification still mandatory).
- Earlier treatment sequencing/report placement; current E1 includes physician-approved diagnostic report; E3 execution only; E4 family result is side branch.
- Intended Flutter/Next.js/FastAPI/PostgreSQL + AI/RAG architecture is a **design target**. A diagram does not prove running services.
- Supervisor's six-epic corrections and test cases supersede old BPMN verbal scripts.

If asked to build **new** BPMN, UML or component diagrams, create new date/version-named artifacts and map all actors, 18 UCs, approvals and consent boundaries from the current baseline; preserve these existing models for provenance.
