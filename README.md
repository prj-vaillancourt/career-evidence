# Career Evidence

Claude skills that turn a career into an evidence database, then draft honest resumes, cover letters and STAR stories from it, with every claim traced to its source.

The idea is simple. First, build a detailed, factual record of everything you have done. Then let an agent pick from that record for each job posting. Nothing gets invented or inflated along the way.

## Why

After 20 years, most of what an engineer has done never makes it onto a resume. It gets forgotten, or it gets compressed into vague lines. Rewriting a resume by hand for every posting is slow, and AI tools that "improve" a resume tend to inflate it.

This project separates the two jobs:

1. **Remembering**: an interview skill that helps you recall forgotten projects and skills, job by job, and records them as structured evidence.
2. **Writing**: skills that select from that evidence for resumes, cover letters and STAR stories, and are not allowed to claim anything it does not support.

## Pipeline

| Step | Skill | Status |
|---|---|---|
| 1. Build the expertise database | `expertise-interview` | done |
| 2. Assess knowledge depth | `grill-interview` | planned |
| 3. Score relevance to a job posting | `relevance` | planned |
| 4. Write the resume | `generic-resume` (untargeted) | done |
| 4b. Write a targeted resume | `resume-draft` | planned |
| 5. Format the final document | `resume-format` (PDF) | done |
| 6. Write a cover letter | cover letter skill | planned |
| 7. Prepare STAR stories for interviews and government postings | STAR skill | planned |

## Getting started

This takes about ten minutes to set up. The interview itself takes several sessions for a long career, and you can stop and resume at any point.

### What you need

- A Claude account with Projects and Skills (claude.ai or the Claude desktop app).
- Optional: a GitHub account connected to Claude, for the private backup.
- Your old resume, as a file or pasted text. It is the starting map, not the final word.

### 1. Create a Claude project

Create a project, for example "Resume Builder". Every file the skills write is a doc in this project, so each new chat in the project picks up where the last one stopped.

### 2. Add the skills

Download this repository and add each folder under `skills/` as a skill:

- **claude.ai or the desktop app**: in your settings, upload each skill folder (or a zip of it).
- **Claude Code**: copy each skill folder into `~/.claude/skills/`.

Add `resume-format` as a whole folder, not only its `SKILL.md`: the layout lives in `scripts/render_resume.py`. It needs Python with `reportlab` and `pyyaml`, and the Carlito font (metric-compatible with Calibri). Claude's cloud workspace usually has all three.

### 3. Add your settings (optional)

Copy `examples/sample-career-evidence-settings.md` into the project as `claude/career-evidence-settings.md` and fill in your values:

| Setting | What it does |
|---|---|
| Private backup repository | After each save, the skills offer to push a snapshot of your personal files here. Create it on GitHub first and make it **private**. The skills check that it is private before every push and refuse otherwise. |
| Public repository | Optional. Where a public copy of your resume goes, with no phone, email or city. Leave it blank to keep everything private. |

Skip this step and the skills simply keep everything in the project.

### 4. Build your database

In a chat in the project, ask Claude to run `expertise-interview` and attach your old resume. It goes through your jobs newest first, asks a few questions at a time, and saves `claude/expertise-database.md` after each job. Before each job you choose the depth: full, quick or skip.

To continue later, open a new chat in the project and ask to resume the interview.

### 5. Write your resume

Ask Claude to run `generic-resume`. It writes two files:

- `claude/resume-generic.md`: the resume content in a plain Markdown schema (`resume-md/1`).
- `claude/resume-generic-trace.md`: which database entries back each line.

The first run asks for your contact details and a few choices (headline, graduation year, clearances). They are saved in `claude/resume-overrides.md`, so you are not asked again.

### 6. Format it

Ask Claude to run `resume-format`. It renders the Markdown into a two-page PDF and checks every page before sending it to you. It never changes your wording, and it refuses to render while a placeholder such as `[email]` is left.

### 7. Change things

Ask Claude in chat, for example "change the second JSI bullet to ...". It updates the resume and records the change in the overrides file, so the next run keeps it. If the change is a fact (a number, a date, a role), it goes in the expertise database instead, so every future resume gets it right.

## Where your files live

| File in the project | Written by | Holds |
|---|---|---|
| `claude/expertise-database.md` | `expertise-interview` | Every job, entry, skill and open lead. The only source of evidence. |
| `claude/resume-generic.md` | `generic-resume` | Resume content, no design |
| `claude/resume-generic-trace.md` | `generic-resume` | Evidence behind each resume line |
| `claude/resume-overrides.md` | you, through chat | Contact details, lines you rewrote, banned words, standing choices |
| `claude/career-evidence-settings.md` | you | Backup and public repository names |
| `<First>_<Last>_Resume.pdf` | `resume-format` | The formatted resume, sent to you in chat |

The database stores no personal identifiers. Your name and contact details live only in the overrides file.

## Design principles

- **Evidence first.** The expertise database is the only source of truth. Every resume bullet cites the entries behind it in a separate trace file.
- **No overstating.** Each entry records involvement (1 to 5), autonomy and ownership separately. The resume verbs must match: someone who contributed does not get "led".
- **Honest numbers.** Figures are marked measured or estimate. Estimates become "about" or "over" on the resume. No invented metrics.
- **Honest history.** Rejected, cancelled or shelved work is recorded as such and never presented as delivered.
- **Content separate from design.** The resume skill outputs structured Markdown. The formatting skill owns the look and never touches the words.
- **Plain, punchy writing.** Bullets aim for 15 to 18 words, one point each, in plain English.
- **Your edits survive.** Hand edits and decisions live in an overrides file that every run reads. Wording you rewrote stays word for word, banned words stay out, and settled questions are not asked again.
- **Private by default, versioned when you want it.** Personal files stay in your Claude project. A private backup repository, if you set one, gives them a history you can diff and roll back.

## Repository layout

```
skills/
  expertise-interview/SKILL.md             Career discovery interview that builds the database
  generic-resume/SKILL.md                  Builds the general-purpose resume from the database
  resume-format/SKILL.md                   Renders resume Markdown into a two-page PDF
  resume-format/scripts/render_resume.py   The layout itself (ReportLab, Carlito font)
examples/
  sample-expertise-database.md             A short fictional database showing the format
  sample-resume-overrides.md               A short fictional overrides file showing the format
  sample-career-evidence-settings.md       Settings template: backup and public repositories
resume/
  resume.md                                My current generic resume, produced by the pipeline
```

The skills are generic: nothing in them names an employer, a date or a person. Everything personal comes from your own project files. Layout decisions for your resume, such as which roles get bullets and which become one-line Earlier Experience entries, are recorded as Choices in your overrides file, so they survive every rerun.

## Privacy

My real expertise database is not in this repository. It lives in my Claude project and in a private backup repository. The samples in `examples/` show the same formats with made-up data.

## License

The skills and the samples are under the MIT License (see `LICENSE`). The resume in `resume/` is personal and not covered.

## About

Built by Pierre Vaillancourt, P.Eng., a senior software developer working on Kubernetes, storage platforms and AI-assisted development. [LinkedIn](https://www.linkedin.com/in/pierrevaillancourt/)
