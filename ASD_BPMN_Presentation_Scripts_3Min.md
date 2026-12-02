# ASD Care Platform — BPMN 2.0 Presentation Scripts (3 Minutes Each)

> **Project:** Autism Spectrum Disorder (ASD) Care Platform
> **Context:** FYP Presentation, Viva Voce & Architecture Defense
> **Standard:** BPMN 2.0 (Business Process Model and Notation)

---

## ⏱️ Master Script: All 7 Processes in 3 Minutes

* **Target Duration:** 3 Minutes (180 Seconds)
* **Audience:** FYP Examination Committee / Project Evaluators / Clinical Stakeholders

| Time Window | Process & Focus | On-Screen Visual Cue | Spoken Presentation Script |
| :--- | :--- | :--- | :--- |
| **0:00 - 0:25** | **Architecture Overview & Problem Context** | *Overview / Org Chart (org.png)* | Respected evaluators, our Final Year Project is an Enterprise Clinical Platform for Autism Spectrum Disorder (ASD). Managing ASD care is fragmented across parents, clinicians, therapists, and schools. To solve this, we modeled an enterprise-grade, human-in-the-loop architecture spanning 7 core BPMN 2.0 processes, strictly governed by medical safety and AI guardrails. |
| **0:25 - 0:50** | **Process 7.1: Patient Registration & Intake** | *BPMN 7.1 Diagram* | Process 7.1 handles patient onboarding. When a parent registers, the system verifies their identity and mandates granular consent across clinical, research, and media permissions. If consent is incomplete, access is restricted. Once submitted, our AI Assistant summarizes the intake and checks for acute red flags. If an urgent concern is detected, it triggers immediate clinician escalation; otherwise, it assigns a coordinator to open the clinical episode. |
| **0:50 - 1:15** | **Process 7.2: Early Screening to Clinical Assessment** | *BPMN 7.2 Diagram* | Process 7.2 bridges screening to diagnosis. The parent completes standardized questionnaires and video observations. Here, AI validates data completeness and calculates validated scoring metrics, but never issues a diagnosis. A coordinator reviews the evidence queue and books the specialist. The clinical expert conducts the assessment, and once sufficient evidence is reached, approves the formal diagnostic report and transitions the child into the care-planning phase. |
| **1:15 - 1:40** | **Process 7.3: Personalized Therapy & Skill-Building** | *BPMN 7.3 Diagram* | Process 7.3 governs ongoing behavioral therapy. The clinical expert establishes baselines and safety boundaries. The AI assistant recommends evidence-based exercises from an approved library. The therapist approves the personalized regimen, and tasks are pushed to the caregiver. When parents record completion, the therapist reviews progress. If milestones lag, the care plan automatically adapts and versions without losing historical evidence. |
| **1:40 - 2:05** | **Process 7.4: Behavioral & Emotional Regulation** | *BPMN 7.4 Diagram* | Process 7.4 handles acute meltdown or behavioral episodes in real time. Caregivers log situational triggers and coping tactics. The AI classifies non-diagnostic metadata to detect recurring environmental patterns and surfaces approved calming resources. If safety escalation criteria are met, the case is routed instantly to a clinical expert for intervention protocol; otherwise, routine skill practice continues. |
| **2:05 - 2:25** | **Process 7.5: Medication & Treatment Effectiveness** | *BPMN 7.5 Diagram* | Process 7.5 tracks medical interventions. Clinicians prescribe medications and monitoring protocols. Parents log daily adherence and observed side-effects. Crucially, the AI Assistant analyzes trends and flags adverse exceptions, but has zero authority to alter doses. Only the licensed physician can adjust or discontinue treatment, with every plan update strictly versioned. |
| **2:25 - 2:45** | **Process 7.6: Research Data Access** | *BPMN 7.6 Diagram* | Process 7.6 enables clinical research while guaranteeing HIPAA and GDPR compliance. External researchers submit study protocols. Institutional governance evaluates ethics and patient consent. Our automated pipeline creates a pseudonymized cohort, which a Data Steward verifies with small-cell suppression. Research access is strictly time-bounded and automatically expires upon project completion. |
| **2:45 - 3:00** | **Process 7.7: Donation Campaign & Conclusion** | *BPMN 7.7 Diagram* | Finally, Process 7.7 connects verified community therapy needs with transparent donor campaigns. Restricted funds are tracked directly to service delivery, giving donors aggregated outcome metrics without compromising patient confidentiality. In conclusion, these 7 models establish an accountable, automated, and clinically safe ecosystem for ASD care. Thank you, and we welcome your questions. |

