---
name: cv-builder
description: "Builds a tailored CV (.md draft) and one-page cover letter (Word .docx) from a pasted job ad and your master CV, then can copy the approved CV into a Canva file. Use whenever a job ad is pasted with a CV, resume or cover letter request."
---

# CV Builder

Builds a tailored CV and cover letter from a pasted job listing, in two stages: draft the CV as markdown and the cover letter as a Word .docx first, then (only after approval) mirror the CV into the Canva design.

## Before the first run

The person needs a **master CV**: one file listing every real role, date, result, qualification and skill. Look for `{{MASTER_CV_LOCATION}}` or an attached CV. If there is none, interview them and write it first. Every claim in a tailored CV must come from it.

## Workflow

### Stage 1 — Clarify (only if needed)

Check the conversation/memory first. Only ask a clarifying question (via `ask_user_input_v0`, single question, 2-4 options) when genuinely ambiguous — e.g. which of two plausible angles to lead with, or whether a hard eligibility requirement (licence class, visa status, minimum experience) actually disqualifies the applicant and is worth flagging before building anything. Don't ask when the answer is inferable from the job listing or prior CVs in this conversation.

If the listing has a hard, binary eligibility requirement the person may not meet, check this **before** building the CV and raise it plainly, with a factual timeline if relevant (e.g. licence stage durations from a web search). Let the person decide whether to proceed anyway.

### Stage 2 — Draft the CV (.md) and cover letter (.docx)

Build the CV **and** the cover letter together, in the same turn — don't wait for approval of one before drafting the other.

- **CV:** `.md` draft, unless the person specifies otherwise. Save as `/mnt/user-data/outputs/CV-{Employer}-{Role}.md`.
- **Cover letter:** always a Word `.docx` the person can download (it also opens in Google Docs if uploaded to Drive). Save as `/mnt/user-data/outputs/Cover-Letter-{Employer}-{Role}.docx`. See "Cover letter .docx build" below.

Send both files with SendUserFile. Wait for the person to review/request edits before touching Canva. When the person asks for cover letter edits, update and resend the .docx (not a .md copy).

