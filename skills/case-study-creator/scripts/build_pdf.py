"""
Case Study Creator — PDF Builder
=================================
Everything in CLIENT_DATA below is a MADE-UP sample project.

HOW TO USE:
1. Replace every value in CLIENT_DATA with facts from your own project
2. Set "is_sample" to False, and "facts_confirmed" to True once checked
3. Run: python3 build_pdf.py
4. Find the PDF at CLIENT_DATA["output_path"]

These can be left empty and the builder skips them: cover_stats, result_stats,
flows, pillars, timeline_weeks, arch_pillars (use []) and pull_quote (use None).
"""

import datetime
import math
import os
import tempfile
from PIL import Image as PILImage, ImageDraw, ImageFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, PageBreak, Image as RLImage
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import Flowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ════════════════════════════════════════════════════════════════
#  CLIENT DATA — EDIT THIS BLOCK ONLY
# ════════════════════════════════════════════════════════════════
CLIENT_DATA = {
    # ── Output ───────────────────────────────────────────────────
    "output_path": "CaseStudy_Sample.pdf",

    # ── Truth checks ─────────────────────────────────────────────
    "is_sample": True,          # True prints "SAMPLE, MADE-UP DATA" on every page
    "facts_confirmed": False,   # must be True for a real project
    "project_type": "Client project",  # or "Student project", "Personal project", "Concept"
    "anonymised": True,         # False only if the client agreed to be named

    # ── Colour theme ─────────────────────────────────────────────
    # Options: "golden" | "midnight" | "navy" | "forest"
    # See references/palette.md for details
    "theme": "golden",

    # ── Cover ────────────────────────────────────────────────────
    "cover_title_lines": [
        "From Chaos to Command:",
        "How a Sample Swim",
        "School Got an",
        "AI Ops System",
    ],
    "cover_subtitle": "Done-for-you AI automation case study",
    "cover_tags": ["Claude Code", "Make.com", "AI Automation"],
    # 4 stat cards on cover (number, 2-line label split by \n)
    "cover_stats": [
        ("18 hrs",   "Admin reclaimed\nper week"),
        ("5",        "Systems fully\nautomated"),
        ("3×",       "Faster customer\nresponse"),
        ("0 hrs",    "Manual content\nscheduling"),
    ],

    # ── Consultant ───────────────────────────────────────────────
    "consultant_name": "Your Name",
    "consultant_role": "Your Role",
    "consultant_website": "example.com",
    "cta_link_text": "Get in touch: example.com/contact",
    "consultant_bio_lines": [
        "Your Name is a sample person. Replace this with two or three lines about who you are and who you help.",

        "Add a second short paragraph about your background and how you like to work.",
    ],

    # ── Client Snapshot ──────────────────────────────────────────
    "snapshot": [
        ("Industry",         "Swim School (sample)"),
        ("Location",         "Sample City"),
        ("Business Size",    "Growing multi-program operation"),
        ("Engagement Type",  "Done-for-you AI systems build"),
        ("Scope",            "Operations, Marketing, Sales, Internal Systems + Training"),
        ("Tool Stack",       "Claude Code, Make.com, Notion, Gmail, Zapier, ChatGPT"),
        ("Duration",         "4 weeks"),
    ],

    # ── Problem ──────────────────────────────────────────────────
    "problem_heading": "Growing Fast, Drowning in Manual Work",
    "problem_intro": (
        "A sample swim school was scaling quickly — running camps, "
        "coaching programs, and seasonal experiences. As they grew, the operational weight grew with them. "
        "Every new program meant more manual emails, scheduling chaos, content created from scratch, "
        "and customer enquiries handled by hand."
    ),
    # 6 bottleneck items (12 words max each)
    "bottlenecks": [
        "Admin team spending 15+ hrs/week on repetitive emails, scheduling & CRM updates",
        "No automated follow-up — leads going cold after initial enquiry",
        "Marketing content created manually with no repurposing or automation",
        "Customer enquiries handled ad hoc — no chatbot, inconsistent response times",
        "No internal SOPs or knowledge base — every new hire needed hand-holding",
        "Tools disconnected — CRM, email, social & scheduling not talking to each other",
    ],
    "pull_quote": (
        "\u201cThis is a sample quote. Paste your client\u2019s real words here, "
        "with their permission, or set pull_quote to None.\u201d"
    ),

    # ── System Architecture ───────────────────────────────────────
    "arch_heading": "The Full AI Operations Stack",
    "arch_intro": (
        "Rather than automating tasks in isolation, the entire operation was mapped as a connected system. "
        "Five pillars, each with its own automation layer, all feeding into a central AI brain — "
        "Claude Code orchestrated via Make.com."
    ),
    "arch_closing": (
        "Every pillar shares a common intelligence layer — context from one area (e.g. a customer enquiry) "
        "informs another (e.g. a follow-up sequence). The system learns the business over time."
    ),
    # Central brain label (2 lines)
    "brain_label": ("AI BRAIN", "Claude + Make.com"),
    # Tool bar at bottom of diagram
    "tools_bar": ["Claude Code", "Make.com", "Notion", "Gmail API", "Zapier", "Whisper AI"],
    # 5 satellite pillars: (label \n wrapped, sub-items \n wrapped, dx_normalised, dy_normalised)
    # dx/dy are directional weights — keep abs values ≤ 1
    "arch_pillars": [
        ("OPS &\nADMIN",        "Email \u2022 Scheduling\nCRM \u2022 Reports",    -1,   0.45),
        ("MARKETING\n& CONTENT","Social \u2022 Email\nAds \u2022 SEO",            -0.5, -0.85),
        ("SALES\n& CX",         "Chatbot \u2022 CRM\nPipeline \u2022 Follow-up",   0.5, -0.85),
        ("INTERNAL\nSYSTEMS",   "SOPs \u2022 KB\nOnboarding",                      1,    0.45),
        ("TRAINING\n& STACK",   "Tools \u2022 SOPs\nWorkshops",                    0,    1),
    ],

    # ── Pillars ───────────────────────────────────────────────────
    "pillars_heading": "Five Pillars, Fully Automated",
    "pillars_intro": "Each pillar was audited, scoped, and built in priority order based on highest ROI impact:",
    # 5 pillars: (title with \n for line wrap, [list of 5 items])
    "pillars": [
        ("OPS &\nADMIN",        ["Email triage", "Scheduling auto", "CRM updates", "Reporting", "Task sync"]),
        ("MARKETING\n& CONTENT",["Social scheduling","Email campaigns","Ad copywriting","Lead funnels","Auto-publish"]),
        ("SALES\n& CX",         ["AI chatbot","CRM pipeline","Lead scoring","Follow-up seq.","Booking flows"]),
        ("INTERNAL\nSYSTEMS",   ["SOP creation","Knowledge base","Team comms","Onboarding","Doc mgmt"]),
        ("TRAINING\n& STACK",   ["Tool audit","Claude setup","Make.com","Team training","Usage SOPs"]),
    ],

    # ── Process Timeline ──────────────────────────────────────────
    "process_heading": "A Structured 4-Week Sprint",
    "process_intro": (
        "The engagement followed a proven sprint model: audit first, build in priority order, "
        "test in parallel, hand over with full documentation. Every week had a defined deliverable."
    ),
    # 4 weeks: (label, title \n wrapped, description \n wrapped)
    "timeline_weeks": [
        ("WK 1", "Audit &\nDiscovery",          "Map all ops, tools\n& pain points"),
        ("WK 2", "Core\nAutomations",           "Email, scheduling,\nCRM pipelines"),
        ("WK 3", "Marketing &\nContent Systems","Social, chatbot,\nfunnel build"),
        ("WK 4", "Training &\nHandover",        "SOPs, team training,\ndashboard"),
    ],

    # ── Automation Flows ──────────────────────────────────────────
    "flows_heading": "Inside the Workflows We Built",
    "flows_intro": (
        "Below are three of the core automation flows deployed across the business. "
        "Each flow is a standalone pipeline connected to the central Make.com orchestration layer."
    ),
    # 3 flows. Set image_path to a real PNG path or None to auto-generate.
    "flows": [
        {
            "label":      "FLOW 1 \u2014 EMAIL AUTOMATION",
            "title":      "EMAIL AUTOMATION FLOW",
            "steps":      ["Email\nReceived", "AI Triage\n& Classify", "Draft\nResponse", "Human\nReview", "Send &\nLog CRM"],
            "caption":    "Email received \u2192 AI triage \u2192 Draft response \u2192 Human review \u2192 Send + CRM log",
            "image_path": None,
        },
        {
            "label":      "FLOW 2 \u2014 CUSTOMER ENQUIRY & LEAD CAPTURE",
            "title":      "CUSTOMER ENQUIRY & LEAD FLOW",
            "steps":      ["Website\nEnquiry", "Chatbot\nQualifies", "CRM\nCreated", "Auto\nFollow-up", "Booking\nConfirmed"],
            "caption":    "Website enquiry \u2192 Chatbot qualifies \u2192 CRM created \u2192 Auto follow-up \u2192 Booking confirmed",
            "image_path": None,
        },
        {
            "label":      "FLOW 3 \u2014 CONTENT AUTOMATION ENGINE",
            "title":      "CONTENT AUTOMATION FLOW",
            "steps":      ["Topic\nBrief", "AI Drafts\nContent", "Format\nVersions", "Schedule\n& Publish", "Analytics\nReport"],
            "caption":    "Topic brief \u2192 AI drafts content \u2192 Format versions \u2192 Schedule & publish \u2192 Analytics report",
            "image_path": None,
        },
    ],

    # ── Results ───────────────────────────────────────────────────
    "results_heading": "What Changed After 30 Days",
    # 4 stat cards (number, 2-line label split by \n)
    "result_stats": [
        ("18 hrs",   "Admin time\nreclaimed/week"),
        ("5 systems","Fully automated\nend-to-end"),
        ("3\u00d7 faster", "Customer enquiry\nresponse time"),
        ("0 hrs",    "Manual content\nscheduling/week"),
    ],

    # ── Deliverables ─────────────────────────────────────────────
    "deliverables_heading": "What the Client Received",
    "deliverables": [
        (
            "End-to-End Email Automation",
            "Triage, draft, route, and send — covering camp enquiries, parent comms, booking confirmations, "
            "and follow-up sequences. A person checks every reply.",
        ),
        (
            "AI Content Engine",
            "Connected system generating social posts, email newsletters, and ad copy from a single brief. "
            "Scheduled and published automatically across channels.",
        ),
        (
            "Customer Enquiry Chatbot",
            "Deployed on their website — handles FAQs, collects lead info, books discovery calls, escalates when needed.",
        ),
        (
            "Internal Knowledge Base + SOPs",
            "Full documentation of every automated system, plus AI-generated SOPs for recurring team processes. "
            "New hires onboard in days, not weeks.",
        ),
        (
            "Tool Stack Audit + Team Training",
            "Complete audit of existing tools, migration to a leaner stack, and two live training sessions "
            "so the team can maintain and extend the system independently.",
        ),
    ],

    # ── CTA ───────────────────────────────────────────────────────
    "cta_hook":    "WANT THIS BUILT FOR YOUR BUSINESS?",
    "cta_headline":"Go from manual chaos to a fully automated AI operation \u2014 in 4 weeks.",
    "cta_body": (
        "I specialise in done-for-you AI systems for growing service businesses. "
        "If you\u2019re scaling and the manual work is catching up with you, this is exactly what I build."
    ),
}
# ════════════════════════════════════════════════════════════════
#  END CLIENT DATA
# ════════════════════════════════════════════════════════════════


