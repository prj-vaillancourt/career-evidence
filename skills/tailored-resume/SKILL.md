---
name: "tailored-resume"
description: "Build a resume tailored to one job posting (link, or pasted text, image, flyer or PDF), or biased toward a company with no posting, from the expertise database. Not for cover letters."
---

# Tailored resume

Produces a version of the user's resume aimed at one target. Same evidence, rules and schema as the generic resume. What changes is which entries are chosen, their order, and the wording of the headline, summary and skills.

| Mode | Input | `variant` |
|---|---|---|
| Link | A URL to a posting | `tailored` |
| Pasted | Posting text, screenshot, photo of a flyer or brochure, PDF or Word file | `tailored` |
| Company | A company name, often with a recruiter's message, and no posting | `biased` |

A tailored resume answers a posting. A biased resume is a best guess about a company, so it leans toward the company's signals without dropping the user's general profile.

Out of scope: cover letters (a later skill) and formatting (the resume-format skill renders the output). The target brief saved here is meant to be reused by the cover letter skill.

## Shared rules: read first

Read the project doc `claude/resume-rules.md` with the Projects tool at the start of every run, and follow it. It holds the evidence rules, bullet and style rules, section budgets, the checks before saving, the resume-md/1 schema, target IDs and the applications index, trace files, edits after a run, and the private backup. This SKILL.md only adds what is specific to tailoring. If the doc is missing, stop and tell the user: do not write a resume from memory of the rules.

## Inputs

- `claude/resume-rules.md` (above).
- `claude/expertise-database.md`: the only evidence. Read in full every run.
- `claude/resume-overrides.md`: see "Using the overrides" below.
- `claude/applications-index.md`: to pick a target ID and spot reruns. Create it from the rules doc's template if missing.
- `claude/resume-generic.md` and its trace, if present: the baseline. Reuse its bullets where they fit, after the rules doc's evidence check, so the tailored copy stays consistent with what the user approved.
- `claude/career-evidence-settings.md`: for the backup.
- The target, gathered as in Mode 1, 2 or 3 below.

## Using the overrides

- Contact details, Avoid, and every Choice not marked "(generic resume)": always apply.
- Choices marked "(generic resume)": a starting point. Tailor from there. When a Choice names an option for a kind of target (for example a headline that "suits targeted storage-platform applications"), use that option when the target matches.
- Kept lines in Experience: used exactly as written whenever their entry is selected.
- Kept lines in Summary, Headline and Core Skills: start from them and change only what the target calls for.
- Target overrides in an existing brief for this target: always apply on a rerun.

## Tailoring rules

On top of the rules doc, which tailoring never relaxes:

- Never add a skill, tool, domain or title because the target asks for it. Only select, reorder and reword what the database supports.
- Use the target's words when the database supports the same thing: "CI/CD" for GitHub Actions and Jenkins work, "infrastructure as code" for OpenTofu and Crossplane work. Pair the target's term with the real tool when both help ("CI/CD with GitHub Actions"). If the match is a stretch, do not use the term. Report it as a gap.
- The headline may echo the target's role name only when the evidence supports that level and kind of role. Otherwise use the nearest true description.
- Echo the target's technical and role terms, never its marketing phrases.
- A requirement the user does not meet is reported to the user as a gap, never hidden behind vague wording.

## Mode 1: posting from a link

1. Fetch the page with WebFetch. Ask for: job title, company, requisition or job ID, location and work model, seniority, required qualifications, preferred qualifications, responsibilities, tech stack named anywhere, posting and closing dates, and the full posting text (for the private snapshot).
2. Many job boards (LinkedIn, Workday, Greenhouse, Lever, iCIMS, Taleo) need JavaScript or a sign-in, so WebFetch may return a shell or an error. Then try the company's own careers page for the same posting, then a browser if one is available in the session, and otherwise ask the user to paste the text or a screenshot and continue in Mode 2.
3. If the posting is closed or expired, tell the user before doing more work and ask whether to continue.
4. Run "Company context" below, lightly (2-4 searches), unless the user says to skip it.

