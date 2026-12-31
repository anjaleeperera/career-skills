# Automation Flow Definitions

Each flow is rendered as a horizontal step diagram with numbered nodes, coloured boxes, and arrows. Use the step definitions below to populate each flow.

The flow diagram builder in `build_pdf.py` accepts:
```python
{
    "title": "FLOW TITLE",
    "steps": ["Step 1\nLabel", "Step 2\nLabel", ...],  # 4–6 steps, \n for line break
    "caption": "Step A → Step B → Step C → ...",
    "image_path": None  # or path to a real screenshot PNG
}
```

---

## Flow A: Email Automation

**Title:** EMAIL AUTOMATION FLOW

**Steps:**
1. "Email\nReceived"
2. "AI Triage\n& Classify"
3. "Draft\nResponse"
4. "Human\nReview"
5. "Send &\nLog CRM"

**Caption:** Email received → AI triage & classify → Draft response → Human review → Send + CRM log

---

## Flow B: Customer Enquiry & Lead Capture

**Title:** CUSTOMER ENQUIRY & LEAD FLOW

**Steps:**
1. "Website\nEnquiry"
2. "Chatbot\nQualifies"
3. "CRM\nCreated"
4. "Auto\nFollow-up"
5. "Booking\nConfirmed"

**Caption:** Website enquiry → Chatbot qualifies → CRM created → Auto follow-up → Booking confirmed

---

## Flow C: Content Automation Engine

**Title:** CONTENT AUTOMATION FLOW

**Steps:**
1. "Topic\nBrief"
2. "AI Drafts\nContent"
3. "Format\nVersions"
4. "Schedule\n& Publish"
5. "Analytics\nReport"

**Caption:** Topic brief → AI drafts content → Format versions → Schedule & publish → Analytics report

---

## Flow D: Meeting Intelligence

**Title:** MEETING INTELLIGENCE FLOW

**Steps:**
1. "Meeting\nRecorded"
2. "Auto\nTranscribe"
3. "AI Extracts\nActions"
4. "Push to\nNotion"
5. "Summary\nEmailed"

**Caption:** Meeting recorded → Auto transcribe → AI extracts actions → Push to Notion → Summary emailed

---

## Flow E: CRM Pipeline Automation

**Title:** CRM PIPELINE FLOW

**Steps:**
1. "Lead\nEnters CRM"
2. "Auto\nScore"
3. "Assign\nOwner"
4. "Follow-up\nSequence"
5. "Deal\nClosed"

**Caption:** Lead enters CRM → Auto score → Assign owner → Follow-up sequence → Deal closed

---

## Flow F: Report Generation

**Title:** AUTOMATED REPORTING FLOW

**Steps:**
1. "Data\nPulled"
2. "AI\nSummarises"
3. "Report\nFormatted"
4. "Review\nQueue"
5. "Distributed\nto Team"

**Caption:** Data pulled → AI summarises → Report formatted → Review queue → Distributed to team

---

## Flow G: Social Media Content

**Title:** SOCIAL CONTENT FLOW

**Steps:**
1. "Content\nBrief"
2. "AI Writes\nPost"
3. "Image\nGenerated"
4. "Scheduled\nin Tool"
5. "Posted\n& Tracked"

**Caption:** Content brief → AI writes post → Image generated → Scheduled → Posted & tracked

---

## Choosing 3 Flows

Pick the 3 most relevant to the client's scope. Default selection:
- **Always include:** Flow A (Email) or Flow B (Enquiry) — foundational
- **Second:** Pick based on their biggest pain (content = C, meetings = D, CRM = E)
- **Third:** Pick based on their marketing/sales focus

For a sports/camps business: A, B, C
For a law firm: A, D, E
For a marketing agency: A, C, G
For a coaching business: B, D, E
