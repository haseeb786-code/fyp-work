import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle, Polygon
import os

os.makedirs(r'C:\Users\haseeb\Desktop\fyp\bpmn\diagrams', exist_ok=True)

# ==============================================================================
# 1. RENDER ORGANIZATIONAL STRUCTURE DIAGRAM
# ==============================================================================
fig, ax = plt.subplots(figsize=(15, 9), dpi=300)
ax.set_xlim(0, 15)
ax.set_ylim(0, 9)
ax.axis('off')

# Background
fig.patch.set_facecolor('#F8FAFC')
ax.set_facecolor('#F8FAFC')

def draw_box(x, y, w, h, title, subtitle="", bg_color="#1E3A5F", text_color="#FFFFFF", border_color="#CBD5E1", is_sub=False):
    box = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.08,rounding_size=0.15",
                         facecolor=bg_color, edgecolor=border_color, linewidth=1.5, zorder=3)
    ax.add_patch(box)
    
    if subtitle:
        ax.text(x, y + 0.12, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color=text_color, zorder=4)
        ax.text(x, y - 0.15, subtitle, ha='center', va='center', fontsize=7.5, color=text_color, alpha=0.9, zorder=4)
    else:
        ax.text(x, y, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color=text_color, zorder=4)

def draw_line(x1, y1, x2, y2, color="#64748B", lw=1.8):
    ax.plot([x1, x2], [y1, y2], color=color, lw=lw, zorder=2)

# Title
ax.text(7.5, 8.6, "Autism & Developmental Health Platform — Organizational Structure", 
        ha='center', va='center', fontsize=14, fontweight='bold', color='#0F172A')
ax.text(7.5, 8.25, "Clinical Governance, Operations, Technology & Research Hierarchy", 
        ha='center', va='center', fontsize=9.5, color='#475569')

# Level 1: Governance Board
draw_box(7.5, 7.5, 3.8, 0.7, "Clinical Governance Board", "Strategic Oversight & Ethics", bg_color="#1E3A5F")

# Level 2: Executive & CGC
draw_box(5.0, 6.3, 3.2, 0.65, "Executive Director", "Operations & Strategy Lead", bg_color="#2563EB")
draw_box(10.0, 6.3, 3.8, 0.65, "Clinical Governance Council (CGC)", "Medical, Psychology & Therapy Authority", bg_color="#0D9488")

# Connections Level 1 -> Level 2
draw_line(7.5, 7.15, 7.5, 6.8)
draw_line(5.0, 6.8, 10.0, 6.8)
draw_line(5.0, 6.8, 5.0, 6.62)
draw_line(10.0, 6.8, 10.0, 6.62)

# Horizontal line for Level 3 Directorates
draw_line(5.0, 5.97, 5.0, 5.5)
draw_line(10.0, 5.97, 10.0, 5.5)
draw_line(2.0, 5.5, 13.0, 5.5)

# Level 3: Four Directorate Pillars
draw_line(2.0, 5.5, 2.0, 5.0)
draw_box(2.0, 4.6, 2.7, 0.7, "Clinical & Medical", "Director of Clinical Care", bg_color="#0369A1")

draw_line(5.66, 5.5, 5.66, 5.0)
draw_box(5.66, 4.6, 2.7, 0.7, "Technology & AI", "Director of Tech & ML", bg_color="#4F46E5")

draw_line(9.33, 5.5, 9.33, 5.0)
draw_box(9.33, 4.6, 2.7, 0.7, "Clinical Operations", "Director of Operations", bg_color="#D97706")

draw_line(13.0, 5.5, 13.0, 5.0)
draw_box(13.0, 4.6, 2.7, 0.7, "Research & Community", "Director of Research & Ethics", bg_color="#059669")

