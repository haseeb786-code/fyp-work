# Meeting 5 transcript excerpts · 18 December 2026

The team supplied this Roman Urdu transcription from Google Gemini. It may contain transcription errors. The original slides were unavailable. Use the [meeting record](README.md) to distinguish instructions from estimates, examples and team decisions.

The opening at 00:00–02:16 and passages about individuals have been omitted for public release. The two photo references now refer to the [numbered engineering sheets](Engineering_Sheets.pdf). The transcription tool’s appended recap and follow-up offer have been omitted.

### 02:17 – 06:21 | Core Positioning, Diagnostic Process & Clinical Workflow (Walking Through Unshared Slides)

**Supervisor:** Achha, jo important cheezein kuch samajhni hain aapne pehle. Sabse pehla hamara hai **Diagnostic Process**, jisme yeh system hai hamara aur yeh outcomes nikal ke aate hain. Outcomes humne dekhna hai ke jab hum inputs de rahe hain to pehle to woh batayega positive hai ya negative hai, aur phir uske saath detailed reporting.

System hamara kisko help kar raha hai? **Diagnostic process** ko help kar raha hai. Diagnostic process kaun karta hai? **Doctors** karte hain, **Psychiatrists** karte hain, unke clinic mein hoti hai. To yeh software kiske liye banaya ja raha hai? **Clinical services ko improve karne ke liye.** Yeh help kisko karega? **Doctors ko**—ke woh proper tareeqe se diagnose kar sakein, unko isme yeh help out karega. Isme koi confusion nahi honi chahiye, jaise us din yeh present karte confuse ho gaya tha. Bilkul crystal clear hai ke yeh clinician ke liye hai—usi ne diagnose karna hai.

Ab do tareeqe hain: iska **business enhance** hoga, aur iske kaam ki **efficiency enhance** hogi. Pehle to yeh pata hona chahiye ke hamare yahan Pakistan mein jo psychiatrists hain, unka ratio to population kya hai—jo ke bohot adverse hai: **1 lakh (ya 1.5 lakh) bande ke liye 1 psychiatrist** hai. Bohot bada masla hai.

Ab agar yeh doctor hai, to iske paas bhi diagnostic process mein aane se pehle yeh ek **free-of-cost service** de raha hai—iski ek app hai. Us app pe agar koi parent samajhna chahta hai ke mujhe bache mein kuch symptoms nazar aa rahe hain, to woh uski site pe **questionnaires** fill karega aur submit karega. To general baat to us tak pahunch jayegi, lekin saath mein woh yeh recommend karega ke agar koi symptoms hain to aap zaroor kisi doctor ya physician ke paas jayein, aur saath mein detail bata dega ke is clinic mein yeh services bhi di ja rahi hain.

Ab aata hai doosra process: ek to general information ke liye log aate hain, check kiya aur nikal gaye—lekin ek **lead generate** ho gayi. Is lead ka record aur isko track karega jo bhi Business Development Manager clinic ke saath associated hai. Woh ek alag business cycle hai, usme hum abhi nahi jaate.

Doosra case yeh hai ke parent ne opt kar liya is doctor ke paas aana jiske paas hamara software hai. Iske paas **multiple diagnostic questionnaires** hain, kuch **exercises** hain, kuch **observations** hain—woh hamare system mein in hongi: **questionnaires, videos, clinical/clinician questionnaires, caregiver questionnaires** (parent ya jo bhi saath hai, unki taraf se feedback). Ab system mein jayega, wahan kuch **algorithms** honge, **classifiers** lage honge autism ke upar—woh diagnose mein assist karenge aur results is tarah se hamare paas aa jayenge.

### 06:22 – 11:22 | System Architecture, Stakeholders, Outputs & AI Pipeline