---

## 🎙️ Individual 3-Minute Presentation Scripts (Process by Process)

### Process 7.1: 7.1 Patient Registration & Intake

* **Duration:** 3:00 Minutes (~420 words at 140 words/min)
* **Assigned Swimlane Roles:** `Parent/Patient, System, Clinical Expert, AI Assistant, Clinical Coordinator`

#### 1. Purpose & Clinical Governance Context `[0:00 - 0:40]`
> 🎬 **Screen Action / Visual Cue:** Point to Lane 1 (Parent/Patient) and Start Event 'N_7_1_s'

**Spoken Script:**

> "Good morning respected committee. Process 7.1 models the Patient Registration and Clinical Intake workflow. In autism care, early and accurate onboarding is vital, but healthcare privacy regulations like HIPAA and GDPR mandate strict safeguards. Notice that we divide this workflow into 5 distinct swimlanes: the Parent or Patient, the System core, the Clinical Expert, the AI Assistant, and the Clinical Coordinator. This separation of concerns ensures that administrative, clinical, and automated tasks never overlap without governance."

#### 2. Step-by-Step Flow & Consent Gateways `[0:40 - 1:25]`
> 🎬 **Screen Action / Visual Cue:** Trace through Task N_7_1_id, Task N_7_1_con, and Gateway N_7_1_g1

**Spoken Script:**

> "The process begins when a parent initiates registration or a physician submits an external referral. The System immediately verifies identity via multi-factor authentication and binds legal guardianship. The parent is then presented with our granular consent module. Unlike typical one-click signups, we separate clinical treatment consent, research participation consent, and video observation permissions into independent checkboxes. Here, we encounter Exclusive Gateway 1: 'Consent complete?'. If consent is withheld or incomplete, the system downgrades the account to a restricted sandbox and issues automated reminders. Clinical data gathering cannot proceed until full consent is certified."

#### 3. Intake & The AI Triage Engine `[1:25 - 2:15]`
> 🎬 **Screen Action / Visual Cue:** Highlight Task N_7_1_int, Task N_7_1_tri, and Gateway N_7_1_g2

**Spoken Script:**

> "Once consent is validated, the parent completes the comprehensive intake module: demographics, developmental milestones, family history, sensory sensitivities, and current medications. Now observe the hand-off to the AI Assistant lane. The AI performs automated triage: it extracts chief concerns, cross-checks clinical completeness, and scans for critical red-flag triggers—such as self-injurious behavior or severe regression. This brings us to Gateway 2: 'Urgent concern?'. If an urgent risk is detected, the flow bypasses standard scheduling and escalates immediately to a Clinical Expert for same-day emergency review."

#### 4. Coordinator Assignment & Episode Activation `[2:15 - 3:00]`
> 🎬 **Screen Action / Visual Cue:** Point to Task N_7_1_asg and End Event N_7_1_e3

**Spoken Script:**

> "In non-urgent cases, the flow proceeds to the Clinical Coordinator. The coordinator reviews the AI summary, assigns the child to the appropriate multidisciplinary team, and books the initial diagnostic slot. The process concludes at End Event N_7_1_e3: 'Patient episode opened, next action scheduled'. By combining automated identity verification, strict consent gating, and AI-assisted safety triage, this process reduces administrative intake backlog by an estimated 60% while guaranteeing that high-risk children receive urgent clinical oversight immediately."

---

### Process 7.2: 7.2 Early Screening to Clinical Assessment

* **Duration:** 3:00 Minutes (~425 words at 140 words/min)
* **Assigned Swimlane Roles:** `Parent/Patient, AI Assistant, Clinical Coordinator, Clinical Expert, System`

#### 1. Purpose & Diagnostic Gap Context `[0:00 - 0:40]`
> 🎬 **Screen Action / Visual Cue:** Show Pool 7.2 and highlight the transition from Screening to Clinical lanes

