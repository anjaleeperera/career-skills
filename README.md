# Career Skills for AI Agents

![Career Skills](assets/hero.png)

Six skills that let Claude help you find work. They watch your target employers, score each job against your CV, write tailored applications, find events where you can meet people, and turn your projects into case studies and freelance proposals. Built for a real job search in New Zealand, and easy to change for another country.

Designed by [Anjalee Perera](https://www.linkedin.com/in/anjaleeperera/), an aspiring marketing engineer in Auckland, New Zealand. I design the workflow, the rules and the checks. Claude writes the code.

**Suggestions welcome!** Have a fix or an idea? [Open a pull request](#contributing).

Have a problem or a question? [Open an issue](https://github.com/anjaleeperera/career-skills/issues).

## What are Skills?

Skills are text files that teach an AI agent how to do one job: the steps, the rules and the checks. Add one to Claude, ask for the job in normal words, and it follows the skill.

## How Skills Work Together

Two skills find opportunities. Two help you apply.

<pre align="center">
┌────────────────────┐          ┌────────────────────┐
│  employer-tracker  │          │   events-tracker   │
│  finds open roles  │          │ finds people to    │
│                    │          │ meet               │
└─────────┬──────────┘          └─────────┬──────────┘
          │                               │           
          └───────────────┬───────────────┘           
                          ▼                           
               ┌────────────────────┐                 
               │     career-ops     │                 
               │ scores the fit,    │                 
               │ says apply or skip │                 
               └──────────┬─────────┘                 
                          ▼                           
               ┌────────────────────┐                 
               │     cv-builder     │                 
               │ tailored CV and    │                 
               │ cover letter       │                 
               └────────────────────┘                 
</pre>

Two more show what you can do:

<pre align="center">
┌─────────────────────────┐          ┌─────────────────────────┐
│   case-study-creator    │          │ upwork-proposal-builder │
│ a finished project      │          │ a freelance job ad      │
│ becomes a designed PDF  │          │ becomes three proposals │
└─────────────────────────┘          └─────────────────────────┘
</pre>

You always press send. No skill applies for jobs, messages people or posts comments for you.

## Available Skills

<table>
<tr>
<td width="50%" valign="top">
<a href="skills/employer-tracker/SKILL.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/employer-tracker-dark.png"><img src="assets/employer-tracker-light.png" alt="Employer Tracker" width="100%"></picture></a>
<p><a href="skills/employer-tracker/SKILL.md"><b>Employer Tracker</b></a><br>Emails a weekly digest of marketing jobs at your target employers, plus public LinkedIn posts worth replying to.</p>
</td>
<td width="50%" valign="top">
<a href="skills/career-ops/SKILL.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/career-ops-dark.png"><img src="assets/career-ops-light.png" alt="Career Ops" width="100%"></picture></a>
<p><a href="skills/career-ops/SKILL.md"><b>Career Ops</b></a><br>Scores a job ad against your CV and gives an honest apply or skip. Also tracks applications, preps interviews and drafts outreach.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="skills/cv-builder/SKILL.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cv-builder-dark.png"><img src="assets/cv-builder-light.png" alt="CV Builder" width="100%"></picture></a>
<p><a href="skills/cv-builder/SKILL.md"><b>CV Builder</b></a><br>Turns a job ad and your master CV into a tailored CV and a one-page cover letter.</p>
</td>
<td width="50%" valign="top">
<a href="skills/events-tracker/SKILL.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/events-tracker-dark.png"><img src="assets/events-tracker-light.png" alt="Events Tracker" width="100%"></picture></a>
<p><a href="skills/events-tracker/SKILL.md"><b>Events Tracker</b></a><br>Keeps a Google Sheet of marketing events up to date and flags the ones that need volunteers.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="skills/case-study-creator/SKILL.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-study-creator-dark.png"><img src="assets/case-study-creator-light.png" alt="Case Study Creator" width="100%"></picture></a>
<p><a href="skills/case-study-creator/SKILL.md"><b>Case Study Creator</b></a><br>Turns a real project into a designed PDF case study. It stops if the facts haven't been checked.</p>
</td>
<td width="50%" valign="top">
<a href="skills/upwork-proposal-builder/SKILL.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/upwork-proposal-builder-dark.png"><img src="assets/upwork-proposal-builder-light.png" alt="Upwork Proposal Builder" width="100%"></picture></a>
<p><a href="skills/upwork-proposal-builder/SKILL.md"><b>Upwork Proposal Builder</b></a><br>Turns a freelance job ad into three different proposals, using only your real experience.</p>
</td>
</tr>
</table>

## Installation

### Option 1: Upload to the Claude App (No Coding)

1. Click the green **Code** button, choose **Download ZIP**, and unzip it.
2. Open the `skills` folder and pick a skill.
3. Replace every `{{PLACEHOLDER}}` in the skill's `SKILL.md` with your own details. [What You Need](#what-you-need) lists them.
4. Zip that one folder and upload it to Claude as a skill.

### Option 2: CLI Install

Use [npx skills](https://github.com/vercel-labs/skills) if you work in Claude Code or another coding agent:

```bash
# Install all skills
npx skills add anjaleeperera/career-skills

# Install specific skills
npx skills add anjaleeperera/career-skills --skill employer-tracker career-ops

# List available skills
npx skills add anjaleeperera/career-skills --list
```

Then replace the `{{PLACEHOLDER}}` values in each skill you installed.

### Option 3: Clone and Copy

```bash
git clone https://github.com/anjaleeperera/career-skills.git
mkdir -p .claude/skills
cp -r career-skills/skills/* .claude/skills/
```

### Option 4: Fork and Customise

Fork this repo, change the skills to suit you, and install from your fork.

## What You Need

A Claude plan that supports skills, and these details for the skill you pick:

| Skill | Fill in | Connect |
|---|---|---|
| `employer-tracker` | Your email, target employers, people whose public work posts you follow | Firecrawl, Composio with GetAnyAPI, Gmail (uses paid credits) |
| `career-ops` | Your CV | Nothing |
| `cv-builder` | Where your master CV is saved | Canva (optional) |
| `events-tracker` | Your email, a Google Sheet in the layout the skill describes | Composio, Firecrawl, Gmail |
| `case-study-creator` | Your project details, inside the PDF script | Nothing |
| `upwork-proposal-builder` | Your experience, in the chat | Nothing |

`career-ops` is the easiest one to start with.

## Usage

Ask for the job in normal words:

```
"Should I apply for this job?" (paste the ad)
→ Uses career-ops

"Write a CV and cover letter for this role"
→ Uses cv-builder

"Any new marketing jobs at my target employers?"
→ Uses employer-tracker

"Check my events sheet for changes"
→ Uses events-tracker

"Turn this project into a case study"
→ Uses case-study-creator

"Write a proposal for this Upwork job" (paste the ad)
→ Uses upwork-proposal-builder
```

You can also call a skill directly, for example `/employer-tracker`.

## Skill Categories

### Find Opportunities
- `employer-tracker` - Weekly jobs and LinkedIn digest
- `events-tracker` - Marketing events and volunteer calls

### Apply
- `career-ops` - Job scoring, application tracker, interview prep and outreach
- `cv-builder` - Tailored CVs and cover letters

### Show Your Work
- `case-study-creator` - Designed PDF case studies
- `upwork-proposal-builder` - Three proposal angles per job

## Design Choices

- **Truth only.** The CV, case study and proposal skills can't invent skills, numbers, quotes or job titles.
- **"Skip" is a useful answer.** Career Ops says so when a job isn't worth your time.
- **No list of real people.** The people list in Employer Tracker is blank, because yours belongs in a private copy.

## What Has Been Tested

Career Ops was tested on three made-up cases with 21 checks. It passed 21, and Claude without the skill passed 16. The Case Study Creator script was run on sample data, and it correctly refused to build when facts were unconfirmed or sample text was left in.

My own versions run with my accounts and documents. In these public copies, private details are replaced with placeholders. Nobody has set up the public copies from scratch yet, so please open an issue if a step is unclear.

## More Skills

[Marketing skills](https://github.com/anjaleeperera/marketing-skills) · [Learning skills](https://github.com/anjaleeperera/learning-skills) · [Productivity skills](https://github.com/anjaleeperera/productivity-skills)

## Contributing

Pull requests and issues are welcome. Please leave out personal details, passwords and API keys.

## Credits

`career-ops` is adapted from [career-ops](https://github.com/career-ops-hq/career-ops) by Santiago Fernández de Valderrama (MIT). I turned it into a version that needs no installation. The other five are my own.

## License

[MIT](LICENSE). Adapted skills keep their original licence in their own folder.
