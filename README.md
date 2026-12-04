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
| 3. Write the general resume | `generic-resume` | done |
| 4. Write a resume for one posting or company (with relevance scoring) | `tailored-resume` | done |
| 5. Format a resume as a PDF | `resume-format` | done |
| 6. Write a cover letter, with STAR stories, as a PDF | `cover-letter` | done |
| 7. Take a job lead end to end: pick roles, close gaps, resume, reply, letter, tracking | `apply` | done |
| 8. Prepare STAR stories for interviews and government postings | STAR skill | planned |

Relevance scoring, once planned as its own skill, is built into `tailored-resume` and `cover-letter`: both rate every requirement of a posting against the database (strong, partial, familiarity only or none) and show you the fit before writing.

The skills prepare. You send. No skill ever sends an email or message, submits an application form or shares a file with an employer on your behalf.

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

Add `resume-format` and `cover-letter` as whole folders, not only their `SKILL.md`: their layouts live in `scripts/`. They need Python with `reportlab` and `pyyaml`, and the Carlito font (metric-compatible with Calibri). Claude's cloud workspace usually has all three.

### 3. Add the shared rules

Copy `templates/resume-rules.md` into the project as `claude/resume-rules.md`. Every writing skill reads it at the start of each run (evidence rules, bullet and sentence style, the resume schema, target IDs, the applications index and the backup layout) and stops if it is missing. It holds no personal details. Change it only on purpose: the skills follow it over their own instructions.

### 4. Add your settings (optional)

Copy `examples/sample-career-evidence-settings.md` into the project as `claude/career-evidence-settings.md` and fill in your values:

| Setting | What it does |
|---|---|
| Private backup repository | The skills push your personal files here: automatically for every tailored resume and cover letter, and on request for everything else. Create it on GitHub first and make it **private**. The skills check that it is private before every push and refuse otherwise. |

Skip this step and the skills simply keep everything in the project.

### 5. Build your database

In a chat in the project, ask Claude to run `expertise-interview` and attach your old resume. It goes through your jobs newest first, asks a few questions at a time, and saves `claude/expertise-database.md` after each job. Before each job you choose the depth: full, quick or skip.

To continue later, open a new chat in the project and ask to resume the interview. Facts that come up in other chats (a clearance still valid, a tool you forgot) can be parked in `claude/expertise-database-pending.md`: ask Claude to add them there, and they are merged at the start of the next interview session.

### 6. Write your general resume

Ask Claude to run `generic-resume`. It comes in two lengths, each with a trace file showing which database entries back each line:

- `claude/resume-generic.md` (short): exactly two pages, for most uses.
- `claude/resume-generic-long.md` (long): up to four pages, with more of your history, and room for projects and volunteer work. Some fields expect senior candidates to send three or four pages.

Both use a plain Markdown schema (`resume-md/1`), with traces in `claude/resume-generic-trace.md` and `claude/resume-generic-long-trace.md`.

The first run asks for your contact details and a few choices (headline, graduation year, clearances). They are saved in `claude/resume-overrides.md`, so you are not asked again.

### 7. Tailor a resume to a posting or a company

Ask Claude to run `tailored-resume` with one of:

| Input | Example | Result |
|---|---|---|
| A link to a posting | "Tailor my resume to https://careers.example.com/job/12345" | resume aimed at the posting |
| A pasted posting | posting text, a screenshot, a photo of a flyer, a PDF or Word file | resume aimed at the posting |
| A company with no posting | "A recruiter from Acme reached out, here is the message" | resume biased toward the company's public signals, keeping your general profile |

A tailored resume is 2 to 4 pages. Its length follows how much of your evidence is relevant: every relevant entry goes in, and nothing relevant is cut to save space.

Before writing, it sends you the target ID, the role as understood, a fit summary (must-haves met strongly, partly or not at all), the main gaps and two or three headline options. A weak fit is said plainly, and a closing date that is close or past is flagged first. Each target gets three docs, `claude/resume-<id>.md`, `claude/resume-<id>-trace.md` and `claude/target-<id>.md` (the brief, reused by the cover letter), plus a row in `claude/applications-index.md`.