**Spoken Script:**

> "Respected panel, Process 7.2 represents one of the most critical pathways in ASD care: Early Screening to Clinical Assessment. Currently, families face waitlists of 12 to 18 months for an autism evaluation. Our objective in modeling this process is to structure the pre-diagnostic evidence pipeline so that the specialist’s time is focused purely on high-value clinical diagnosis rather than sorting through unverified forms."

#### 2. Pre-Screening & AI Evidence Validation `[0:40 - 1:25]`
> 🎬 **Screen Action / Visual Cue:** Trace Tasks N_7_2_a1, N_7_2_a2 to AI Assistant Tasks N_7_2_b1, b2, b3

**Spoken Script:**

> "The workflow begins when screening is requested. The parent completes authorized digital screening instruments—such as the M-CHAT-R or developmental questionnaires—and uploads short video clips showing natural interaction in home environments. These inputs flow to the AI Assistant lane. Here, our AI performs three automated operations: First, it validates completeness to prevent missing answers. Second, it calculates standardized scoring algorithms. Third, it generates an objective evidence dossier, explicitly highlighting any contradictory responses between parent reports and video observations."

#### 3. Clinical Assessment & Decision Gateway `[1:25 - 2:15]`
> 🎬 **Screen Action / Visual Cue:** Highlight Coordinator Task N_7_2_c1, c2, and Clinician Gateway N_7_2_g

**Spoken Script:**

> "The Clinical Coordinator verifies the queue and books the clinical appointment. When the Clinical Expert meets the child, they already have a structured, synthesized profile containing historical scores, uploaded clips, and AI-flagged observations. The clinician conducts the formal ADOS or clinical evaluation. Notice Gateway N_7_2_g: 'Sufficient evidence for clinical decision?'. If the diagnostic indicators are inconclusive, the clinician triggers an additional specialty referral—for instance, audiology or genetic testing—closing the loop cleanly."

#### 4. Report Generation & Transition to Care `[2:15 - 3:00]`
> 🎬 **Screen Action / Visual Cue:** Trace Clinician Task N_7_2_d3, System Task N_7_2_s1, and End Event N_7_2_e

**Spoken Script:**

> "When conclusive evidence exists, the clinician records their diagnostic conclusion. The System drafts the formal multi-page clinical report automatically from assessment findings. The clinician edits and provides final medical sign-off. Finally, the System shares the encrypted report with the authorized guardian and immediately opens the Care-Plan episode. Note the architectural safeguard: the AI only computes validated psychometric scores; the actual clinical diagnosis is strictly reserved for the human expert. This ensures full regulatory compliance while cutting diagnostic wait times dramatically."

---

### Process 7.3: 7.3 Personalized Therapy & Skill-Building

* **Duration:** 3:00 Minutes (~415 words at 140 words/min)
* **Assigned Swimlane Roles:** `Clinical Expert, AI Assistant, Clinician/Therapist, System, Parent/Patient`

#### 1. Purpose & Longitudinal Therapy Context `[0:00 - 0:40]`
> 🎬 **Screen Action / Visual Cue:** Show Pool 7.3 with its 5 swimlanes

**Spoken Script:**

> "Process 7.3 models Personalized Therapy and Skill-Building. Autism intervention is not a one-time event; it is an iterative, multi-year journey involving speech therapy, occupational therapy, and behavioral interventions like ABA. This model solves the critical challenge of maintaining continuous feedback between home practice and clinical oversight, ensuring care plans stay dynamically personalized as the child grows."

#### 2. Plan Generation & Therapist Approval `[0:40 - 1:25]`
> 🎬 **Screen Action / Visual Cue:** Trace Tasks N_7_3_s, N_7_3_a1, N_7_3_b1, and N_7_3_c1

**Spoken Script:**

> "Once a care episode is initialized, the Clinical Expert establishes measurable baseline metrics, target goals, session frequencies, and escalation rules. The AI Assistant searches our clinically validated intervention catalog and drafts suggested daily activities matched to the child’s sensory tolerance. Notice that the AI's suggestions cannot go directly to the parent; the licensed Clinician/Therapist must review and formally approve the individualized plan. Once approved, the System schedules home exercises and alerts the caregiver via push notification."