## Mode 2: pasted posting

1. Read what the user gave. Read text from images directly. Extract text from a PDF or Word file (the file-reading or pdf-reading skill helps if the content is not already in context). Note whether the original file is on disk, for the snapshot.
2. Pull out the same fields as Mode 1. Flyers and brochures are often thin: a role family, several roles, few requirements. Note what is missing.
3. If the title, company or posting ID cannot be read with confidence (a blurry photo, a cropped flyer), state your reading and ask the user to confirm before building.
4. If the material names several roles, ask which one, or offer one resume per role (each its own target).
5. If there are fewer than about 4 concrete requirements, say so and offer Mode 3 research on the company to fill out the picture. The variant stays `tailored` if a real role is named.
6. Run "Company context" below, lightly, unless the user says to skip it.

## Mode 3: company (biased resume)

For when someone reaches out about a company with no specific posting, or the user wants a resume pointed at a company in general.

1. Gather what the user has: company name, the recruiter's or contact's message (pasted, or from Gmail if the user points to it and a Gmail connector is available), any role hint ("a senior backend role", "our platform team").
2. Research the company's public footprint as thoroughly as the sources allow, with WebSearch and WebFetch, running independent searches together. Cover where they exist:
   - the company website: about, products, industries served, values or culture pages;
   - the careers page and every current opening there and on public job boards. Open postings are the best signal of what they hire for and the stack they use, even for roles the user would not apply to;
   - engineering blog, tech talks, conference talks, podcasts;
   - public code: GitHub or GitLab organization, open-source projects they maintain or sponsor, their languages;
   - product and API documentation (stack, deployment model, cloud or on-premises);
   - news and press releases from the last 12-18 months (funding, acquisitions, launches, expansion, layoffs);
   - size, headquarters and offices, remote policy;
   - security, compliance or government work they advertise (relevant to the user's clearances);
   - their LinkedIn company page, if readable without signing in.
3. Do not try sources that need a sign-in the session lacks, and do not research individual employees beyond the contact's public professional role.
4. Record every signal with its source URL and confidence:
   - strong: stated by the company in several places, or in a current posting;
   - medium: stated once, or inferred from code or docs;
   - weak: older than about 2 years, from a third party, or inferred from a single hint.
5. Build a likely target: the role or role family the user would most likely be considered for, the recurring stack and practices, the domain, and values the evidence could speak to. Weight signals around any role or team the outreach names.
6. Bias gently. Weight selection toward strong and medium signals, but keep the overall profile visible since the real role is unknown: at least one bullet each for platform work, hands-on development, troubleshooting and performance, and leadership, where the database has them.
7. If research finds a current posting that matches the outreach, tell the user and offer to switch to Mode 1 for it. A real posting beats a guess.

## Company context (Modes 1 and 2)

A quick look at the company behind a posting: what it builds, its stack beyond the posting, size and domain. Use it only to break ties between equally relevant entries and to choose words. The posting's own requirements come first.

## Relevance mapping

Do this before writing anything, in every mode.

1. List the target's requirements: must-have (required, "you have"), nice-to-have (preferred, "bonus", "asset") and responsibilities. In company mode, the strong and medium signals.
2. Map each to database entries and skills index items, and rate the match:
   - strong: an entry with involvement 3-5 shows the user doing this, recently (last 5-7 years) or often;
   - partial: older, lower involvement, an adjacent technology, or a contributor role;
   - familiarity only: marked (familiarity), so it can go in "Familiar with" and nowhere else;
   - none: no entry supports it.
3. Score candidate entries, in this order: must-haves or strong signals covered and how well; recency; involvement 4-5, technical owner or directing others; outcome strength (shipped to customers, a measured figure, adoption). Entries whose `gaps_or_notes` ask to be highlighted get a small boost. "Keep light" notes still limit an entry to a short clause.
4. Summarize the fit for the user: must-haves met strongly, partly, not at all. Do not inflate it. A weak fit is worth knowing before applying.
5. If several must-haves have no support, say so plainly before building and ask whether to go ahead.

## Where tailoring shows

Section shapes and budgets come from the rules doc. Within them:

- Headline: role plus 2-3 themes from the target's top requirements that the evidence supports. Offer 2-3 options.
- Summary: same shape as the rules doc, with themes and the distinguishing trait chosen for the target. Never name the target company (that belongs in a cover letter).
- Core Skills: groups and skills the target asks for first, in the target's names where they mean the same thing. Drop skills that only crowd the list for this target.
- Experience: keep the layout from Choices. Include every entry relevant to the target, and put the most relevant bullets first within each employer. Theme sub-headings for a long tenure may be renamed or reordered to fit the target, as long as each still describes its bullets truthfully.
- Credentials, Projects, Languages: include when relevant. Sections the overrides' Choices require in every resume (for example Volunteer Experience) are always included. If the target mentions clearance or government work, ask the user whether any clearance status has changed.
- Locale: from Choices. If the posting is in another country, ask once whether to use that country's conventions and record the answer in the brief.
- Length: follows relevance, 2 to 4 pages (rules doc, sections 3 and 6). Never cut relevant evidence to save space. Cut only lines that are not relevant to the target, or that repeat a point another bullet makes, and never add irrelevant lines to fill a page.

## Process

1. Read the rules doc, database (note its "Last updated" date), overrides, applications index, settings, and the generic resume and trace if present.
2. Identify the mode. If unclear, ask in one line.
3. Gather the target (Mode 1, 2 or 3) and pick its target ID by the rules doc. If the ID is in the index for the same posting, this is a rerun: read the existing brief, check whether the posting changed or closed, and keep its Target overrides.
4. Relevance mapping. Send the user, in one short message: the target ID, the target as understood (title, company, location and work model, seniority), the fit summary, the main gaps and 2-3 headline options. Ask only what blocks the build. If the user is not around, take the best headline, state it, and carry on.
5. Shortlist entries per job by relevance score. Place Experience kept lines for selected entries first. Reuse generic bullets that fit. Draft the rest.
6. Run the rules doc's checks before saving (evidence, word counts, style, schema). In the evidence check, also confirm no term borrowed from the target goes beyond its entries.
7. Coverage check: each must-have or strong signal with a strong or partial match shows in at least one place, ideally a bullet, not only Core Skills. Fix gaps the budget allows. List the rest in open items.
8. Save to the project with the Projects tool: the resume, its trace, the target brief, and the updated applications index row (status draft).
9. Push to the private backup automatically, as the rules doc describes, including the posting snapshot.
10. Present the resume in the chat with the fit summary, selection notes and open items. Offer next steps: revise wording, or run the resume-format skill on this file.

## Output

For target ID `<id>`, three project docs, replaced on each rerun:

- `claude/resume-<id>.md`: the resume only, in resume-md/1, with `variant` (`tailored` or `biased`) and `target_id: <id>` in the front matter.
- `claude/resume-<id>-trace.md`: the trace sections from the rules doc, plus a relevance map (each requirement or signal, its type, match rating and supporting entry IDs) and, in the evidence trace, the requirement each line answers. Mark reused generic lines "from generic".
- `claude/target-<id>.md`: the target brief, below.

Plus the applications index row, and the posting snapshot in the private backup only.

### Target brief

- Target ID, mode, date gathered, source (URL, "pasted text", "image", "PDF" or "company research").
- Company, role (or likely role), posting ID, location and work model, seniority, posting and closing dates when known.
- Requirements as extracted short points: must-have, nice-to-have, responsibilities. The full text lives in the snapshot, not here.
- Company context: a few lines on what it builds, its stack, size and domain, each with a source URL.
- Company mode: the signal table (signal, source URL, confidence), the likely target, and the outreach message summarized with its date.
- Fit summary and main gaps, as shown to the user.
- Target overrides: per-target wording and choices (starts empty).