# ── Colour Themes ────────────────────────────────────────────────
THEMES = {
    "golden": dict(
        BG=HexColor("#FFF8EC"), PRIMARY=HexColor("#C17F24"), A1=HexColor("#E8762B"),
        A2=HexColor("#F2A65A"), A3=HexColor("#C45E1A"), DARK=HexColor("#2C2416"),
        DARK2=HexColor("#8B5E0A"), CARD=HexColor("#FDF4E3"), DIV=HexColor("#EDE0C8"),
        MUTED=HexColor("#A89880"), WHITE=HexColor("#FFFFFF"),
    ),
    "midnight": dict(
        BG=HexColor("#F5F0E8"), PRIMARY=HexColor("#800020"), A1=HexColor("#5C1A2E"),
        A2=HexColor("#F5F0E8"), A3=HexColor("#800020"), DARK=HexColor("#0D0D0D"),
        DARK2=HexColor("#1A1A2E"), CARD=HexColor("#F5F0E8"), DIV=HexColor("#E8E4DC"),
        MUTED=HexColor("#888888"), WHITE=HexColor("#FFFFFF"),
    ),
    "navy": dict(
        BG=HexColor("#F0F4FF"), PRIMARY=HexColor("#1E3A8A"), A1=HexColor("#0891B2"),
        A2=HexColor("#67E8F9"), A3=HexColor("#0E7490"), DARK=HexColor("#0F172A"),
        DARK2=HexColor("#1E3A8A"), CARD=HexColor("#EFF6FF"), DIV=HexColor("#BFDBFE"),
        MUTED=HexColor("#94A3B8"), WHITE=HexColor("#FFFFFF"),
    ),
    "forest": dict(
        BG=HexColor("#F2F7F2"), PRIMARY=HexColor("#2D6A4F"), A1=HexColor("#52B788"),
        A2=HexColor("#95D5B2"), A3=HexColor("#1B4332"), DARK=HexColor("#1A2E1A"),
        DARK2=HexColor("#2D6A4F"), CARD=HexColor("#EAF4EA"), DIV=HexColor("#D8EDDD"),
        MUTED=HexColor("#8FAE97"), WHITE=HexColor("#FFFFFF"),
    ),
}

