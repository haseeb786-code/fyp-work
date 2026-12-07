"""Builds FYP_Midterm_Presentation_v2.pptx - visual, low-text mid-term deck.
Run: python generate_midterm_v2.py
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "04_Diagrams_and_Architecture", "Architecture_and_Context")
OUT = os.path.join(HERE, "FYP_Midterm_Presentation_v2.pptx")


def C(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


NAVY, INK, MUTED = "0F2A43", "1F2937", "64748B"
TEAL, CORAL, AMBER, GREEN, RED = "0D9488", "F97316", "F59E0B", "16A34A", "DC2626"
BG, WHITE, SOFT = "F6F8FB", "FFFFFF", "E8EEF5"
HOME, CLIN, RES = "0EA5E9", "0D9488", "7C3AED"          # stakeholder groups
OWN = {"Mustafa": "F59E0B", "Taha": "0D9488", "Haseeb": "7C3AED"}  # member colours

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
FONT = "Calibri"


# ---------------------------------------------------------------- primitives
def shape(s, kind, x, y, w, h, fill=None, line=None, lw=1.0, dash=False):
    sh = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        sh.fill.solid(); sh.fill.fore_color.rgb = C(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = C(line); sh.line.width = Pt(lw)
        if dash:
            sh.line.dash_style = MSO_LINE.DASH
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def rrect(s, x, y, w, h, fill=None, line=None, lw=1.0, r=0.12, dash=False):
    sh = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill, line, lw, dash)
    sh.adjustments[0] = min(0.5, r / max(0.01, min(w, h)))
    return sh


def text(s, x, y, w, h, t, size=14, bold=False, color=INK, align="l", anchor="t", italic=False):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04); tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    lines = t if isinstance(t, list) else [t]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        r_ = p.add_run(); r_.text = ln
        r_.font.size = Pt(size); r_.font.bold = bold; r_.font.italic = italic
        r_.font.color.rgb = C(color); r_.font.name = FONT
    return tb


def label_in(sh, t, size=14, bold=True, color=WHITE):
    tf = sh.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    lines = t if isinstance(t, list) else [t]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r_ = p.add_run(); r_.text = ln
        r_.font.size = Pt(size); r_.font.bold = bold; r_.font.color.rgb = C(color); r_.font.name = FONT


def line(s, x1, y1, x2, y2, color=MUTED, lw=2.0, dash=False, arrow=False):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    ln.line.color.rgb = C(color); ln.line.width = Pt(lw)
    if dash:
        ln.line.dash_style = MSO_LINE.DASH
    if arrow:
        lnx = ln.line._get_or_add_ln()
        from lxml import etree
        tail = etree.SubElement(lnx, "{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd")
        tail.set("type", "triangle"); tail.set("w", "med"); tail.set("len", "med")
    return ln


def arrow(s, x, y, w, h, color=MUTED):
    return shape(s, MSO_SHAPE.RIGHT_ARROW, x, y, w, h, color)


# ---------------------------------------------------------------- icons
def person(s, cx, cy, d, col=WHITE):
    hd = d * 0.34
    shape(s, MSO_SHAPE.OVAL, cx - hd / 2, cy - d * 0.30, hd, hd, col)
    shape(s, MSO_SHAPE.ROUND_2_SAME_RECTANGLE, cx - d * 0.28, cy + d * 0.08, d * 0.56, d * 0.30, col)


def icon(s, kind, cx, cy, d=0.9, color=TEAL, ring=None):
    """Flat circular badge with a white pictogram built from shapes."""
    c = shape(s, MSO_SHAPE.OVAL, cx - d / 2, cy - d / 2, d, d, color, ring or WHITE, 3.5 if ring else 1.5)
    W = WHITE
    if kind in ("parent", "family"):
        person(s, cx - d * 0.13, cy - d * 0.03, d * 0.78)
        person(s, cx + d * 0.20, cy + d * 0.10, d * 0.50)
    elif kind == "patient":
        person(s, cx, cy + d * 0.03, d * 0.66)
        shape(s, MSO_SHAPE.STAR_5_POINT, cx + d * 0.16, cy - d * 0.34, d * 0.22, d * 0.22, AMBER)
    elif kind == "caretaker":
        person(s, cx, cy, d * 0.70)
        shape(s, MSO_SHAPE.HEART, cx + d * 0.16, cy - d * 0.34, d * 0.24, d * 0.22, "FB7185")
    elif kind == "community":
        person(s, cx - d * 0.22, cy + d * 0.08, d * 0.46)
        person(s, cx + d * 0.22, cy + d * 0.08, d * 0.46)
        person(s, cx, cy - d * 0.05, d * 0.54)
    elif kind == "physician":
        person(s, cx, cy, d * 0.74)
        shape(s, MSO_SHAPE.MATH_PLUS, cx - d * 0.09, cy + d * 0.14, d * 0.18, d * 0.18, RED)
    elif kind == "therapist":
        person(s, cx - d * 0.05, cy, d * 0.70)
        shape(s, MSO_SHAPE.HEART, cx + d * 0.12, cy - d * 0.30, d * 0.26, d * 0.24, "FB7185")
    elif kind == "pharmacist":
        person(s, cx, cy - d * 0.04, d * 0.66)
        p = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx - d * 0.16, cy + d * 0.18, d * 0.32, d * 0.14, W, color, 1)
        shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx - d * 0.16, cy + d * 0.18, d * 0.16, d * 0.14, AMBER)
    elif kind == "practice":
        shape(s, MSO_SHAPE.RECTANGLE, cx - d * 0.24, cy - d * 0.08, d * 0.48, d * 0.34, W)
        shape(s, MSO_SHAPE.ISOSCELES_TRIANGLE, cx - d * 0.30, cy - d * 0.30, d * 0.60, d * 0.24, W)
        shape(s, MSO_SHAPE.RECTANGLE, cx - d * 0.06, cy + d * 0.06, d * 0.12, d * 0.20, color)
    elif kind == "researcher":
        shape(s, MSO_SHAPE.DONUT, cx - d * 0.28, cy - d * 0.30, d * 0.46, d * 0.46, W)
        ln = line(s, cx + d * 0.10, cy + d * 0.12, cx + d * 0.30, cy + d * 0.32, W, 4)
    elif kind == "platform":
        shape(s, MSO_SHAPE.CUBE, cx - d * 0.26, cy - d * 0.26, d * 0.52, d * 0.52, W)
    elif kind == "workflow":
        for i in range(3):
            shape(s, MSO_SHAPE.CHEVRON, cx - d * 0.30 + i * d * 0.2, cy - d * 0.16, d * 0.24, d * 0.32, W)
    elif kind == "ai":
        shape(s, MSO_SHAPE.GEAR_6, cx - d * 0.28, cy - d * 0.28, d * 0.56, d * 0.56, W)
    elif kind == "audit":
        shape(s, MSO_SHAPE.FLOWCHART_DOCUMENT, cx - d * 0.2, cy - d * 0.26, d * 0.4, d * 0.5, W)
    elif kind == "star":
        shape(s, MSO_SHAPE.STAR_5_POINT, cx - d * 0.28, cy - d * 0.27, d * 0.56, d * 0.54, W)
    elif kind == "check":
        shape(s, MSO_SHAPE.MATH_MULTIPLY, cx - d * 0.3, cy - d * 0.3, d * 0.6, d * 0.6, W).rotation = 0
    elif kind == "warn":
        shape(s, MSO_SHAPE.ISOSCELES_TRIANGLE, cx - d * 0.28, cy - d * 0.28, d * 0.56, d * 0.5, W)
    elif kind == "book":
        shape(s, MSO_SHAPE.FLOWCHART_DOCUMENT, cx - d * 0.2, cy - d * 0.26, d * 0.4, d * 0.5, W)
    return c


# ---------------------------------------------------------------- slide shell
page_no = [0]


def new_slide(title=None, subtitle=None, dark=False):
    s = prs.slides.add_slide(BLANK)
    page_no[0] += 1
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = C(NAVY if dark else BG)
    if title:
        shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 0.16, 7.5, TEAL)
        text(s, 0.6, 0.32, 11.5, 0.7, title, 32, True, NAVY)
        if subtitle:
            text(s, 0.6, 0.98, 12, 0.4, subtitle, 15, False, MUTED)
        text(s, 0.6, 7.1, 8, 0.3, "AI-Assisted ASD Care & Management Platform  |  Mid-Term Evaluation", 10, False, MUTED)
        text(s, 12.0, 7.1, 0.8, 0.3, str(page_no[0]), 10, False, MUTED, "r")
    return s


def notes(s, t):
    s.notes_slide.notes_text_frame.text = t


# ================================================================ 1. TITLE
s = new_slide(dark=True)
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 0.35, 7.5, TEAL)
for i, (k, col) in enumerate([("parent", HOME), ("physician", CLIN), ("therapist", CLIN), ("researcher", RES)]):
    icon(s, k, 9.0 + (i % 2) * 1.5, 1.6 + (i // 2) * 1.5, 1.2, col, ring=WHITE)
line(s, 9.0, 1.6, 10.5, 1.6, "5EEAD4", 3); line(s, 9.0, 3.1, 10.5, 3.1, "5EEAD4", 3)
line(s, 9.0, 1.6, 9.0, 3.1, "5EEAD4", 3); line(s, 10.5, 1.6, 10.5, 3.1, "5EEAD4", 3)
text(s, 1.0, 1.7, 7.6, 2.2, ["AI-Assisted ASD Care", "& Management Platform"], 44, True, WHITE)
text(s, 1.0, 3.7, 7.6, 0.8, "One connected platform. AI assists, humans decide.", 20, False, "5EEAD4")
for i, (n, rid, mem) in enumerate([("Raja Mustafa", "BSE233193", "Mustafa"), ("Muhammad Taha", "BSE233186", "Taha"),
                                    ("Abdul Haseeb", "BSE233195", "Haseeb")]):
    x = 1.0 + i * 2.7
    icon(s, "patient" if False else "family", x + 0.35, 5.4, 0.7, OWN[mem], ring=WHITE)
    text(s, x + 0.8, 5.15, 1.9, 0.3, n, 14, True, WHITE)
    text(s, x + 0.8, 5.45, 1.9, 0.3, rid, 11, False, "CBD5E1")
text(s, 1.0, 6.4, 11, 0.4, "Supervisor: Shahzad Rafiq   |   Capital University of Science & Technology   |   Mid-Term Evaluation, December 2026", 13, False, "CBD5E1")
notes(s, "Introduce the team and supervisor. One line on the project: a connected, human-in-the-loop care platform for children with ASD.")

# ================================================================ 2. THE PROBLEM
s = new_slide("The Problem", "What goes wrong in ASD care today")
b = rrect(s, 0.6, 1.5, 12.1, 1.05, NAVY)
text(s, 0.9, 1.55, 11.5, 0.95,
     "A child's ASD care is split across many people, and nothing connects them. "
     "Families carry the burden, and the child's care is delayed.", 20, True, WHITE, "l", "m")
pains = [
    ("parent", HOME, "History retold", "Parents repeat the child's full history at every visit.", "No shared record"),
    ("physician", CLIN, "Referrals lost", "A referral may never reach the therapist. Months of delay.", "Gaps between stages"),
    ("therapist", CLIN, "Results untracked", "Nobody records if therapy or medicine actually worked.", "Decisions by impression"),
    ("caretaker", AMBER, "Follow-ups forgotten", "Missed visits and overdue reviews go unnoticed.", "No reminders"),
]
for i, (k, col, ttl, body, imp) in enumerate(pains):
    x = 0.6 + i * 3.06
    rrect(s, x, 2.9, 2.88, 3.85, WHITE, "E2E8F0", 1.2, 0.15)
    shape(s, MSO_SHAPE.RECTANGLE, x + 0.25, 2.9, 2.38, 0.07, RED)
    icon(s, k, x + 1.44, 3.75, 1.1, col)
    text(s, x + 0.15, 4.45, 2.58, 0.4, ttl, 18, True, NAVY, "c")
    text(s, x + 0.2, 4.9, 2.48, 1.0, body, 13, False, INK, "c")
    chip = rrect(s, x + 0.35, 6.05, 2.18, 0.45, "FEE2E2", None, 0, 0.2)
    label_in(chip, imp, 12, True, RED)
notes(s, "Say the problem clearly: care is fragmented. Four concrete consequences: history retold, referrals lost, results untracked, follow-ups forgotten. Who faces it: children with ASD, parents/family, and the clinicians treating them.")

# ================================================================ 3. TODAY vs PLATFORM
s = new_slide("Today vs. With Our Platform", "How the solution makes it better")
rrect(s, 0.6, 1.5, 5.6, 3.7, "FEF2F2", "FCA5A5", 1.5, 0.18)
rrect(s, 7.13, 1.5, 5.6, 3.7, "ECFDF5", "86EFAC", 1.5, 0.18)
text(s, 0.6, 1.58, 5.6, 0.4, "TODAY: disconnected", 16, True, RED, "c")
text(s, 7.13, 1.58, 5.6, 0.4, "WITH OUR PLATFORM: connected", 16, True, GREEN, "c")
pts = [("parent", HOME, 1.5, 2.6), ("physician", CLIN, 4.2, 2.6), ("therapist", CLIN, 1.5, 4.2), ("pharmacist", CLIN, 4.2, 4.2)]
for (k, col, x, y) in pts:
    icon(s, k, x + 0.5, y, 0.95, col)
line(s, 2.5, 2.6, 4.7, 2.6, RED, 2.5, True); line(s, 2.5, 4.2, 4.7, 4.2, RED, 2.5, True)
for (x, y) in [(3.6, 2.6), (3.6, 4.2), (2.0, 3.4), (4.7, 3.4)]:
    c = shape(s, MSO_SHAPE.OVAL, x - 0.17, y - 0.17, 0.34, 0.34, RED); label_in(c, "x", 11)
arrow(s, 6.3, 3.2, 0.75, 0.5, TEAL)
hub = shape(s, MSO_SHAPE.OVAL, 9.38, 2.98, 1.1, 1.1, NAVY, WHITE, 2)
shape(s, MSO_SHAPE.CUBE, 9.68, 3.25, 0.5, 0.5, WHITE)
pts2 = [("parent", HOME, 8.0, 2.5), ("physician", CLIN, 11.1, 2.5), ("therapist", CLIN, 8.0, 4.4), ("pharmacist", CLIN, 11.1, 4.4)]
for (k, col, x, y) in pts2:
    line(s, 9.93, 3.53, x + 0.5, y, GREEN, 3)
for (k, col, x, y) in pts2:
    icon(s, k, x + 0.5, y, 0.95, col)
text(s, 7.13, 4.72, 5.6, 0.4, "One shared record. Human-approved AI. Tracked outcomes.", 13, True, GREEN, "c")
text(s, 0.6, 4.72, 5.6, 0.4, "Paper and memory. Delays. Lost information.", 13, True, RED, "c")
fixes = [("Shared record", "no more retelling"), ("Tracked referrals", "none get lost"),
         ("Outcome logs", "results become visible"), ("Auto reminders", "follow-ups are kept")]
for i, (a, b2) in enumerate(fixes):
    x = 0.6 + i * 3.06
    ch = rrect(s, x, 5.55, 2.88, 1.15, NAVY, None, 0, 0.14)
    text(s, x + 0.1, 5.65, 2.68, 0.45, a, 17, True, "5EEAD4", "c")
    text(s, x + 0.1, 6.12, 2.68, 0.45, b2, 14, False, WHITE, "c")
notes(s, "Left: today every person works alone. Right: all stakeholders share one platform. Bottom row maps each problem to its fix.")

# ================================================================ 4. VISION
s = new_slide("Project Vision", "Where we want ASD care to be")
rrect(s, 0.6, 1.5, 5.4, 4.0, NAVY, None, 0, 0.2)
text(s, 0.95, 1.75, 4.8, 0.4, "OUR VISION", 14, True, "5EEAD4")
text(s, 0.95, 2.2, 4.8, 3.2, ["Every person in a", "child's ASD care", "journey, connected", "on one platform."], 28, True, WHITE)
text(s, 0.95, 4.65, 4.8, 0.8, "Less repetition. No lost referrals. Results that are tracked.", 15, False, "CBD5E1")
# HITL loop
text(s, 6.4, 1.45, 6.3, 0.4, "Human in the loop: AI assists, humans decide", 17, True, NAVY, "c")
nodes = [("ai", NAVY, "AI drafts", 7.0, 2.1), ("physician", CLIN, "Clinician reviews", 10.6, 2.1),
         ("check", GREEN, "Approved or edited", 10.6, 4.3), ("family", HOME, "Family acts", 7.0, 4.3)]
for (k, col, lab, x, y) in nodes:
    icon(s, k, x + 0.7, y + 0.5, 1.1, col)
    text(s, x - 0.2, y + 1.1, 1.8, 0.4, lab, 13, True, NAVY, "c")
arrow(s, 8.9, 2.38, 1.5, 0.45, TEAL)
d1 = shape(s, MSO_SHAPE.DOWN_ARROW, 11.05, 3.45, 0.45, 0.7, TEAL)
arrow(s, 8.9, 4.58, 1.5, 0.45, TEAL).rotation = 180
text(s, 8.6, 3.05, 1.6, 0.6, "Nothing goes out unreviewed", 11, False, MUTED, "c", "m", True)
for i, (t_) in enumerate(["Not a diagnosis tool", "Not a prescriber", "Not a medical device"]):
    x = 0.6 + i * 4.1
    ch = rrect(s, x, 5.95, 3.9, 0.7, "FEF2F2", RED, 1.5, 0.2)
    xx = shape(s, MSO_SHAPE.OVAL, x + 0.18, 6.12, 0.36, 0.36, RED); label_in(xx, "x", 12)
    text(s, x + 0.65, 5.95, 3.2, 0.7, t_, 16, True, RED, "l", "m")
notes(s, "Vision in our own words. The loop on the right is the safety firewall: AI never acts alone. Bottom row: what the platform is NOT.")

# ================================================================ 5. STAKEHOLDERS
s = new_slide("Key Stakeholders", "Nine roles, three groups, one platform")


def panel(x, y, w, h, col, title):
    rrect(s, x, y, w, h, WHITE, col, 2.5, 0.2)
    t = rrect(s, x + 0.3, y - 0.22, w - 0.6, 0.44, col, None, 0, 0.2)
    label_in(t, title, 14)


def stake(kind, name, role, cx, cy, col, owner):
    icon(s, kind, cx, cy, 0.85, col, ring=OWN[owner])
    text(s, cx - 0.85, cy + 0.48, 1.7, 0.3, name, 13, True, NAVY, "c")
    text(s, cx - 0.9, cy + 0.76, 1.8, 0.5, role, 10, False, MUTED, "c")


panel(0.5, 1.65, 4.7, 3.7, HOME, "HOME & COMMUNITY")
stake("patient", "Patient", "subject of the care record", 1.45, 2.55, HOME, "Mustafa")
stake("family", "Parents / Family", "history & care decisions", 3.0, 2.55, HOME, "Mustafa")
stake("caretaker", "Caretaker", "daily task & medicine logs", 1.45, 4.15, HOME, "Taha")
stake("community", "Community", "moderated peer support", 3.0, 4.15, HOME, "Haseeb")
panel(8.15, 1.65, 4.7, 3.7, CLIN, "CLINICAL GROUP")
stake("physician", "Physician", "diagnosis, plan, referrals", 9.1, 2.55, CLIN, "Mustafa")
stake("therapist", "Therapist", "treatment & session outcomes", 10.65, 2.55, CLIN, "Taha")
stake("pharmacist", "Pharmacist", "dispensing records", 9.1, 4.15, CLIN, "Taha")
stake("practice", "Other Practices", "consent-scoped referrals", 10.65, 4.15, CLIN, "Haseeb")
panel(5.0 + 0.0, 5.65, 3.3, 1.35, RES, "RESEARCH")
stake("researcher", "Researchers", "", 6.65, 6.22, RES, "Haseeb")
text(s, 5.4, 6.55, 1.1, 0.4, "", 9)
text(s, 7.15, 6.15, 1.2, 0.7, "de-identified, governed access", 10, False, MUTED, "l", "m")
# hub
shape(s, MSO_SHAPE.OVAL, 5.55, 2.65, 2.25, 2.25, NAVY, TEAL, 4)
text(s, 5.6, 3.25, 2.15, 1.1, ["ASD Care", "Platform"], 18, True, WHITE, "c", "m")
arrow(s, 5.25, 3.5, 0.3, 0.3, TEAL); arrow(s, 7.85, 3.5, 0.3, 0.3, TEAL)
line(s, 6.68, 4.95, 6.68, 5.62, RES, 3)
# legend
text(s, 0.5, 5.7, 3, 0.3, "Ring colour = owner", 11, True, MUTED)
for i, (n, c_) in enumerate(OWN.items()):
    shape(s, MSO_SHAPE.OVAL, 0.55, 6.05 + i * 0.3, 0.2, 0.2, c_)
    text(s, 0.82, 5.99 + i * 0.3, 2, 0.3, n, 11, False, INK)
text(s, 9.0, 5.8, 3.9, 1.2, "RBAC enforces every rule. There is no separate Administrator role.", 12, False, MUTED, "l", "m", True)
notes(s, "Nine stakeholders in three groups. Ring colour shows which team member owns it: Mustafa = Patient, Parent, Physician; Taha = Caretaker, Therapist, Pharmacist; Haseeb = Community, Other Practices, Researchers.")

# ================================================================ 6. GOALS
s = new_slide("Project Goals", "Five things this project must achieve")
goals = [("workflow", TEAL, "Model real workflows", "Map every process in BPMN first"),
         ("platform", HOME, "One connected platform", "Mobile app + web portal + backend"),
         ("ai", RES, "Human-reviewed AI", "Assists, never decides"),
         ("audit", AMBER, "Auditable history", "Every action is logged"),
         ("star", GREEN, "Prove it works", "A working, tested prototype")]
line(s, 1.4, 3.05, 11.95, 3.05, "CBD5E1", 6)
for i, (k, col, ttl, sub) in enumerate(goals):
    cx = 1.4 + i * 2.64
    icon(s, k, cx, 3.05, 1.3, col, ring=WHITE)
    n = shape(s, MSO_SHAPE.OVAL, cx - 0.78, 2.28, 0.42, 0.42, NAVY, WHITE, 2); label_in(n, str(i + 1), 13)
    rrect(s, cx - 1.2, 4.1, 2.4, 1.9, WHITE, "E2E8F0", 1.2, 0.15)
    shape(s, MSO_SHAPE.RECTANGLE, cx - 0.95, 4.1, 1.9, 0.07, col)
    text(s, cx - 1.1, 4.35, 2.2, 0.7, ttl, 17, True, NAVY, "c", "m")
    text(s, cx - 1.05, 5.1, 2.1, 0.8, sub, 13, False, MUTED, "c")
notes(s, "Five goals, left to right. Model workflows, build one platform, add human-reviewed AI, keep an audit trail, prove it with a prototype.")

# ================================================================ 7. SCRUM CHAIN
s = new_slide("How We Run the Project: Scrum", "From vision to delivery, one chain")
chain = [("Project Vision", "Connected, human-in-the-loop care", NAVY),
         ("Key Stakeholders", "9 roles in 3 groups", HOME),
         ("Product Goals", "5 goals", CLIN),
         ("Epics", "9 epics, 3 per member", RES),
         ("Product Backlog", "User stories, ranked", AMBER),
         ("Sprint Backlog", "Sprint 3: 16 Nov to 3 Dec", CORAL),
         ("Cycles", "1-week Scrum cycles", GREEN)]
w_ = 1.62
for i, (a, b2, col) in enumerate(chain):
    x = 0.55 + i * 1.78
    ch = shape(s, MSO_SHAPE.PENTAGON if i < 6 else MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.5, w_ + 0.1, 1.5, col)
    label_in(ch, a, 14)
    n = shape(s, MSO_SHAPE.OVAL, x + 0.6, 2.05, 0.4, 0.4, WHITE, col, 2.5); label_in(n, str(i + 1), 12, True, col)
    text(s, x - 0.05, 4.15, w_ + 0.1, 0.9, b2, 12, False, INK, "c")
rrect(s, 0.6, 5.5, 12.1, 1.3, WHITE, "E2E8F0", 1.2, 0.15)
text(s, 0.9, 5.58, 11.5, 0.4, "Who does what", 14, True, NAVY)
for i, (k, col, t_) in enumerate([("practice", OWN["Mustafa"], "Business Analyst"), ("audit", OWN["Taha"], "System Analyst / Product Owner"),
                                  ("workflow", OWN["Haseeb"], "Architect & Designer")]):
    x = 0.9 + i * 4.0
    icon(s, k, x + 0.3, 6.35, 0.6, col)
    text(s, x + 0.7, 6.1, 3.2, 0.5, t_, 14, True, INK, "l", "m")
    if i < 2:
        arrow(s, x + 3.5, 6.2, 0.35, 0.3, MUTED)
notes(s, "This slide mirrors our Scrum artefact chain: vision, stakeholders, goals, epics, product backlog, sprint backlog, cycles. The bottom strip shows the roles that rotate through each cycle.")

# ================================================================ 8. EPICS
s = new_slide("Epics", "Each member owns three stakeholder epics")
lanes = [("Raja Mustafa", "Mustafa", [("patient", "E7", "Patient", "Continuous care record"),
                                      ("family", "E8", "Parent / Family", "Registration, history & consent"),
                                      ("physician", "E9", "Physician", "Diagnosis, plan, prescriptions & referrals")]),
         ("Muhammad Taha", "Taha", [("caretaker", "E4", "Caretaker", "Daily task & medicine logs"),
                                    ("pharmacist", "E5", "Pharmacist", "Dispensing records"),
                                    ("therapist", "E6", "Therapist", "Treatment plans & session outcomes")]),
         ("Abdul Haseeb", "Haseeb", [("community", "E1", "Community", "Moderated peer-support space"),
                                     ("practice", "E2", "Other Practices", "Consent-scoped referrals"),
                                     ("researcher", "E3", "Researchers", "Governed, de-identified data access")])]
for r, (nm, key, eps) in enumerate(lanes):
    y = 1.55 + r * 1.85
    col = OWN[key]
    band = rrect(s, 0.6, y, 2.2, 1.65, col, None, 0, 0.15)
    text(s, 0.65, y + 0.2, 2.1, 0.5, nm, 17, True, WHITE, "c")
    text(s, 0.65, y + 0.9, 2.1, 0.5, "3 epics", 13, False, WHITE, "c")
    for j, (k, eid, ttl, sub) in enumerate(eps):
        x = 3.0 + j * 3.3
        rrect(s, x, y, 3.1, 1.65, WHITE, col, 2, 0.15)
        icon(s, k, x + 0.62, y + 0.82, 0.9, col)
        text(s, x + 1.2, y + 0.12, 1.8, 0.3, eid, 12, True, col)
        text(s, x + 1.2, y + 0.4, 1.85, 0.45, ttl, 16, True, NAVY)
        text(s, x + 1.2, y + 0.9, 1.85, 0.7, sub, 11, False, MUTED)
notes(s, "Mustafa: Patient, Parent, Physician. Taha: Caretaker, Pharmacist, Therapist. Haseeb: Community, Other Practices, Researchers. E1-E3 are the final Jira epics; E4-E9 numbering is our proposal.")

# ================================================================ 9-11. PRODUCT BACKLOG
PRIO = {"High": (RED, "FEE2E2"), "Medium": (AMBER, "FEF3C7"), "Low": (GREEN, "DCFCE7")}


def backlog(owner_name, key, epics, foot=None):
    s = new_slide(f"Product Backlog: {owner_name}", "Epics broken into ranked user stories (SP = story points)")
    col = OWN[key]
    for i, (k, eid, ttl, stories) in enumerate(epics):
        x = 0.6 + i * 4.1
        tot = sum(st[3] for st in stories)
        head = rrect(s, x, 1.55, 3.9, 0.95, col, None, 0, 0.15)
        icon(s, k, x + 0.55, 2.03, 0.7, "FFFFFF")
        icon(s, k, x + 0.55, 2.03, 0.62, col)
        text(s, x + 1.0, 1.58, 2.0, 0.3, eid, 12, True, WHITE)
        text(s, x + 1.0, 1.85, 2.2, 0.55, ttl, 16, True, WHITE)
        tb = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + 3.05, 1.8, 0.75, 0.45, WHITE); label_in(tb, f"{tot} SP", 13, True, col)
        for j, (sid, ttl2, pr, sp) in enumerate(stories):
            y = 2.7 + j * 1.0
            rrect(s, x, y, 3.9, 0.88, WHITE, "E2E8F0", 1.2, 0.12)
            shape(s, MSO_SHAPE.RECTANGLE, x, y + 0.08, 0.08, 0.72, col)
            text(s, x + 0.2, y + 0.04, 2.9, 0.3, sid, 10, True, MUTED)
            text(s, x + 0.2, y + 0.28, 2.9, 0.55, ttl2, 13, True, INK, "l", "t")
            pc, pbg = PRIO[pr]
            pch = rrect(s, x + 3.0, y + 0.1, 0.8, 0.28, pbg, None, 0, 0.1); label_in(pch, pr, 10, True, pc)
            spb = shape(s, MSO_SHAPE.OVAL, x + 3.28, y + 0.45, 0.36, 0.36, NAVY); label_in(spb, str(sp), 11)
    if foot:
        text(s, 0.6, 6.75, 12, 0.3, foot, 10, False, MUTED, "l", "t", True)
    return s


PROP = "Stories and points for this member are proposed for team review. Epic scope comes from the stakeholder definitions."
s = backlog("Abdul Haseeb", "Haseeb", [
    ("community", "E1", "Community", [("E1-US1", "Post or reply in the community", "High", 3), ("E1-US2", "Hold posts with clinical details", "High", 3), ("E1-US3", "Review held and reported posts", "High", 3)]),
    ("practice", "E2", "Other Practices", [("E2-US1", "View a consent-scoped referral", "High", 3), ("E2-US2", "Accept or decline, build linked plan", "High", 5), ("E2-US3", "Log session outcome and cause", "High", 3)]),
    ("researcher", "E3", "Researchers", [("E3-US1", "Submit a data-access request", "High", 3), ("E3-US2", "Review and decide a request", "High", 3), ("E3-US3", "Query a de-identified cohort", "High", 5), ("E3-US4", "Time-bounded access and audit", "High", 3)])])
notes(s, "Real Jira backlog: 3 epics, 10 stories, 34 story points, 20 test cases.")
s = backlog("Muhammad Taha", "Taha", [
    ("caretaker", "E4", "Caretaker", [("E4-US1", "Log daily tasks", "High", 3), ("E4-US2", "Log medicine given", "High", 3), ("E4-US3", "View today's care plan", "Medium", 2)]),
    ("pharmacist", "E5", "Pharmacist", [("E5-US1", "Record dispensing", "High", 3), ("E5-US2", "Verify a prescription", "High", 3), ("E5-US3", "Report a side effect to physician", "Medium", 3)]),
    ("therapist", "E6", "Therapist", [("E6-US1", "View the treatment plan", "High", 2), ("E6-US2", "Log a session outcome", "High", 3), ("E6-US3", "Track goal progress", "Medium", 5)])], PROP)
notes(s, "Stories for E4-E6 are proposed; confirm with Taha before the evaluation.")
s = backlog("Raja Mustafa", "Mustafa", [
    ("patient", "E7", "Patient", [("E7-US1", "Keep a continuous care record", "High", 5), ("E7-US2", "View care plan and milestones", "Medium", 2), ("E7-US3", "See who viewed the record", "Medium", 3)]),
    ("family", "E8", "Parent / Family", [("E8-US1", "Register child and give history once", "High", 5), ("E8-US2", "Grant or revoke guardian consent", "High", 5), ("E8-US3", "Review care plan and follow-ups", "Medium", 3)]),
    ("physician", "E9", "Physician", [("E9-US1", "Review and approve AI summary", "High", 5), ("E9-US2", "Create plan and prescribe", "High", 5), ("E9-US3", "Issue a referral", "High", 3)])], PROP)
notes(s, "Stories for E7-E9 are proposed; confirm with Mustafa before the evaluation.")

# ================================================================ 12. SPRINT BACKLOG
s = new_slide("Sprint Backlog", "Sprint 3: Mid-Term Prototype  |  16 Nov to 3 Dec 2026")
rrect(s, 0.6, 1.5, 12.1, 0.8, NAVY, None, 0, 0.15)
text(s, 0.9, 1.5, 11.5, 0.8, "Sprint goal: every stakeholder epic has stories, test cases and a working UI ready to demo.", 17, True, WHITE, "l", "m")
rows = [("Raja Mustafa", "Mustafa", "E7 Patient  |  E8 Parent  |  E9 Physician", [5, 2, 3, 5, 5, 3, 5, 5, 3], "9 stories, 36 SP", "Planned"),
        ("Muhammad Taha", "Taha", "E4 Caretaker  |  E5 Pharmacist  |  E6 Therapist", [3, 3, 2, 3, 3, 3, 2, 3, 5], "9 stories, 27 SP", "Planned"),
        ("Abdul Haseeb", "Haseeb", "E1 Community  |  E2 Other Practices  |  E3 Researchers", [3, 3, 3, 3, 5, 3, 3, 3, 5, 3], "10 stories, 34 SP", "Done")]
for i, (nm, key, eps, sps, tot, st) in enumerate(rows):
    y = 2.6 + i * 1.4
    col = OWN[key]
    rrect(s, 0.6, y, 12.1, 1.25, WHITE, "E2E8F0", 1.2, 0.15)
    shape(s, MSO_SHAPE.RECTANGLE, 0.6, y + 0.1, 0.1, 1.05, col)
    text(s, 0.85, y + 0.1, 3.4, 0.4, nm, 16, True, NAVY)
    text(s, 0.85, y + 0.5, 4.2, 0.4, eps, 11, False, MUTED)
    text(s, 0.85, y + 0.85, 3, 0.3, tot, 12, True, col)
    # stacked SP bar (one segment per story)
    x0, tw = 5.2, 5.4
    full = 36.0
    cx_ = x0
    for sp in sps:
        wseg = tw * sp / full
        shape(s, MSO_SHAPE.RECTANGLE, cx_, y + 0.45, wseg - 0.03, 0.4, col if st == "Done" else "CBD5E1")
        cx_ += wseg
    text(s, x0, y + 0.88, tw, 0.3, "each block = one story, sized by story points", 10, False, MUTED)
    chip = rrect(s, 10.95, y + 0.4, 1.55, 0.5, GREEN if st == "Done" else "E2E8F0", None, 0, 0.2)
    label_in(chip, "Done" if st == "Done" else "Planned", 14, True, WHITE if st == "Done" else MUTED)
text(s, 0.6, 6.8, 12, 0.3, "Haseeb's lane reflects the Jira board (10/10 stories done, 20/20 test cases passed). Other lanes show planned scope.", 10, False, MUTED, "l", "t", True)
notes(s, "Haseeb's lane is real Jira data. Update Taha's and Mustafa's lanes to Done / In Progress once their Jira status is confirmed.")

# ================================================================ 13. CYCLES
s = new_slide("Scrum Cycles", "One-week cycles on Jira board F3AAA")
steps = [("practice", OWN["Mustafa"], "Business Analyst", "Needs, vision, epics"),
         ("audit", OWN["Taha"], "System Analyst / PO", "Stories, test cases"),
         ("workflow", OWN["Haseeb"], "Architect & Designer", "UI designs, traceability")]
for i, (k, col, ttl, sub) in enumerate(steps):
    x = 0.8 + i * 3.1
    rrect(s, x, 1.75, 2.7, 2.3, WHITE, col, 2.5, 0.18)
    icon(s, k, x + 1.35, 2.5, 0.95, col)
    text(s, x + 0.1, 3.1, 2.5, 0.4, ttl, 16, True, NAVY, "c")
    text(s, x + 0.1, 3.5, 2.5, 0.4, sub, 12, False, MUTED, "c")
    if i < 2:
        arrow(s, x + 2.75, 2.7, 0.3, 0.45, MUTED)
dm = shape(s, MSO_SHAPE.DIAMOND, 10.15, 1.75, 2.6, 2.3, NAVY)
label_in(dm, ["Documents", "accepted?"], 15)
arrow(s, 9.6, 2.7, 0.5, 0.45, MUTED)
y1 = rrect(s, 10.0, 4.55, 1.5, 0.6, GREEN, None, 0, 0.2); label_in(y1, "Yes: increment", 13)
n1 = rrect(s, 11.7, 4.55, 1.5, 0.6, RED, None, 0, 0.2); label_in(n1, "No: revision", 13)
line(s, 11.0, 4.0, 10.75, 4.55, GREEN, 2.5); line(s, 11.9, 4.0, 12.45, 4.55, RED, 2.5)
line(s, 12.45, 5.15, 12.45, 5.55, RED, 2.5); line(s, 12.45, 5.55, 2.1, 5.55, RED, 2.5, True); line(s, 2.1, 5.55, 2.1, 4.1, RED, 2.5, True, True)
text(s, 4.5, 5.6, 5, 0.3, "back to the start of the cycle", 11, False, RED, "c", "t", True)
for i, t_ in enumerate(["Vision statement", "Epics", "User stories", "Test cases", "UI designs", "Traceability matrix"]):
    x = 0.8 + i * 2.0
    c = rrect(s, x, 6.2, 1.85, 0.5, SOFT, None, 0, 0.2); label_in(c, t_, 12, True, NAVY)
text(s, 0.8, 5.88, 4, 0.3, "Artifacts produced", 12, True, MUTED)
notes(s, "Each week the three roles hand work forward. If documents are accepted we take the increment; if not we revise. Validation by users, verification by product owner.")

# ================================================================ 14-15. DIAGRAMS
for title, sub, fn in [("Business Context", "Who exchanges what with the platform", "ASD_Business_Context_Diagram.png"),
                        ("System Architecture", "Two-tier AI with a human-in-the-loop firewall", "ASD_System_Architecture_Diagram.png")]:
    s = new_slide(title, sub)
    from PIL import Image
    im = Image.open(os.path.join(IMG, fn)); ar = im.size[0] / im.size[1]
    ph = 5.45; pw = ph * ar
    if pw > 12.1:
        pw = 12.1; ph = pw / ar
    rrect(s, 0.6 + (12.1 - pw) / 2 - 0.08, 1.5 - 0.0, pw + 0.16, ph + 0.16, WHITE, "E2E8F0", 1.2, 0.1)
    s.shapes.add_picture(os.path.join(IMG, fn), Inches(0.6 + (12.1 - pw) / 2), Inches(1.58), Inches(pw), Inches(ph))

# ================================================================ 16. CONCLUSION
s = new_slide("Conclusion & Next Steps", "Where we are and where we are going")
cards = [("star", GREEN, "Expected impact", ["Families stop repeating history", "No lost referrals", "Results tracked over time"]),
         ("warn", AMBER, "Limits", ["Prototype on synthetic data", "Every AI output needs human approval", "Not a deployed clinical system"]),
         ("workflow", HOME, "Next steps", ["Finish the Figma UI", "Integrate all three modules", "Security and AI testing, then pilot"])]
for i, (k, col, ttl, bl) in enumerate(cards):
    x = 0.6 + i * 4.1
    rrect(s, x, 1.7, 3.9, 4.9, WHITE, "E2E8F0", 1.2, 0.18)
    shape(s, MSO_SHAPE.RECTANGLE, x + 0.3, 1.7, 3.3, 0.08, col)
    icon(s, k, x + 1.95, 2.75, 1.3, col)
    text(s, x + 0.2, 3.65, 3.5, 0.5, ttl, 22, True, NAVY, "c")
    for j, b_ in enumerate(bl):
        d = shape(s, MSO_SHAPE.OVAL, x + 0.4, 4.43 + j * 0.62, 0.16, 0.16, col)
        text(s, x + 0.7, 4.3 + j * 0.62, 3.1, 0.55, b_, 14, False, INK, "l", "m")
notes(s, "Close with impact, honest limits, and next steps.")

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
