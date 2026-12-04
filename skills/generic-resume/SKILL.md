---
name: "generic-resume"
description: "Build the user's generic (untargeted) master resume from the expertise database as a schema-structured Markdown file a formatting skill can render, with claims traced to entry IDs."
---

# Generic resume

Produces the user's general-purpose resume in two lengths: a short version that fills exactly two pages, and a long version of up to four pages (the rules doc, sections 3 and 6, and the overrides' "Generic resume lengths" Choice). It is the version sent when there is no specific posting, and the baseline that tailored resumes are cut from. Build both unless the user asks for one. Output is content only, in the resume-md/1 schema, with no visual design. The resume-format skill turns it into the finished document, so the file must carry everything that skill needs and nothing it has to guess.

## Shared rules: read first

Read the project doc `claude/resume-rules.md` with the Projects tool at the start of every run, and follow it. It holds the evidence rules, the non-negotiable rules, content conventions, bullet and style rules, section shapes and budget, the checks before saving, the resume-md/1 schema, trace files, edits after a run, and the private backup. This SKILL.md only adds what is specific to the generic resume. If the doc is missing, stop and tell the user: do not write a resume from memory of the rules.

## Inputs

- `claude/resume-rules.md` (above).
- `claude/expertise-database.md`: the only evidence. Read in full every run. It changes often.
- `claude/resume-overrides.md`: read every run if it exists. Contact details fill the header. Kept lines are used exactly as written, in their section, if their entry IDs still support them (if not, leave them out and flag them in open items). Avoid lists banned wording. Choices records decisions already made (headline, clearances, graduation year, experience layout). Personal details are deliberately not in the database. If a contact value is missing, ask, save it to the table, then use it.
- `claude/development-plan.md` is NOT evidence (see the rules doc).
- `claude/career-evidence-settings.md`: for the backup.

## Selecting entries

With no posting to match, choose entries that best show the user's overall profile. Score each candidate informally on:

- recency (last 5 years weigh most);
- involvement 4-5, technical owner, independent or directing others;
- outcome strength: delivered to customers, a measured figure, or adoption of the user's solution;
- theme coverage: the set as a whole shows platform and infrastructure work, hands-on development, troubleshooting and performance, and leadership, without three bullets saying the same thing.

Merge closely related entries into one bullet only when the merged bullet still fits the bullet limits (for example a parent epic and its children), citing all IDs. Otherwise split them into short bullets, or keep the stronger entry and drop the other. Prefer entries whose `gaps_or_notes` say the user wants them highlighted. Respect "keep light" notes with a short clause at most.

For the most recent role, cover breadth across the whole tenure, weighted to the last 3 years.

Headline: derive from the strongest recent evidence and offer 2-3 options, unless Choices already records one. Core Skills: most recent and most used first, picked from the skills index weighted by last-used year and number of entries. Education: ask whether to show graduation years unless Choices records it, defaulting to hidden. Clearances: ask before including them unless Choices records it.

## Process

1. Read the rules doc, the database (note its "Last updated" date), the overrides and the settings.
2. Ask in one short message only for what is missing and blocking, and only for choices the overrides do not record: headline, clearance status, graduation year. If the user is not around, pick the best headline, omit clearances and the year, and list them as open items.
3. Shortlist entries per job with the scoring above. Place every Kept line first, then draft the remaining summary, skills and bullets around them within the budget. Kept lines count toward the budget and are not reworded, but still get the evidence check.
4. Run the rules doc's checks before saving (section 7). Short version: render it and add evidence-backed bullets until page 2 is at least about 85% full, or trim the oldest and weakest bullets until it is exactly two pages. Long version: four pages at most, with about half a page or more kept free for projects and volunteer work. Never pad, and never widen spacing or enlarge type to fill a page.
5. Include every section the overrides' Choices require in every resume (for example Volunteer Experience).
6. Write the output files, check each resume against the schema, save them to the project with the Projects tool, then present them in the chat with the selection notes and open items. If a PDF of an earlier version exists, say that it is now out of date and offer to re-render it.
7. Offer the private backup, as the rules doc describes (section 12). Offer next steps: revise wording, or run the resume-format skill.

## Output

Four project docs, replaced on each run:

- `claude/resume-generic.md` (short, `length: short`, `page_target: 2`) and `claude/resume-generic-long.md` (long, `length: long`, `page_target: 4`): the resume only, in resume-md/1 with `variant: generic` and no `target_id`. Nothing else goes in these files, so a formatter can render all of them.
- `claude/resume-generic-trace.md` and `claude/resume-generic-long-trace.md`: the trace sections from the rules doc (section 10).