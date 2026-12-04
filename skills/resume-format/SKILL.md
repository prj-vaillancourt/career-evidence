---
name: resume-format
description: Turn the user's unformatted resume Markdown (resume-md/1, such as claude/resume-generic.md) into their approved PDF layout (2 to 4 pages, per the resume's page_target). Use when asked to format, render or export a resume as a PDF.
---

# Resume format

Renders a resume Markdown file into the user's approved PDF layout (approved 2026-12-03). The page count comes from the resume's `page_target`: exactly 2 for the short generic resume, up to 4 for the long generic and tailored resumes. Content comes only from the Markdown file. This skill never writes or rewords resume content; the generic-resume skill and the overrides file own the words.

## Inputs

- The resume Markdown in the user's Claude project, read with the Projects tool. Default: `claude/resume-generic.md`. If the user names a tailored or biased resume (`claude/resume-<target-id>.md`, or the company or role it was written for, looked up in `claude/applications-index.md`), use that one.
- `claude/resume-rules.md`, for the private backup layout (section 12) and the applications index (section 9).
- `claude/resume-overrides.md`, only for its Contact details table (see step 2).

## Process

1. Read the resume Markdown from the project and save it to a local working file, for example `resume.md`. Do not edit its wording.
2. Placeholders: the user never wants template fields in a resume. If the file has any square-bracket value such as `[email]` or `[LinkedIn URL]`, fill it from the Contact details table in `claude/resume-overrides.md`. If a value is not in the table, ask the user, save the answer to that table, then fill it. Write the filled file back to the project so the source stays placeholder-free.
3. Render:
   ```
   python3 <skill folder>/scripts/render_resume.py resume.md "/mnt/user-data/outputs/<file name>.pdf"
   ```
   File name (the "PDF file names" Choice in the overrides wins if it differs): name first, then document type, then the target. Generic resume: `<First>_<Last>_Resume.pdf`. Tailored or biased resume (front matter has a `target_id`): `<First>_<Last>_Resume_<Company>_<Posting ID>.pdf`, for example `Alex_Example_Resume_Acme_R12345.pdf`, taking the company and posting ID from the applications index row, with words joined by underscores. Use the role title when the posting has no ID, and the company alone for a biased resume. A cover letter for the same target follows the same pattern with `Cover_Letter` in place of `Resume`. The name tells the recruiter which competition the file belongs to and keeps files from different applications apart.
   The script stops with a list if any placeholder is left. Add `--include-familiar` only if the user asks to show the "Familiar with" skills line (left out by default, as in the approved layout). It needs Python with `reportlab` and `pyyaml`, and the Carlito font (metric-compatible with Calibri; package `fonts-crosextra-carlito`). If one is missing and cannot be installed, say which one.
4. Check: run `pdfinfo` for the page count (the front matter's `page_target` is the most pages allowed: 2 for the short generic resume, up to 4 for the long generic and for tailored or biased resumes, per `claude/resume-rules.md` section 6), and look at each page as an image (`pdftoppm -r 80 -png`, then Read the images). Check that no heading sits alone at a page bottom and nothing overflows. If it runs over `page_target`, or a short generic resume does not fill two pages, do not shrink the type or margins; tell the user which section pushes it over and suggest trimming the Markdown instead.
5. Send the PDF with SendUserFile, under the file name from step 3. In one line, say which Markdown file it came from and anything that differs from the last version.
6. If the front matter has a `target_id`, set that row's Status to "formatted" and its Updated date in `claude/applications-index.md`, and save it to the project.
7. Private backup, as described in "Settings and private backup" below. For a resume with a `target_id`, push automatically: the PDF goes to `applications/<target-id>/` and the index to `applications/README.md`. For the generic resume, offer in one line.

## Settings and private backup

Personal settings live in the project doc `claude/career-evidence-settings.md` (a sample is in the career-evidence repository under `examples/`). Read it at the start if it exists. The setting that matters here:

- **Private backup repository** (`owner/name`): a private GitHub repository that keeps a versioned copy of the project's personal files.

If the file is missing or the setting is blank, skip the backup without comment. Never guess a repository name.

After you save project files, and when a private backup repository is set, offer in one line to push a snapshot. If the user agrees:

1. Attach the repository to the session with push access if it is not already attached, then clone it.
2. Check that it is private (for example `gh api repos/OWNER/NAME -q .private` must print `true`). If it is public or the check fails, stop and tell the user: these files hold personal details.
3. Copy each changed file to its path in the layout table in `claude/resume-rules.md` (section 12), replacing the old copy. Leave other files alone.
4. Commit with a message that says what changed (for a tailored or biased resume, start with its target ID), push, and report the commit in one line.

Never push these files, or anything personal, to a public repository. Personal files, including every resume version, belong only in the private backup.

## The layout (what the script does)

Keep this design. Change it only when the user asks, and then change the script, not a one-off copy.

- US Letter, margins 0.85 in left and right, 0.7 in top, 0.75 in bottom. Font Carlito throughout.
- Header: name with credentials in 24 pt bold navy (#1F3A68); headline in 12 pt with " | " separators; contact line in 9 pt grey with " · " separators, in the front matter's order. LinkedIn and GitHub are clickable and shown without "https://www." or a trailing slash.
- Section headings: 11.5 pt bold navy capitals with a thin navy rule underneath. Order: Summary, Core Skills, Experience, Earlier Experience, Education and Credentials (Education, Credentials and Languages merged), Projects.
- Body 10 pt. Core Skills lines indented, with the group label in bold.
- Each job: bold "Employer — Title" on the left (a note such as "formerly Example Corp" in parentheses after the employer), grey dates on the right as "Apr 2016 – Nov 2026". A multi-role job shows its roles in one grey italic line. Theme sub-headings are grey italic. Bullets are small round bullets with a hanging indent.
- Earlier Experience: "**Title**, Employer (Jan – Nov 2006): description".
- Credentials: "P.Eng., Professional Engineers Ontario"; a field whose value is a list gets a colon ("Security clearances (previously held): ...").
- Projects: "**Name:** description", with " - " in a name shown as an en dash.
- Straight apostrophes become typographic ones. Pages 2 and later carry a small grey footer at the bottom right: "Name — page N".
- Short jobs (3 bullets or fewer) stay together on one page; longer jobs keep their heading with their first lines.
- Section headings (with their rule) and theme sub-headings are kept with the line that follows, so none sits alone at a page bottom (added 2026-12-04 after "Earlier Experience" was left alone at the bottom of a page).

## Rules

- Never add, drop or reword content to make it fit or look better. Content changes go through the user, the overrides file and the generic-resume skill.
- Never leave a placeholder in a resume, and never print a bracketed field.
- Resumes and PDFs are personal. Save them to the project and, if set, the private backup. Never to a public repository.