**Supervisor:** Yeh iska **general architecture** hai. Is architecture mein aapko hardware aur software ke components nazar aa rahe hain. Parent apni kisi bhi device (mobile, laptop, desktop) jahan internet available hai, wahan se apni information input karega. Uske baad yahan andar kuch steps hain jo abhi humne black-box rakhe hue hain. Idhar se **therapist** bhi apni information dalega—parent aur therapist ek se zyada bhi ho sakte hain. System ke saath kuch **training datasets** aur **medical records** pade hue hain jo isko train karne mein help out kar rahe hain, aur phir uski base pe aapki information nikal rahi hai.

Main stakeholders kaun hain? **Physicians**, **Therapists**, aur **Parents**. Outcomes humein kya chahiye? Sirf saade-saade 4 points:

1. **Clinical Decision Support**
2. **Evidence**
3. **Review Treatment Plans**
4. **Follow-up Schedules & Progress Reports**

Is application ko banane ke fayde kya hain? **Early accurate detection**, **personalized treatment plan**, **monitoring progress**, aur **supporting users**.

Agar main iske architecture ko mazeed generalize karoon: yeh hamari **data sources** hain, yeh hamari **outputs** hain, aur in teen (Physician, Therapist, Parent) ke apne workflows hain jo system ke saath judenge. Physician patient data/reports review karega aur diagnostic plan confirm karega; therapist apna kaam karega; parents apna kaam karenge. System apne andar processing kaise kar raha hai: **data processing, cleaning, tokenization** waghera. Overall pipeline aisi ban rahi hai: **Inputs → Pre-processing → Transformers → Output Layers → Results**. Is tarah se bana lein ya doosri tarah se, all up to you. Isi ke ird-gird hamara system daud raha hai, isse bahar nahi ja raha.

Abhi is waqt jo **As-Is** therapy aise chalti hai: *Concern → Screening → Referral → Assessment → Diagnosis → Therapy → Follow-ups*. Yeh current process hai.

Capabilities kya hain? **Families' engagement**, **Assessment**, **Therapies**, **Coordination**, aur **Governance**. Kahan-kahan AI involve hoga? **Questionnaires**, **progress checking**, **clinical history**, **evidence reviews**—baaki kahin pe AI involve nahi hai.

### 11:23 – 15:25 | To-Be Process, Quality Attributes, 4+1 Views & Layered Architecture

**Supervisor:** Ab **To-Be** process kaise hoga? Parents questionnaire fill karenge, therapist apni information feed karega. ASD system ke paas process run hoga (AI), woh information **Physician** ke paas jayegi, Physician usme apni input add karega ya **approve** karega. **Human-in-the-loop** hai—**AI-assisted** hai, **autonomous AI system nahi hai**. Aur phir results nikal ke bahar aate hain. Pehle As-Is tha, ab To-Be mein yeh chalega.

Data packets kya use ho rahe hain: **Child**, **Consent**, waghera. Important quality attributes jo saath chalenge: **Privacy of information**, **Safety & Security**, **Accuracy**, **Modifiability**, aur **Performance**.

Hamara overall architecture **4+1 View Model** mein banega: **Logical, Development, Process, Physical**, aur center mein **Use Cases / Scenarios** har step ke liye. Context mein kaun hai? Parents, Therapist, Physician, Hospital, Scheduler, AI Engine, aur center mein hamara ASD Care System.

UI aur layers kaise hongi:

* **UI Layer:** Parents interface, Therapist interface, Physician interface, aur Administrator console.
* **Business Logic Layer:** In sab ke processes aur role-based access yahan flow karenge.
* **AI Layer & Services / Persistence Layer:** AI processing aur backend services.

AI pipeline kaise kaam karegi: jab hum data ingest karenge—**video, text, voice** (bache ke mutaliq jo bhi information aayi) + **doctor ke parameters**—woh **NLP (Natural Language Processing)** steps se guzregi. Architecture mein ja ke hum multiple methods test karenge ke kaunsa reality ke sabse qareeb result deta hai. Uske baad workflow, message passing sequence between data objects, aur code generation.

### 15:26 – 23:52 | Sheet 1: Scrum Engineering, Teams, QA Verification & User Validation

