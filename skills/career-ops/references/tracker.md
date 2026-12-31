# Applications tracker (`applications.md`)

One running markdown file. The user attaches it each session (or it's read from a connected drive), you update it, and you send back the full updated file. If none exists, create it.

## Format

```markdown
# Applications

_Last updated: {YYYY-MM-DD}_

| # | Date | Company | Via | Role | Score | Status | Next action | Due | Notes |
|---|------|---------|-----|------|-------|--------|-------------|-----|-------|
| 1 | 2026-11-03 | Acme | — | Content Marketer | 4.2 | Evaluated | Decide / tailor CV | 2026-11-06 | hybrid Auckland; closes 2026-11-15 |
```

- `#` is a permanent row ID. New rows take the next number, and numbers are never reused.
- `Via` = the recruitment agency, or `—` for a direct application. If the employer isn't named yet, `Company` = `?` and Notes describes the role (e.g. "fintech, Auckland CBD").
- `Score` = the overall score from the evaluation, or `N/A` if the role wasn't evaluated.
- `Notes`: short and factual. Put the closing date in Notes when it's known.

## Statuses (use exactly these)
`Evaluated` → `Applied` → `Responded` → `Assessment` → `Interview` → `Offer` / `Rejected` / `Discarded` / `SKIP`

- `Evaluated`: report done, decision pending
- `Applied`: submitted by the user
- `Responded`: the employer replied, no interview yet
- `Assessment`: a test or async screen is in progress
- `Interview`: in interviews
- `Offer` / `Rejected`: outcome from the employer
- `Discarded`: the user dropped it or the role closed
- `SKIP`: evaluated as a poor fit, not applying

## Operations

- **Add after an evaluation:** one row, status `Evaluated` (or `SKIP` if the verdict was Skip), next action from the verdict.
- **Add by hand:** ask for the company, role and status if they aren't given. Don't guess.
- **Update:** change the status and the Next action/Due, and add a dated note (`2026-11-10 phone screen booked`). When the user gives a vague date ("last week"), ask for the actual day.
- **Duplicates:** before adding, check for the same company + role. If found, update that row instead.
- **Follow-up cadence** (fill in Next action/Due automatically):
  - Applied → follow up 7 days after applying if there's no reply, again at 14 days, then suggest `Discarded` at 30 days.
  - Interview → thank-you note within 24 hours, then check in 5 working days after the interview date.
  - Offer → a response deadline note.
- **Overview** ("where am I at"): a short summary in chat: counts by status, anything overdue (Due before today), and the top 3 actions this week. The file holds the detail.

Always send back the **whole** updated file, not just the changed rows, so the user's copy stays the single source of truth.

## `career-profile.md` template (offer to create after the first session)

```markdown
# Career profile

## Target roles (in priority order)
1. {archetype / titles}
2. …

## Location & work rights
- Based in: {city, country}
- Can work in: {countries} · Sponsorship needed elsewhere: {yes/no}
- Work mode: {onsite / hybrid / remote preferences}

## Pay
- Salary floor: {amount, currency, per year/hour}
- Target: {amount}

## Availability
- Notice period / start date: {…}
- Hours: {full-time / part-time / max hours per week}

## Dealbreakers
- {…}

## Languages
- {language: level}

## Strengths to lead with
- {3-5 themes the user wants emphasised}

## Writing style notes
- {tone preferences, words to avoid}
```

Fill it only with what the user tells you. Leave unknown fields blank rather than guessing.
