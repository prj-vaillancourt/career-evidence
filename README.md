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

## Design principles

- **Evidence first.** The expertise database is the only source of truth. Every resume bullet cites the entries behind it in a separate trace file.
- **No overstating.** Each entry records involvement (1 to 5), autonomy and ownership separately. The resume verbs must match: someone who contributed does not get "led".
- **Honest numbers.** Figures are marked measured or estimate. Estimates become "about" or "over" on the resume. No invented metrics.
- **Honest history.** Rejected, cancelled or shelved work is recorded as such and never presented as delivered.
- **Content separate from design.** The resume skill outputs structured Markdown (schema `resume-md/1`). Formatting is a separate step.
- **Plain, punchy writing.** Bullets aim for 15 to 18 words, one point each, in plain English.
- **Your edits survive.** Hand edits and decisions live in an overrides file that every run reads. Wording you rewrote stays word for word, banned words stay out, and settled questions are not asked again.

## Repository layout

```
skills/
  expertise-interview/SKILL.md   Career discovery interview that builds the database
  generic-resume/SKILL.md        Builds the general-purpose resume from the database
  resume-format/SKILL.md         Renders resume Markdown into a two-page PDF
  resume-format/scripts/render_resume.py   The layout itself (ReportLab, Carlito font)
examples/
  sample-expertise-database.md   A short fictional database showing the format
  sample-resume-overrides.md     A short fictional overrides file showing the format
resume/
  resume.md                      My current generic resume, produced by the pipeline
```

The `generic-resume` skill is my personal instance. It names my employers and dates, so adapt that section if you reuse it.

## Using the skills

- **Claude (claude.ai or the desktop app)**: add each `SKILL.md` as a skill in your settings, then ask Claude to run it.
- **Claude Code**: copy each skill folder into `~/.claude/skills/`.
- `resume-format` includes a script, so add its whole folder, not only `SKILL.md`. It needs Python with `reportlab` and `pyyaml`, and the Carlito font.

Start with `expertise-interview` and your old resume. It takes several sessions to cover a long career. Then run `generic-resume` against the database it produces, and `resume-format` to turn the result into a PDF. The formatter never changes wording, and it refuses to render a resume that still has a placeholder such as `[email]`.

To change a resume line, ask Claude in chat. It updates the resume and records the change in the overrides file, so the next run keeps it. If the change is a fact (a number, a date, a role), it goes in the expertise database instead.

## Privacy

My real expertise database is not in this repository. It holds the detailed record of every job, including notes that are only useful to me. The sample in `examples/` shows the same format with made-up data.

## License

The skills and the sample database are under the MIT License (see `LICENSE`). The resume in `resume/` is personal and not covered.

## About

Built by Pierre Vaillancourt, P.Eng., a senior software developer working on Kubernetes, storage platforms and AI-assisted development. [LinkedIn](https://www.linkedin.com/in/pierrevaillancourt/)