C = THEMES[CLIENT_DATA["theme"]]
W, H = A4

# ── Register Poppins (with Helvetica fallback) ────────────────────
FONT_DIR = "/usr/share/fonts/truetype/google-fonts"
FONT_HEAD = "Helvetica-Bold"
FONT_BODY = "Helvetica"
FONT_ITALIC = "Helvetica-Oblique"

try:
    pdfmetrics.registerFont(TTFont('Poppins', f'{FONT_DIR}/Poppins-Regular.ttf'))
    pdfmetrics.registerFont(TTFont('Poppins-Bold', f'{FONT_DIR}/Poppins-Bold.ttf'))
    pdfmetrics.registerFont(TTFont('Poppins-Italic', f'{FONT_DIR}/Poppins-Italic.ttf'))
    FONT_HEAD = "Poppins-Bold"
    FONT_BODY = "Poppins"
    FONT_ITALIC = "Poppins-Italic"
except Exception:
    pass  # Falls back to Helvetica silently


# ── Styles ───────────────────────────────────────────────────────
def make_styles():
    return {
        "label":    ParagraphStyle("sl", fontName=FONT_HEAD, fontSize=8,  textColor=C["PRIMARY"], spaceAfter=3,  leading=12),
        "heading":  ParagraphStyle("sh", fontName=FONT_HEAD, fontSize=19, textColor=C["DARK"],    spaceAfter=8,  leading=25),
        "body":     ParagraphStyle("bo", fontName=FONT_BODY, fontSize=9.5,textColor=C["DARK"],    spaceAfter=6,  leading=16),
        "body_b":   ParagraphStyle("bb", fontName=FONT_HEAD, fontSize=9.5,textColor=C["DARK"],    spaceAfter=4,  leading=16),
        "quote":    ParagraphStyle("qt", fontName=FONT_ITALIC,fontSize=10.5,textColor=C["DARK"],  leading=18, leftIndent=10,rightIndent=10),
        "card_h":   ParagraphStyle("ch", fontName=FONT_HEAD, fontSize=10, textColor=C["DARK"],    leading=14, spaceAfter=2),
        "card_b":   ParagraphStyle("cb", fontName=FONT_BODY, fontSize=8.5,textColor=C["DARK"],    leading=14),
        "flow_cap": ParagraphStyle("fc", fontName=FONT_HEAD, fontSize=7.5,textColor=C["PRIMARY"], leading=12, alignment=TA_CENTER),
        "footer":   ParagraphStyle("fs", fontName=FONT_BODY, fontSize=7.5,textColor=C["MUTED"],   leading=12),
    }


# ── Truth checks ─────────────────────────────────────────────────
SAMPLE_WORDS = ("example.com", "Your Name", "Your Role", "sample swim", "Swim School (sample)", "Sample City",
                "From Chaos to Command", "18 hrs", "15+ hrs/week on repetitive", "This is a sample quote",
                "Rather than automating tasks in isolation", "Email triage", "proven sprint model",
                "End-to-End Email Automation", "manual chaos to a fully automated")


def footer_text():
    if CLIENT_DATA["is_sample"]:
        return "SAMPLE, MADE-UP DATA"
    text = f"\u00a9 {datetime.date.today().year} {CLIENT_DATA['consultant_name']}"
    return text + ("  \u00b7  Client details anonymised" if CLIENT_DATA["anonymised"] else "")


