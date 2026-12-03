---
name: "generic-resume"
description: "Build the user's generic (untargeted) master resume from the expertise database as a schema-structured Markdown file a formatting skill can render, with claims traced to entry IDs."
---

# Generic resume

Produces the user's general-purpose resume: the version sent when there is no specific posting, and the baseline that targeted resumes are cut from. Output is content only: a Markdown file that follows the schema in "Output" below, with no visual design. A separate formatting skill turns it into the finished document, so the file must carry everything that skill needs and nothing it has to guess.

## Inputs

- `claude/expertise-database.md` in the user's Claude project: the only source of evidence. Read it in full with the Projects tool every run; it changes often.
- `claude/resume-overrides.md` in the same project: the user's hand edits and standing choices. Read it every run if it exists. It has four tables: Contact details (the user's name and contact information; fill the resume header from it), Kept lines (use each line exactly as written, in its section, if its entry IDs still support it; if not, do not use it and flag it in the open items), Avoid (words or phrasings never to use) and Choices (decisions already made, such as headline, clearances, graduation year and what the public copy shows). Overrides govern wording and choices only. They never add a claim the database does not support.
- `claude/development-plan.md` is NOT evidence. Never use it for claims (gaps and goals are not experience).
- Personal details (name, email, phone, city, LinkedIn, GitHub) are deliberately not stored in the database. They live in the Contact details table of `claude/resume-overrides.md`, which stays in the private project. Fill the header from that table. Never output square-bracket placeholders such as `[email]`. If a value is missing from the table, ask the user for it, save it to the table, then use it. Public copies show only the contact fields the Choices table allows.

## Non-negotiable rules

Obey section 1 of the database ("Rules for the resume agent") in full. The ones most often broken when writing bullets:

- Every bullet traces to one or more entry IDs. No claim without an entry.
- Claim only what `what_i_did`, `how` or `technical_depth` says. Do not move claims between entries, and do not carry job-level notes into individual claims.
- Match verbs to the ratings. Involvement 1-2 / contributor: "contributed to", "helped", "worked on". Involvement 4-5 / technical owner: "designed", "built", "led", "owned". Directing others: "led", "managed". Never write "owned" or "led" for a contributor entry.
- No proficiency words ("expert", "advanced", "deep expertise", "mastery"): expertise is not assessed.
- Skills marked (familiarity) go only in a "Familiar with" line, never in bullets or core skills.
- Rejected, cancelled, shelved or replaced work is never shown as adopted. It may appear only framed honestly (an evaluation, a proposal, a recommendation backed by research).
- Numbers: use only those in `scale_and_outcome` and keep their marker. (estimate) or "recalled" figures get "about" or "over"; (measured) can be stated plainly. Never invent metrics, percentages or user counts. A bullet without a number is fine; a fake number is not.
- No public cloud claims (AWS, GCP, Azure). S3 and STS were compatible APIs on self-hosted infrastructure; write "S3-compatible" and "on-premises".
- Confidentiality: no customer names, sites, internal code names or classified detail. Employers and public products (Hullo, Zip.ca) may be named.
- Status matters: describe prototypes, lab work, evaluations and internal demos as what they were (from each entry's `usage` and `status`). Never say they shipped or reached production.

## Content decisions (researched December 2026)

- Reverse-chronological. No functional or skills-only layout.
- Two pages maximum for experienced candidates, one page for early-career ones. Page 1 must carry the header, summary, skills and the most recent role.
- Follow the conventions of the country the user applies in, set by `locale` in the front matter. If unknown, ask once and record it under Choices in the overrides. Canada (en-CA): no photo, age, date of birth, marital status or SIN; Canadian spelling (behaviour, centre, licence); list the official languages spoken. United States (en-US): no photo, age or date of birth; US spelling.
- Detail fades with age: full bullets for roughly the last 15 years, one line per role before that, co-op terms covered by the degree line. Going far back invites age bias and adds little.
- Bullet pattern: strong past-tense verb + what was built or fixed + result or scope, with one or two key technologies. Put technology names inside bullets too, not only in the skills list, because ATS and readers both look for them in context.

## Short, punchy bullets

The reader skims each bullet in a few seconds. Write for that.

- Aim for 15-18 words per bullet, one printed line. Go up to 25 words only when cutting would lose real evidence or impact. Never exceed 25.
- One point per bullet. When an entry has two strong points, write two short bullets rather than one long one.
- Lead with the verb and the result. Do not bury the outcome in a trailing clause.
- At most 2 technology names per bullet. The rest belong in Core Skills. No parenthetical tool lists.
- Cut filler: "in order to", "including", "various", "responsible for", "helped to", "was able to", and context the sub-heading already gives.
- Drop the how unless the how is the achievement.

Example, too long (44 words): "Designed and prototyped self-service S3-compatible bucket provisioning for multitenant Kubernetes applications on Ceph, using Crossplane with the OpenTofu provider, Keycloak OIDC trust and STS AssumeRoleWithWebIdentity; the prototype provisioned each bucket in 2 minutes and was demoed at an internal milestone before hand-off for adoption."
Better, as two bullets (13 and 14 words):
- "Designed self-service S3-compatible bucket provisioning for Kubernetes on Ceph, using Crossplane and OIDC."
- "Prototype provisioned each bucket in 2 minutes and was demoed at an internal milestone."

## Plain English, no AI style

Write the way a clear human engineer writes, in short everyday words.

- No em dashes or en dashes as punctuation. Hyphens inside words (S3-compatible, on-premises) and date ranges are fine.
- No semicolons. Use two sentences or two bullets instead.
- No colons inside sentences. Colons are allowed only where the schema needs them (the "Group name:" lines in Core Skills and the "- key: value" lines).
- Strong resume words (leveraged, spearheaded, streamlined, orchestrated, robust, seamless and similar) are allowed in moderation, as the user prefers: each word at most once, and no more than 3 of them in the whole resume. Simple verbs (built, designed, fixed, made, led, wrote, cut, moved, found, ran) stay the default.
- Such words must still match the evidence. Spearheaded and orchestrated mean leading, so use them only for involvement 4-5 or directing others. Robust and seamless are claims about quality, so use them only when the entry backs them (for example "very few issues in the field").
- Never use words that read as AI filler and add nothing on a resume: delve, showcasing, synergy, holistic, pivotal, tapestry, testament, landscape, realm.
- No rule-of-three padding ("fast, reliable and scalable") unless all three are backed by entries.
- Past tense for past roles. Present tense only for a current role (dates ending in `present`).
- Content only: no tables, columns, icons, skill bars or graphics in the resume content (they break ATS parsing). Visual design belongs to the formatting skill.

## Structure and budget

Target about 550-750 words of resume text. Shorter is better when nothing of substance is lost.

1. **Header** (front matter): name, credentials (such as a professional licence) if any, and contact details from the overrides Contact details table.
2. **Headline** (front matter): one line, role plus 2-3 themes, e.g. "Senior Software Developer | Kubernetes and Storage Platforms | Performance and Troubleshooting". Derive from the strongest recent evidence; offer the user 2-3 options.
3. **Summary**: 2-3 short sentences, 45 words maximum, each sentence 18 words or fewer. A summary, not an essay. Open with identity and years (count from the start of the first professional job in the database), then the dominant recent themes, then one line combining leadership (if management or team lead experience exists) with one distinguishing trait backed by entries (for example measured performance work or customer-site troubleshooting). No tool lists (Core Skills holds those) and no project descriptions (bullets hold those). No cliches ("results-driven", "passionate", "team player").
   Example shape (37 words): "Senior developer and P.Eng. with over 20 years of experience. Recent focus is on-premises Kubernetes and Ceph storage platforms and their automation. Former development manager with a record of measured performance gains and hard customer-site fixes." Back every phrase with entries.
4. **Core Skills**: 4-6 grouped lines, about 25-35 skills total, most recent and most used first. Suggested groups: Languages; Cloud-native and infrastructure; Storage; Observability and security; Practices; Leadership. Pick from the skills index weighted by last-used year and number of entries. Add a final "Familiar with" line only if it helps.
5. **Experience**: one block per employer, newest first, taken from the database's job index.
   - Most recent role: 7-10 short bullets. A long tenure under one title may group its bullets under 2-3 short theme sub-headings without dates. Cover breadth across the tenure, weighted to the last 3 years.
   - Other roles within roughly the last 15 years: 2-6 short bullets each, fewer the older the role.
   - An employer where the user held several titles uses `roles` (each title with its dates) instead of `title`, with 4-6 bullets across the roles. A renamed or acquired employer gets a short `note`, for example "formerly X".
6. **Earlier Experience**: one line each for roles older than roughly 15 years. No bullets. Co-op terms and internships are covered by the degree line unless they are the user's only experience.
7. **Education**: the degrees in the database. Ask whether to show graduation years; default to omitting them.
8. **Credentials**: professional licences and certifications from the database, only those currently held (show a licence only while it is valid). Security clearances: ask the user before including them. If their current status is unconfirmed, list them as "Security clearances (previously held)", which stays true either way, and keep the status question in the open items.
9. **Languages**: spoken languages from the database.
10. **Projects** (optional, 1-3 lines): only side projects with recorded facts in the database. Keep claims to what the database states, including whether a project is still live.

Do not use behavioural-only entries on the resume. These are entries about conduct rather than work, such as a conflict, a termination or an abusive customer message, usually with involvement "not applicable" or notes that reserve them for interviews. They are interview stories.

## Selecting entries for a generic resume

With no posting to match, choose entries that best show the user's overall profile. Score each candidate entry informally on:

- recency (last 5 years weigh most);
- involvement 4-5, technical owner, independent or directing others;
- outcome strength: delivered to customers, a measured figure, or adoption of the user's solution;
- theme coverage: the set as a whole should show platform and infrastructure work, hands-on development, troubleshooting and performance, and leadership, without three bullets saying the same thing.

Merge closely related entries into one bullet only when the merged bullet still fits the bullet limits (for example a parent epic and its children), citing all IDs. Otherwise split them into short bullets, or keep the stronger entry and drop the other. Prefer entries whose `gaps_or_notes` say the user wants them highlighted. Respect notes that say "keep light" by giving them a short clause at most.

## Process

1. Read the database. Note its "Last updated" date.
2. Ask in one short message only for what is missing and blocking, and only for choices that `claude/resume-overrides.md` does not already record: headline choice, clearance status, whether to show the graduation year. If the user is not around, pick the best headline, omit clearances and the year, and list them as open items.
3. Shortlist entries per job with the scoring above. Place every Kept line from the overrides first, then draft the remaining summary, skills and bullets around them within the budget. Kept lines count toward the budget and are exempt from rewording in steps 5 and 6, but still get the step 4 evidence check.
4. Verify every bullet against its entries, one by one: verbs match the ratings, numbers carry the right qualifier, nothing comes from another entry or from the development plan, no familiarity skill appears, nothing confidential. Fix or drop anything that fails.
5. Count words: the total, the summary, and every bullet one by one. Rewrite or split any bullet over 18 words unless the extra words carry real evidence, and any bullet over 25 words without exception. Then, if over the total budget, trim the oldest and weakest bullets first.
6. Style pass: search the resume text for dashes used as punctuation, semicolons, colons inside sentences and the AI filler words, and fix every hit. Count the strong resume words and cut any repeats or any beyond 3. Reread each bullet as a skimming recruiter would. If its point is not clear from the first six words, rewrite it.
7. Write both output files, check the resume file against the schema (front matter keys present, section names exact, dates in YYYY-MM), save both to the project with the Projects tool, then present the resume in the chat.
8. Public copy (only if the settings name a public repository and it is attached to the session): build `resume/resume.md` from the new resume. Keep the name and contact block from the repo's current file, apply the public-copy rules in the overrides Choices table (no phone, city, email or placeholders; clearances only as the Choices table says), show the user what changed, and commit and push only after the user agrees. The project copy is the master. Never edit the GitHub copy by hand.
9. Private backup: offer a snapshot as described in "Settings and private backup" below.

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

## Edits after a run

When the user asks in chat to change a line, make the change in the project resume, then record it in `claude/resume-overrides.md`: wording goes under Kept lines (with its section and entry IDs), a banned word goes under Avoid, a decision goes under Choices. If the edit changes a fact (a number, a date, a role, what the user did), do not record it as an override. Tell the user it belongs in the expertise database and offer to update the entry there. Note each hand edit in the trace file.

## Output

Two files in the project, both replaced on each run:

- `claude/resume-generic.md`: the resume only, in the schema below. Nothing else goes in this file, so a formatter can render all of it.
- `claude/resume-generic-trace.md`: the evidence trace, open items and selection notes.

### Resume file schema (resume-md/1)

The formatting skill relies on this contract. Keep section names, order and field names exactly as shown. Omit an optional section entirely rather than leaving it empty. The square-bracket values in the template below show where data goes. A saved resume must contain none of them: fill each from the overrides Contact details table, and if the formatter ever finds one, it should flag it. Text in parentheses after a line below is an explanation for you, not output.

```markdown
---
schema: resume-md/1
variant: generic
generated: YYYY-MM-DD
database_updated: YYYY-MM-DD
locale: en-CA
page_target: 2
name: "[Full name]"
credentials: "P.Eng."
headline: "Senior Software Developer | Theme | Theme"
contact:
  location: "[City, ON]"
  email: "[email]"
  phone: "[phone]"
  linkedin: "[LinkedIn URL]"
  github: "[GitHub URL]"
---

## Summary

One paragraph, 2-3 short sentences, 45 words maximum.

## Core Skills

- Group name: skill, skill, skill
- Group name: skill, skill
- Familiar with: skill, skill        (optional, always last)

## Experience

### Employer name

- title: Senior Software Developer
- dates: 2016-04 to 2026-11
- location: [City, ON]               (optional)
- note: formerly prairieFyre          (optional, short)

#### Theme sub-heading               (optional; only to group bullets)

- Bullet.
- Bullet.

### Employer with several roles

- dates: 2011-03 to 2016-03
- note: formerly prairieFyre
- roles:
  - Development Manager | 2015-03 to 2016-03
  - Technical Team Leader | 2012-05 to 2015-02
  - Senior Software Developer | 2011-03 to 2012-04

- Bullet.

## Earlier Experience

- Title | Employer | 2006-01 to 2006-11 | One-line description.

## Education

- B.A.Sc. Software Engineering (Co-operative Program) | University of Ottawa | 2005   (drop the year field when hidden)

## Credentials

- P.Eng. | Professional Engineers Ontario

## Languages

- English, French

## Projects

- Name | One-line description.
```

Schema rules:

- `contact` keys are listed in display order; omit a key the user does not want shown.
- Dates always as `YYYY-MM` (or `YYYY` where only the year is known), ranges as `START to END`; use `present` only for a current role. The formatter chooses how dates are displayed.
- Experience entries newest first. Under each `###`, the block of `- key: value` lines comes first, then a blank line, then any `####` sub-headings and bullets. A single-title job has `title`; a multi-role job has `roles` instead.
- Bullets are single lines starting with "- " and ending with a period.
- Plain Markdown text inside sections: no bold, italics, links, tables, emoji, HTML, comments or entry IDs. Separators inside a line are " | ".

### Trace file

`claude/resume-generic-trace.md` holds:

1. **Evidence trace**: a table mapping the headline, every summary claim and every bullet to entry IDs, with any qualifier used (about, over, measured). Mark lines taken from the overrides file as "kept line (user)".
2. **Open items**: any contact details still missing from the overrides, questions for the user, and strong material left out for lack of evidence (candidates for the grill interview or more database work).
3. **Selection notes**: two or three lines on what was emphasized and what was left out, and why.

In the chat, show the resume content, the selection notes and the open items. Offer next steps: revise wording, or run the formatting skill.