# Level 4: Operational Teams
# Column 1: Clinical Teams
c1_items = [
    ("Medical Director (Pediatrician)", "Medication & Physical Protocols"),
    ("Psychology Director", "Diagnostic Tools & Assessments"),
    ("Therapy Director", "Speech, OT & Behavioral Plans"),
    ("Clinical Experts", "Diagnostic & Review Authority")
]
y_start = 3.6
for i, (title, sub) in enumerate(c1_items):
    y = y_start - (i * 0.78)
    draw_line(2.0, 4.25, 2.0, y)
    draw_box(2.0, y, 2.6, 0.58, title, sub, bg_color="#F0F9FF", text_color="#0369A1", border_color="#BAE6FD", is_sub=True)

# Column 2: Tech Teams
c2_items = [
    ("AI / ML Engineering Lead", "Triage, NLP Summaries & RAG"),
    ("Platform Engineering Lead", "Mobile Apps, Portals & APIs"),
    ("Data & Research Eng.", "De-identification & Cohorts"),
    ("Cybersecurity & Compliance", "DRAP Compliance, Audit & RBAC")
]
for i, (title, sub) in enumerate(c2_items):
    y = y_start - (i * 0.78)
    draw_line(5.66, 4.25, 5.66, y)
    draw_box(5.66, y, 2.6, 0.58, title, sub, bg_color="#EEF2FF", text_color="#4338CA", border_color="#C7D2FE", is_sub=True)

# Column 3: Operations Teams
c3_items = [
    ("Clinical Coordinators", "Referrals, Queues & Intake Triage"),
    ("Therapists & Counselors", "Interventions & Care Session Logs"),
    ("Parent Support Liaison", "Onboarding & Guidance Support"),
    ("Appointment Schedulers", "Clinician Booking & Sessions")
]
for i, (title, sub) in enumerate(c3_items):
    y = y_start - (i * 0.78)
    draw_line(9.33, 4.25, 9.33, y)
    draw_box(9.33, y, 2.6, 0.58, title, sub, bg_color="#FFFBEB", text_color="#B45309", border_color="#FDE68A", is_sub=True)

# Column 4: Research & Community
c4_items = [
    ("Research Ethics Committee", "Protocol & Consent Approval"),
    ("Data Stewardship Office", "Safe Exports & Pseudonymization"),
    ("Community & Donor Team", "Verified Campaigns & Aid"),
    ("Regulatory Affairs Officer", "Medical Device & Health Data Law")
]
for i, (title, sub) in enumerate(c4_items):
    y = y_start - (i * 0.78)
    draw_line(13.0, 4.25, 13.0, y)
    draw_box(13.0, y, 2.6, 0.58, title, sub, bg_color="#ECFDF5", text_color="#047857", border_color="#A7F3D0", is_sub=True)

