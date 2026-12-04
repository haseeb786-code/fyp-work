"""
Generate a professional Word document containing:
  1. Title / Cover page
  2. Organizational Structure (hierarchy table + role descriptions)
  3. BPMN Workflow Diagrams (pool/swimlane tables for each of 7 workflows)
  4. Governance & Safety section summary
"""
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy, datetime, os

# ─────────────────────────────────────────────
# COLOUR PALETTE
# ─────────────────────────────────────────────
C_DARK_BLUE   = RGBColor(0x1d, 0x4e, 0xd8)   # header text
C_MID_BLUE    = RGBColor(0x1e, 0x3a, 0x5f)   # table header bg
C_LIGHT_BLUE  = RGBColor(0xdb, 0xea, 0xfe)   # accent row bg
C_POOL_HDR    = RGBColor(0x0f, 0x17, 0x2a)   # BPMN pool header bg
C_POOL_TEXT   = RGBColor(0xff, 0xff, 0xff)   # BPMN pool header text
C_GW          = RGBColor(0xf5, 0xf3, 0xff)   # gateway row bg
C_TASK        = RGBColor(0xf0, 0xfd, 0xf4)   # task row bg
C_MSG         = RGBColor(0xff, 0xf1, 0xf2)   # message row bg
C_WHITE       = RGBColor(0xff, 0xff, 0xff)
C_GREY_BG     = RGBColor(0xf8, 0xfa, 0xfc)
C_BLACK       = RGBColor(0x0f, 0x17, 0x2a)
C_ORG_CEO     = RGBColor(0x1d, 0x4e, 0xd8)
C_ORG_DIR     = RGBColor(0x06, 0x95, 0x8e)
C_ORG_MGR     = RGBColor(0x7c, 0x3a, 0xed)

doc = Document()

