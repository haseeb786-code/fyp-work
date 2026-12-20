# Roles and clinical authority

See the [business rules](Review_Package/01_Business_Architecture/FYP36_Business_Architecture.md) and [role and record checks](Review_Package/02_Solution_Architecture/FYP36_Solution_Architecture.md).

| Participant | Access boundary |
| --- | --- |
| Child | Subject of care, with no login. |
| Guardian or parent | May obtain general screening guidance. Clinical work requires a verified child link and relevant consent. May view only released results for their own child. |
| Therapist | Uses assigned records and submits assessments or session evidence. Cannot approve a physician’s report or activate a plan. |
| Lead physician | Reviews evidence, requests missing information and approves a specific formal report. Separately approves the exact family summary and each selected treatment plan version. |
| Administrator | Manages permitted assignments. Administrative access alone grants no clinical sign-off rights. |
| AI service | Provides optional advice in four permitted areas. Cannot diagnose, prescribe, release results or activate treatment. |

Apply authorization at the service boundary. Retain actor, time and version evidence for decisions. Research requires separate active consent, verified authorization and non-identifying output if brought into scope. See [deferred scope](Review_Package/03_Product_Backlog/FYP36_Product_Backlog.md#51-deferred--confirmation-register) and the [historical nine groups](../99_Archive/2026-12-10_Midterm/Baseline_2026-12-11/STAKEHOLDERS_AND_PERMISSIONS.md).
