---
name: employer-tracker
description: "Weekly digest of marketing jobs at your target employers, plus public LinkedIn posts from their company pages and from people you choose to follow. Use for \"check my target employers\" or the weekly run."
---

# Employer Tracker

Each run looks back **7 days** and produces one email digest with:
1. **New marketing jobs** at the target employers (NZ-based roles only)
2. **Company page posts** from each employer's official LinkedIn page
3. **Posts from tracked people** (marketing leaders + recruiters) worth engaging with
4. **Housekeeping**: profiles not found, wallet balance, cost of this run

Refer to the user as "user", never by name. Public professional content only. Don't collect contact details and don't act on LinkedIn (no likes, comments or DMs).

## Tools

- **Jobs**: `mcp__Firecrawl__jobs_search` (load via ToolSearch).
- **LinkedIn**: Vomposio → GetAnyAPI. Load `select:mcp__Vomposio__COMPOSIO_SEARCH_TOOLS,mcp__Vomposio__COMPOSIO_MULTI_EXECUTE_TOOL`. First call `COMPOSIO_SEARCH_TOOLS` with `session: {generate_id: true}` and the use case "get recent posts from LinkedIn company page and person profile using getanyapi". Reuse the session id it returns.
  - Company pages: `GETANYAPI_LINKEDIN_COMPANY_POSTS` → `{url, limit: 5, posted_limit: "week", include_reposts: false, max_cost_usd: "0.01", idempotency_key: "jt-co-<slug>-<YYYYMMDD>", jq: "{items:[.data.items[]? | {text:(.text[0:400]), url, date:.createdUtc, likes:.engagement.likes, comments:.engagement.comments}]}"}` (~US$0.004 each)
  - People: `GETANYAPI_LINKEDIN_PROFILE_POSTS_FULL` → `{url, limit: 5, posted_limit: "week", include_reposts: true, max_cost_usd: "0.005", idempotency_key: "jt-p-<handle>-<YYYYMMDD>", jq: "{items:[(.data.items // [])[]? | {text:((.text // \"\")[0:400]), repost:(.repostText // null | if . then .[0:200] else null end), url, date:.createdUtc, reactions:.engagement.reactions, comments:.engagement.comments}]}"}` (~US$0.0013 each)
  - Batch up to 40 calls per `COMPOSIO_MULTI_EXECUTE_TOOL`, with `sync_response_to_workbench: false`.
  - If a result comes back `jq_busy`, re-run that call with the **same** idempotency key. Replays are free.
  - If a call returns HTTP 402 / `insufficient_balance`: stop all LinkedIn calls, finish the digest with jobs only, and put **"⚠️ GetAnyAPI wallet empty — top up at getanyapi.com"** at the top of the email.
- **Email**: Gmail connector `mcp__Gmail__send_message` (load via ToolSearch). Send to `{{YOUR_EMAIL}}`. If the Gmail connector isn't available, try Vomposio `GMAIL_SEND_EMAIL`. If neither works, return the digest as the final message.

**Budget guard:** Expected spend is about US$0.35 per run on GetAnyAPI plus about 290 Firecrawl credits. Never exceed US$0.60 per run.

## Step 1: Jobs (Firecrawl)

For each employer, call `jobs_search` with `{company: <domain>, query: "marketing", limit: 15, max_credits: 15, objective: "Weekly tracker of marketing job openings at target NZ employers for a job-seeking marketing graduate"}`.

Then run **one market sweep**: `{query: "marketing", location: "New Zealand", posted_within_days: 7, limit: 100, max_credits: 60}`. Keep only rows whose company matches a target employer (fuzzy match on name).

**Keep a row only if all of these are true:**
- Location is in NZ (or "Remote" with NZ/ANZ mentioned)
- The title is marketing-related: marketing, brand, content, social, digital, growth, CRM, lifecycle, communications, SEO, campaign, product marketing, or graduate/intern in those
- `status` is `open`, or `posted_at` is within the last 14 days

De-duplicate by URL and by title + company. Mark postings from the last 7 days as **🆕**. For each row, note the seniority fit:
- **Good fit**: coordinator, specialist, executive, assistant, graduate, analyst
- **Stretch**: manager
- **Skip**: head, director, lead with 8+ years required

## Step 2: Company page posts

Call company posts for every employer below that has a LinkedIn page URL. If a URL returns `found: false`, run `WebSearch "site:linkedin.com/company <company name> New Zealand"` once, retry with the best match, and add **"Update URL: <old> → <new>"** under Housekeeping.

Flag company posts that mention: hiring, careers, jobs, graduate, intern, campaign launch, awards, or events. These are good hooks for comments or cover letters.

## Step 3: People posts

Call profile posts for every person in the roster. Skip anyone marked [X].

For each post from the last 7 days, write **one line on why it matters**, for example:
- Hiring signal
- Campaign worth commenting on
- Event the user could attend
- Opinion piece the user could add a perspective to

Then pick the **top 5 "engage this week"** posts. Rank recruiters' hiring posts and marketing leaders' campaign or opinion posts highest. Always include any post from people tagged "priority" in the roster, and flag any internship, graduate or early-careers post first. Suggest one short, specific comment angle for each (an angle, not a ready-made comment).

## Step 4: Email digest

Subject: `Employer Tracker: <N> new jobs, <M> posts to engage with (week of <date>)`

Send the body as HTML (`is_html: true`) with these sections in order:
1. **⚠️ Alerts** (only if there are any): wallet empty, a tool failing, URL fixes needed
2. **🆕 New marketing jobs** in a table: Company · Title · Location · Posted · Fit · Link. Then a line: "Also still open: <count>" followed by a compact list
3. **🎯 Top 5 posts to engage with**: Person (Company, role) · one-line summary · comment angle · link
4. **🏢 Company page highlights**: one line per notable company post, max 10
5. **👥 All people activity**: grouped by company, one line per post (date · first 100 characters · link). Then a single line listing the people with no posts this week
6. **Housekeeping**: profiles not found, URLs to fix, credits/USD spent this run

Keep the digest scannable. Summarise posts in your own words and don't paste whole posts.

## Employers (name · careers domain · LinkedIn page)

The LinkedIn page URLs marked (?) are best guesses. Fix them on the first run using the Step 2 fallback.

| Employer | Domain | LinkedIn page |
|---|---|---|
| {{EMPLOYER_1}} | {{domain.co.nz}} | linkedin.com/company/{{page}} (?) |
| {{EMPLOYER_2}} | {{domain.com}} | linkedin.com/company/{{page}} (?) |

Start with 10 employers. All URLs take the `https://www.` prefix.

## People roster (linkedin.com/in/<handle>)

Add marketing leaders and recruiters whose public work posts are useful to you. Keep this list in your own private copy and never publish it.

Format: Company: Name (role, type) `handle` [status].
Status codes: A = active, Q = quiet, ? = unchecked, X = not found (skip).

- {{EMPLOYER_1}}: {{NAME}} ({{ROLE}}) `{{handle}}` [?]
- {{EMPLOYER_2}}: {{NAME}} ({{ROLE}}, recruiter) `{{handle}}` [?]

On the **first run**, add a Housekeeping line listing every [?] person as "now active" or "quiet (0 posts in 7 days)", so the user can update the roster.

## Maintenance
- Refresh the roster about every 3 months. Use `mcp__Firecrawl__people_company_search` with `company_domains` + `locations: ["New Zealand"]` + marketing / talent-acquisition titles, and replace anyone who has moved on.
- Excluded on purpose: Education New Zealand, Pure SEO.