# ─────────────────────────────────────────────
# PAGE MARGINS
# ─────────────────────────────────────────────
for section in doc.sections:
    section.left_margin   = Cm(2.0)
    section.right_margin  = Cm(2.0)
    section.top_margin    = Cm(2.2)
    section.bottom_margin = Cm(2.2)

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def set_cell_bg(cell, hex_color: str):
    """Set table cell background colour via XML."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  hex_color)
    tcPr.append(shd)

def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side in ['top','left','bottom','right']:
        el = OxmlElement(f'w:{side}')
        el.set(qn('w:val'),   kwargs.get('val',   'single'))
        el.set(qn('w:sz'),    kwargs.get('sz',    '4'))
        el.set(qn('w:space'), '0')
        el.set(qn('w:color'), kwargs.get('color', 'CCCCCC'))
        tcBorders.append(el)
    tcPr.append(tcBorders)

def add_run(para, text, bold=False, italic=False,
            size=10, color=None, font='Calibri'):
    run = para.add_run(text)
    run.bold   = bold
    run.italic = italic
    run.font.name = font
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = color
    return run

def heading(doc, text, level=1, color=C_DARK_BLUE):
    p = doc.add_heading(text, level=level)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in p.runs:
        run.font.color.rgb = color
        run.font.name = 'Calibri'
    return p

def para(doc, text='', bold=False, size=10, color=None,
         align=WD_ALIGN_PARAGRAPH.LEFT, space_after=4):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    if text:
        add_run(p, text, bold=bold, size=size, color=color)
    return p

def divider(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(2)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'),   'single')
    bottom.set(qn('w:sz'),    '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '3B82F6')
    pBdr.append(bottom)
    pPr.append(pBdr)

def page_break(doc):
    doc.add_page_break()

def rgb_hex(color: RGBColor):
    return str(color)  # RGBColor.__str__ returns 'RRGGBB' hex string

# ─────────────────────────────────────────────────────────────
# ██████████████  COVER PAGE  ██████████████
# ─────────────────────────────────────────────────────────────
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(60)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_run(p, '🧠  AUTISM & DEVELOPMENTAL HEALTH PLATFORM',
        bold=True, size=20, color=C_DARK_BLUE)

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_run(p2, 'Clinical Platform FYP\nFinal Year Project Documentation',
        size=13, color=RGBColor(0x47,0x55,0x69))

doc.add_paragraph()

p3 = doc.add_paragraph()
p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_run(p3,
    'Organizational Structure  ·  BPMN 2.0 Clinical Service Workflows',
    bold=True, size=14, color=C_MID_BLUE)

doc.add_paragraph()
doc.add_paragraph()

info_tbl = doc.add_table(rows=4, cols=2)
info_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
info_tbl.style = 'Table Grid'
for r, (k, v) in enumerate([
    ('Document Type',  'FYP Technical Specification'),
    ('Module',         'Section 7 – Clinical Service Workflows'),
    ('Standard',       'BPMN 2.0 · Camunda 8.10 · Zeebe Extensions'),
    ('Date',           datetime.date.today().strftime('%B %d, %Y')),
]):
    cells = info_tbl.rows[r].cells
    cells[0].text = k
    cells[1].text = v
    set_cell_bg(cells[0], 'DBEAfe')
    for c in cells:
        c.paragraphs[0].runs[0].bold = (c == cells[0])
        c.paragraphs[0].runs[0].font.size = Pt(10)
        c.paragraphs[0].runs[0].font.name = 'Calibri'

page_break(doc)

# ─────────────────────────────────────────────────────────────
# ██████████████  SECTION 1 – TABLE OF CONTENTS  ██████████████
# ─────────────────────────────────────────────────────────────
heading(doc, '1  Table of Contents', level=1)
toc_items = [
    ('2', 'Organizational Structure'),
    ('2.1', 'Governance Hierarchy'),
    ('2.2', 'Departmental Roles & Responsibilities'),
    ('2.3', 'Clinical Governance Council'),
    ('2.4', 'Technology & AI Team'),
    ('3', 'BPMN Clinical Service Workflows'),
    ('3.1', '7.1  Patient Registration & Intake'),
    ('3.2', '7.2  Early Screening → Clinical Assessment'),
    ('3.3', '7.3  Personalized Therapy & Skill-Building'),
    ('3.4', '7.4  Behavioral / Emotional Regulation Episode'),
    ('3.5', '7.5  Medication / Treatment Effectiveness Tracking'),
    ('3.6', '7.6  Research Data Access'),
    ('3.7', '7.7  Donation / Support Campaign'),
    ('4',   'BPMN Legend & Notation Guide'),
    ('5',   'Clinical Governance, Safety & Ethics Summary'),
]
for num, title in toc_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Inches(0.3 if '.' in num else 0)
    add_run(p, f'{num}  {title}', bold=('.' not in num), size=10)

page_break(doc)

# ─────────────────────────────────────────────────────────────
# ██████████████  SECTION 2 – ORGANIZATIONAL STRUCTURE  ███████
# ─────────────────────────────────────────────────────────────
heading(doc, '2  Organizational Structure', level=1)
para(doc,
     'The following hierarchy defines the governance, clinical, technical, and community '
     'stakeholder structure of the Autism & Developmental Health Platform. Every role '
     'participates in at least one BPMN workflow defined in Section 3.',
     size=10, space_after=8)
divider(doc)

# ── 2.1 Governance Hierarchy ──────────────────────────────────
heading(doc, '2.1  Governance Hierarchy', level=2)
para(doc,
     'The platform operates under a three-tier governance model: Strategic (Board), '
     'Operational (Directors), and Delivery (Managers/Coordinators/Clinicians/Technology).',
     size=10, space_after=6)

p_img = doc.add_paragraph()
p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_picture(r'C:\Users\haseeb\Desktop\fyp\bpmn\diagrams\org_structure.png', width=Inches(6.4))
caption = doc.add_paragraph()
caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_run(caption, 'Figure 1: Platform Organizational & Clinical Governance Structure', italic=True, size=9, color=RGBColor(0x64, 0x74, 0x8B))
doc.add_paragraph()

# Org-chart table (5 levels, left-indented)
org_data = [
    # (indent_level, label, role_type, hex_bg)
    (0, 'Clinical Governance Board',            'Strategic',          '1d4ed8', 'FFFFFF'),
    (1, 'Executive Director',                   'Strategic',          '1e3a5f', 'FFFFFF'),
    (2, 'Clinical Governance Council (CGC)',    'Governance',         '065f46', 'FFFFFF'),
    (3, 'Medical Director',                     'Clinical',           '0f6b5c', 'DBEAFE'),
    (3, 'Psychology Director',                  'Clinical',           '0f6b5c', 'DBEAFE'),
    (3, 'Therapy Director',                     'Clinical',           '0f6b5c', 'DBEAFE'),
    (2, 'Director of Technology & AI',          'Technology',         '4c1d95', 'FFFFFF'),
    (3, 'AI/ML Engineering Lead',               'Technology',         '5b21b6', 'F5F3FF'),
    (3, 'Platform Engineering Lead',            'Technology',         '5b21b6', 'F5F3FF'),
    (3, 'Data & Research Engineering Lead',     'Technology',         '5b21b6', 'F5F3FF'),
    (3, 'Cybersecurity & Compliance Lead',      'Technology',         '5b21b6', 'F5F3FF'),
    (2, 'Director of Clinical Operations',      'Operations',         '92400e', 'FFFFFF'),
    (3, 'Clinical Coordinators',                'Operations',         'b45309', 'FFF7ED'),
    (3, 'Screening & Assessment Team',          'Clinical',           'b45309', 'FFF7ED'),
    (3, 'Therapy & Skill-Building Team',        'Clinical',           'b45309', 'FFF7ED'),
    (3, 'Behavioral Support Team',              'Clinical',           'b45309', 'FFF7ED'),
    (2, 'Director of Research & Ethics',        'Research',           '1e40af', 'FFFFFF'),
    (3, 'Research Ethics Committee',            'Research',           '1d4ed8', 'DBEAFE'),
    (3, 'Data Stewardship Office',              'Research',           '1d4ed8', 'DBEAFE'),
    (3, 'Regulatory Affairs Officer',           'Research',           '1d4ed8', 'DBEAFE'),
    (2, 'Director of Community & Partnerships', 'Community',          '065f46', 'FFFFFF'),
    (3, 'Community Coordinators',               'Community',          '047857', 'D1FAE5'),
    (3, 'Donor Relations',                      'Community',          '047857', 'D1FAE5'),
    (3, 'Service Directory Managers',           'Community',          '047857', 'D1FAE5'),
    (1, 'Parent / Patient Representative',      'Stakeholder',        '374151', 'F9FAFB'),
    (1, 'External Researchers',                 'Stakeholder',        '374151', 'F9FAFB'),
]

tbl = doc.add_table(rows=len(org_data)+1, cols=4)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

# Header row
hdr_cells = tbl.rows[0].cells
for i, h in enumerate(['Level', 'Role / Unit', 'Category', 'Reports To']):
    hdr_cells[i].text = h
    set_cell_bg(hdr_cells[i], rgb_hex(C_MID_BLUE))
    run = hdr_cells[i].paragraphs[0].runs[0]
    run.font.bold = True
    run.font.color.rgb = C_WHITE
    run.font.size = Pt(9)
    run.font.name = 'Calibri'

level_labels = ['Board', 'Director', 'Manager', 'Lead/Coordinator', 'Staff']
reports_to_map = {
    0: '—',
    1: 'Clinical Governance Board',
    2: 'Executive Director',
    3: 'Respective Director',
}

for i, (lvl, label, cat, bg, fg) in enumerate(org_data):
    cells = tbl.rows[i+1].cells
    indent = '   ' * lvl
    cells[0].text = level_labels[lvl] if lvl < len(level_labels) else 'Staff'
    cells[1].text = indent + label
    cells[2].text = cat
    cells[3].text = reports_to_map.get(lvl, 'Manager')
    set_cell_bg(cells[1], bg)
    fg_color = RGBColor(0xff,0xff,0xff) if bg not in ('F9FAFB','DBEAFE','FFF7ED','F5F3FF','D1FAE5') else C_BLACK
    for c in cells:
        for run in c.paragraphs[0].runs:
            run.font.size = Pt(8.5)
            run.font.name = 'Calibri'
    cells[1].paragraphs[0].runs[0].font.color.rgb = fg_color
    cells[1].paragraphs[0].runs[0].font.bold = (lvl <= 1)

# Set column widths
col_widths = [Cm(2.2), Cm(8.0), Cm(3.0), Cm(4.5)]
for col_i, width in enumerate(col_widths):
    for row in tbl.rows:
        row.cells[col_i].width = width

doc.add_paragraph()

# ── 2.2 Role Descriptions ─────────────────────────────────────
heading(doc, '2.2  Departmental Roles & Responsibilities', level=2)

roles_tbl = doc.add_table(rows=1, cols=3)
roles_tbl.style = 'Table Grid'
roles_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(['Role', 'Responsibility', 'BPMN Workflows']):
    roles_tbl.rows[0].cells[i].text = h
    set_cell_bg(roles_tbl.rows[0].cells[i], rgb_hex(C_MID_BLUE))
    run = roles_tbl.rows[0].cells[i].paragraphs[0].runs[0]
    run.font.bold, run.font.color.rgb = True, C_WHITE
    run.font.size = Pt(9); run.font.name = 'Calibri'

roles = [
    ('Parent / Patient',       'Register, submit intake and consent, complete screening questionnaires, upload observations/videos, perform assigned therapy tasks, log behavioral events, record medication adherence',  '7.1, 7.2, 7.3, 7.4, 7.5'),
    ('Clinical Coordinator',   'Receive referrals and triage results, check screening queues, request missing items, book assessments, assign coordinators, manage episode workflow',                                      '7.1, 7.2'),
    ('Clinical Expert',        'Review history and screening, conduct assessments, record diagnostic conclusions, define therapy goals and safety rules, approve plan changes',                                            '7.2, 7.3'),
    ('Therapist / Counselor',  'Approve individualized therapy plans, review patient evidence and session notes, update progress, manage behavioral escalations',                                                         '7.3, 7.4'),
    ('AI Assistant (System)',  'Validate completeness, calculate approved scores, summarize evidence, detect patterns, suggest coping resources, summarize medication trends. Never makes clinical decisions.',            '7.2, 7.3, 7.4, 7.5'),
    ('Clinician (Prescriber)', 'Create and approve medication/treatment interventions, review trend summaries, decide continue/adjust/stop, authorize plan changes',                                                     '7.5'),
    ('Researcher',             'Submit research protocol and cohort criteria, analyze approved de-identified datasets, cannot access operational identifiers',                                                            '7.6'),
    ('Governance / Ethics',    'Review research ethics, consent, legal basis and conflict of interest, issue ethics approval decisions',                                                                                  '7.6'),
    ('Data Steward',           'Approve dataset releases, suppress small-cell and identifying information, enforce de-identification standards',                                                                          '7.6'),
    ('Community / Donor',      'Create verified service/need requests, select campaigns and make contributions',                                                                                                          '7.7'),
    ('Admin / Governance',     'Validate organizations and service needs, define permitted disclosure for campaigns',                                                                                                     '7.7'),
    ('Coordinator (Delivery)', 'Deliver approved services and resources to beneficiaries',                                                                                                                                '7.7'),
    ('System',                 'Record all events and decisions with actor, timestamp, source, version and approval state. Version care plans. Generate report drafts. Audit exports. Update dashboards.',               'All'),
]

for role, resp, wf in roles:
    row_cells = roles_tbl.add_row().cells
    row_cells[0].text = role
    row_cells[1].text = resp
    row_cells[2].text = wf
    set_cell_bg(row_cells[0], 'DBEAFE')
    set_cell_bg(row_cells[2], 'F0FDF4')
    for c in row_cells:
        for run in c.paragraphs[0].runs:
            run.font.size = Pt(8.5)
            run.font.name = 'Calibri'
    row_cells[0].paragraphs[0].runs[0].font.bold = True

col_w2 = [Cm(3.8), Cm(10.0), Cm(2.8)]
for ci, w in enumerate(col_w2):
    for row in roles_tbl.rows:
        row.cells[ci].width = w

doc.add_paragraph()

# ── 2.3 Clinical Governance Council ──────────────────────────
heading(doc, '2.3  Clinical Governance Council (CGC)', level=2)
para(doc,
     'The CGC holds final authority over all clinical decisions on the platform. '
     'Its composition and mandate are defined as follows:', size=10, space_after=4)

cgc_tbl = doc.add_table(rows=1, cols=3)
cgc_tbl.style = 'Table Grid'
for i, h in enumerate(['Member', 'Qualification', 'Mandate']):
    cgc_tbl.rows[0].cells[i].text = h
    set_cell_bg(cgc_tbl.rows[0].cells[i], '065F46')
    run = cgc_tbl.rows[0].cells[i].paragraphs[0].runs[0]
    run.font.bold, run.font.color.rgb = True, C_WHITE
    run.font.size = Pt(9); run.font.name = 'Calibri'

cgc_rows = [
    ('Medical Director (Chair)',          'MBBS / MD + Paediatrics',     'Clinical authority, safety incidents, medication approvals'),
    ('Consultant Psychologist',           'PhD/PsyD, licensed',          'Diagnostic protocol oversight, AI transparency review'),
    ('Senior Therapist',                  'MSc + 5 yr clinical exp.',    'Therapy plan approval, escalation protocols'),
    ('Research Ethics Representative',    'Ethics board member',          'Research consent, data governance, IRB liaison'),
    ('Patient/Parent Representative',     'Elected community member',     'Community interests, consent design, accessibility'),
    ('Regulatory Affairs Officer',        'DRAP/Health Ministry liaison', 'Regulatory classification, compliance, device law'),
    ('AI/ML Governance Lead',             'ML engineering + ethics',      'AI audit, bias evaluation, transparency standards'),
]

for member, qual, mandate in cgc_rows:
    r = cgc_tbl.add_row().cells
    r[0].text, r[1].text, r[2].text = member, qual, mandate
    for c in r:
        for run in c.paragraphs[0].runs:
            run.font.size = Pt(8.5); run.font.name = 'Calibri'
    r[0].paragraphs[0].runs[0].font.bold = True

for ci, w in enumerate([Cm(4.5), Cm(4.2), Cm(8.0)]):
    for row in cgc_tbl.rows:
        row.cells[ci].width = w

doc.add_paragraph()

# ── 2.4 Technology & AI Team ──────────────────────────────────
heading(doc, '2.4  Technology & AI Team', level=2)
ai_tbl = doc.add_table(rows=1, cols=3)
ai_tbl.style = 'Table Grid'
for i, h in enumerate(['Sub-Team', 'Responsibilities', 'Key Technologies']):
    ai_tbl.rows[0].cells[i].text = h
    set_cell_bg(ai_tbl.rows[0].cells[i], '4C1D95')
    run = ai_tbl.rows[0].cells[i].paragraphs[0].runs[0]
    run.font.bold, run.font.color.rgb = True, C_WHITE
    run.font.size = Pt(9); run.font.name = 'Calibri'

ai_rows = [
    ('AI/ML Engineering',     'AI triage, scoring, summarization, pattern detection, RAG pipeline, bias evaluation, AI audit log', 'Python, Gemini API, LangChain, FAISS, MLflow'),
    ('Platform Engineering',  'REST/FHIR APIs, identity, RBAC, notifications, audit trail, appointment engine, mobile apps',        'Flutter, Firebase, Node.js, PostgreSQL, Camunda 8'),
    ('Data & Research Eng.',  'De-identification, pseudonymization, research cohort engine, analytics, FHIR export',               'BigQuery, dbt, Apache Beam, Python'),
    ('Cybersecurity & Comp.', 'Pen testing, threat modeling, DRAP regulatory compliance, break-glass logging, encryption',         'OWASP ZAP, Vault, PKI, ISO 27001'),
]
for sub, resp, tech in ai_rows:
    r = ai_tbl.add_row().cells
    r[0].text, r[1].text, r[2].text = sub, resp, tech
    set_cell_bg(r[0], 'F5F3FF')
    for c in r:
        for run in c.paragraphs[0].runs:
            run.font.size = Pt(8.5); run.font.name = 'Calibri'
    r[0].paragraphs[0].runs[0].font.bold = True

for ci, w in enumerate([Cm(3.5), Cm(8.5), Cm(4.5)]):
    for row in ai_tbl.rows:
        row.cells[ci].width = w

page_break(doc)

# ─────────────────────────────────────────────────────────────
# ██████████████  SECTION 3 – BPMN WORKFLOWS  █████████████████
# ─────────────────────────────────────────────────────────────
heading(doc, '3  BPMN Clinical Service Workflows', level=1)
para(doc,
     'All seven workflows below are modelled as BPMN 2.0 Collaboration Diagrams with Pools, '
     'Swimlanes, Start/End Events, Tasks, Exclusive Gateways and Message Flows. '
     'The formal .bpmn XML files (Camunda 8 / Zeebe format) are located in the '
     'bpmn/ directory of the project repository.',
     size=10, space_after=4)

POOL_BG   = 'EFF6FF'   # light blue pool header
LANE_BG   = 'DBEAFE'
TASK_BG   = 'F0FDF4'
GW_BG     = 'FFF7ED'
MSG_BG    = 'FFF1F2'
START_BG  = 'D1FAE5'
END_BG    = 'FEE2E2'
SYS_BG    = 'F5F3FF'

# ─── helper: build one BPMN swimlane table ─────────────────
def bpmn_section(doc, num, title, description, file_name, pools, image_path=None, caption_text=""):
    """
    pools: list of dicts:
      { 'name': str, 'color': hex_str, 'rows': [(element_type, text, notes)] }
    element_type: 'start' | 'end' | 'task' | 'service' | 'user' | 'gateway' | 'message' | 'label'
    """
    heading(doc, f'{num}  {title}', level=2, color=C_MID_BLUE)
    para(doc, description, size=10, space_after=4)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    add_run(p, f'📁  BPMN File: ', bold=True, size=9, color=C_MID_BLUE)
    add_run(p, file_name, size=9, color=RGBColor(0x47,0x55,0x69), italic=True)

    if image_path and os.path.exists(image_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_picture(image_path, width=Inches(6.4))
        if caption_text:
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_run(cap, caption_text, italic=True, size=9, color=RGBColor(0x64, 0x74, 0x8B))
        doc.add_paragraph()

    # Legend within section
    icon_map = {
        'start':   ('⬤',  'Start Event',    START_BG),
        'end':     ('⬤',  'End Event',      END_BG),
        'task':    ('▣',  'Task',           TASK_BG),
        'service': ('⚙▣', 'Service Task',   SYS_BG),
        'user':    ('👤▣', 'User Task',      TASK_BG),
        'gateway': ('◈',  'XOR Gateway',    GW_BG),
        'message': ('✉',  'Message Catch',  MSG_BG),
        'label':   ('',   '',               'FFFFFF'),
    }

    # Main BPMN swimlane table: col0=icon, col1=element, col2=description
    tbl = doc.add_table(rows=0, cols=3)
    tbl.style = 'Table Grid'

    for pool in pools:
        # Pool header row
        pool_row = tbl.add_row()
        merged = pool_row.cells[0].merge(pool_row.cells[1]).merge(pool_row.cells[2])
        # after merge, reference first cell
        hdr_cell = pool_row.cells[0]
        hdr_cell.text = f'  POOL / LANE:  {pool["name"]}'
        set_cell_bg(hdr_cell, pool.get('color', rgb_hex(C_POOL_HDR)))
        pr = hdr_cell.paragraphs[0].runs[0]
        pr.font.bold = True
        pr.font.color.rgb = C_WHITE if pool.get('dark', True) else C_BLACK
        pr.font.size = Pt(9); pr.font.name = 'Calibri'

        for etype, text, note in pool['rows']:
            icon, label, bg = icon_map.get(etype, ('', etype, 'FFFFFF'))
            r = tbl.add_row()
            r.cells[0].text = f'{icon} {label}'
            r.cells[1].text = text
            r.cells[2].text = note
            set_cell_bg(r.cells[0], bg)
            set_cell_bg(r.cells[1], bg)
            set_cell_bg(r.cells[2], 'F8FAFC')
            for ci, cell in enumerate(r.cells):
                for run in cell.paragraphs[0].runs:
                    run.font.size = Pt(8.5); run.font.name = 'Calibri'
                    if ci == 0:
                        run.font.bold = True
                        run.font.color.rgb = C_MID_BLUE

    # column widths
    col_ws = [Cm(2.8), Cm(7.8), Cm(6.0)]
    for ci, w in enumerate(col_ws):
        for row in tbl.rows:
            row.cells[min(ci, len(row.cells)-1)].width = w

    # Header row for table (insert at top)
    # Add column headers right before first pool row
    doc.add_paragraph()

# ─── 7.1 Patient Registration & Intake ───────────────────────────
bpmn_section(doc, '3.1', '7.1  Patient Registration & Intake',
    'Covers the full patient onboarding journey from first contact through consent, '
    'intake, AI triage, urgency assessment and episode opening.',
    '7.1-patient-registration-intake.bpmn',
    [
        {'name': 'POOL 1 — Parent / Patient', 'color': '1D4ED8',
         'rows': [
            ('start',   'Select Register / Clinician creates referral', 'Trigger: self-registration or referral'),
            ('user',    'Create account; verify mobile/email; establish guardian relationship', 'Identity task – guardian link required'),
            ('user',    'Sign privacy, clinical-use, research and media/video consent separately', 'Each consent presented individually'),
            ('user',    'Submit demographics, developmental history, concerns, prior reports, medications, allergies, goals', 'Intake form'),
            ('message', 'Receive: Episode opened + next action scheduled', 'Confirmation from System pool'),
            ('end',     'Awaiting next appointment', 'Episode open'),
        ]},
        {'name': 'POOL 2 — System', 'color': '4C1D95',
         'rows': [
            ('message', 'Receive: Registration request', 'From Parent pool'),
            ('service', 'Present privacy, clinical-use, research and media/video consent separately', 'Service task type: present-consent-forms'),
            ('message', 'Receive: Signed consent', 'Awaiting parent pool'),
            ('gateway', 'Consent complete?  [Yes → continue]  [No → restricted account]', 'XOR — default: No (restricted)'),
            ('service', 'Create restricted account + send reminder (No path)', 'Service task type: restrict-account-reminder'),
            ('message', 'Receive: Intake data submitted', 'From Parent pool'),
            ('service', 'AI summarizes concern; identifies missing information; flags urgency', 'Service task type: ai-triage-intake'),
            ('gateway', 'Urgent concern?  [Yes → escalate]  [No → assign coordinator]', 'XOR — default: No'),
            ('service', 'Route to clinical coordinator; open episode; schedule next action', 'Service task type: assign-coordinator'),
            ('end',     'Patient episode opened; next action scheduled', 'Normal path end'),
        ]},
        {'name': 'POOL 3 — Clinical Team', 'color': '065F46',
         'rows': [
            ('message', 'Receive: Urgent triage flag', 'Message from System (Yes path of Urgent gateway)'),
            ('user',    'Clinician escalation: review urgent concern; contact patient/parent', 'User task – clinician action'),
            ('end',     'Escalation handled; episode opened', 'Urgent path end'),
        ]},
    ])

# ─── 7.2 Early Screening → Clinical Assessment ────────────────
bpmn_section(doc, '3.2', '7.2  Early Screening → Clinical Assessment',
    'Five-pool collaboration covering questionnaire submission, AI scoring, '
    'coordinator booking, expert assessment and approved report generation.',
    '7.2-early-screening-clinical-assessment.bpmn',
    [
        {'name': 'POOL 1 — Parent / Patient', 'color': '1D4ED8',
         'rows': [
            ('start',   'Authorized screening begins', ''),
            ('user',    'Complete authorized screening questionnaire', 'Approved instrument only'),
            ('user',    'Upload permitted observations and videos', 'Media consent required'),
            ('user',    'Submit screening package', 'Triggers AI validation'),
            ('end',     'Submission complete', ''),
        ]},
        {'name': 'POOL 2 — AI Assistant', 'color': '4C1D95',
         'rows': [
            ('message', 'Receive: Screening submission', ''),
            ('service', 'Validate completeness of submission', 'type: ai-validate-screening'),
            ('service', 'Calculate approved scoring only', 'type: ai-calculate-screening-score'),
            ('service', 'Summarize evidence; flag missing or contradictory information', 'type: ai-summarize-evidence'),
            ('end',     'AI summary ready', ''),
        ]},
        {'name': 'POOL 3 — Clinical Coordinator', 'color': '065F46',
         'rows': [
            ('message', 'Receive: AI summary', ''),
            ('user',    'Check coordination queue; request missing items', ''),
            ('user',    'Book clinical assessment with expert', ''),
            ('end',     'Assessment booked', ''),
        ]},
        {'name': 'POOL 4 — Clinical Expert', 'color': '92400E',
         'rows': [
            ('message', 'Receive: Assessment booking', ''),
            ('user',    'Review history, screening results and observations', ''),
            ('user',    'Conduct clinical assessment; document findings', ''),
            ('gateway', 'Sufficient evidence for clinical decision?  [Yes → conclude]  [No → request more]', 'XOR'),
            ('user',    'Request additional assessment or referral (No path)', ''),
            ('user',    'Record diagnostic conclusion or differential assessment per professional protocol', ''),
            ('end',     'Diagnosis recorded', ''),
        ]},
        {'name': 'POOL 5 — System', 'color': '1E293B',
         'rows': [
            ('message', 'Receive: Diagnostic conclusion', ''),
            ('service', 'Generate report draft', 'type: generate-report-draft'),
            ('user',    'Clinician edits and approves report', 'Human-in-loop approval required'),
            ('service', 'Share approved report with authorized patient/guardian', 'type: share-report'),
            ('end',     'Diagnostic episode closed / care-plan episode opened', ''),
        ]},
    ],
    image_path=r'C:\Users\haseeb\Desktop\fyp\bpmn\diagrams\bpmn_screening_flow.png',
    caption_text='Figure 2: BPMN 2.0 Collaboration Diagram — Early Screening to Clinical Assessment'
)

# ─── 7.3 Personalized Therapy & Skill-Building ────────────────
bpmn_section(doc, '3.3', '7.3  Personalized Therapy & Skill-Building',
    'Five-pool workflow from goal definition through AI-assisted plan preparation, '
    'therapist approval, task delivery, patient activity and progress review.',
    '7.3-personalized-therapy-skill-building.bpmn',
    [
        {'name': 'POOL 1 — Clinical Expert', 'color': '1D4ED8',
         'rows': [
            ('start',   'Care-plan episode opened', ''),
            ('user',    'Define goals, baseline measures, frequency and safety/escalation rules', ''),
            ('message', 'Receive: Progress update (from Therapist pool)', ''),
            ('gateway', 'Progress on target?  [Yes → continue]  [No → review options]', 'XOR'),
            ('user',    'Review revised options; approve plan change if clinically consequential', 'No path'),
            ('end',     'Continue / generalize plan', 'Yes path'),
            ('end',     'Plan change approved; new version created', 'No path'),
        ]},
        {'name': 'POOL 2 — AI Assistant', 'color': '4C1D95',
         'rows': [
            ('message', 'Receive: Goals and safety rules', ''),
            ('service', 'Prepare activity options from approved content library; identify scheduling conflicts', 'type: ai-prepare-therapy-options'),
            ('end',     'Options ready for therapist review', ''),
        ]},
        {'name': 'POOL 3 — Clinician / Therapist', 'color': '065F46',
         'rows': [
            ('message', 'Receive: AI activity options', ''),
            ('user',    'Approve individualized therapy plan', ''),
            ('message', 'Receive: Completion evidence (from Patient pool)', ''),
            ('user',    'Review evidence; record session note', ''),
            ('user',    'Update progress toward goals', ''),
            ('end',     'Progress recorded', ''),
        ]},
        {'name': 'POOL 4 — System', 'color': '1E293B',
         'rows': [
            ('message', 'Receive: Approved plan', ''),
            ('service', 'Assign home/clinic tasks; notify caregiver/patient', 'type: assign-therapy-tasks'),
            ('service', 'Version care plan and outcome history', 'type: version-care-plan'),
            ('end',     'Care plan versioned', ''),
        ]},
        {'name': 'POOL 5 — Parent / Patient', 'color': '92400E',
         'rows': [
            ('message', 'Receive: Assigned home/clinic task', ''),
            ('user',    'Perform assigned activity', ''),
            ('user',    'Record completion, observations and optional media', ''),
            ('end',     'Evidence submitted', ''),
        ]},
    ])

page_break(doc)

# ─── 7.4 Behavioral / Emotional Regulation ────────────────────
bpmn_section(doc, '3.4', '7.4  Behavioral / Emotional Regulation Episode',
    'Captures behavioral event logging, AI pattern detection, therapist review, '
    'escalation gateway, clinical expert action and system outcome recording.',
    '7.4-behavioral-emotional-regulation.bpmn',
    [
        {'name': 'POOL 1 — Patient / Parent', 'color': '1D4ED8',
         'rows': [
            ('start',   'Behavioral / emotional event occurs', ''),
            ('user',    'Log event, trigger, emotion, context and selected coping strategy', ''),
            ('end',     'Event logged', ''),
        ]},
        {'name': 'POOL 2 — AI Assistant', 'color': '4C1D95',
         'rows': [
            ('message', 'Receive: Event log', ''),
            ('service', 'Classify non-diagnostic event metadata; detect repeated patterns; suggest approved coping resources', 'type: ai-classify-behavioral-event'),
            ('end',     'Pattern analysis ready', ''),
        ]},
        {'name': 'POOL 3 — Therapist / Counselor', 'color': '065F46',
         'rows': [
            ('message', 'Receive: AI pattern analysis', ''),
            ('user',    'Review pattern and contextual notes', ''),
            ('gateway', 'Escalation criteria met?  [Yes → protocol]  [No → skill practice]', 'XOR'),
            ('user',    'Initiate clinical/safety escalation protocol (Yes path)', ''),
            ('user',    'Continue skill practice; document notes (No path)', ''),
            ('end',     'Skill practice recorded', 'No path'),
            ('end',     'Escalation initiated', 'Yes path'),
        ]},
        {'name': 'POOL 4 — Clinical Expert', 'color': '92400E',
         'rows': [
            ('message', 'Receive: Escalation', ''),
            ('user',    'Review and determine clinical action required', ''),
            ('end',     'Clinical action determined', ''),
        ]},
        {'name': 'POOL 5 — System', 'color': '1E293B',
         'rows': [
            ('message', 'Receive: Clinical action decision', ''),
            ('service', 'Record outcome and link to care-plan goal', 'type: record-behavioral-outcome'),
            ('end',     'Outcome recorded; care-plan goal updated', ''),
        ]},
    ])

# ─── 7.5 Medication / Treatment Effectiveness ─────────────────
bpmn_section(doc, '3.5', '7.5  Medication / Treatment Effectiveness Tracking',
    'Four-pool workflow from clinician intervention approval through system recording, '
    'patient adherence data, AI trend summary and clinician review with change gateway.',
    '7.5-medication-treatment-effectiveness.bpmn',
    [
        {'name': 'POOL 1 — Clinician', 'color': '1D4ED8',
         'rows': [
            ('start',   'Treatment intervention identified', ''),
            ('user',    'Create/approve medication or treatment intervention', 'Human approval mandatory'),
            ('message', 'Receive: AI trend summary', ''),
            ('user',    'Review trend; decide continue / adjust / stop', ''),
            ('gateway', 'Change required?  [Yes → new version]  [No → continue]', 'XOR — default: No'),
            ('user',    'Create new approved version of treatment plan (Yes path)', ''),
            ('end',     'Continue monitoring', 'No path'),
            ('end',     'Plan change approved', 'Yes path'),
        ]},
        {'name': 'POOL 2 — System', 'color': '4C1D95',
         'rows': [
            ('message', 'Receive: Approved intervention', ''),
            ('service', 'Record start date, schedule, intended outcome and monitoring plan', 'type: record-treatment-plan'),
            ('service', 'Version treatment plan; preserve previous record; schedule follow-up', 'type: version-treatment-plan'),
            ('end',     'Treatment plan versioned; follow-up scheduled', ''),
        ]},
        {'name': 'POOL 3 — Parent / Patient', 'color': '065F46',
         'rows': [
            ('message', 'Receive: Treatment schedule', ''),
            ('user',    'Record adherence, observed benefit, side effects and relevant measurements', ''),
            ('end',     'Adherence data submitted', ''),
        ]},
        {'name': 'POOL 4 — AI Assistant', 'color': '92400E',
         'rows': [
            ('message', 'Receive: Adherence data', ''),
            ('service', 'Summarize adherence trend; flag predefined exceptions (never changes medication)', 'type: ai-summarize-medication-trend'),
            ('end',     'AI trend summary ready for clinician', ''),
        ]},
    ])

# ─── 7.6 Research Data Access ─────────────────────────────────
bpmn_section(doc, '3.6', '7.6  Research Data Access',
    'Four-pool governance-controlled workflow: protocol submission, ethics review, '
    'de-identified cohort creation, data steward approval, researcher analysis and audit.',
    '7.6-research-data-access.bpmn',
    [
        {'name': 'POOL 1 — Researcher', 'color': '1D4ED8',
         'rows': [
            ('start',   'Research need identified', ''),
            ('user',    'Submit research protocol, cohort criteria and data fields', ''),
            ('message', 'Receive: Approved dataset access', ''),
            ('user',    'Analyze approved de-identified dataset (no operational identifiers)', ''),
            ('end',     'Access expires automatically unless renewed', 'Time-bounded access'),
        ]},
        {'name': 'POOL 2 — Governance / Ethics', 'color': '065F46',
         'rows': [
            ('message', 'Receive: Research protocol', ''),
            ('user',    'Review ethics, consent, legal basis and conflict of interest', ''),
            ('end',     'Ethics decision issued', ''),
        ]},
        {'name': 'POOL 3 — System', 'color': '4C1D95',
         'rows': [
            ('message', 'Receive: Ethics approval', ''),
            ('service', 'Check consent and eligibility; create de-identified/pseudonymized cohort', 'type: create-research-cohort'),
            ('message', 'Receive: Analysis complete', ''),
            ('service', 'Audit query/export; record publication and project linkage', 'type: audit-research-export'),
            ('end',     'Access log closed', ''),
        ]},
        {'name': 'POOL 4 — Data Steward', 'color': '92400E',
         'rows': [
            ('message', 'Receive: De-identified cohort', ''),
            ('user',    'Approve dataset release; suppress small-cell/identifying information', ''),
            ('end',     'Dataset released to researcher', ''),
        ]},
    ])

# ─── 7.7 Donation / Support Campaign ─────────────────────────
bpmn_section(doc, '3.7', '7.7  Donation / Support Campaign',
    'Five-pool community workflow from need verification through governance validation, '
    'donor contribution, service delivery and aggregate impact dashboard.',
    '7.7-donation-support-campaign.bpmn',
    [
        {'name': 'POOL 1 — Community / Coordinator', 'color': '065F46',
         'rows': [
            ('start',   'Service or need identified', ''),
            ('user',    'Create verified service/need request', ''),
            ('end',     'Request submitted for governance review', ''),
        ]},
        {'name': 'POOL 2 — Admin / Governance', 'color': '92400E',
         'rows': [
            ('message', 'Receive: Service request', ''),
            ('user',    'Validate organization/need; define permitted disclosure', ''),
            ('end',     'Campaign validated and published', ''),
        ]},
        {'name': 'POOL 3 — Donor', 'color': '1D4ED8',
         'rows': [
            ('message', 'Receive: Campaign notification', ''),
            ('user',    'Select campaign and review permitted disclosure', ''),
            ('user',    'Make contribution (funds or in-kind)', ''),
            ('end',     'Contribution recorded', ''),
        ]},
        {'name': 'POOL 4 — System', 'color': '4C1D95',
         'rows': [
            ('message', 'Receive: Contribution', ''),
            ('service', 'Record funds/restricted purpose; notify service coordinator', 'type: record-donation-notify-coordinator'),
            ('message', 'Receive: Delivery confirmation', ''),
            ('service', 'Record aggregate impact; update non-identifiable donor outcome dashboard', 'type: record-donation-impact'),
            ('end',     'Impact dashboard updated', ''),
        ]},
        {'name': 'POOL 5 — Coordinator (Delivery)', 'color': '1E293B',
         'rows': [
            ('message', 'Receive: Funds confirmed notification', ''),
            ('user',    'Deliver approved service/resource to beneficiary', ''),
            ('end',     'Service delivered', ''),
        ]},
    ])

page_break(doc)

# ─────────────────────────────────────────────────────────────
# SECTION 4 – BPMN LEGEND
# ─────────────────────────────────────────────────────────────
heading(doc, '4  BPMN Legend & Notation Guide', level=1)
para(doc,
     'All seven diagrams use the following BPMN 2.0 standard elements. '
     'The XML files can be opened in Camunda Web Modeler, Camunda Desktop Modeler, '
     'or Draw.io/diagrams.net.', size=10, space_after=6)

legend_data = [
    ('⬤ (green)',   'Start Event',          'Marks the beginning of a pool\'s process flow. None-type unless specified.'),
    ('⬤ (red)',     'End Event',            'Marks the termination of a flow path.'),
    ('▣',           'Task (User Task)',      'Human interaction step assigned to a pool\'s participant. Requires form.'),
    ('⚙▣',          'Service Task',         'Automated system/AI action. Backed by a Zeebe job worker.'),
    ('◈',           'Exclusive Gateway (XOR)', 'Exactly one outgoing path taken based on condition. Default flow always set.'),
    ('✉ (start)',   'Message Start Event',  'Pool process starts when a message arrives from another pool.'),
    ('✉ (catch)',   'Message Catch Event',  'Pauses flow within a pool waiting for an inter-pool message.'),
    ('- - - →',     'Message Flow',         'Dashed arrow crossing pool boundaries. Represents inter-pool communication.'),
    ('→',           'Sequence Flow',        'Solid arrow connecting elements within the same pool.'),
    ('Pool',        'Pool / Participant',   'Top-level container representing one organizational role or system.'),
]

leg_tbl = doc.add_table(rows=1, cols=3)
leg_tbl.style = 'Table Grid'
for i, h in enumerate(['Symbol', 'Element', 'Meaning']):
    leg_tbl.rows[0].cells[i].text = h
    set_cell_bg(leg_tbl.rows[0].cells[i], rgb_hex(C_MID_BLUE))
    run = leg_tbl.rows[0].cells[i].paragraphs[0].runs[0]
    run.font.bold, run.font.color.rgb = True, C_WHITE
    run.font.size = Pt(9); run.font.name = 'Calibri'

for sym, elem, meaning in legend_data:
    r = leg_tbl.add_row()
    r.cells[0].text, r.cells[1].text, r.cells[2].text = sym, elem, meaning
    for c in r.cells:
        for run in c.paragraphs[0].runs:
            run.font.size = Pt(8.5); run.font.name = 'Calibri'
    r.cells[0].paragraphs[0].runs[0].font.bold = True
    set_cell_bg(r.cells[0], 'DBEAFE')

for ci, w in enumerate([Cm(2.2), Cm(4.5), Cm(10.0)]):
    for row in leg_tbl.rows:
        row.cells[ci].width = w

doc.add_paragraph()

# Camunda task types used
heading(doc, '4.1  Camunda Zeebe Job Types (AI Service Tasks)', level=2)
para(doc,
     'Each AI service task has a unique job type. In production, a job worker '
     '(Python / TypeScript / Java) subscribes to this type and executes the AI logic.',
     size=10, space_after=4)

job_tbl = doc.add_table(rows=1, cols=3)
job_tbl.style = 'Table Grid'
for i, h in enumerate(['Job Type', 'Pool', 'Description']):
    job_tbl.rows[0].cells[i].text = h
    set_cell_bg(job_tbl.rows[0].cells[i], '4C1D95')
    run = job_tbl.rows[0].cells[i].paragraphs[0].runs[0]
    run.font.bold, run.font.color.rgb = True, C_WHITE
    run.font.size = Pt(9); run.font.name = 'Calibri'

jobs = [
    ('ai-triage-intake',             'System (7.1)',    'Summarize intake, identify missing info, flag urgency'),
    ('ai-validate-screening',        'AI Asst. (7.2)',  'Check completeness of submitted screening package'),
    ('ai-calculate-screening-score', 'AI Asst. (7.2)',  'Calculate only approved instrument scores'),
    ('ai-summarize-evidence',        'AI Asst. (7.2)',  'Summarize and flag contradictory screening evidence'),
    ('ai-prepare-therapy-options',   'AI Asst. (7.3)',  'Prepare activities from approved library; detect conflicts'),
    ('ai-classify-behavioral-event', 'AI Asst. (7.4)',  'Classify event metadata; detect patterns; suggest coping'),
    ('ai-summarize-medication-trend','AI Asst. (7.5)',  'Summarize adherence trend; flag predefined exceptions only'),
    ('present-consent-forms',        'System (7.1)',    'Present each consent document separately'),
    ('restrict-account-reminder',    'System (7.1)',    'Create restricted account; send consent reminder'),
    ('assign-coordinator',           'System (7.1)',    'Route to coordinator; open episode; schedule next action'),
    ('generate-report-draft',        'System (7.2)',    'Generate AI-assisted diagnostic report draft'),
    ('share-report',                 'System (7.2)',    'Distribute approved report to authorized parties'),
    ('assign-therapy-tasks',         'System (7.3)',    'Assign therapy tasks; notify caregiver/patient'),
    ('version-care-plan',            'System (7.3)',    'Save versioned care plan with outcome history'),
    ('record-behavioral-outcome',    'System (7.4)',    'Record outcome linked to care-plan goal'),
    ('record-treatment-plan',        'System (7.5)',    'Record intervention start, schedule, monitoring'),
    ('version-treatment-plan',       'System (7.5)',    'Version plan; preserve history; schedule follow-up'),
    ('create-research-cohort',       'System (7.6)',    'Check consent; create de-identified cohort'),
    ('audit-research-export',        'System (7.6)',    'Audit query/export; record publication linkage'),
    ('record-donation-notify-coord', 'System (7.7)',    'Record funds/purpose; notify coordinator'),
    ('record-donation-impact',       'System (7.7)',    'Record aggregate impact; update donor dashboard'),
]

for jtype, pool, desc in jobs:
    r = job_tbl.add_row()
    r.cells[0].text, r.cells[1].text, r.cells[2].text = jtype, pool, desc
    set_cell_bg(r.cells[0], 'F5F3FF')
    for c in r.cells:
        for run in c.paragraphs[0].runs:
            run.font.size = Pt(8); run.font.name = 'Calibri'
            run.font.name = 'Courier New' if c == r.cells[0] else 'Calibri'
    r.cells[0].paragraphs[0].runs[0].font.bold = True

for ci, w in enumerate([Cm(5.5), Cm(3.0), Cm(8.2)]):
    for row in job_tbl.rows:
        row.cells[ci].width = w

page_break(doc)

# ─────────────────────────────────────────────────────────────
# SECTION 5 – GOVERNANCE & SAFETY SUMMARY
# ─────────────────────────────────────────────────────────────
heading(doc, '5  Clinical Governance, Safety & Ethics Summary', level=1)
para(doc,
     'The following controls apply across all seven BPMN workflows and must be '
     'enforced at both design and implementation time.',
     size=10, space_after=6)

gov_data = [
    ('Clinical Authority',   'Named Clinical Governance Council (CGC) with medical, psychology and therapy representation. All diagnostic conclusions, treatment changes, medication decisions and escalations require an authorized human approval step.'),
    ('Human-in-the-Loop',    'No AI task autonomously closes a clinical event. Every AI summary, scoring output or pattern flag must pass through a named clinician review task before affecting patient records.'),
    ('Traceability',         'Every clinical and AI action records: actor ID, timestamp, data source, model version, input hash and approval state. Stored in append-only audit log.'),
    ('AI Transparency',      'AI-generated content is labelled, source evidence linked, uncertainty and limitations noted, and reviewer status shown to the clinician before display to patients or guardians.'),
    ('Data Minimization',    'Only data required for care, research or service delivery is collected. Research and media consent are separate optional opt-ins.'),
    ('Consent Management',   'Guardian/participant consent, withdrawal workflow, research consent (separate), data-sharing scope and media consent are each independently revocable.'),
    ('Access Control',       'Least-privilege RBAC, organization-boundary enforcement, clinician-patient relationship checks, and break-glass logging for emergency access.'),
    ('Research Governance',  'All research requests require IRB/ethics approval, de-identification or pseudonymization, controlled cohorts and executed data-use agreements before data release.'),
    ('Bias & Validation',    'AI models evaluated across age, sex/gender, language, socioeconomic and geographic groups before clinical deployment. Evaluation repeated after every model update.'),
    ('Incident Response',    'Defined workflows for: clinical safety incident, data breach, model failure and wrong-patient event. Each has escalation path and notification timeline.'),
    ('Regulatory Pathway',   'Intended use classified early (DRAP / medical device law). Regulatory classification treated as an active design workstream, not deferred to final development.'),
]

gov_tbl = doc.add_table(rows=1, cols=2)
gov_tbl.style = 'Table Grid'
for i, h in enumerate(['Control Area', 'Required Design Control']):
    gov_tbl.rows[0].cells[i].text = h
    set_cell_bg(gov_tbl.rows[0].cells[i], '0F172A')
    run = gov_tbl.rows[0].cells[i].paragraphs[0].runs[0]
    run.font.bold, run.font.color.rgb = True, C_WHITE
    run.font.size = Pt(9); run.font.name = 'Calibri'

for area, detail in gov_data:
    r = gov_tbl.add_row()
    r.cells[0].text, r.cells[1].text = area, detail
    set_cell_bg(r.cells[0], 'DBEAFE')
    for c in r.cells:
        for run in c.paragraphs[0].runs:
            run.font.size = Pt(8.5); run.font.name = 'Calibri'
    r.cells[0].paragraphs[0].runs[0].font.bold = True

for ci, w in enumerate([Cm(4.0), Cm(12.7)]):
    for row in gov_tbl.rows:
        row.cells[ci].width = w

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_run(p, '— End of Document —', size=9, color=RGBColor(0x94,0xa3,0xb8), italic=True)

# ─────────────────────────────────────────────────────────────
# SAVE
# ─────────────────────────────────────────────────────────────
out_path = r'C:\Users\haseeb\Desktop\fyp\Clinical_Platform_OrgStructure_BPMN.docx'
doc.save(out_path)
print(f'SUCCESS: {out_path}')