plt.tight_layout()
org_path = r'C:\Users\haseeb\Desktop\fyp\bpmn\diagrams\org_structure.png'
plt.savefig(org_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close()
print(f"Generated: {org_path}")

# ==============================================================================
# 2. RENDER BPMN SWIMLANE COLLABORATION DIAGRAM (CLINICAL WORKFLOW)
# ==============================================================================
fig, ax = plt.subplots(figsize=(16, 10), dpi=300)
ax.set_xlim(0, 16)
ax.set_ylim(0, 10)
ax.axis('off')
fig.patch.set_facecolor('#FFFFFF')
ax.set_facecolor('#FFFFFF')

# Draw Pools / Swimlanes
pools = [
    ("Parent / Patient", 7.5, 9.5, "#E0F2FE", "#0284C7"),
    ("AI Clinical Coordinator (System)", 5.2, 7.2, "#EDE9FE", "#7C3AED"),
    ("Clinical Coordinator", 2.9, 4.9, "#FEF3C7", "#D97706"),
    ("Clinical Expert / Clinician", 0.6, 2.6, "#D1FAE5", "#059669"),
]

for name, y_bot, y_top, bg, border in pools:
    h = y_top - y_bot
    # Main lane
    lane = patches.Rectangle((1.5, y_bot), 14.2, h, facecolor='#FAFAFA', edgecolor='#CBD5E1', linewidth=1.2, zorder=1)
    ax.add_patch(lane)
    # Header box on left
    hdr = patches.Rectangle((0.3, y_bot), 1.2, h, facecolor=border, edgecolor='#CBD5E1', linewidth=1.2, zorder=2)
    ax.add_patch(hdr)
    ax.text(0.9, y_bot + h/2, name, rotation=90, ha='center', va='center', fontsize=9, fontweight='bold', color='#FFFFFF', zorder=3)

# Helpers for BPMN shapes
def bpmn_start(x, y, label=""):
    c = Circle((x, y), 0.22, facecolor='#DCFCE7', edgecolor='#16A34A', linewidth=2, zorder=4)
    ax.add_patch(c)
    if label:
        ax.text(x, y - 0.38, label, ha='center', va='top', fontsize=7.5, color='#1E293B', fontweight='bold', zorder=5)

def bpmn_end(x, y, label=""):
    c1 = Circle((x, y), 0.22, facecolor='#FEE2E2', edgecolor='#DC2626', linewidth=3, zorder=4)
    ax.add_patch(c1)
    if label:
        ax.text(x, y - 0.38, label, ha='center', va='top', fontsize=7.5, color='#1E293B', fontweight='bold', zorder=5)

def bpmn_task(x, y, w, h, title, task_type="user", bg="#F8FAFC", border="#64748B"):
    box = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.04,rounding_size=0.1",
                         facecolor=bg, edgecolor=border, linewidth=1.5, zorder=4)
    ax.add_patch(box)
    
    icon = "" # Clean text rendering without missing emoji fonts
    ax.text(x - w/2 + 0.12, y + h/2 - 0.14, icon, fontsize=7.5, zorder=5)
    ax.text(x, y, title, ha='center', va='center', fontsize=7.5, color='#0F172A', wrap=True, zorder=5)

def bpmn_gateway(x, y, size=0.45, label=""):
    half = size / 2
    points = [[x, y + half], [x + half, y], [x, y - half], [x - half, y]]
    poly = Polygon(points, facecolor='#FEF08A', edgecolor='#CA8A04', linewidth=1.6, zorder=4)
    ax.add_patch(poly)
    ax.text(x, y, "✕", ha='center', va='center', fontsize=9, fontweight='bold', color='#854D0E', zorder=5)
    if label:
        ax.text(x, y + half + 0.1, label, ha='center', va='bottom', fontsize=7, fontweight='bold', color='#854D0E', zorder=5)

def seq_flow(x1, y1, x2, y2, label=""):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color="#334155", lw=1.4, mutation_scale=10), zorder=3)
    if label:
        mx, my = (x1 + x2)/2, (y1 + y2)/2 + 0.12
        ax.text(mx, my, label, ha='center', va='bottom', fontsize=7, color='#1E293B', fontweight='bold', zorder=5)

def msg_flow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", linestyle="dashed", color="#DC2626", lw=1.3, mutation_scale=10), zorder=3)

# Title
ax.text(8.0, 9.75, "7.2 Early Screening → Clinical Assessment (BPMN 2.0 Collaboration)", 
        ha='center', va='center', fontsize=13, fontweight='bold', color='#0F172A')

# ----------------- POOL 1: Parent / Patient (y ~ 8.5) -----------------
bpmn_start(2.2, 8.5, "Start Screening")
bpmn_task(3.8, 8.5, 1.8, 0.75, "Complete\nScreening Form", task_type="user", bg="#E0F2FE", border="#0284C7")
bpmn_task(6.0, 8.5, 1.8, 0.75, "Upload Observations\n& Video Clips", task_type="user", bg="#E0F2FE", border="#0284C7")
bpmn_task(8.2, 8.5, 1.6, 0.75, "Submit Screening\nPackage", task_type="user", bg="#E0F2FE", border="#0284C7")
bpmn_end(14.8, 8.5, "Screening Complete")

