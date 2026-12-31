---
name: case-study-creator
description: >
  Generate a professionally designed, multi-page PDF case study for a freelance, consulting or student project portfolio, for LinkedIn, Upwork, a job application or a client. Use this skill whenever the user asks to "build a case study", "create a portfolio case study", "turn this project into a case study", "make a PDF case study", "document this client project", "build a case study for Upwork", or wants to showcase a client engagement as a polished deliverable. This skill produces a fully designed PDF (not just a document) with custom visuals: cover page, system architecture diagram, process timeline, bottleneck cards, stat cards, pillar cards, automation flow diagrams, results section, CTA page, and consultant bio.
---

# Case Study Creator

## Truth Rules

A case study is a claim about real work, so these come before design.

1. **Never invent a result.** Every number needs a source from the user. If there isn't one, describe what was built and leave the results page out.
2. **Never write a client quote.** Use a quote only if the user pastes the client's real words and has permission. Otherwise set `pull_quote` to `None`.
3. **Say what kind of project it was.** Set `project_type` to "Client project", "Student project", "Personal project" or "Concept". A concept is never shown as client work.
4. **Ask before naming a client.** Leave `anonymised` on unless the user says the client agreed.
5. **Get a yes on the facts.** Show the user every number, date and claim, then set `facts_confirmed` to `True`. The builder stops if this is missing.

---

## Purpose

Produce a polished, multi-page PDF case study that showcases a real project. Output is portfolio-quality — suitable for Upwork, LinkedIn, client proposals, or a personal website.

**A case study can include:**
- Cover page with stat callout cards
- Client snapshot table
- Problem section with visual bottleneck cards
- System diagram (centre + up to 5 pillars)
- Scope-of-work cards
- Timeline
- Flow diagrams (up to 3)
- Results stat cards, only when the numbers are confirmed
- Deliverables checklist
- Contact and bio page

---

## Step 0 — Read these first

Before writing any code, check available resources in this skill:
- `references/palette.md` — colour systems and when to use each
- `references/copy-guide.md` — section copy formulas and tone rules
- `references/flows.md` — how to build automation flow diagrams
- `scripts/build_pdf.py` — the full ReportLab PDF builder (copy, fill in variables, run)

---

## Step 1 — Gather Inputs

Collect the following before building. Ask for anything marked "Ask". Never fill it in yourself.

| Input | How Provided | Default if Missing |
|---|---|---|
| Client industry / niche | User description | Ask |
| Client location | User mention | Leave the row out |
| Business size | User mention | Leave the row out |
| Problem / pain points | User description or job post | Ask |
| Scope of work | User description | Ask |
| Tools used | User mention | Ask |
| Results / metrics | User mention, with where the number came from | Leave the results page out |
| Your name, role and link | User | Ask |
| Colour theme | User preference | Golden/warm (default) |
| Output filename | User mention | `CaseStudy_[Industry]_v1.pdf` |

**If the user pastes a job description:** it shows what was asked for, not what was done. Ask which parts they actually delivered.

**Quick questions:**
> "Four quick things: (1) Who was it for, and can I name them? (2) What problem did you solve? (3) What did you build or do yourself? (4) What changed afterwards, and how do you know?"

---

## Step 2 — Choose Colour Theme

See `references/palette.md` for full palettes. Quick selector:

| Theme | When to Use |
|---|---|
| **Golden/Warm** (default) | General, sports, wellness, coaching |
| **Midnight/Burgundy** | Corporate, legal, finance, construction |
| **Navy/Teal** | Tech, SaaS, digital agencies |
| **Forest/Sage** | Health, sustainability, education |

---

## Step 3 — Map Inputs to Content Blocks

### Problem Section → Bottleneck Cards
Convert pain points into 6 short, punchy bottleneck statements (max 12 words each). Each gets its own card with a left accent bar and warning icon.

### Scope → 5 Pillar Cards
Group the real work into up to 5 pillars. Examples to choose from:
1. **Ops & Admin** — Email, scheduling, CRM, reporting
2. **Marketing & Content** — Social, email campaigns, ad copy, funnels
3. **Sales & CX** — Chatbot, pipeline, follow-up sequences
4. **Internal Systems** — SOPs, knowledge base, onboarding
5. **Training & Stack** — Tool audit, team training, SOPs

If the job has different pillars, relabel and adjust items accordingly.

### Automation Flows
Show up to 3 flows that were really built. Leave the rest out. Examples:
- Email Automation Flow
- Lead / Enquiry Flow
- Content Engine Flow
- Meeting Intelligence Flow
- CRM Pipeline Flow
- Report Generation Flow

See `references/flows.md` for step definitions per flow type.

### Results → Stat Cards
Use confirmed numbers only. If there are none, leave `cover_stats` and `result_stats` as empty lists and the builder skips those cards.

---

## Step 4 — Build the PDF

Copy `scripts/build_pdf.py` into your working folder as `case_study_build.py`. Replace every value in the CLIENT_DATA block, set `is_sample` to `False`, then run:

```bash
pip install reportlab pillow
python3 case_study_build.py
```

The PDF is saved to the path in `output_path`. The script ships with a made-up sample project, and every page says so until `is_sample` is `False`.

The script handles all layout automatically. Only edit the CLIENT_DATA block — do not modify the drawing functions unless instructed.

See `scripts/build_pdf.py` for the full annotated builder.

---

## Step 5 — Quality Check

Before presenting to user, verify:

- [ ] Every number, date and quote matches what the user gave you
- [ ] Nothing from the sample project is left in
- [ ] Cover stat cards are equal height, text doesn't overflow
- [ ] Bottleneck boxes are all same size, 2-column grid
- [ ] Timeline nodes are fully visible (not cropped at top or bottom)
- [ ] Stat cards on results page are consistent height
- [ ] Every flow diagram renders
- [ ] Pillar cards all fit in one visual row
- [ ] No text overflow in any table cell
- [ ] PDF opens without errors

---

## Step 6 — Present

Send the PDF to the user. Follow with a short summary of what's inside (no more than 6 bullet points).

---

## Customisation Notes

**To change colours:** edit the palette constants at the top of `build_pdf.py` (see `references/palette.md` for values).

**To add a page:** add a new `PageBreak()` in the story and follow the existing section pattern.

**To change fonts:** Poppins is default. Fallback to Helvetica if not installed. Font paths are at the top of the builder script.

**To add a real screenshot:** replace the flow image path in `CLIENT_DATA["flows"]` with the actual file path. Image will auto-scale to content width.

---

## File Map

```
case-study-creator/
├── SKILL.md                  ← You are here
├── references/
│   ├── palette.md            ← Colour systems (4 themes)
│   ├── copy-guide.md         ← Section copy formulas + tone
│   └── flows.md              ← Automation flow step definitions
└── scripts/
    └── build_pdf.py          ← Full ReportLab PDF builder
```