def check_facts():
    if CLIENT_DATA["is_sample"]:
        return
    if not CLIENT_DATA["facts_confirmed"]:
        raise SystemExit("Stopped: check every number, date and quote with the user, then set facts_confirmed to True.")
    text = repr(CLIENT_DATA).lower()
    left = [w for w in SAMPLE_WORDS if w.lower() in text]
    if left:
        raise SystemExit(f"Stopped: sample text is still in CLIENT_DATA: {', '.join(left)}")


# ── Page callbacks ────────────────────────────────────────────────
def draw_cover(canvas, doc):
    c = canvas
    CD = CLIENT_DATA
    c.saveState()

    # Background
    c.setFillColor(C["BG"])
    c.rect(0, 0, W, H, fill=1, stroke=0)

    # Top bar
    c.setFillColor(C["DARK2"])
    c.rect(0, H - 8*mm, W, 8*mm, fill=1, stroke=0)

    # Decorative circles
    c.setFillColor(HexColor("#F2D9A2") if CD["theme"] == "golden" else C["DIV"])
    c.circle(W + 10*mm, H - 30*mm, 80*mm, fill=1, stroke=0)
    c.setFillColor(C["CARD"])
    c.circle(W - 20*mm, H * 0.45, 55*mm, fill=1, stroke=0)

    # Left dark panel
    c.setFillColor(C["DARK"])
    c.rect(0, 0, 90*mm, H - 8*mm, fill=1, stroke=0)

    # Accent stripe
    c.setFillColor(C["PRIMARY"])
    c.rect(86*mm, 0, 4*mm, H - 8*mm, fill=1, stroke=0)

    # Label
    c.setFillColor(C["PRIMARY"])
    c.setFont(FONT_HEAD, 8)
    c.drawString(12*mm, H - 26*mm, "CASE STUDY  \u00b7  " + CD["project_type"].upper())
    c.setStrokeColor(C["PRIMARY"])
    c.setLineWidth(1)
    c.line(12*mm, H - 28*mm, 70*mm, H - 28*mm)

    # Title lines
    c.setFillColor(C["WHITE"])
    size = 20
    while size > 11 and max(c.stringWidth(l, FONT_HEAD, size) for l in CD["cover_title_lines"]) > 70*mm:
        size -= 0.5
    c.setFont(FONT_HEAD, size)
    y = H - 46*mm
    for i, line in enumerate(CD["cover_title_lines"]):
        if i >= 2:
            c.setFillColor(C["A2"])
        c.drawString(12*mm, y, line)
        y -= 11*mm

    # Subtitle
    c.setFillColor(C["MUTED"])
    c.setFont(FONT_BODY, 8.5)
    c.drawString(12*mm, y - 3*mm, CD["cover_subtitle"])

    # Tags
    ty = 46*mm
    for tag in CD["cover_tags"]:
        tw = c.stringWidth(tag, FONT_HEAD, 7.5) + 10
        c.setFillColor(C["PRIMARY"])
        c.roundRect(12*mm, ty, tw, 6.5*mm, 3, fill=1, stroke=0)
        c.setFillColor(C["DARK"])
        c.setFont(FONT_HEAD, 7.5)
        c.drawString(12*mm + 5, ty + 2*mm, tag)
        ty -= 9*mm

    # Stat cards (right panel)
    rx, sy = 100*mm, H - 42*mm
    cw2, ch = 82*mm, 28*mm
    stat_colors = [C["PRIMARY"], C["A1"], C["A2"], C["A3"]]
    for i, (num, lbl) in enumerate(CD["cover_stats"]):
        by = sy - i * (ch + 4*mm)
        c.setFillColor(stat_colors[i])
        c.roundRect(rx, by, cw2, ch, 5, fill=1, stroke=0)
        c.setFillColor(C["WHITE"])
        c.setFont(FONT_HEAD, 22)
        c.drawString(rx + 6*mm, by + ch - 11*mm, num)
        c.setFont(FONT_BODY, 8)
        for j, ll in enumerate(lbl.split('\n')):
            c.drawString(rx + 6*mm, by + 8*mm - j * 4.5*mm, ll)

    # Bottom bar
    c.setFillColor(C["DARK2"])
    c.rect(0, 0, W, 10*mm, fill=1, stroke=0)
    c.setFillColor(C["WHITE"])
    c.setFont(FONT_BODY, 7.5)
    name = CD["consultant_name"]
    website = CD["consultant_website"]
    if CD["is_sample"]:
        c.drawRightString(W - 12*mm, 3.5*mm, footer_text())
    c.drawString(12*mm, 3.5*mm, f"Built by {name}  \u00b7  {CD['consultant_role']}  \u00b7  {website}")
    c.restoreState()


def draw_inner(canvas, doc):
    c = canvas
    CD = CLIENT_DATA
    c.saveState()
    c.setFillColor(C["DARK2"])
    c.rect(0, H - 9*mm, W, 9*mm, fill=1, stroke=0)
    c.setFillColor(C["WHITE"])
    c.setFont(FONT_HEAD, 7.5)
    c.drawString(20*mm, H - 6*mm, f"CASE STUDY  \u00b7  {CD['project_type']}")
    c.setFont(FONT_BODY, 7.5)
    c.drawRightString(W - 20*mm, H - 6*mm, CD["consultant_website"])
    c.setStrokeColor(C["DIV"])
    c.setLineWidth(0.5)
    c.line(20*mm, 14*mm, W - 20*mm, 14*mm)
    c.setFillColor(C["MUTED"])
    c.setFont(FONT_BODY, 7.5)
    c.drawString(20*mm, 8*mm, footer_text())
    c.drawRightString(W - 20*mm, 8*mm, f"Page {doc.page - 1}")
    c.restoreState()


# ── Custom Flowables ─────────────────────────────────────────────