**Supervisor:** Ab karna humne yeh hai: yeh wali slides main aapke hawale karta hoon. Aapne iske upar **Epics** banani hain. Main samjhata hoon *(starts drawing Sheet 1 — `sheet 1`)*.

Sabse pehle hum banate hain **Product Backlog**. Yeh banane wala hota hai **Product Owner (Business Analyst)**. Isme hamesha **Epics** ke naam hote hain (`Epic 1`, `Epic 2`, `Epic 3`, `Epic 4`...).

Iske neeche banegi development—woh handle karega **Scrum Master (Project Manager)**. Uske paas teams hoti hain:

1. **System Analysis** team
2. **Architecture & Design** team
3. **Coding** team
4. **Testing & QA** team
5. **Deployment** team

Yeh sabse pehle select karta hai **Epic 1**. Har epic ka time hota hai **1 se 4 hafte maximum**. Epic ke andar aati hain aapki **User Stories** (`US 1`, `US 2`, `US 3`...). Uske baad hoti hai **Daily Planning (`Daily Plg`)** jisme 3 columns hote hain: **To Do | In Progress | Done**. Yahan se **24 hours** ka cycle chalta hai: *System Analysis → Architecture & Design → Coding → Testing & QA → Deployment*.

Uske baad do gates aate hain:

1. **QA — Verification:** Agar **Fail** ho to wapas **Code** mein jayega; agar **Pass** ho to aage jayega.
2. **User — Validation:** Yeh user karta hai. Agar **Fail** ho to wapas revision/code mein; agar **Pass** ho to aapka **Increment** lagta hai (ek complete working piece of software).

Isi tarah **Epic 2** chalegi aur **Epic 3** chalegi. Aapke case mein chunkay 3 log kaam kar rahe hain, to Epic 1 ek implement karega, Epic 2 doosra, Epic 3 teesra. Do cheezein pehle ban jaati hain: **Business Architecture** aur **Solution Architecture**.

### 23:53 – 34:00 | Module Ownership, Separate Grading, Test Scripts & Full Artifact Chain

**Supervisor:** Ab humne **module-wise** implement karna hai: Parents wala kaam end-to-end, Therapist wala end-to-end, Physician/Admin wala alag—3 log, 3 kaam. Har banda apna module lead karega. Epic 1 mein Parents-related modules (1–4 weeks), Epic 2 mein Therapist-related, Epic 3/4 mein baaki—yeh core implementation hogi, phir NLP wali implementation.

Isse fayda yeh hoga ke jo kaam kar raha hai woh grade le lega aur jo nahi kar raha woh nahi lega—kisi ke upar bojh nahi aayega. Maine project ko split/separate kar diya hai. Aakhir mein **Integration** hogi, aur integration tabhi hogi jab sab **Business Architecture, Solution Architecture, aur coding/design principles** same follow karein.

Har **User Story** ke saath kya-kya zaroori hai:

1. **User Story + Success Criteria** (likhna zaroori hai).
2. **User Interface (UI)** (pehle look & feel discuss hoga, phir banegi).
3. **Test Cases:** Jaise aapne pehle likhe the aise nahi likhne! Sahi tareeqa yeh hai: **Test Case Name → Test Script → Test Data → Expected Results**. Ek User Story ka ek test case nahi hota—multiple test cases run hote hain, isko **Test Group** kehte hain.
4. **Use Case (Detailed):** User Story se backend classes, design, aur message passing sequence nikalne ke liye detailed Use Case likhenge.
5. **Activity Diagram** → **Class Diagram** (text mein se objects identify honge) → **Code** → **Code Review & Testing** → **Integration**.

Har week mein aap ek epic ka poora chalta hua cycle la ke mujhe dikhayenge (running software + PPT). Pehli 2 epics pe time lagega, teesri khud-ba-khud chalna shuru ho jayegi. **Tuesday** ko main har individual ko uska task de doonga, lekin pehle aap khud study karke apni division bana ke layein. Yaad rakhein: epics aapas mein zyada dependent nahi hotin; database level pe aapas mein connect ho sakti hain.