**CV structure, in order:**
1. Name + contact header (phone, email, address; note visa/work-eligibility status if relevant)
2. Profile / Summary (4–5 lines — see "Career Advice Rules")
3. Availability (one short line, only when the ad asks for it or the role is shift-based; otherwise put it in the cover letter)
4. Key Skills (5–6 skills, each with one line of evidence; mirror the job ad's own phrasing where it fits naturally — ATS + human skim)
5. Relevant Experience (paid or voluntary, New Zealand roles first; reorder or reframe existing real roles rather than inventing new ones)
6. Other Experience (remaining roles, usually one line each, New Zealand roles first)
7. Education (with one key project or group assignment where space allows)
8. Certifications (own section; only real, previously-established ones relevant to the role)
9. Clubs and Activities (memberships and leadership only; volunteer work goes in experience)
10. References ("References available upon request" only)

Work languages into the Profile or Key Skills when they help for the role; add a separate Languages section only if there is room.

**Cover letter** — one page, first-person, references the specific role/employer/reference number if given, closes with a warm sign-off. If the person supplies exact opening language, use it verbatim as the opening line.

**Cover letter .docx build:**
1. Load the `docx` skill's SKILL.md with the Skill tool before building, and follow it.
2. Page: A4, 2.54 cm margins, one font family (Calibri), body 11–12 pt, name 14–16 pt bold. No tables, images or text boxes.
3. Layout, top to bottom: name (bold) → one contact line (phone | email | suburb, city) → date → recipient block (Hiring Manager / employer / group) → bold "Re: {Role}" line (add reference number if given) → "Dear Hiring Manager," → body paragraphs → "Warm regards," → name (bold).
4. Keep it to **one page**. Convert to PDF (e.g. LibreOffice headless) and check the page count before sending. If it runs over, cut words, don't shrink the font below 11 pt or narrow the margins.
5. Don't include "Untitled" document titles or metadata; set the document title property to `Cover Letter – {Employer}`.

### Stage 3 — Mirror into Canva (optional, only after the person asks / approves)

Use this only if the person keeps CVs in Canva. The file is `{{CANVA_DESIGN_ID}}`. Pages may use different templates, so **never assume page count, order or template from a previous turn: always `read-design` fresh first.**

Steps:
1. `read-design` with `open_transaction: true` on the target page.
2. If no suitable spare page exists, use `merge-designs` (`insert_pages`, one operation per call — the API rejects multiple operations in one request) to duplicate an existing matching-layout page. Confirm with the person first ("I'll insert a copy of page X as page Y — proceed?").
3. Use `find_and_replace_text` for surgical edits on multi-region text blocks (preserves per-region formatting like bold headers vs. body) — this is essential on the single-block letter/CV templates where header, contact line, and body all live in one element with different regions. Use `replace_text` only when the entire element's content should change.
4. **Some templates auto-reflow**: raw x/y coordinates you set may not match final visual position (Canva applies its own layout logic). Others render literally at the stored coordinates. You can't tell which in advance — after any `add_text` or `position_element` call, always check the returned thumbnail before trusting the layout.
5. Some templates lock section order entirely (e.g. a "SUMMARY → WORK EXPERIENCE → EDUCATION → KEY SKILLS" template where sections stack in a fixed sequence regardless of coordinate edits). If asked to reorder sections and repositioning doesn't visibly move things, say so plainly and offer the person the option to drag it manually in the Canva editor rather than guessing further.
6. Match new elements' formatting (font size, weight) to the surrounding design via `format_text` so they blend in. Font sizes in this API must be passed as integers, not floats.
7. Show the person the returned thumbnail URL before committing — Canva edits render for Claude but not automatically for the person, so always paste the thumbnail link. Double check the URL is copied exactly (no typos) before sending.
8. **Never commit without an explicit go-ahead** ("commit", "yes", or equivalent) in the same or a following turn. If a message is ambiguous (typo, unclear), name your best-guess interpretation, proceed, and flag it.
9. When a person asks to "update X, keep everything else" — only touch the specific named element(s). Don't restructure, don't touch sibling pages, don't re-flow layout unless asked.
10. If an open transaction goes stale (a `cancel`, `commit` or further edit call returns "transaction not found"), it simply means nothing was saved — no cleanup needed. Start a fresh `read-design` with `open_transaction: true`, reapply the exact edits the person already approved, check the thumbnail matches, then commit (the earlier approval still stands for identical edits).

## Career Advice Rules

CV advice for international students and graduates applying in New Zealand. These rules take priority over anything else in this skill that conflicts with them. The person's instructions in the conversation still come first.

**Profile**
- Keep it to 4–5 lines: what they're good at, what they've done, where they're going.
- Lead with outcomes and real numbers (e.g. organic traffic +200%). Specific results read as authentic rather than AI-generated.
- Don't repeat "I am". Start with action or skill words ("Skilled in…", "Served…").
- Leave technical skills out; they belong in Key Skills.

**Experience**
- New Zealand experience comes first, whether paid or voluntary.
- Put the strongest recent New Zealand roles at or near the top. If one is off-topic for the job, put it first in Other Experience and say so.
- Split into two sections: Relevant Experience and Other Experience (New Zealand and overseas is an acceptable alternative split).
- Move volunteer work out of clubs and into experience, with "Volunteer" in the title where the role is unpaid.
- Write bullets with the XYZ formula: what was achieved, the measure, and how it was done. Ask for a number if none is known; never invent one.

**Skills**
- Use 5–6 top skills, each with one line of evidence beside it.
- Combine related skills: SEO + analytics, email marketing + social media, content + copywriting.
- Change the set by role type. Marketing CVs and admin/retail/hospitality CVs should differ.

**Education, certifications, references**
- Replace subject lists with one key project or group assignment in 2 bullets. Ask which project to use if none is known.
- If space is tight, keep the project ahead of the Bachelor of Arts.
- Give certifications their own section.
- Write "References available upon request" only, with no contact details.

**Availability**
- Leave it out unless the job ad asks for it, and put it in the cover letter instead.
- Exception: for shift-based retail and hospitality roles, or a general CV handed in by hand, keep one short line, because rosters often decide who is hired. Tell the person when using this exception.

**Formatting**
- Left-align every entry, dates included (e.g. "**Role**, Employer | Oct 2026 – Nov 2026"). Don't push dates to the right margin.
- Keep spacing and date format consistent throughout.

**Using AI**
- Use AI to polish language and grammar, not to make up content. Build from the person's real facts and wording, and ask when a detail is missing.
- On the final pass, make it professional and remove repetitive adjectives.
- Check grammar and spelling closely, and suggest a Grammarly check before sending. Errors count heavily against international applicants.

**Cover letter**
- Prefer a skills-focused structure.

**Interview follow-up (only if asked)**
- Draft likely questions from the job ad and prepare 2 example answers for each, using STAR (Situation, Task, Action, Result).

## Tone & Style Guide

**Voice:** Warm but professional, direct. Cover letters are first-person ("I'm...", "I bring...", "I hold..."). On the CV, start sentences and bullets with action or skill words instead of repeating "I am" or "I'm".

**Sentence length:** Short. One idea per sentence. Break up any sentence doing more than one job.

**Date format:** For work experience, use `MM/YYYY - MM/YYYY` (or `MM/YYYY - Present`) once the person requests explicit formatting — otherwise `Mon YYYY – Mon YYYY` / `YYYY – Present` is the default. Match whatever format is already established elsewhere on the same document; don't mix formats within one CV.

**Contact details:** Bold when the template allows it and the person asks — it's a small legibility win.

**Do:**
- Put the experience most relevant to *this* role in Relevant Experience, with New Zealand roles first.
- Mirror the job ad's own key phrases naturally (e.g. if the ad says "operate a POS system," say "operate a POS system," not "handle transactions").
- Keep bullets concrete and specific.
- Use real employer names and honest date ranges only.
- Sprinkle in personal descriptors and power verbs (see word banks below) where they fit naturally — don't stack more than one or two descriptors per sentence, and vary verbs across bullets rather than repeating the same one twice on one page.
- Ask before assuming which of several honest angles to foreground.

**Don't:**
- Don't fabricate metrics, certifications, GPAs, or awards. If a template has placeholder achievements, replace with honest, real content — never a made-up equivalent.
- Don't over-claim enthusiasm for something the person is new to.
- Don't stack multiple long clauses in one sentence.
- Don't add corporate filler unless it's already the person's own established phrasing.
- Don't silently skip a hard eligibility mismatch — surface it before building.
- Don't turn every bullet into a keyword salad — descriptors and power verbs should read like natural professional writing, not a list dump.

## Word Banks

Use these to replace clichéd or repeated words in the profile/summary and bullet points. Pick words that are *true* of the person's actual experience — never apply a descriptor or verb to something that didn't happen.

### Personal Descriptors (for Profile/Summary)

- **Creative:** artistic, inventive, original, visionary, imaginative, innovative
- **Critical thinker:** analytical, inquisitive, investigative, logical, methodical, systematic, decisive
- **Flexible:** adaptable, responsive, agile, versatile, resilient
- **Good with people:** approachable, attentive, empathetic, diplomatic, cooperative, friendly, patient
- **Hardworking:** dedicated, diligent, committed, industrious, resourceful, conscientious, efficient
- **Intelligent:** accomplished, adept, astute, knowledgeable, competent, perceptive, resourceful
- **Motivated:** enthusiastic, proactive, confident, determined, driven, tenacious, persistent
- **Organised:** meticulous, careful, methodical, thorough, scrupulous, accurate
- **Reliable:** authentic, honest, credible, dependable, trustworthy, ethical, mature
- **General personality:** calm, positive, energetic, sincere, level-headed, easy-going

### Power Verbs (for bullet points — group by what actually happened)

- **Achieved:** achieved, attained, delivered, secured, exceeded, outperformed, accomplished, won
- **Analysed:** analysed, assessed, evaluated, examined, researched, reviewed, audited, forecasted
- **Changed/Improved:** adapted, streamlined, upgraded, revamped, transformed, optimised, restructured, boosted, increased, reduced
- **Communicated:** advised, briefed, liaised, presented, promoted, reported, summarised, translated
- **Created:** built, designed, developed, established, launched, founded, formulated, authored
- **Helped:** assisted, coached, mentored, supported, facilitated, guided
- **Led/Managed:** directed, coordinated, oversaw, supervised, spearheaded, delegated, mentored, trained
- **Organised:** arranged, scheduled, catalogued, compiled, systemised, prioritised, allocated
- **Showed initiative:** initiated, launched, proposed, instigated, pioneered

## ATS & Skills Section Best Practices

A Key Skills section and skills woven through Work Experience both matter — ATS software scans for skills to rank/filter a CV before a human sees it, and often summarises years of experience per skill back to the recruiter.

**Do:**
- Include a dedicated **Key Skills** section with the most role-relevant skills, and back each one up with evidence in Work Experience — repetition across sections signals real experience, not just a claim.
- Weave skills through work history too, not only the skills section — this is how an ATS estimates *how much* experience the person has with a skill and *when* they last used it.
- Match the job description's **precise wording** (if the ad says "copywriting," write "copywriting," not "copy editing" — near-synonyms may not register as a match).
- Mention every skill the person genuinely has that the ad asks for — this is not the place for modesty.
- Double-check spelling of skill terms specifically — a misspelled skill is invisible to an ATS even if a human would forgive it.
- If using a skills-based format (useful for limited work history or a career change), present each key transferable skill in its own short section above the work history, naming where it was gained.

**Don't:**
- Don't create a separate subheading for every skill under each job entry — this confuses an ATS into reading skills as additional job roles.
- Don't put skills in tables or images — many ATS parsers can't read them there.
- Don't hide extra keywords in white text or other tricks to game the ATS — it gets converted to plain text and becomes visible (and embarrassing) to the human reader.
- Don't rely on a single mention of an important skill if it's central to the role — dominance (how often a skill appears) is read as a signal of strength, so don't bury a key skill in one throwaway line if it's genuinely a strength.

## The 10 Core Employability Skills

These are near-universally requested and should be woven throughout the CV using the standard terminology below (or natural synonyms), always backed by a concrete example of when/where they were demonstrated — never just asserted. When drafting Profile, Key Skills, or bullet points, check the job ad against this list and pull in the matching skill's vocabulary and evidence angle.

| Skill | Core vocabulary to use | Evidence sources to draw on |
|---|---|---|
| **1. Adaptability & Flexibility** | agility, flexibility, learning mindset, resourcefulness, versatility, responsiveness, comfortable with change/uncertainty | new roles/responsibilities, study/work/travel abroad, combining study with part-time work, joining a new team |
| **2. Commercial & Customer Awareness** | business acumen, customer service, understanding trends, knowing the market | sector-specific work experience, researching employers/competitors, following industry news, networking events |
| **3. Communication & Interpersonal Skills** | listening, negotiating, presenting, consulting, facilitating, empathy, self-awareness, networking, writing | customer-facing roles, group work, mentoring, writing/blogging, student union or society roles |
| **4. Creativity & Innovation** | creating, innovation, design skills, launching, establishing, ingenuity, imaginative | creative fundraising, building a blog/site/app, finding new solutions to a problem in a role, any artistic endeavour |
| **5. Critical Thinking & Problem Solving** | analysing, evaluating, decision-making, numeracy, researching, being logical, open-mindedness | course research/assignments, resolving complaints in a customer-facing role, analysing data for a project |
| **6. IT Skills & Digital Literacy** | name the specific tools (MS Excel, MS Office, Project Management software, relevant programming languages/design software) | training courses, using specific packages in a role, coursework, relevant professional-body membership |
| **7. Leadership & Management** | accountability, delegating, mentoring, influencing, supervising, directing — favour these over the bare word "leader" | captaining a team, leading a club/society, taking the lead on a group project, mentoring, student council |
| **8. Organisation & Planning** | co-ordinating, planning, prioritising, detail-oriented, methodical, project planning | organising an event, travel arrangements, planning a dissertation/final-year project, event/project management work |
| **9. Self-management & Initiative** | time management, meeting deadlines, taking initiative, conscientious, resilience, positive attitude | working independently on tasks, meeting self-set deadlines, closing a skill gap via a course, starting a personal project |
| **10. Teamworking & Collaboration** | collaboration, co-operation, being reliable, contributing, participation | group work, sports team/band/society membership, organising a volunteer project, team-based part-time work |

Don't just assert one of these ("I'm a team player") — pair the vocabulary with a specific instance from the person's real history (a role, project, or activity) that actually demonstrates it.

## Document Structure & Formatting Best Practices

Beyond content, structure and formatting affect whether both a human and an ATS can actually read the CV. Apply these when building the `.md` file and when it's later turned into a Canva/PDF/Word deliverable.

**Section headers & order:**
- Use standard section headings, each on its **own line above** its content (never inline with the text) — e.g. "Personal Profile" / "Education" / "Work Experience" / "Key Skills" / "Interests" / "References," not embedded run-on headers like "Contact Profile Key Skills Experience Education."
- Always include **Work Experience** and **Education** as clearly separate, standardly-named sections — omitting either risks rejection at the first ATS pass.
- List Education and each experience section in **reverse chronological order** (most recent first), keeping New Zealand roles ahead of overseas ones.
- Only one instance of each section — don't duplicate a "Skills" section unless there's a deliberate reason (e.g. a skills-based CV format for a career change or thin work history).
- Section prominence should reflect intent: putting Key Skills above Work Experience signals it should be read as skills-focused — do this deliberately, not by accident.

**Contact details:**
- Full first and last name at the top.
- Phone number and a professional email address — always both, and only in **one place** (the header) to avoid ATS confusion.
- Postal address is optional — useful for commute-distance judgement or job-board local matching, but only include if it doesn't work against the person (e.g. a long commute).
- A LinkedIn URL is close to expected for professional CVs — include it if the profile is complete and presentable.
- Never include age, ID numbers, marital status, or date of birth — discrimination/identity-theft risk, and not relevant.

**Education section:**
- Always include full dates, institution name, course name, and level for the most recent record; grades can be summarised or omitted for older records.
- Don't list subjects. Highlight one key project or group assignment in 2 bullets instead.

**Work experience section:**
- Every entry needs a **real, accurate job title** (never invent one), the **company name**, and dates.
- Prioritise quality and relevance of experience over sheer quantity — but a reasonable spread (including part-time work, volunteering, or hobby-based roles) helps demonstrate breadth of skills.
- Never list two "current" roles at the same employer — a formatting/date error to double-check for.

**Personal Profile:**
- Optional but valuable — a short, scannable hook under its own clearly labelled heading.
- Keep it to roughly **50–80 words / 4–5 lines** — long enough to be useful, short enough to be read in a glance.

**Hobbies/Interests & References:**
- Both optional. Interests, if included, should be genuinely interesting/distinctive, not generic filler.
- For references, write "References available upon request" only. Don't list named contacts or their details.

**Formatting & file mechanics:**
- Length: max **two A4 pages**; a single page is often preferred for less-experienced candidates. Three+ pages only for academic/medical CVs.
- Word count: roughly **350–800 words** total (~400 words/page) — enough to inform, not so much that it can't be skimmed.
- Fonts: **one font family**, and no more than ~4 font sizes (reserve larger sizes for headings). Keep font colour conservative and consistent — avoid busy colour variation.
- Whitespace: balance text density with breathing room — too cramped feels cluttered, too sparse looks like there's not enough substance.
- Never use the spacebar or repeated tabs to fake layout/indentation — this breaks ATS parsing. Use single tabs, line breaks, or proper alignment tools instead.
- File type: prefer **MS Word (.docx)** or **PDF** — both are ATS-readable, Word tends to parse most accurately. Avoid other formats.
- File name: include the person's **full name** (and ideally the role) but keep it under **~24 characters** where possible, since some ATSs truncate longer names; don't include version numbers or dates — a hiring manager assumes the copy they received is current.
- File size: keep it under **1MB** (ideal range ~20KB–1MB). No embedded images/graphics for the CV body — an ATS can't read them, and they bloat file size.
- Keep the document reasonably fresh — resaving/lightly updating an old file (rather than submitting a long-untouched version) can help with ATS/recency prioritisation.