class SystemDiagram(Flowable):
    def __init__(self, width, height=115*mm):
        self.w = width
        self.h = height

    def wrap(self, *args): return self.w, self.h

    def draw(self):
        c = self.canv
        w, h = self.w, self.h
        CD = CLIENT_DATA

        c.setFillColor(C["DARK"])
        c.roundRect(0, 0, w, h, 6, fill=1, stroke=0)

        # Title strip
        c.setFillColor(C["PRIMARY"])
        c.roundRect(0, h - 12*mm, w, 12*mm, 6, fill=1, stroke=0)
        c.rect(0, h - 12*mm, w, 6*mm, fill=1, stroke=0)
        c.setFillColor(C["DARK"])
        c.setFont(FONT_HEAD, 9.5)
        c.drawCentredString(w/2, h - 8*mm, "HOW THE SYSTEM FITS TOGETHER")

        # Central brain
        cx, cy = w/2, 54.5*mm
        br = 13*mm
        c.setFillColor(C["PRIMARY"])
        c.circle(cx, cy, br, fill=1, stroke=0)
        c.setFillColor(C["WHITE"])
        c.setFont(FONT_HEAD, 7.5)
        brain_label, brain_sub = CD["brain_label"]
        c.drawCentredString(cx, cy + 3, brain_label)
        c.setFont(FONT_BODY, 6)
        c.drawCentredString(cx, cy - 5, brain_sub)

        pillar_colors = [C["A3"], C["A1"], C["PRIMARY"], C["DARK2"], C["A2"]]
        orbit_rx, orbit_ry = 60*mm, 37*mm
        box_w, box_h = 32*mm, 19*mm

        for i, (label, sub, dx_n, dy_n) in enumerate(CD["arch_pillars"]):
            bx = cx + dx_n * orbit_rx - box_w/2
            by = cy + dy_n * orbit_ry - box_h/2
            angle = math.atan2(dy_n, dx_n)
            ex = cx + br * math.cos(angle)
            ey = cy + br * math.sin(angle)
            nx = bx + box_w/2 - (box_w/2 if dx_n > 0 else -box_w/2) if abs(dx_n) > abs(dy_n) else bx + box_w/2
            ny = cy + dy_n * orbit_ry + (0 if dy_n == 0 else (-box_h/2 if dy_n > 0 else box_h/2))

            c.setStrokeColor(C["PRIMARY"])
            c.setLineWidth(0.7)
            c.setDash([2, 3])
            c.line(ex, ey, nx, ny)
            c.setDash([])

            c.setFillColor(pillar_colors[i])
            c.roundRect(bx, by, box_w, box_h, 4, fill=1, stroke=0)
            c.setFillColor(C["WHITE"])
            c.setFont(FONT_HEAD, 7)
            for j, ll in enumerate(label.split('\n')):
                c.drawCentredString(bx + box_w/2, by + box_h - 5.5*mm - j*3.5*mm, ll)
            c.setFillColor(C["CARD"])
            c.setFont(FONT_BODY, 5.8)
            sub_lines = sub.split('\n')
            for j, sl in enumerate(sub_lines):
                c.drawCentredString(bx + box_w/2, by + 3.5*mm + (len(sub_lines)-1-j)*3*mm, sl)

        # Tool bar
        c.setFillColor(HexColor("#0A0800") if CLIENT_DATA["theme"] == "golden" else HexColor("#050510"))
        c.roundRect(6*mm, 3*mm, w - 12*mm, 9*mm, 3, fill=1, stroke=0)
        tools = CD["tools_bar"]
        spacing = (w - 24*mm) / len(tools)
        c.setFillColor(C["MUTED"])
        c.setFont(FONT_BODY, 6)
        for i, tool in enumerate(tools):
            c.drawCentredString(12*mm + i*spacing + spacing/2, 6.5*mm, tool)


class ProcessTimeline(Flowable):
    def __init__(self, width, height=58*mm):
        self.w = width
        self.h = height

    def wrap(self, *args): return self.w, self.h

    def draw(self):
        c = self.canv
        w, h = self.w, self.h
        weeks = CLIENT_DATA["timeline_weeks"]
        colors = [C["PRIMARY"], C["A3"], C["A1"], C["DARK"]]
        n = len(weeks)
        col_w = w / n
        spine_y = h * 0.48
        top_box_h = h * 0.38
        node_r = 6*mm

        # Spine
        c.setStrokeColor(C["DIV"])
        c.setLineWidth(2)
        c.line(col_w * 0.5, spine_y, w - col_w * 0.5, spine_y)

        for i, (wk, title, desc) in enumerate(weeks):
            col_cx = col_w * i + col_w / 2
            box_w_val = col_w - 6*mm
            bx = col_cx - box_w_val / 2
            box_top = spine_y + node_r + 3*mm

            # Top box
            c.setFillColor(colors[i % len(colors)])
            c.roundRect(bx, box_top, box_w_val, top_box_h, 4, fill=1, stroke=0)
            c.setFillColor(C["WHITE"])
            c.setFont(FONT_HEAD, 8)
            ty = box_top + top_box_h - 5.5*mm
            for tl in title.split('\n'):
                c.drawCentredString(col_cx, ty, tl)
                ty -= 4.5*mm

            # Node
            c.setFillColor(colors[i % len(colors)])
            c.circle(col_cx, spine_y, node_r, fill=1, stroke=0)
            c.setFillColor(C["WHITE"])
            c.setFont(FONT_HEAD, 6.5)
            c.drawCentredString(col_cx, spine_y - 2.5, wk)

            # Description below
            c.setFillColor(C["DARK"])
            c.setFont(FONT_BODY, 7)
            dy = spine_y - node_r - 4.5*mm
            for dl in desc.split('\n'):
                c.drawCentredString(col_cx, dy, dl)
                dy -= 3.8*mm