### 34:01 – 39:15 | Video Inputs, Timeline Pressure, Messaging Rules & Attendance Warning

**Student:** Sir, jo videos ki aapne baat ki, woh videos kis tarah ki hongi—like child ki?
**Supervisor:** Filhaal usko chhodo. Humein sirf itna pata hai ke patient ka data in karna hai—chahe text ho, JPG ho, MP4 ho ya MP3, sab input files hi hain. Abhi sirf **file handling** karni hai. Baad mein engine decide karega kis type ko kaise process karna hai.

Pehle aapne khud se project breakdown karna hai, Epics banani hain, aur apni-apni PPTs banani hain (aap apni presentation, aap apni presentation).

[Personal comments and individual attendance discussion omitted. The supervisor required attendance at scheduled meetings and individual preparation for assessment.]

Doosri baat: **mujhe shaam 5 baje ke baad messages pasand nahi hain.** Subah early hours mein message karein, office mein hota hoon to reply milega. Shaam ya raat ka koi message na main dekhoonga na reply karoonga.

Agle hafte thoda easy pace pe lekin pressure le ke chalna hai; usse agle hafte tez chalna hoga. Midterm ke baad 2 hafte guzar gaye, sirf **5 hafte** reh gaye hain aur **30% implementation** karni hai. Agar 6 epics hain to kam az kam **3 epics** implement ho jani chahiyein—har bande ke paas 5 hafte hain, aur pehli epic pehle hafte ke baad dikhani hai.

### 39:16 – 46:45 | Sheet 2: UI Templates, Domain Objects (Classes) & Database Mapping

**Supervisor:** Ab aate hain application banti kaise hai *(starts drawing Sheet 2 — `sheet 2`)*. Jab bhi UI design karte hain, hum target language mein **4 tarah ke Form Templates** bana ke rakh dete hain:

1. **Dashboards:** Login ke baad (pehle splash screen → login → dashboard). Upar **Menu** aur side pe **Quick Menu** (icons/links jaise Walk-in, Patient Information, Doctor Information, Appointments, Patient History—click karo to usi ke andar open ho).
2. **Base Forms:** Simple dialogs jahan text ya ek text field aur sirf ek button (`OK` / `Save`) hota hai.
3. **Data Management Forms (Single-Entity CRUD):** Upar `Id` aur fields, neeche database navigation buttons (`<< | < | > | >>` — First, Previous, Next, Last) aur CRUD action buttons (**Create | Edit | Delete | Save | Cancel**).
4. **Master-Detail Forms:** Bilkul Data Management Form jaisa (`Id`, fields, navigation, CRUD buttons), lekin darmiyan mein ek **Detail Table/Grid** hota hai. Jaise upar **Child** select karte ja rahe hain, neeche uska **Treatment Plan** change hota ja raha hai (ya child + treatment plan + feedback).

In forms ke peeche kya hota hai?

* **Middle Layer — Object / Class (`Data Type`):** Jaise `Child` class (`Id`, attributes)—navigation buttons (`First/Prev/Next/Last`) is object ke records se link hote hain.
* **Bottom Layer — Database Tables:** `Child` table (`rec 1, 2, 3...`), `Doctor` table, `Therapist` table, `Treatment Plan` table. `Child` table Data Management Form aur Master-Detail ke Master section se bind hota hai, aur `Treatment Plan` table Master-Detail ke Detail grid se bind hota hai.

### 46:46 – 50:46 | Required deliverables for next week

**Supervisor:** Aaj date kya hai? **December 18, 2026**. Meeting number **5**. Project: *AI Assisted Diagnostic and Treatment Management (ASD)*.

[Individual attendance and marks omitted.]

**Next week ka task — yeh 4 cheezein aapne bana ke laani hain:**

1. **Business Architecture**
2. **Solution Architecture**
3. **Product Backlog**
4. **Software Development Plan**

Chalo ji, yeh dono pages saath pakdo.