#### 3. Home Practice & Gateway Evaluation `[1:25 - 2:15]`
> 🎬 **Screen Action / Visual Cue:** Trace Task N_7_3_e1, Review N_7_3_c2, and Gateway N_7_3_g

**Spoken Script:**

> "The parent conducts the exercise at home—such as speech repetition or social turn-taking—and records completion notes along with optional video snippets. The therapist reviews these session logs alongside quantifiable metrics. At Gateway N_7_3_g: 'Progress on target?', the flow branches. If the child is meeting or exceeding benchmarks, the therapist prescribes skill generalization to new environments. But if the child struggles or experiences regression, the branch diverts to an investigation of environmental barriers and clinical review."

#### 4. Versioned Care Plans & Outcome Tracking `[2:15 - 3:00]`
> 🎬 **Screen Action / Visual Cue:** Trace System Task N_7_3_v to End Event N_7_3_e

**Spoken Script:**

> "Crucially, any consequential plan adjustment requires formal therapist sign-off before being finalized. Both branches converge at System Task N_7_3_v: 'Version care plan and outcome history'. The platform archives the previous plan iteration, updates the active goal matrix, and logs a tamper-evident audit record. This prevents goal obsolescence and gives families and doctors a verifiable longitudinal trajectory of the child's developmental progress."

---

### Process 7.4: 7.4 Behavioral & Emotional Regulation Episode

* **Duration:** 3:00 Minutes (~410 words at 140 words/min)
* **Assigned Swimlane Roles:** `Patient/Parent, AI Assistant, Therapist/Counselor, Clinical Expert, System`

#### 1. Purpose & Acute Crisis Management `[0:00 - 0:40]`
> 🎬 **Screen Action / Visual Cue:** Show Pool 7.4 with Start Event 'N_7_4_s'

**Spoken Script:**

> "Process 7.4 addresses Behavioral and Emotional Regulation episodes. Children with ASD frequently experience sensory overload leading to meltdowns or severe emotional dysregulation. In conventional therapy, parents try to recall these episodes days later during clinic visits, resulting in recall bias and missed triggers. This process establishes an immediate, objective event-capture and rapid-response safety loop."

#### 2. Real-Time Logging & AI Pattern Detection `[0:40 - 1:25]`
> 🎬 **Screen Action / Visual Cue:** Trace Parent Task N_7_4_a1 to AI Tasks N_7_4_b1, b2

**Spoken Script:**

> "When a behavioral episode occurs, the parent or patient uses our streamlined mobile interface to log the event: environmental triggers like fluorescent lighting or loud noises, emotional state, duration, and coping strategies attempted. The AI Assistant immediately classifies non-diagnostic metadata and checks historical logs to identify recurring temporal or sensory patterns. In parallel, it serves the parent approved, non-pharmacological de-escalation resources, such as sensory grounding exercises."

#### 3. Escalation Decision & Safety Protocol `[1:25 - 2:15]`
> 🎬 **Screen Action / Visual Cue:** Highlight Gateway N_7_4_g ('Escalation criteria met?') and Clinical Review

**Spoken Script:**

> "The log is forwarded to the therapist’s monitoring dashboard. Now examine Gateway N_7_4_g: 'Escalation criteria met?'. The system evaluates severity: has the duration exceeded safety thresholds? Was self-injurious behavior present? If escalation criteria are met, the flow triggers an urgent notification to the Clinical Expert. The expert reviews the episode context and activates an emergency clinical safety protocol—including same-day telehealth consultation if required."

#### 4. Longitudinal Goal Correlation & Closure `[2:15 - 3:00]`
> 🎬 **Screen Action / Visual Cue:** Trace System Task N_7_4_s1 to End Event N_7_4_e

**Spoken Script:**

> "If the episode did not meet emergency thresholds, the caregiver is guided to continue skill practice. Both paths merge at System Task N_7_4_s1, where the episode outcome is permanently linked to the child's active care-plan regulation goal. This enables therapists to correlate specific sensory triggers with long-term skill progression. It transforms isolated crisis moments into structured data that guides therapeutic prevention."

---

### Process 7.5: 7.5 Medication/Treatment Effectiveness Tracking