class BottleneckBoxes(Flowable):
    def __init__(self, width, items, height=50*mm):
        self.w = width
        self.items = items
        self.h = height

    def wrap(self, *args): return self.w, self.h

    def draw(self):
        c = self.canv
        cols, pad = 2, 3*mm
        rows = math.ceil(len(self.items) / cols)
        box_w = (self.w - pad * (cols-1)) / cols
        box_h = (self.h - pad * (rows-1)) / rows
        icon_colors = [C["A3"], C["A1"], C["PRIMARY"], C["DARK2"], C["A1"], C["A3"]]

        for i, item in enumerate(self.items):
            col = i % cols
            row = i // cols
            bx = col * (box_w + pad)
            by = self.h - (row+1)*box_h - row*pad

            c.setFillColor(C["CARD"])
            c.roundRect(bx, by, box_w, box_h, 4, fill=1, stroke=0)
            c.setStrokeColor(C["DIV"])
            c.setLineWidth(0.5)
            c.roundRect(bx, by, box_w, box_h, 4, fill=0, stroke=1)

            c.setFillColor(icon_colors[i % len(icon_colors)])
            c.roundRect(bx, by, 4, box_h, 4, fill=1, stroke=0)
            c.rect(bx + 2, by, 2, box_h, fill=1, stroke=0)

            c.setFillColor(icon_colors[i % len(icon_colors)])
            c.circle(bx + 9*mm, by + box_h/2, 3.5*mm, fill=1, stroke=0)
            c.setFillColor(C["WHITE"])
            c.setFont(FONT_HEAD, 8)
            c.drawCentredString(bx + 9*mm, by + box_h/2 - 2.5, "!")

            c.setFillColor(C["DARK"])
            c.setFont(FONT_BODY, 7.8)
            words = item.split()
            lines, line, max_w = [], "", box_w - 20*mm
            for word in words:
                test = line + " " + word if line else word
                if c.stringWidth(test, FONT_BODY, 7.8) < max_w:
                    line = test
                else:
                    if line: lines.append(line)
                    line = word
            if line: lines.append(line)

            total_h = len(lines) * 4*mm
            ty = by + box_h/2 + total_h/2 - 3*mm
            for ln in lines:
                c.drawString(bx + 15*mm, ty, ln)
                ty -= 4*mm


class StatCards(Flowable):
    def __init__(self, width, stats, height=32*mm):
        self.w = width
        self.stats = stats
        self.h = height

    def wrap(self, *args): return self.w, self.h

    def draw(self):
        c = self.canv
        n = len(self.stats)
        gap = 3*mm
        card_w = (self.w - gap * (n-1)) / n
        colors = [C["PRIMARY"], C["A3"], C["A1"], C["DARK2"]]

        for i, (num, lbl) in enumerate(self.stats):
            bx = i * (card_w + gap)
            color = colors[i % len(colors)]

            c.setFillColor(C["CARD"])
            c.roundRect(bx, 0, card_w, self.h, 5, fill=1, stroke=0)
            c.setFillColor(color)
            c.roundRect(bx, self.h - 6*mm, card_w, 6*mm, 5, fill=1, stroke=0)
            c.rect(bx, self.h - 6*mm, card_w, 3*mm, fill=1, stroke=0)

            c.setFillColor(color)
            c.setFont(FONT_HEAD, 20)
            nw = c.stringWidth(num, FONT_HEAD, 20)
            c.drawString(bx + (card_w - nw)/2, self.h/2 + 1.5*mm, num)

            c.setFillColor(C["DARK"])
            c.setFont(FONT_BODY, 7.5)
            ly = self.h/2 - 5*mm
            for ll in lbl.split('\n'):
                lw = c.stringWidth(ll, FONT_BODY, 7.5)
                c.drawString(bx + (card_w - lw)/2, ly, ll)
                ly -= 4*mm


class PillarCards(Flowable):
    def __init__(self, width, pillars, height=65*mm):
        self.w = width
        self.pillars = pillars
        self.h = height

    def wrap(self, *args): return self.w, self.h

    def draw(self):
        c = self.canv
        n = len(self.pillars)
        gap = 2.5*mm
        card_w = (self.w - gap * (n-1)) / n
        colors = [C["PRIMARY"], C["A3"], C["A1"], C["DARK2"], C["A2"]]

        for i, (title, items) in enumerate(self.pillars):
            bx = i * (card_w + gap)
            color = colors[i % len(colors)]

            c.setFillColor(color)
            c.roundRect(bx, 0, card_w, self.h, 5, fill=1, stroke=0)

            # Number badge
            badge_y = 8*mm
            c.setFillColor(C["DARK"])
            c.circle(bx + card_w/2, badge_y, 4*mm, fill=1, stroke=0)
            c.setFillColor(C["WHITE"])
            c.setFont(FONT_HEAD, 8)
            c.drawCentredString(bx + card_w/2, badge_y - 2.5, str(i+1))

            # Title
            c.setFillColor(C["WHITE"])
            c.setFont(FONT_HEAD, 7.5)
            ty = self.h - 5.5*mm
            for tl in title.split('\n'):
                c.drawCentredString(bx + card_w/2, ty, tl)
                ty -= 4*mm

            # Divider
            c.setStrokeColor(HexColor("#FFFFFF55"))
            c.setLineWidth(0.5)
            c.line(bx + 3*mm, ty + 1.5*mm, bx + card_w - 3*mm, ty + 1.5*mm)

            # Items
            c.setFillColor(C["CARD"])
            c.setFont(FONT_BODY, 6.5)
            iy = ty - 3.5*mm
            for item in items:
                c.drawCentredString(bx + card_w/2, iy, item)
                iy -= 3.5*mm