seq_flow(2.42, 8.5, 2.9, 8.5)
seq_flow(4.7, 8.5, 5.1, 8.5)
seq_flow(6.9, 8.5, 7.4, 8.5)

# ----------------- POOL 2: AI Clinical Coordinator (y ~ 6.2) -----------------
bpmn_task(8.2, 6.2, 1.9, 0.75, "Validate Intake\nCompleteness", task_type="service", bg="#EDE9FE", border="#7C3AED")
bpmn_task(10.5, 6.2, 1.9, 0.75, "Calculate Standard\nClinical Scores", task_type="service", bg="#EDE9FE", border="#7C3AED")
bpmn_task(12.8, 6.2, 2.0, 0.75, "AI Summarization &\nEvidence Flagging", task_type="service", bg="#EDE9FE", border="#7C3AED")

msg_flow(8.2, 8.12, 8.2, 6.58)
seq_flow(9.15, 6.2, 9.55, 6.2)
seq_flow(11.45, 6.2, 11.8, 6.2)

# ----------------- POOL 3: Clinical Coordinator (y ~ 3.9) -----------------
bpmn_task(12.8, 3.9, 2.0, 0.75, "Review Queue &\nAI Summary", task_type="user", bg="#FEF3C7", border="#D97706")
bpmn_gateway(10.5, 3.9, 0.45, "Info Missing?")
bpmn_task(8.5, 3.9, 1.8, 0.75, "Request Missing\nDocumentation", task_type="user", bg="#FEF3C7", border="#D97706")
bpmn_task(6.0, 3.9, 1.8, 0.75, "Book Clinical\nAssessment", task_type="user", bg="#FEF3C7", border="#D97706")

msg_flow(12.8, 5.82, 12.8, 4.28)
seq_flow(11.8, 3.9, 10.73, 3.9)
seq_flow(10.27, 3.9, 9.4, 3.9, "Yes")
seq_flow(8.5, 3.52, 8.5, 2.0) # Down to review or up to parent
seq_flow(10.5, 3.67, 7.0, 3.9, "No (Complete)")
seq_flow(5.1, 3.9, 3.8, 3.9)

# ----------------- POOL 4: Clinical Expert / Clinician (y ~ 1.6) -----------------
bpmn_task(6.0, 1.6, 1.9, 0.75, "Review History &\nObservations", task_type="user", bg="#D1FAE5", border="#059669")
bpmn_task(8.5, 1.6, 2.0, 0.75, "Conduct In-Depth\nClinical Assessment", task_type="user", bg="#D1FAE5", border="#059669")
bpmn_gateway(10.8, 1.6, 0.45, "Sufficient Evidence?")
bpmn_task(13.0, 1.6, 2.0, 0.75, "Record Diagnostic\nConclusion & Plan", task_type="user", bg="#D1FAE5", border="#059669")
bpmn_end(14.8, 1.6, "Episode Closed")

msg_flow(6.0, 3.52, 6.0, 1.98)
seq_flow(6.95, 1.6, 7.5, 1.6)
seq_flow(9.5, 1.6, 10.57, 1.6)
seq_flow(11.03, 1.6, 12.0, 1.6, "Yes")
seq_flow(14.0, 1.6, 14.58, 1.6)

# Flow back if insufficient evidence
ax.plot([10.8, 10.8, 8.5], [1.37, 0.9, 0.9], color="#334155", lw=1.4, zorder=3)
ax.annotate("", xy=(8.5, 1.22), xytext=(8.5, 0.9), arrowprops=dict(arrowstyle="-|>", color="#334155", lw=1.4), zorder=3)
ax.text(10.9, 1.1, "No (Referral)", fontsize=7, fontweight='bold', color='#1E293B', zorder=5)

# Notify parent end
msg_flow(13.0, 1.98, 14.8, 8.28)

plt.tight_layout()
bpmn_path = r'C:\Users\haseeb\Desktop\fyp\bpmn\diagrams\bpmn_screening_flow.png'
plt.savefig(bpmn_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close()
print(f"Generated: {bpmn_path}")