* **Duration:** 3:00 Minutes (~420 words at 140 words/min)
* **Assigned Swimlane Roles:** `Clinician, System, Parent/Patient, AI Assistant`

#### 1. Purpose & Pharmacological Safety Context `[0:00 - 0:40]`
> 🎬 **Screen Action / Visual Cue:** Show Pool 7.5 and highlight Clinician and AI Assistant swimlanes

**Spoken Script:**

> "Respected panel, Process 7.5 governs Medication and Treatment Effectiveness Tracking. In autism management, pharmacotherapy is often prescribed for co-occurring conditions such as ADHD, severe anxiety, sleep disturbances, or aggressive behaviors. However, children with ASD are uniquely vulnerable to adverse pharmacological reactions and dosage sensitivities. This process creates a fail-safe monitoring architecture that keeps the licensed physician strictly in control."

#### 2. Prescription Setup & Parent Adherence Logging `[0:40 - 1:25]`
> 🎬 **Screen Action / Visual Cue:** Trace Clinician Task N_7_5_a1, System Task N_7_5_b1, and Parent Task N_7_5_c1

**Spoken Script:**

> "The workflow starts when a licensed Clinician approves a medication or biomedical intervention. The System logs the start date, titration schedule, target clinical indicators, and a structured monitoring protocol. In the home setting, the parent records daily adherence, observable benefits, biometric measurements, and any side effects like appetite changes or sleep disruption. This closes the feedback gap between clinical visits."

#### 3. AI Anomaly Flagging with Hard Clinical Guardrails `[1:25 - 2:15]`
> 🎬 **Screen Action / Visual Cue:** Focus on AI Assistant Task N_7_5_d1 and Clinician Review N_7_5_a2

**Spoken Script:**

> "Now look closely at Task N_7_5_d1 in the AI Assistant lane. The AI synthesizes multi-week adherence curves and checks for adverse trend deviations. Notice the explicit BPMN constraint: 'Never changes medication'. The AI is hardcoded as an analytical assistant; it cannot suggest or alter dosages. If an alarming side effect pattern emerges, it flags the exception for immediate physician attention. The Clinician reviews the synthesized trends at Task N_7_5_a2 to determine whether clinical adjustment is required."

#### 4. Gateway Decision & Audit Versioning `[2:15 - 3:00]`
> 🎬 **Screen Action / Visual Cue:** Trace Gateway N_7_5_g, Clinician Task N_7_5_y, and System Task N_7_5_v

**Spoken Script:**

> "At Gateway N_7_5_g: 'Change required?', if the medication is effective and well-tolerated, monitoring continues as planned. If adverse reactions or diminished efficacy occur, the Clinician authoritatively updates the prescription regimen. In both cases, the System versions the plan, archives past dosages, and automatically schedules the next clinical checkup. This provides complete pharmacological traceability and eliminates unmonitored medication drift."

---

### Process 7.6: 7.6 Research Data Access

* **Duration:** 3:00 Minutes (~415 words at 140 words/min)
* **Assigned Swimlane Roles:** `Researcher, Governance, System, Data Steward`

#### 1. Purpose & Health Data Ethics Context `[0:00 - 0:40]`
> 🎬 **Screen Action / Visual Cue:** Show Pool 7.6 and highlight Governance and Data Steward lanes

**Spoken Script:**

> "Process 7.6 models Research Data Access. Advancing autism research requires large longitudinal datasets, but patient privacy—especially for pediatric and neurodivergent populations—demands uncompromising protection. This model implements a zero-trust, privacy-preserving research pipeline that bridges clinical repositories with academic researchers without ever leaking protected health information (PHI)."

#### 2. Protocol Submission & Governance Review `[0:40 - 1:25]`
> 🎬 **Screen Action / Visual Cue:** Trace Researcher Task N_7_6_a1, Governance Task N_7_6_b1, and Gateway N_7_6_g

**Spoken Script:**

> "The process is triggered when an accredited research institution requests data. The researcher submits an IRB-approved research protocol detailing the hypothesis, requested data fields, and cohort criteria. In the Governance lane, our ethics committee and legal review board evaluate whether the request complies with regulatory statutes and patient consent flags collected during Process 7.1. At Gateway N_7_6_g: 'Approved?', if ethics or consent criteria fail, the request is definitively terminated."