# ── Flow image generator ─────────────────────────────────────────
def make_flow_image(flow_data, save_path):
    """Generate a flow diagram PNG if no real image is provided."""
    steps = flow_data["steps"]
    title = flow_data["title"]
    w, h = 800, 210

    # Map theme colours to RGB tuples for PIL
    theme_rgb = {
        "golden":   ((193, 127, 36), (232, 118, 43), (196, 94, 26)),
        "midnight": ((128, 0, 32),   (92, 26, 46),   (128, 0, 32)),
        "navy":     ((30, 58, 138),  (8, 145, 178),  (14, 116, 144)),
        "forest":   ((45, 106, 79),  (82, 183, 136), (27, 67, 50)),
    }
    theme = CLIENT_DATA["theme"]
    p_col, a1_col, a2_col = theme_rgb.get(theme, theme_rgb["golden"])
    bg_col = (253, 244, 227) if theme == "golden" else (240, 244, 255)

    img = PILImage.new('RGB', (w, h), color=bg_col)
    draw = ImageDraw.Draw(img)

    try:
        fb = ImageFont.truetype(f"{FONT_DIR}/Poppins-Bold.ttf", 15)
        fr = ImageFont.truetype(f"{FONT_DIR}/Poppins-Regular.ttf", 11)
    except Exception:
        fb = fr = ImageFont.load_default()

    # Title bar
    draw.rectangle([0, 0, w, 36], fill=p_col)
    draw.text((16, 8), title, fill=(255, 255, 255), font=fb)

    n = len(steps)
    box_w = (w - 40 - (n-1)*28) // n
    sx = 20
    cy = 128
    step_colors = [p_col, a1_col, a2_col, p_col, a1_col]

    for i, step in enumerate(steps):
        bx = sx + i*(box_w + 28)
        sc = step_colors[i % len(step_colors)]
        r = 8
        draw.rounded_rectangle([bx, cy-48, bx+box_w, cy+48], radius=r, fill=sc)

        # Number circle
        draw.ellipse([bx+box_w//2-13, cy-64, bx+box_w//2+13, cy-38], fill=p_col, outline=(255,255,255), width=2)
        draw.text((bx+box_w//2-5, cy-60), str(i+1), fill=(255,255,255), font=fb)

        # Step text
        lines = step.split('\n')
        ty = cy - 28
        for line in lines:
            bbox = draw.textbbox((0,0), line, font=fr)
            tw = bbox[2]-bbox[0]
            draw.text((bx+(box_w-tw)//2, ty), line, fill=(255,255,255), font=fr)
            ty += 18

        # Arrow
        if i < n-1:
            ax = bx + box_w + 5
            ay = cy
            draw.polygon([(ax, ay-8),(ax+18, ay),(ax, ay+8)], fill=p_col)

    img.save(save_path)
    return save_path


# ── Helpers ──────────────────────────────────────────────────────
_count = [0]


def section(story, label, heading, S, numbered=True):
    if numbered:
        _count[0] += 1
        label = f"{_count[0]:02d} \u2014 {label}"
    story.append(Paragraph(label.upper(), S["label"]))
    story.append(Paragraph(heading, S["heading"]))
    story.append(HRFlowable(width="100%", thickness=1, color=C["DIV"], spaceAfter=8))

def sp(n=8): return Spacer(1, n)


# ── BUILD ────────────────────────────────────────────────────────
def build():
    CD = CLIENT_DATA
    check_facts()
    S = make_styles()
    cw = W - 40*mm  # content width

    doc = SimpleDocTemplate(
        CD["output_path"], pagesize=A4,
        leftMargin=20*mm, rightMargin=20*mm,
        topMargin=18*mm, bottomMargin=22*mm,
    )
    story = []

    # ── COVER ────────────────────────────────────────────────────
    story.append(sp(1))
    story.append(PageBreak())

    # ── PAGE 2: Snapshot + Problem ───────────────────────────────
    snap = Table(CD["snapshot"], colWidths=[45*mm, 125*mm])
    snap.setStyle(TableStyle([
        ("FONTNAME",(0,0),(0,-1), FONT_HEAD),
        ("FONTNAME",(1,0),(1,-1), FONT_BODY),
        ("FONTSIZE",(0,0),(-1,-1), 8.5),
        ("TEXTCOLOR",(0,0),(0,-1), C["PRIMARY"]),
        ("TEXTCOLOR",(1,0),(1,-1), C["DARK"]),
        ("TOPPADDING",(0,0),(-1,-1), 5),
        ("BOTTOMPADDING",(0,0),(-1,-1), 5),
        ("LEFTPADDING",(0,0),(-1,-1), 8),
        ("ROWBACKGROUNDS",(0,0),(-1,-1), [C["CARD"], C["BG"]]*10),
        ("GRID",(0,0),(-1,-1), 0.5, C["DIV"]),
    ]))
    story.append(Paragraph("CLIENT SNAPSHOT", S["label"]))
    story.append(snap)
    story.append(sp(14))

    section(story, "Problem", CD["problem_heading"], S)
    story.append(Paragraph(CD["problem_intro"], S["body"]))
    story.append(sp(6))
    story.append(Paragraph("<b>The bottlenecks showing up across the business:</b>", S["body_b"]))
    story.append(sp(5))
    story.append(BottleneckBoxes(cw, CD["bottlenecks"], height=50*mm))
    story.append(sp(10))

    # Pull quote
    qt = Table([[
        Table([[""]], colWidths=[4], style=TableStyle([
            ("BACKGROUND",(0,0),(-1,-1), C["PRIMARY"]),
            ("TOPPADDING",(0,0),(-1,-1), 0),("BOTTOMPADDING",(0,0),(-1,-1), 0),
        ])),
        Paragraph(CD["pull_quote"] or "", S["quote"])
    ]], colWidths=[6, 152*mm])
    qt.setStyle(TableStyle([
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("TOPPADDING",(0,0),(-1,-1),10),("BOTTOMPADDING",(0,0),(-1,-1),10),
        ("LEFTPADDING",(0,0),(-1,-1),0),
        ("BACKGROUND",(1,0),(1,0), C["CARD"]),
    ]))
    if CD["pull_quote"]:
        story.append(KeepTogether([qt]))
    story.append(PageBreak())

    # ── PAGE 3: Architecture ──────────────────────────────────────
    if CD["arch_pillars"]:
        section(story, "System Architecture", CD["arch_heading"], S)
        story.append(Paragraph(CD["arch_intro"], S["body"]))
        story.append(sp(6))
        story.append(SystemDiagram(cw, height=115*mm))
        story.append(sp(10))
        story.append(Paragraph(CD["arch_closing"], S["body"]))
        story.append(PageBreak())

    # ── PAGE 4: Pillars + Timeline ───────────────────────────────
    if CD["pillars"]:
        section(story, "Scope of Work", CD["pillars_heading"], S)
        story.append(Paragraph(CD["pillars_intro"], S["body"]))
        story.append(sp(8))
        story.append(PillarCards(cw, CD["pillars"], height=65*mm))
        story.append(sp(14))

    if CD["timeline_weeks"]:
        section(story, "Process", CD["process_heading"], S)
        story.append(Paragraph(CD["process_intro"], S["body"]))
        story.append(sp(8))
        story.append(ProcessTimeline(cw, height=58*mm))
        story.append(PageBreak())

    # ── PAGE 5: Automation Flows ──────────────────────────────────
    if CD["flows"]:
        section(story, "Automation Flows", CD["flows_heading"], S)
        story.append(Paragraph(CD["flows_intro"], S["body"]))
        story.append(sp(8))

        for flow in CD["flows"]:
            story.append(Paragraph(flow["label"], S["label"]))
            img_path = flow.get("image_path")
            if not img_path or not os.path.exists(img_path):
                tmp_path = os.path.join(tempfile.gettempdir(), f"flow_{CD['flows'].index(flow)}.png")
                img_path = make_flow_image(flow, tmp_path)
            img = RLImage(img_path, width=cw, height=cw * 0.27)
            story.append(img)
            story.append(Paragraph(flow["caption"].replace("\u2192", "\u203a"), S["flow_cap"]))
            story.append(sp(10))

        story.append(PageBreak())

    # ── PAGE 6: Results + Deliverables ───────────────────────────
    if CD["result_stats"]:
        section(story, "Results", CD["results_heading"], S)
        story.append(sp(4))
        story.append(StatCards(cw, CD["result_stats"], height=32*mm))
        story.append(sp(16))

    section(story, "Deliverables", CD["deliverables_heading"], S)
    for title, desc in CD["deliverables"]:
        row = Table([[
            Paragraph("\u2714", ParagraphStyle("chk", fontName="ZapfDingbats",
                fontSize=11, textColor=C["PRIMARY"], leading=15)),
            Table([[Paragraph(title, S["card_h"])],[Paragraph(desc, S["card_b"])]],
                colWidths=[150*mm], style=TableStyle([
                    ("LEFTPADDING",(0,0),(-1,-1),0),
                    ("TOPPADDING",(0,0),(-1,-1),2),
                    ("BOTTOMPADDING",(0,0),(-1,-1),3),
                ]))
        ]], colWidths=[10*mm, 150*mm])
        row.setStyle(TableStyle([
            ("VALIGN",(0,0),(-1,-1),"TOP"),
            ("TOPPADDING",(0,0),(-1,-1),0),
            ("BOTTOMPADDING",(0,0),(-1,-1),0),
            ("LEFTPADDING",(0,0),(-1,-1),0),
        ]))
        story.append(KeepTogether([row, sp(5)]))

    story.append(PageBreak())

    # ── PAGE 7: CTA + About ───────────────────────────────────────
    story.append(sp(16))
    cta = Table([
        [Paragraph(CD["cta_hook"], ParagraphStyle("ctah", fontName=FONT_HEAD, fontSize=8,
            textColor=C["PRIMARY"], leading=12))],
        [Paragraph(CD["cta_headline"], ParagraphStyle("ctas", fontName=FONT_HEAD, fontSize=17,
            textColor=C["WHITE"], leading=23, spaceAfter=6))],
        [Paragraph(CD["cta_body"], ParagraphStyle("ctab", fontName=FONT_BODY, fontSize=10,
            textColor=C["BG"], leading=16, spaceAfter=10))],
        [Paragraph(CD["cta_link_text"],
            ParagraphStyle("ctal", fontName=FONT_HEAD, fontSize=11,
            textColor=C["PRIMARY"], leading=16))],
    ], colWidths=[160*mm])
    cta.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1), C["DARK"]),
        ("TOPPADDING",(0,0),(-1,-1), 8),
        ("BOTTOMPADDING",(0,0),(-1,-1), 8),
        ("LEFTPADDING",(0,0),(-1,-1), 13*mm),
        ("RIGHTPADDING",(0,0),(-1,-1), 10*mm),
    ]))
    story.append(cta)
    story.append(sp(20))

    section(story, "About", f"{CD['consultant_name']} \u2014 {CD['consultant_role']}", S, numbered=False)
    for para in CD["consultant_bio_lines"]:
        story.append(Paragraph(para, S["body"]))
    story.append(sp(10))
    story.append(HRFlowable(width="100%", thickness=0.5, color=C["DIV"], spaceAfter=6))
    story.append(Paragraph(
        f"{footer_text()}  \u00b7  {CD['consultant_website']}",
        S["footer"]
    ))

    doc.build(story, onFirstPage=draw_cover, onLaterPages=draw_inner)
    print(f"✅  Case study PDF saved to: {CD['output_path']}")


if __name__ == "__main__":
    build()
