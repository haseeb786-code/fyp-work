import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]  # Blank slide

    # Theme Colors
    BG_DARK = RGBColor(11, 25, 44)        # #0B192C Dark Navy
    CARD_BG = RGBColor(26, 43, 76)        # #1A2B4C Deep Blue Card
    ACCENT_CYAN = RGBColor(0, 210, 255)   # #00D2FF Glowing Cyan
    ACCENT_TEAL = RGBColor(0, 168, 150)   # #00A896 Teal
    TEXT_LIGHT = RGBColor(245, 247, 250)  # Off white
    TEXT_MUTED = RGBColor(160, 174, 192)  # Gray
    ACCENT_RED = RGBColor(255, 99, 99)    # Warning Red
    ACCENT_AMBER = RGBColor(255, 179, 71) # Gold/Amber
    ACCENT_GREEN = RGBColor(46, 213, 115) # Emerald Green

    def add_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    def add_header(slide, tag_text, title_text, subtitle_text):
        # Header Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.4), Inches(3.2), Inches(0.35))
        badge.fill.solid()
        badge.fill.fore_color.rgb = CARD_BG
        badge.line.color.rgb = ACCENT_CYAN
        badge.line.width = Pt(1)
        tf_b = badge.text_frame
        tf_b.text = tag_text
        tf_b.paragraphs[0].font.size = Pt(10)
        tf_b.paragraphs[0].font.bold = True
        tf_b.paragraphs[0].font.color.rgb = ACCENT_CYAN
        tf_b.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Title
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.7), Inches(0.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = TEXT_LIGHT

        # Subtitle
        p2 = tf.add_paragraph()
        p2.text = subtitle_text
        p2.font.size = Pt(12)
        p2.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 1: TITLE SLIDE
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1)

    # Decorative background card
    decor = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9))
    decor.fill.solid()
    decor.fill.fore_color.rgb = CARD_BG
    decor.line.color.rgb = ACCENT_CYAN
    decor.line.width = Pt(1.5)

    # University Badge
    u_badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.3), Inches(1.3), Inches(4.5), Inches(0.4))
    u_badge.fill.solid()
    u_badge.fill.fore_color.rgb = BG_DARK
    u_badge.line.color.rgb = ACCENT_CYAN
    u_badge.line.width = Pt(1)
    tf_u = u_badge.text_frame
    tf_u.text = "CUST • DEPARTMENT OF SOFTWARE ENGINEERING"
    tf_u.paragraphs[0].font.size = Pt(11)
    tf_u.paragraphs[0].font.bold = True
    tf_u.paragraphs[0].font.color.rgb = ACCENT_CYAN
    tf_u.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Project Title Box
    t_box = s1.shapes.add_textbox(Inches(1.3), Inches(1.85), Inches(10.7), Inches(2.2))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True
    
    p_main = tf_t.paragraphs[0]
    p_main.text = "AI-Assisted Autism Spectrum Disorder (ASD)\nCare & Management Platform"
    p_main.font.size = Pt(32)
    p_main.font.bold = True
    p_main.font.color.rgb = TEXT_LIGHT

    p_sub = tf_t.add_paragraph()
    p_sub.text = "A Human-in-the-Loop Digital Health Prototype for Care Coordination & Personalized Skill Management"
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = ACCENT_CYAN
    p_sub.space_before = Pt(10)

    # Divider line
    div = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.3), Inches(4.3), Inches(10.7), Inches(0.02))
    div.fill.solid()
    div.fill.fore_color.rgb = ACCENT_CYAN
    div.line.fill.background()

    # Team Members Box
    team_box = s1.shapes.add_textbox(Inches(1.3), Inches(4.5), Inches(10.7), Inches(1.8))
    tf_team = team_box.text_frame
    tf_team.word_wrap = True

    p_th = tf_team.paragraphs[0]
    p_th.text = "DEVELOPMENT TEAM (BSSE 2026–2027):"
    p_th.font.size = Pt(12)
    p_th.font.bold = True
    p_th.font.color.rgb = ACCENT_AMBER

    # Team cards
    members = [
        ("Abdul Haseeb", "Team Lead / AI Workflow Architect"),
        ("Muhammad Taha", "Backend & Security Engineer"),
        ("Raja Mustafa", "Frontend & Mobile PWA Engineer")
    ]
    
    left_start = Inches(1.3)
    card_w = Inches(3.4)
    gap = Inches(0.25)

    for i, (name, role) in enumerate(members):
        m_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_start + i * (card_w + gap), Inches(4.9), card_w, Inches(1.3))
        m_card.fill.solid()
        m_card.fill.fore_color.rgb = BG_DARK
        m_card.line.color.rgb = ACCENT_CYAN
        m_card.line.width = Pt(1)
        tf_m = m_card.text_frame
        tf_m.vertical_anchor = MSO_ANCHOR.MIDDLE
        
        pm1 = tf_m.paragraphs[0]
        pm1.text = name
        pm1.font.size = Pt(15)
        pm1.font.bold = True
        pm1.font.color.rgb = TEXT_LIGHT
        pm1.alignment = PP_ALIGN.CENTER
        
        pm2 = tf_m.add_paragraph()
        pm2.text = role
        pm2.font.size = Pt(10)
        pm2.font.color.rgb = ACCENT_CYAN
        pm2.alignment = PP_ALIGN.CENTER

    # ==========================================
    # SLIDE 2: PROBLEM STATEMENT (DIAGRAMMATIC)
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2)
    add_header(s2, "CLINICAL & HUMAN CRISIS", "Problem Statement: The Broken Autism Care Journey in Pakistan", "Why Autism Care is in Crisis: Information Fragmentation, Delayed Intervention & Caregiver Burnout")

    # 3 Stat Cards on Top
    stats = [
        ("1 in 100 Children", "Affected by ASD in South Asia with severely delayed screening intake (average diagnosis at age 4-6).", ACCENT_RED),
        ("< 50 Specialists", "Severe shortage of certified child psychiatrists and ABA therapists in Pakistan.", ACCENT_AMBER),
        ("40% Time Wasted", "Clinicians spend 40% of their consultation hours on manual, repetitive paperwork & history taking.", ACCENT_CYAN)
    ]
    stat_left = Inches(0.8)
    stat_w = Inches(3.75)
    stat_gap = Inches(0.22)
    for i, (num, desc, col) in enumerate(stats):
        sc = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, stat_left + i*(stat_w + stat_gap), Inches(1.8), stat_w, Inches(1.4))
        sc.fill.solid()
        sc.fill.fore_color.rgb = CARD_BG
        sc.line.color.rgb = col
        sc.line.width = Pt(1.5)
        tf_sc = sc.text_frame
        p_n = tf_sc.paragraphs[0]
        p_n.text = num
        p_n.font.size = Pt(20)
        p_n.font.bold = True
        p_n.font.color.rgb = col
        p_d = tf_sc.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(10)
        p_d.font.color.rgb = TEXT_LIGHT
        p_d.space_before = Pt(4)

    # Diagrammatic Flow Title
    dt_box = s2.shapes.add_textbox(Inches(0.8), Inches(3.35), Inches(11.7), Inches(0.4))
    tf_dt = dt_box.text_frame
    p_flow = tf_dt.paragraphs[0]
    p_flow.text = "THE CURRENT AS-IS DISCONNECTED CYCLE (WHAT PATIENTS & FAMILIES SUFFER):"
    p_flow.font.size = Pt(11)
    p_flow.font.bold = True
    p_flow.font.color.rgb = ACCENT_AMBER

    # Flow Cards (5 Steps with Arrows)
    steps = [
        ("1. Disconnected Care", "Parents consult 4-5 isolated clinics (Speech, OT, Psych, Neuro) with zero shared data.", ACCENT_RED),
        ("2. Repetitive History", "Exhausted parents repeatedly fill 15-page developmental questionnaires at every new visit.", ACCENT_AMBER),
        ("3. Lost Paper Records", "Crucial therapy notes, reaction logs, and developmental milestones are lost or forgotten.", ACCENT_RED),
        ("4. At-Home Void", "Zero guided home therapy between appointments. Parents feel helpless during daily meltdowns.", ACCENT_AMBER),
        ("5. Caregiver Burnout", "High family stress, inconsistent skill progression, and unmeasured developmental regression.", ACCENT_RED)
    ]
    flow_left = Inches(0.8)
    flow_w = Inches(2.15)
    flow_gap = Inches(0.24)
    for i, (title, text, col) in enumerate(steps):
        fc = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, flow_left + i*(flow_w + flow_gap), Inches(3.8), flow_w, Inches(3.0))
        fc.fill.solid()
        fc.fill.fore_color.rgb = CARD_BG
        fc.line.color.rgb = col
        fc.line.width = Pt(1)
        tf_fc = fc.text_frame
        p_t = tf_fc.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = col
        p_m = tf_fc.add_paragraph()
        p_m.text = text
        p_m.font.size = Pt(10.5)
        p_m.font.color.rgb = TEXT_LIGHT
        p_m.space_before = Pt(8)

        # Arrow between cards
        if i < len(steps) - 1:
            arr = s2.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, flow_left + i*(flow_w + flow_gap) + flow_w + Inches(0.04), Inches(5.1), Inches(0.16), Inches(0.25))
            arr.fill.solid()
            arr.fill.fore_color.rgb = ACCENT_CYAN
            arr.line.fill.background()

    # ==========================================
    # SLIDE 3: CONTEXT DIAGRAM & ALL USERS WORKFLOW
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3)
    add_header(s3, "SYSTEM CONTEXT & STAKEHOLDERS", "System Context Diagram: Multi-User Workflow Ecosystem", "Unified Digital Hub Connecting Doctors, Parents, Patients, Donors & Community")

    # Central Hub
    center_hub = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.7), Inches(2.8), Inches(3.9), Inches(3.8))
    center_hub.fill.solid()
    center_hub.fill.fore_color.rgb = CARD_BG
    center_hub.line.color.rgb = ACCENT_CYAN
    center_hub.line.width = Pt(2.5)
    tf_ch = center_hub.text_frame
    tf_ch.vertical_anchor = MSO_ANCHOR.MIDDLE
    
    pch1 = tf_ch.paragraphs[0]
    pch1.text = "AI-ASSISTED ASD CARE & MANAGEMENT PLATFORM"
    pch1.font.size = Pt(14)
    pch1.font.bold = True
    pch1.font.color.rgb = ACCENT_CYAN
    pch1.alignment = PP_ALIGN.CENTER

    pch2 = tf_ch.add_paragraph()
    pch2.text = "• Central Clinical Data Repository\n• Supervised AI Workflow Coordinator\n• RAG Evidence Protocol Engine\n• Immutable Audit & Dynamic Consent\n• Telehealth & Analytics Engine"
    pch2.font.size = Pt(10)
    pch2.font.color.rgb = TEXT_LIGHT
    pch2.space_before = Pt(8)

    # Surrounding Stakeholder Cards
    # 1. Doctors / Clinicians (Top-Left)
    doc_card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(3.6), Inches(2.2))
    doc_card.fill.solid()
    doc_card.fill.fore_color.rgb = CARD_BG
    doc_card.line.color.rgb = ACCENT_CYAN
    doc_card.line.width = Pt(1.5)
    tf_doc = doc_card.text_frame
    p_d1 = tf_doc.paragraphs[0]
    p_d1.text = "👨‍⚕️ CLINICIANS & THERAPISTS"
    p_d1.font.size = Pt(13)
    p_d1.font.bold = True
    p_d1.font.color.rgb = ACCENT_CYAN
    p_d2 = tf_doc.add_paragraph()
    p_d2.text = "• Review AI-summarized M-CHAT screening\n• Access unified longitudinal timeline\n• Author & approve personalized care plans\n• Supervise & sign-off AI activity drafts"
    p_d2.font.size = Pt(9.5)
    p_d2.font.color.rgb = TEXT_LIGHT

    # 2. Parents / Caregivers (Bottom-Left)
    parent_card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.3), Inches(3.6), Inches(2.3))
    parent_card.fill.solid()
    parent_card.fill.fore_color.rgb = CARD_BG
    parent_card.line.color.rgb = ACCENT_GREEN
    parent_card.line.width = Pt(1.5)
    tf_par = parent_card.text_frame
    p_p1 = tf_par.paragraphs[0]
    p_p1.text = "👨‍👩‍👧 PARENTS & CAREGIVERS"
    p_p1.font.size = Pt(13)
    p_p1.font.bold = True
    p_p1.font.color.rgb = ACCENT_GREEN
    p_p2 = tf_par.add_paragraph()
    p_p2.text = "• Complete digital developmental intake\n• Execute assigned home skill tasks\n• Log daily behavior & medication effects\n• Manage doctor-specific privacy consent"
    p_p2.font.size = Pt(9.5)
    p_p2.font.color.rgb = TEXT_LIGHT

    # 3. Patients (Autistic Children / Guests) (Top-Right)
    patient_card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.9), Inches(1.8), Inches(3.6), Inches(1.5))
    patient_card.fill.solid()
    patient_card.fill.fore_color.rgb = CARD_BG
    patient_card.line.color.rgb = ACCENT_AMBER
    patient_card.line.width = Pt(1.5)
    tf_pat = patient_card.text_frame
    p_pt1 = tf_pat.paragraphs[0]
    p_pt1.text = "🧒 PATIENTS (AUTISTIC CHILDREN / GUESTS)"
    p_pt1.font.size = Pt(12)
    p_pt1.font.bold = True
    p_pt1.font.color.rgb = ACCENT_AMBER
    p_pt2 = tf_pat.add_paragraph()
    p_pt2.text = "• Accessible gamified skill activities\n• Voice & visual communication aids\n• Low-sensory interactive routines"
    p_pt2.font.size = Pt(9.5)
    p_pt2.font.color.rgb = TEXT_LIGHT

    # 4. Donors & Philanthropists (Middle-Right)
    donor_card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.9), Inches(3.5), Inches(3.6), Inches(1.5))
    donor_card.fill.solid()
    donor_card.fill.fore_color.rgb = CARD_BG
    donor_card.line.color.rgb = ACCENT_RED
    donor_card.line.width = Pt(1.5)
    tf_don = donor_card.text_frame
    p_dn1 = tf_don.paragraphs[0]
    p_dn1.text = "🤝 DONORS & PHILANTHROPISTS"
    p_dn1.font.size = Pt(12)
    p_dn1.font.bold = True
    p_dn1.font.color.rgb = ACCENT_RED
    p_dn2 = tf_don.add_paragraph()
    p_dn2.text = "• Transparent aggregate impact metrics\n• Sponsor therapy sessions for needy families\n• De-identified outcome verification"
    p_dn2.font.size = Pt(9.5)
    p_dn2.font.color.rgb = TEXT_LIGHT

    # 5. Blogging & Community (Bottom-Right)
    comm_card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.9), Inches(5.2), Inches(3.6), Inches(1.5))
    comm_card.fill.solid()
    comm_card.fill.fore_color.rgb = CARD_BG
    comm_card.line.color.rgb = ACCENT_CYAN
    comm_card.line.width = Pt(1.5)
    tf_com = comm_card.text_frame
    p_cm1 = tf_com.paragraphs[0]
    p_cm1.text = "🌐 BLOGGING & CARE COMMUNITY"
    p_cm1.font.size = Pt(12)
    p_cm1.font.bold = True
    p_cm1.font.color.rgb = ACCENT_CYAN
    p_cm2 = tf_com.add_paragraph()
    p_cm2.text = "• Clinically verified awareness blogs\n• Caregiver peer-to-peer support forums\n• Shared sensory diet & coping strategies"
    p_cm2.font.size = Pt(9.5)
    p_cm2.font.color.rgb = TEXT_LIGHT

    # ==========================================
    # SLIDE 4: PROPOSED SOLUTION & INNOVATION
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4)
    add_header(s4, "THE PROPOSED SOLUTION", "How Our Platform Solves the Problem: 4 Innovation Pillars", "Supervised Human-in-the-Loop AI Transforming Autism Care from Fragmentation to Precision")

    pillars = [
        ("Pillar 1: Standardized Digital Intake", 
         "Standardized M-CHAT-R/F intake screening through a caregiver mobile app. Eliminates repetitive manual forms, validates data completeness automatically, and prepares clinicians before the child enters the clinic.",
         "📋 Zero Form Redundancy", ACCENT_CYAN),
        
        ("Pillar 2: Supervised AI Coordinator (RAG)", 
         "RAG-powered AI summarizes years of notes into a 1-page timeline, identifies missing observation data, and drafts personalized therapy activities from an approved evidence library. Saves 40% clinician documentation time.",
         "🤖 40% Clinician Time Saved", ACCENT_GREEN),
        
        ("Pillar 3: Unified Longitudinal Timeline", 
         "Single secure cloud source of truth connecting speech therapists, clinical psychologists, and pediatricians. Tracks developmental milestones, medication side-effects, and behavioral triggers across time.",
         "📈 Longitudinal Tracking", ACCENT_AMBER),
        
        ("Pillar 4: Empowered Home Skill Building", 
         "Bridges the critical gap between clinic visits by giving parents structured micro-tasks, sensory coping routines, and instant logging. Turns parents into active, empowered co-therapists.",
         "🏡 Active Home Therapy", ACCENT_RED)
    ]

    p_left = Inches(0.8)
    p_w = Inches(2.75)
    p_gap = Inches(0.24)
    for i, (title, body, metric, col) in enumerate(pillars):
        card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, p_left + i*(p_w + p_gap), Inches(1.8), p_w, Inches(4.9))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = col
        card.line.width = Pt(1.5)
        tf_c = card.text_frame
        
        # Badge
        pb = tf_c.paragraphs[0]
        pb.text = metric
        pb.font.size = Pt(11)
        pb.font.bold = True
        pb.font.color.rgb = col
        
        # Title
        pt = tf_c.add_paragraph()
        pt.text = title
        pt.font.size = Pt(14)
        pt.font.bold = True
        pt.font.color.rgb = TEXT_LIGHT
        pt.space_before = Pt(8)
        
        # Body
        pbd = tf_c.add_paragraph()
        pbd.text = body
        pbd.font.size = Pt(10.5)
        pbd.font.color.rgb = TEXT_LIGHT
        pbd.space_before = Pt(10)

    # ==========================================
    # SLIDE 5: SYSTEM ARCHITECTURE & AI SAFETY MODEL
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5)
    add_header(s5, "ARCHITECTURE & CLINICAL SAFETY", "Technical Architecture, AI Safety Boundary & Implementation Plan", "Engineered for Clinical Governance, Zero Autonomous Risk, and Rigorous Evaluation")

    # Left Box: 4-Tier Architecture
    arch_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    arch_box.fill.solid()
    arch_box.fill.fore_color.rgb = CARD_BG
    arch_box.line.color.rgb = ACCENT_CYAN
    arch_box.line.width = Pt(1.5)
    tf_a = arch_box.text_frame
    
    pa_h = tf_a.paragraphs[0]
    pa_h.text = "🏛️ 4-TIER ROBUST ARCHITECTURE"
    pa_h.font.size = Pt(14)
    pa_h.font.bold = True
    pa_h.font.color.rgb = ACCENT_CYAN

    arch_tiers = [
        ("Tier 1: Client Experience Layer", "Caregiver Mobile App (Flutter) + Clinician Web Portal (Next.js)"),
        ("Tier 2: API & Consent Enforcement", "FastAPI Gateway, JWT Auth, Granular Guardian Consent Guard"),
        ("Tier 3: Supervised AI Coordinator", "LangChain/LlamaIndex, Clinical Protocol Vector DB (RAG)"),
        ("Tier 4: Clinical Data & Audit Repository", "PostgreSQL Longitudinal Store, Immutable Audit Trail, De-identification")
    ]
    for name, detail in arch_tiers:
        p1 = tf_a.add_paragraph()
        p1.text = "• " + name
        p1.font.size = Pt(11)
        p1.font.bold = True
        p1.font.color.rgb = ACCENT_AMBER
        p1.space_before = Pt(6)
        p2 = tf_a.add_paragraph()
        p2.text = "   " + detail
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_LIGHT

    # Right Box Top: Red Wall AI Safety Boundary
    safety_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(1.8), Inches(5.4), Inches(2.6))
    safety_box.fill.solid()
    safety_box.fill.fore_color.rgb = CARD_BG
    safety_box.line.color.rgb = ACCENT_RED
    safety_box.line.width = Pt(2)
    tf_s = safety_box.text_frame
    
    ps_h = tf_s.paragraphs[0]
    ps_h.text = "🛑 STRICT AI SAFETY BOUNDARY (HUMAN-IN-THE-LOOP)"
    ps_h.font.size = Pt(13)
    ps_h.font.bold = True
    ps_h.font.color.rgb = ACCENT_RED

    safety_rules = [
        "❌ AI CANNOT autonomously diagnose ASD (Clinical diagnostic liability avoided).",
        "❌ AI CANNOT prescribe or adjust medications under any circumstance.",
        "✅ All AI recommendations are NON-BINDING DRAFTS requiring human clinician sign-off.",
        "✅ 100% auditable model versioning, prompt logs, and clinician override rate tracking."
    ]
    for r in safety_rules:
        pr = tf_s.add_paragraph()
        pr.text = r
        pr.font.size = Pt(9.5)
        pr.font.color.rgb = TEXT_LIGHT
        pr.space_before = Pt(4)

    # Right Box Bottom: FYP Roadmap & Success Metrics
    road_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(4.6), Inches(5.4), Inches(2.2))
    road_box.fill.solid()
    road_box.fill.fore_color.rgb = CARD_BG
    road_box.line.color.rgb = ACCENT_GREEN
    road_box.line.width = Pt(1.5)
    tf_r = road_box.text_frame
    
    pr_h = tf_r.paragraphs[0]
    pr_h.text = "🎯 EVALUATION METRICS & ROADMAP"
    pr_h.font.size = Pt(13)
    pr_h.font.bold = True
    pr_h.font.color.rgb = ACCENT_GREEN

    metrics = [
        ("Functional Integrity", "All core BPMN workflows operational with 0 data loss."),
        ("AI Factuality Score", "> 90% grounded clinical summaries with < 5% hallucination rate."),
        ("Clinician Time Savings", "Documented 30–40% reduction in case prep & intake time."),
        ("Usability Evaluation", "System Usability Scale (SUS) Score > 75 across pilot clinicians.")
    ]
    for m_title, m_desc in metrics:
        pm = tf_r.add_paragraph()
        pm.text = f"• {m_title}: {m_desc}"
        pm.font.size = Pt(9.5)
        pm.font.color.rgb = TEXT_LIGHT
        pm.space_before = Pt(3)

    # Save presentation
    output_dir = r"C:\Users\haseeb\Desktop\fyp\finalized ausitm fyp project"
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, "AI_Autism_Care_Platform_FYP_Defense.pptx")
    prs.save(out_file)
    print(f"Presentation successfully saved at: {out_file}")

if __name__ == "__main__":
    create_presentation()
