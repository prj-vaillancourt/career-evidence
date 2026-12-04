# Resume rules

Shared rules for every skill that writes or stores resume content: generic-resume, tailored-resume, resume-format and cover-letter (which uses the evidence, style, applications, edits and backup rules). The skills read this doc at the start of every run and follow it. A skill's own SKILL.md adds what is specific to that skill (what to select, which files to write). Where a skill and this doc disagree, this doc wins, and the skill should be fixed.

This doc holds no personal details, so it is safe to copy to a public repository. Personal values (contact details, choices, kept lines) live in `claude/resume-overrides.md`.

Change this doc only when the user asks. Add a line to the change log at the bottom each time.

## 1. Evidence

- `claude/expertise-database.md` is the only source of evidence. Read it in full every run. Obey its section 1 ("Rules for the resume agent") in full.
- `claude/resume-overrides.md` holds the user's contact details, kept lines, banned words and standing choices. Overrides govern wording and choices only. They never add a claim the database does not support.
- `claude/development-plan.md` is NOT evidence. Never use it for claims. Gaps and goals are not experience.
- Earlier resumes (generic or tailored) are not evidence either. Their lines may be reused only after the line is checked again against its entries.

## 2. Non-negotiable rules

- Every bullet traces to one or more entry IDs. No claim without an entry.
- Claim only what `what_i_did`, `how` or `technical_depth` says. Do not move claims between entries, and do not carry job-level notes into individual claims.
- Match verbs to the ratings. Involvement 1-2 / contributor: "contributed to", "helped", "worked on". Involvement 4-5 / technical owner: "designed", "built", "led", "owned". Directing others: "led", "managed". Never "owned" or "led" for a contributor entry.
- No proficiency words ("expert", "advanced", "deep expertise", "mastery"). Expertise is not assessed.
- Skills marked (familiarity) go only in a "Familiar with" line, never in bullets or core skills, whatever a posting asks for.
- Rejected, cancelled, shelved or replaced work is never shown as adopted. It may appear only framed honestly (an evaluation, a proposal, a recommendation backed by research).
- Numbers: only those in `scale_and_outcome`, with their marker. (estimate) or recalled figures get "about" or "over". (measured) can be stated plainly. Never invent metrics, percentages or user counts. A bullet without a number is fine. A fake number is not.
- No cloud provider claims (AWS, GCP, Azure) unless the database records that provider. Self-hosted compatible APIs are written as such ("S3-compatible"), with "on-premises" where it applies.
- Confidentiality: no customer names, sites, internal code names or classified detail. Employers and products released to the public may be named. Never name a past customer, even when it is the company being applied to or its competitor.
- Status matters: prototypes, lab work, evaluations and internal demos are described as what they were (from each entry's `usage` and `status`). Never say they shipped or reached production.
- Behavioural-only entries (conduct rather than work, such as a conflict, a termination or an abusive customer message, usually with involvement "not applicable" or notes reserving them for interviews) are interview stories, never resume lines.
- Never put a job title in Experience that the user did not hold.

## 3. Content conventions (researched December 2026)

- Reverse-chronological. No functional or skills-only layout.
- Length by resume type (decision 2026-12-04, after a recruiter in the field advised that 1.5 pages undersells a senior candidate and 3 to 4 pages is normal there):
  - Tailored and biased resumes: length follows relevance ("don't skimp on relevant info for length constraints"). Include every entry that is relevant to the target, and never drop relevant evidence to save space. Aim for at least two full pages when the relevant evidence supports it, and go up to four pages when it needs them. Leave out what is not relevant, and never add irrelevant lines to fill space.
  - Generic resume, short version: exactly two pages, with page 2 at least about 85% full. Filling the pages comes from more evidence-backed bullets, never from padding, wider spacing or larger type.
  - Generic resume, long version: four pages maximum. It may use every entry that makes a sound resume line. Keep about half a page or more free for Projects and Volunteer Experience as those entries are filled in. If the database cannot fill four pages honestly, a shorter long version is correct.
  - Early-career candidates: one page.
  Page 1 always carries the header, summary, skills and the start of the most recent role.
- Follow the conventions of the country applied in, set by `locale`. If unknown, ask once and record it under Choices in the overrides. Canada (en-CA): no photo, age, date of birth, marital status or SIN; Canadian spelling (behaviour, centre, licence); list the official languages spoken. United States (en-US): no photo, age or date of birth; US spelling.
- Detail fades with age: full bullets for roughly the last 15 years, one line per older role, co-op terms covered by the degree line. Going far back invites age bias and adds little. Exception: the long generic version may give older roles a few short bullets, because breadth is its purpose.
- Bullet pattern: strong past-tense verb + what was built or fixed + result or scope, with one or two key technologies. Name technologies inside bullets too, not only in the skills list, because ATS and readers look for them in context.

## 4. Short, punchy bullets

The reader skims each bullet in a few seconds. Write for that.

- Aim for 15-18 words per bullet, one printed line. Up to 25 only when cutting would lose real evidence or impact. Never over 25.
- Vary the pacing, so the resume does not read as machine-made. Within each role, most bullets sit at 12-18 words, with one or two short ones (8-11 words) where the point is simple, and at most one or two longer ones (19-25 words) where real evidence earns the space. Never pad a bullet to vary the rhythm, and never cut evidence to make one shorter.
- Vary the openings. No two bullets in a row start with the same verb, and no verb opens more than two bullets in one role.
- One point per bullet. When an entry has two strong points, write two short bullets.
- Lead with the verb and the result. Do not bury the outcome in a trailing clause.
- At most 2 technology names per bullet. The rest belong in Core Skills. No parenthetical tool lists.
- Cut filler: "in order to", "including", "various", "responsible for", "helped to", "was able to", and context the sub-heading already gives.
- Drop the how unless the how is the achievement.

Example, too long (44 words): "Designed and prototyped self-service S3-compatible bucket provisioning for multitenant Kubernetes applications on Ceph, using Crossplane with the OpenTofu provider, Keycloak OIDC trust and STS AssumeRoleWithWebIdentity; the prototype provisioned each bucket in 2 minutes and was demoed at an internal milestone before hand-off for adoption."
Better, as two bullets:
- "Designed self-service S3-compatible bucket provisioning for Kubernetes on Ceph, using Crossplane and OIDC."
- "Prototype provisioned each bucket in 2 minutes and was demoed at an internal milestone."

## 5. Plain English, no AI style

- No em dashes or en dashes as punctuation. Hyphens inside words (S3-compatible, on-premises) and date ranges are fine.
- No semicolons. Use two sentences or two bullets.
- No colons inside sentences. Colons only where the schema needs them ("Group name:" lines in Core Skills, "- key: value" lines).
- Strong resume words (leveraged, spearheaded, streamlined, orchestrated, robust, seamless and similar) in moderation: each at most once, no more than 3 in the whole resume. Simple verbs (built, designed, fixed, made, led, wrote, cut, moved, found, ran) stay the default.
- Strong words must match the evidence. Spearheaded and orchestrated mean leading (involvement 4-5 or directing others). Robust and seamless are quality claims, used only when the entry backs them.
- Never: delve, showcasing, synergy, holistic, pivotal, tapestry, testament, landscape, realm.
- No cliches ("results-driven", "passionate", "team player", "fast-paced", "rockstar", "dynamic").
- No rule-of-three padding unless all three are backed by entries.
- Past tense for past roles. Present tense only for a current role (dates ending in `present`).
- Content only: no tables, columns, icons, skill bars or graphics in resume content. Visual design belongs to the resume-format skill.

## 6. Sections and budget

Budget by resume type. Word counts are of resume text (summary, skills and bullets), not front matter or field lines. The page count is the real test: when the resume-format renderer is available, render and check it.

| Type | Pages | Words (about) | Most recent role | Other roles within about 15 years | Roles older than about 15 years |
|---|---|---|---|---|---|
| Tailored or biased | 2 to 4, set by the relevant evidence | about 850 to 1,900 | every relevant entry, under theme sub-headings when there are many | every relevant entry | one line in Earlier Experience, or short bullets when that role is relevant to the target |
| Generic short | exactly 2, page 2 at least about 85% full | 850-950 | 15-22 bullets under 3-4 theme sub-headings | 3-8 bullets | one line in Earlier Experience |
| Generic long | up to 4 (keep about half a page or more free) | up to about 1,900 | as many sound entries as fit, under theme sub-headings | as many sound entries as fit (a multi-role job may group bullets by role) | 3-5 short bullets each, as Experience |

Shorter is better only when nothing of substance is lost. The generic short version must fill its two pages, and a tailored resume never loses relevant evidence to stay short.

1. Header (front matter): name, credentials (such as a professional licence) if any, contact details from the overrides Contact details table.
2. Headline (front matter): one line, role plus 2-3 themes, for example "Senior Software Developer | Kubernetes and Storage Platforms | Performance and Troubleshooting". Offer the user 2-3 options.
3. Summary: 2-3 short sentences, 45 words maximum, each 18 words or fewer. Vary their lengths, for example one short sentence of 8-11 words beside longer ones. Open with identity and years (count from the start of the first professional job in the database), then the dominant themes, then one line combining leadership (if any) with one distinguishing trait backed by entries. No tool lists (Core Skills holds those), no project descriptions (bullets hold those), no cliches, no company name.
   Example shape (37 words): "Senior developer and P.Eng. with over 20 years of experience. Recent focus is on-premises Kubernetes and Ceph storage platforms and their automation. Former development manager with a record of measured performance gains and hard customer-site fixes." Back every phrase with entries.
4. Core Skills: 4-6 grouped lines, about 25-35 skills, most relevant first (the long generic version may add up to 2 more groups after the kept ones). Suggested groups: Languages; Cloud-native and infrastructure; Storage; Observability and security; Practices; Leadership. Optional final "Familiar with" line.
5. Experience: one block per employer, newest first, from the database's job index.
   - Bullet counts per the budget table above.
   - A long tenure under one title may group bullets under short theme sub-headings without dates.
   - Never drop a role within roughly 15 years, because it leaves a hole in the timeline. Shrink it instead.
   - Several titles at one employer: `roles` instead of `title`. A renamed or acquired employer gets a short `note` ("formerly X").
   - The experience layout recorded under Choices in the overrides (which employers get bullets, which are one-line entries) always applies.
6. Earlier Experience: one line per role older than roughly 15 years. No bullets. Co-op terms and internships are covered by the degree line unless they are the user's only experience. Not used in the long generic version, which shows those roles in Experience.
7. Education: degrees from the database. Graduation year per Choices (default hidden).
8. Credentials: licences and certifications currently held (a licence only while valid). Security clearances per Choices. If their status is unconfirmed, list them as "Security clearances (previously held)".
9. Languages: spoken languages from the database.
10. Projects (optional, 1-3 lines in two-page resumes, more in the long generic version): side projects with recorded facts only, including whether a project is still live.
11. Volunteer Experience (optional): one line per volunteer role from the database's VOL entries. Used in the long generic version, and in other resumes when the target values it.

## 7. Checks before saving

Run all three on every resume, in this order.

1. Evidence check, bullet by bullet: verbs match the ratings, numbers carry the right qualifier, nothing from another entry or the development plan, no familiarity skill, nothing confidential, status described truthfully. Fix or drop anything that fails. Kept lines get this check too.
2. Word counts: the total, the summary, and every bullet one by one. Split or rewrite any bullet over 18 words unless the extra words carry real evidence, and any over 25 without exception. Then fit the budget (each skill says what to cut first). For a tailored or biased resume, cut only lines that are not relevant to the target, or that repeat a point another bullet already makes; relevant evidence stays even if the resume grows past two pages. For the generic short version, render it and add evidence-backed bullets until page 2 is at least about 85% full, or trim until it is exactly two pages.
3. Style pass: search for dashes used as punctuation, semicolons, colons inside sentences, AI filler words and cliches. Count strong words and cut repeats or any beyond 3. Reread each bullet as a skimming recruiter would. If its point is not clear from the first six words, rewrite it. Then check pacing role by role. If every bullet in a role falls within a 4-word range, or two bullets in a row open with the same verb, rewrite one or two to fix it while staying inside the word budget. Kept lines (user) are left as they are.

Then check the file against the schema: front matter keys present, section names exact, dates in YYYY-MM, no square-bracket placeholders. When rendering, also check that no sub-heading sits alone at the bottom of a page.

## 8. Resume file schema (resume-md/1)

The resume-format skill relies on this contract. Keep section names, order and field names exactly as shown. Omit an optional section entirely rather than leaving it empty. Square-bracket values show where data goes and must never appear in a saved resume: fill them from the overrides Contact details table, and ask the user for any value missing there. Text in parentheses after a line is an explanation, not output.

```markdown
---
schema: resume-md/1
variant: generic                     (generic, tailored or biased)
length: short                        (generic only: short or long)
target_id: acme-r12345               (tailored and biased only; see section 9)
generated: YYYY-MM-DD
database_updated: YYYY-MM-DD
locale: en-CA
page_target: 2                       (most pages allowed: 2 for the short generic, up to 4 for the long generic and tailored)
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
- note: formerly Example Corp          (optional, short)

#### Theme sub-heading               (optional; only to group bullets)

- Bullet.
- Bullet.

### Employer with several roles

- dates: 2011-03 to 2016-03
- note: formerly Example Corp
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

## Volunteer Experience

- Role | Organization | 2024-07 to 2026-07 | One-line description.
```

Schema rules:

- `contact` keys in display order. Omit a key the user does not want shown.
- `target_id` appears only on tailored and biased resumes. The renderer ignores it. It ties the file to its row in the applications index.
- `length` appears only on generic resumes. The renderer ignores it.
- Dates always `YYYY-MM` (or `YYYY` where only the year is known), ranges `START to END`, `present` only for a current role. The formatter chooses how dates are displayed.
- Experience newest first. Under each `###`, the `- key: value` lines first, then a blank line, then any `####` sub-headings and bullets. Single-title jobs use `title`, multi-role jobs use `roles`.
- Bullets are single lines starting "- " and ending with a period.
- Plain Markdown inside sections: no bold, italics, links, tables, emoji, HTML, comments or entry IDs. Separators inside a line are " | ".

## 9. Applications: identifiers and index

Every tailored or biased resume belongs to one target, named by a target ID.

Target ID, lowercase ASCII letters, digits and hyphens, 60 characters at most:

- Posting with an ID: `<company>-<posting-id>`, for example `acme-r12345`. The posting ID is the employer's requisition or job number as printed in the posting ("Job ID", "Req #", "R-12345"), or failing that the ID in the posting URL (LinkedIn `/jobs/view/<id>`, Greenhouse `gh_jid`, a Workday `_R12345` suffix, a Lever UUID cut to its first 8 characters). Prefer the employer's own number over a job board's.
- Posting without an ID (most flyers): `<company>-<role-title>`, for example `acme-senior-platform-engineer`.
- Company mode (no posting): `<company>-biased-<YYYY-MM>`, for example `acme-biased-2026-12`, because outreach from the same company months apart is a new target.
- `<company>` is a short recognizable name ("acme", not "acme-technologies-inc").
- Before using a new ID, check the index. If the same ID already belongs to a different posting (different URL, requisition or posting date), add `-2`, `-3` and so on. If it is the same posting, it is a rerun: replace that target's files and keep its history in git.

The applications index is the project doc `claude/applications-index.md`. One row per target, newest first:

| Target ID | Created | Updated | Mode | Company | Role | Posting ID | Source | Status |
|---|---|---|---|---|---|---|---|---|

- Mode: link, pasted or company.
- Role: the posting's title, or the likely role in company mode.
- Posting ID: as found, or "none".
- Source: the posting URL, "pasted text", "image", "PDF" or "company research".
- Status: draft (written, not yet formatted), formatted (PDF made), sent, closed or withdrawn. The skills set draft and formatted. The user tells Claude when it was sent or closed, and Claude updates the row.

The skill that creates or changes a target adds or updates its row in the same run.

## 10. Trace files

Each resume has a trace file beside it. Every trace holds at least:

1. Evidence trace: a table mapping the headline, every summary claim and every bullet to entry IDs, with any qualifier used (about, over, measured). Lines from the overrides are marked "kept line (user)".
2. Open items: missing contact details, questions for the user, and strong material left out for lack of evidence (candidates for the grill interview or more database work).
3. Selection notes: two or three lines on what was emphasized and what was left out, and why.
4. Hand edits: a table of edits the user asked for after the run, with the date and where each was recorded.

Skills may add sections (the tailored skill adds a relevance map).

## 11. Edits after a run

When the user asks to change a line, make the change in the resume, then record it:

- wording goes under Kept lines in `claude/resume-overrides.md` (with its section and entry IDs), a banned word under Avoid, a decision under Choices;
- for a tailored or biased resume, ask in one line whether the edit is for this target only or for every resume, unless the user already said. Target-only edits go under "Target overrides" in that target's brief instead;
- for a generic resume, kept lines apply to both the short and the long version unless the line says which one;
- a change of fact (a number, a date, a role, what the user did) is never an override. It belongs in the expertise database. Tell the user and offer to update the entry there.

Note each hand edit in the trace file.

## 12. Private backup

The private backup repository is the "Private backup repository" setting in `claude/career-evidence-settings.md`. If the doc is missing or the setting is blank, skip the backup without comment. Never guess a repository name.

When to push:

- Tailored and biased resumes: push automatically at the end of every run that creates or changes a target (the user asked to keep each one). Report the commit in one line.
- Everything else: after saving project files, offer in one line to push a snapshot, and push if the user agrees.

How to push:

1. Attach the repository to the session with push access if it is not already attached, then clone it.
2. Check that it is private (`gh api repos/OWNER/NAME -q .private` must print `true`). If it is public or the check fails, stop and tell the user: these files hold personal details.
3. Copy each changed file to its path in the table below, replacing the old copy. Leave other files alone.
4. Commit with a message that says what changed (for a target, start with its target ID), push, and report the commit in one line.

| Source | Path in the backup repository |
|---|---|
| `claude/expertise-database.md` | `database/expertise-database.md` |
| `claude/expertise-database-pending.md` | `database/expertise-database-pending.md` |
| `claude/development-plan.md` | `database/development-plan.md` |
| `claude/resume-rules.md` | `resume/resume-rules.md` |
| `claude/resume-generic.md` | `resume/resume-generic.md` |
| `claude/resume-generic-trace.md` | `resume/resume-generic-trace.md` |
| `claude/resume-generic-long.md` | `resume/resume-generic-long.md` |
| `claude/resume-generic-long-trace.md` | `resume/resume-generic-long-trace.md` |
| `claude/resume-overrides.md` | `resume/resume-overrides.md` |
| formatted PDFs of the generic resume (short and long) | `resume/` (same file names) |
| `claude/applications-index.md` | `applications/README.md` |
| `claude/resume-<target-id>.md` | `applications/<target-id>/resume.md` |
| `claude/resume-<target-id>-trace.md` | `applications/<target-id>/resume-trace.md` |
| `claude/target-<target-id>.md` | `applications/<target-id>/target.md` |
| snapshot of the posting (see below) | `applications/<target-id>/posting.md`, or the original file as `posting.<ext>` |
| formatted PDF of a tailored or biased resume | `applications/<target-id>/` (same file name as sent) |
| `claude/cover-letter-<target-id>.md` | `applications/<target-id>/cover-letter.md` |
| formatted PDF of a cover letter | `applications/<target-id>/` (same file name as sent) |
| `claude/linkedin-profile.md` | `profile/linkedin-profile.md` |
| `claude/recruiting-notes.md` | `profile/recruiting-notes.md` |
| `claude/career-evidence-settings.md` | `settings.md` |

Posting snapshot: postings disappear once closed, and the user will want the exact text before an interview. For link and pasted modes, save the full posting text as fetched or pasted to `posting.md` (with the URL and the date at the top), and, when the user's original file (image, PDF, Word) is on disk, copy it as `posting.<ext>` too. The snapshot goes only to the private repository, never to the project or anywhere public. Company mode has no posting, so its folder has no snapshot.

PDF file names: name first, then document type, then the target, so files from different applications cannot be mixed up. Generic resume `<First>_<Last>_Resume.pdf` (short) and `<First>_<Last>_Resume_Detailed.pdf` (long). Tailored or biased: `<First>_<Last>_Resume_<Company>_<Posting ID>.pdf` and `<First>_<Last>_Cover_Letter_<Company>_<Posting ID>.pdf`, with words joined by underscores, the role title when the posting has no ID, and the company alone for a biased target. A "PDF file names" Choice in the overrides wins if it differs.

When the repository's README.md lists the layout, keep it in step with this table.

Never push any of these files, or anything personal, to a public repository.

## Change log

| Date | Change |
|---|---|
| 2026-12-03 | Created from the generic-resume skill, so generic, tailored and format skills share one set of rules. Added target IDs, the applications index and the applications folder in the backup. |
| 2026-12-03 | Named the cover-letter skill as a user of these rules. Added cover letter text and PDF to the backup table. Added the PDF file name convention to section 12 (user request). |
| 2026-12-04 | Added pacing rules so resumes read less machine-made: varied bullet lengths within each role (mostly 12-18 words, one or two at 8-11, at most one or two at 19-25), no repeated opening verbs in a row, varied summary sentence lengths, and a pacing check in the style pass (user request). Word budget and 25-word ceiling unchanged. |
| 2026-12-04 | Two generic lengths (user request, after recruiter advice): short fills exactly two pages, long goes up to four pages with room kept for projects and volunteer work. Budget table by resume type in section 6; tailored budget unchanged. Added the `length` front matter key, the Volunteer Experience section, render checks, long-version backup paths and PDF name, and recruiting notes to the backup. |
| 2026-12-04 | Tailored and biased resumes: length now follows relevance, 2 to 4 pages. Every relevant entry is included and relevant evidence is never cut for length (user request). Budget table and the trimming check updated. |