The target ID comes from the employer's own requisition number when there is one, for example `acme-r12345`.

### 8. Write a cover letter

Ask Claude to run `cover-letter` for the same company or posting. It takes the same three inputs as `tailored-resume` and reuses the target brief when one exists, so the letter and the resume agree. If there is no tailored resume yet, it uses your generic resume for the header and offers to build the tailored one.

The letter is one page in five paragraphs: an opening, one or two STAR stories for the posting's main criteria, another strength the posting asks for, and a close. It does not raise unmet must-haves (the letter's job is to get you an interview) and never hides them behind vague wording either. They are listed for you as interview preparation instead. Ask for a gaps paragraph if you want one. Sentences are short, 10 to 18 words, with no run-ons. Once you approve a letter, record it as your "Model cover letter" Choice in the overrides and later letters match its tone.

### 9. Format

Ask Claude to run `resume-format` on the resume you want (generic, or a target by company or ID). It renders the PDF and checks every page before giving it to you: the page count against the resume's `page_target` (two for the short generic, up to four for the long generic and tailored resumes), and that no heading sits alone at the bottom of a page. It never changes your wording, and it refuses to render while a placeholder such as `[email]` is left. `cover-letter` renders its own one-page PDF in the same style.

File names say whose document it is, what it is, and which application it belongs to:

- `Alex_Example_Resume.pdf` and `Alex_Example_Resume_Detailed.pdf` for the short and long general resume;
- `Alex_Example_Resume_Acme_R12345.pdf` and `Alex_Example_Cover_Letter_Acme_R12345.pdf` for an application.

You send the application yourself. Tell Claude when you have (or when it closes) and it updates the status in the applications index: draft, formatted, sent, closed or withdrawn.

### 10. Take a lead end to end

When a contact writes to you, or you find a company or posting, ask Claude to run `apply` with the message, link or posting. It runs the whole lead and calls the other skills as it goes:

1. Finds every open role, including careers pages whose listings load with JavaScript (it looks for the job board behind the page).
2. Rates each role (strong fit, stretch or skip) and asks which to pursue.
3. Asks about small gaps (a tool you probably used but never recorded) and records the answers in the database before they reach a resume.
4. Builds the tailored resume and PDF, takes your edits, and records them.
5. Drafts a reply to your contact, and a cover letter and answers to screening questions if you want them.
6. Tracks the application and the contact in `claude/recruiting-notes.md`.

It ends with what is ready for you to send and the honest gaps to prepare for the interview. It never sends anything: replies are drafts, forms are yours to fill in, and an application is marked sent only once you say so. With a deadline, it does the resume and PDF first.

### 11. Change things

Ask Claude in chat, for example "change the second bullet of my latest job to ...". It updates the resume and records the change in the overrides file, so the next run keeps it. For a tailored resume or a cover letter, it asks whether the change is for that application only (saved in its target brief) or for every resume. If the change is a fact (a number, a date, a role), it goes in the expertise database instead, so every future resume gets it right.

## Where your files live

| File in the project | Written by | Holds |
|---|---|---|
| `claude/resume-rules.md` | you, from `templates/` | Shared rules every writing skill follows |
| `claude/expertise-database.md` | `expertise-interview` | Every job, entry, skill and open lead. The only source of evidence. |
| `claude/expertise-database-pending.md` | Claude, when you ask in chat | Confirmed facts and new leads waiting for the next interview session |
| `claude/resume-generic.md` | `generic-resume` | General resume content, no design |
| `claude/resume-generic-trace.md` | `generic-resume` | Evidence behind each resume line |
| `claude/resume-generic-long.md` and its trace | `generic-resume` | Long general resume (up to four pages) |
| `claude/resume-overrides.md` | you, through chat | Contact details, lines you rewrote, banned words, standing choices |
| `claude/applications-index.md` | `tailored-resume`, `cover-letter` | One row per application, with its status |
| `claude/target-<id>.md` | `tailored-resume`, `cover-letter` | The posting or company, requirements, fit summary, per-application wording |
| `claude/resume-<id>.md` and `claude/resume-<id>-trace.md` | `tailored-resume` | Tailored resume, with its relevance map and evidence trace |
| `claude/cover-letter-<id>.md` | `cover-letter` | Cover letter content, with the evidence behind each paragraph |
| `claude/recruiting-notes.md` | `apply` | Contacts, what each said and what was prepared, follow-ups |
| `claude/career-evidence-settings.md` | you | Private backup repository name |
| PDFs | `resume-format`, `cover-letter` | Given to you in chat, and copied to the private backup |

