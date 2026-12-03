---
name: resume-format
description: Turn the user's unformatted resume Markdown (resume-md/1, such as claude/resume-generic.md) into their approved two-page PDF layout. Use when asked to format, render or export a resume as a PDF.
---

# Resume format

Renders a resume Markdown file into the user's approved PDF layout (approved 2026-12-03). Content comes only from the Markdown file. This skill never writes or rewords resume content; the generic-resume skill and the overrides file own the words.

## Inputs

- The resume Markdown in the Resume Builder project, read with the Projects tool. Default: `claude/resume-generic.md`. If the user names a targeted resume (another `claude/resume-*.md` file in the resume-md/1 schema), use that one.
- `claude/resume-overrides.md`, only for its Contact details table (see step 2).

## Process

1. Read the resume Markdown from the project and save it to a local working file, for example `resume.md`. Do not edit its wording.
2. Placeholders: the user never wants template fields in a resume. If the file has any square-bracket value such as `[email]` or `[LinkedIn URL]`, fill it from the Contact details table in `claude/resume-overrides.md`. If a value is not in the table, ask the user, save the answer to that table, then fill it. Write the filled file back to the project so the source stays placeholder-free.
3. Render:
   ```
   python3 <skill folder>/scripts/render_resume.py resume.md "/mnt/user-data/outputs/<First>_<Last>_Resume.pdf"
   ```
   The script stops with a list if any placeholder is left. Add `--include-familiar` only if the user asks to show the "Familiar with" skills line (left out by default, as in the approved layout). It needs Python with `reportlab` and `pyyaml`, and the Carlito font (metric-compatible with Calibri; package `fonts-crosextra-carlito`). If one is missing and cannot be installed, say which one.
4. Check: run `pdfinfo` for the page count (the target is 2 pages; the front matter says `page_target`), and look at each page as an image (`pdftoppm -r 80 -png`, then Read the images). Check that no heading sits alone at a page bottom and nothing overflows. If it runs over 2 pages, do not shrink the type or margins; tell the user which section pushes it over and suggest trimming the Markdown instead.
5. Send the PDF with SendUserFile. In one line, say which Markdown file it came from and anything that differs from the last version.
6. Private backup: offer to add the PDF to the private backup repository, as described in "Settings and private backup" below.

## Settings and private backup

Personal settings live in the project doc `claude/career-evidence-settings.md` (a sample is in the career-evidence repository under `examples/`). Read it at the start if it exists. Two settings matter here:

- **Private backup repository** (`owner/name`): a private GitHub repository that keeps a versioned copy of the project's personal files.
- **Public repository** (`owner/name`, optional): where a public copy of the resume and the skills are published.

If the file is missing or a setting is blank, skip that feature without comment. Never guess a repository name.

After you save project files, and when a private backup repository is set, offer in one line to push a snapshot. If the user agrees:

1. Attach the repository to the session with push access if it is not already attached, then clone it.
2. Check that it is private (for example `gh api repos/OWNER/NAME -q .private` must print `true`). If it is public or the check fails, stop and tell the user: these files hold personal details.
3. Copy each changed project doc into the layout below, replacing the old copy. Leave other files alone.
4. Commit with a message that says what changed, push, and report the commit in one line.

| Project doc | Path in the backup repository |
|---|---|
| `claude/expertise-database.md` | `database/expertise-database.md` |
| `claude/expertise-database-pending.md` | `database/expertise-database-pending.md` |
| `claude/development-plan.md` | `database/development-plan.md` |
| `claude/resume-generic.md` and other `claude/resume-*.md` | `resume/` (same file name) |
| `claude/resume-overrides.md` | `resume/resume-overrides.md` |
| formatted PDFs | `resume/` (same file name) |
| `claude/linkedin-profile.md` | `profile/linkedin-profile.md` |
| `claude/career-evidence-settings.md` | `settings.md` |

Never push these files, or anything with contact details, to the public repository.

## The layout (what the script does)

Keep this design. Change it only when the user asks, and then change the script, not a one-off copy.

- US Letter, margins 0.85 in left and right, 0.7 in top, 0.75 in bottom. Font Carlito throughout.
- Header: name with credentials in 24 pt bold navy (#1F3A68); headline in 12 pt with " | " separators; contact line in 9 pt grey with " · " separators, in the front matter's order. LinkedIn and GitHub are clickable and shown without "https://www." or a trailing slash.
- Section headings: 11.5 pt bold navy capitals with a thin navy rule underneath. Order: Summary, Core Skills, Experience, Earlier Experience, Education and Credentials (Education, Credentials and Languages merged), Projects.
- Body 10 pt. Core Skills lines indented, with the group label in bold.
- Each job: bold "Employer — Title" on the left (a note such as "formerly prairieFyre" in parentheses after the employer), grey dates on the right as "Apr 2016 – Nov 2026". A multi-role job shows its roles in one grey italic line. Theme sub-headings are grey italic. Bullets are small round bullets with a hanging indent.
- Earlier Experience: "**Title**, Employer (Jan – Nov 2006): description".
- Credentials: "P.Eng., Professional Engineers Ontario"; a field whose value is a list gets a colon ("Security clearances (previously held): ...").
- Projects: "**Name:** description", with " - " in a name shown as an en dash.
- Straight apostrophes become typographic ones. Pages 2 and later carry a small grey footer at the bottom right: "Name — page N".
- Short jobs (3 bullets or fewer) stay together on one page; longer jobs keep their heading with their first lines.

## Rules

- Never add, drop or reword content to make it fit or look better. Content changes go through the user, the overrides file and the generic-resume skill.
- Never leave a placeholder in a resume, and never print a bracketed field.
- The public GitHub copy of the resume is not rendered with this skill unless the user asks; if they do, its contact block shows only what the overrides allow for public copies.