#### 3. Automated De-Identification & Human Data Stewardship `[1:25 - 2:15]`
> 🎬 **Screen Action / Visual Cue:** Trace System Task N_7_6_c1 and Data Steward Task N_7_6_d1

**Spoken Script:**

> "Upon approval, the System queries the database and filters only participants whose guardians provided explicit research consent. It executes automated pseudonymization and k-anonymity masking. The extracted dataset is then handed to a human Data Steward. The Data Steward manually audits the cohort to enforce small-cell suppression—ensuring that rare demographic combinations cannot be reverse-engineered to identify an individual child."

#### 4. Sandboxed Analysis & Automatic Timer Expiration `[2:15 - 3:00]`
> 🎬 **Screen Action / Visual Cue:** Trace Researcher Task N_7_6_a2, System Audit N_7_6_c2, and Timer Event N_7_6_t

**Spoken Script:**

> "Once certified by the Data Steward, the researcher accesses the data within a monitored secure enclave. Raw data cannot be downloaded. Every SQL query and statistical export is logged into our immutable compliance audit trail. Notice Intermediate Timer Event N_7_6_t: 'Access period elapses'. Once the authorized 6-month or 1-year research window expires, access privileges terminate automatically. This achieves the perfect balance between open science and absolute pediatric privacy."

---

### Process 7.7: 7.7 Donation/Support Campaign

* **Duration:** 3:00 Minutes (~420 words at 140 words/min)
* **Assigned Swimlane Roles:** `Community/Coordinator, Admin/Governance, Donor, System`

#### 1. Purpose & Philanthropic Accountability Context `[0:00 - 0:40]`
> 🎬 **Screen Action / Visual Cue:** Show Pool 7.7 and highlight Community, Admin, and Donor swimlanes

**Spoken Script:**

> "Respected committee, our final model—Process 7.7—governs Donation and Support Campaigns. Many low-income families cannot afford specialized autism therapies, sensory assistive devices, or respite care. While charitable funding exists, donors often doubt whether funds reach genuine beneficiaries, while families fear public exposure. This process engineers a transparent, privacy-protected community support pipeline."

#### 2. Need Verification & Disclosure Validation `[0:40 - 1:25]`
> 🎬 **Screen Action / Visual Cue:** Trace Coordinator Task N_7_7_a1, Admin Task N_7_7_b1, and Gateway N_7_7_g

**Spoken Script:**

> "The workflow begins when a community care coordinator or verified NGO identifies a high-need patient requiring financial assistance for clinical services. The coordinator creates a verified service request. In the Admin/Governance lane, platform administrators authenticate the financial need and scrub all identifying medical details to establish a privacy-compliant public disclosure profile. Gateway N_7_7_g verifies the request: fraudulent or unverified requests are rejected immediately."

#### 3. Donor Contribution & Restricted Fund Escrow `[1:25 - 2:15]`
> 🎬 **Screen Action / Visual Cue:** Trace Donor Task N_7_7_c1, System Task N_7_7_d1, and Event N_7_7_d2

**Spoken Script:**

> "Once listed, a donor selects the campaign and contributes funds via secure payment gateway. Here is where the platform's architectural integrity shines: System Task N_7_7_d1 locks the donation into a restricted escrow ledger tied exclusively to that therapeutic service code. Funds cannot be diverted to general operating expenses. The System notifies the service coordinator that funding has cleared, authorizing delivery of the clinical service or assistive equipment."

#### 4. Direct Service Delivery & De-Identified Impact Dashboard `[2:15 - 3:00]`
> 🎬 **Screen Action / Visual Cue:** Trace Task N_7_7_a2, System Task N_7_7_d3, and Donor View N_7_7_c2

**Spoken Script:**

> "The provider delivers the approved therapeutic sessions or delivers the device. The system records verified delivery and logs aggregate clinical impact metrics—such as hours of speech therapy funded. Finally, the donor views a real-time, non-identifiable impact dashboard showing exactly how their contribution changed a child’s developmental trajectory, while preserving 100% of the family’s dignity and medical confidentiality. This brings our 7-process ecosystem full circle—connecting clinical excellence, automated efficiency, and community care."

---