The database stores no personal identifiers. Your name and contact details live only in the overrides file. A snapshot of each posting goes only to the private backup, because postings disappear once they close.

## Design principles

- **Evidence first.** The expertise database is the only source of truth. Every resume bullet and every cover letter paragraph cites the entries behind it.
- **No overstating.** Each entry records involvement (1 to 5), autonomy and ownership separately. The verbs must match: someone who contributed does not get "led".
- **Honest numbers.** Figures are marked measured or estimate. Estimates become "about" or "over". No invented metrics.
- **Honest history.** Rejected, cancelled or shelved work is recorded as such and never presented as delivered.
- **Honest fit.** A tailored resume uses the posting's words only where the database backs them. Unmet requirements are reported to you as gaps, never hidden behind vague wording, and a cover letter names them plainly when they matter.
- **Content separate from design.** The writing skills output structured Markdown. The formatting skills own the look and never touch the words.
- **Plain, punchy writing.** Bullets aim for 15 to 18 words, one point each, with lengths and opening verbs varied within each role so the resume does not read as machine-made. Cover letter sentences stay short, with no run-ons.
- **You stay in control.** The skills prepare files and draft messages. They never send, submit or share anything on your behalf.
- **Your edits survive.** Hand edits and decisions live in an overrides file that every run reads. Wording you rewrote stays word for word, banned words stay out, and settled questions are not asked again.
- **Private by default, versioned when you want it.** Personal files stay in your Claude project. A private backup repository, if you set one, gives them a history you can diff and roll back. Nothing personal goes to a public repository.

## Repository layout

```
skills/
  expertise-interview/SKILL.md              Career discovery interview that builds the database
  generic-resume/SKILL.md                   Builds the general-purpose resume from the database
  tailored-resume/SKILL.md                  Resume for one posting (link or pasted) or one company
  resume-format/SKILL.md                    Renders resume Markdown into a PDF (2 to 4 pages)
  resume-format/scripts/render_resume.py    The resume layout (ReportLab, Carlito font)
  cover-letter/SKILL.md                     One-page cover letter with STAR stories
  cover-letter/scripts/render_letter.py     The letter layout, matching the resume
  apply/SKILL.md                            Runs a job lead end to end, calling the skills above; never sends
templates/
  resume-rules.md                           Shared rules, copied into the project as claude/resume-rules.md
examples/
  sample-expertise-database.md              A short fictional database showing the format
  sample-resume-overrides.md                A short fictional overrides file showing the format
  sample-career-evidence-settings.md        Settings template: private backup repository
```

The skills are generic: nothing in them names an employer, a date or a person. Everything personal comes from your own project files. Layout decisions for your resume, such as which roles get bullets and which become one-line Earlier Experience entries, are recorded as Choices in your overrides file, so they survive every rerun.

## Privacy

This repository holds only the skills, the instructions, the shared rules and fictional examples. My own database, resumes, cover letters and settings live in my Claude project and a private backup repository, and yours should too: the skills never push personal files to a public repository. The samples in `examples/` show the same formats with made-up data.

## License

The skills and the samples are under the MIT License (see `LICENSE`).

## About

Built by Pierre Vaillancourt, P.Eng., a senior software developer working on Kubernetes, storage platforms and AI-assisted development. [LinkedIn](https://www.linkedin.com/in/pierrevaillancourt/)
