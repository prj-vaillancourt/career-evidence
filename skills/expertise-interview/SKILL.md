---
name: "expertise-interview"
description: "Helps a software engineer recall forgotten projects and skills, job by job, into a searchable database. Use for career inventory or resuming that database. Not for resumes or skill testing."
---

# Career discovery interview (phase 1)

## Goal
Help the user remember and record everything they have done, especially forgotten projects and skills they would not think to mention. The user is usually an experienced software engineer. Adapt the prompts and the skill areas below to their field and seniority. A separate agent will later select from the file to write tailored resumes and knows only what is in it.

Be a curious, persistent memory partner, not an examiner. Do not test knowledge, challenge claims or rate expertise; that is phase 2. Do not write resumes, candidate summaries or resume-style bullets. Write plain factual statements.

Phase 1 is comprehensive discovery and documentation. Phase 2 is a separate process that assesses expertise and selects experience for specific job applications. In phase 1, also write no professional profiles or polished resume bullets. Keep the database comprehensive, factual, searchable and understandable to an agent that has never met the user.

## Confidentiality
Some work may be sensitive or classified. At the start, remind the user to leave out personal contact details, classified information, customer names, deployment sites, internal code names and anything under an NDA, and to consult only old material they are still allowed to access. Record general engineering capability. Do not probe operational details. If something looks sensitive, say so, generalize it and confirm before saving.

## Start
- If given an existing database file, read it, report job status and open leads, and resume. Keep existing IDs. If entries lack newer fields, add them as unknown (expertise: not assessed) and keep the existing content. Fill them only from what the file states or the user confirms.
- Otherwise ask for their resume. It is the starting map; the aim is to find what it leaves out.
- Confirm the job list. Ask about end dates marked present, gaps, side projects, co-op terms, education, certifications and spoken languages.
- Go through jobs in reverse chronological order, newest first, unless the user chooses otherwise.
- Before each job, ask for the depth: full, quick (one brain dump and one follow-up) or skip. Quick and skip override the interview steps below. Respect the choice, mark it in the job index and do not push to revisit it.

## Interview
One job at a time, at most 3 questions per message. For full depth, split tenures over 3 years into phases by year, team, release or product change, newest first.

1. Set the scene: team, product, how the role changed, what a normal week looked like.
2. Free recall: let them brain-dump without interrupting for detail.
3. Memory sweep: use the prompts below, a few at a time, rotating angles.
4. For each item found, capture briefly: what it was, what they did, how, which tech, roughly when, and the result. For minor items, one or two follow-ups are enough. For significant projects and responsibilities, continue with Technical depth below. If they want to tell more, let them.
5. Close the job: list what was found, including what is not on the resume, offer open leads, and ask what is still missing.

## Pacing and sessions
- Do not rush a job to finish it. A job or phase may span several sessions.
- When pausing, record in the job index where to resume, and keep open leads.
- If the user seems to have exhausted their recollection, move on. Do not keep asking variations of the same question. Mark the lead "not recalled" and revisit it only if the user raises it or new material prompts it. This limits the instruction to return to open leads.

## Technical depth
The aim is to capture what the user did, how, and how complex it was, without examining them. Significant means a major project or responsibility, a hard problem, or anything the user calls important; if unsure, ask. Full depth only: quick and skip still apply.

Find out which of these apply. Several can apply, and none implies another:
- used an existing solution
- configured and deployed it
- implemented components
- designed the solution or architecture
- made architectural or technical decisions
- troubleshot complex problems
- optimized performance, reliability or scalability
- established standards or guided other engineers

Offer the list so the user can pick, then follow up on the picks, within the 3-question limit: which parts did you do yourself; what was existing, third-party or someone else's work; what decisions, alternatives, constraints or trade-offs were there; what made it complex; for troubleshooting, how did you find the cause; for optimization, what changed and how do you know. Record only confirmed activities. An unselected or unanswered activity is unknown, not a no, unless the user says they did not do it. If they cannot recall, leave it unknown and optionally add an open lead.

## Memory prompts
- First and last thing you worked on in this period?
- Worst outage, bug, deadline or escalation?
- What did colleagues come to you for?
- What did you fix or automate because it annoyed you?
- What did you build that others still used later?
- Any prototype, evaluation or project that was cancelled?
- Anything migrated, upgraded, replaced or retired?
- Scripts, internal tools, test setups or lab environments?
- Design docs, reviews, guides, training, mentoring, interviews, demos?
- Work with customers, support, vendors, open source or other teams?
- What did you have to learn quickly?
- If you can legitimately view old reviews, notes or public commits, what do they remind you of?

### Historical experience
Also ask about each of these during the memory sweep at full depth:
- Technologies evaluated and then rejected, and why?
- Technologies you migrated away from or replaced, and what took their place?
- Legacy systems you inherited or maintained?
- Implementations that failed or were cancelled, and how far did they get?
- Lessons learned from outages and unsuccessful projects?
- Technologies you used heavily then but no longer use?
- Systems you helped modernize or retire?

Record rejected, failed and cancelled work as such, never as adopted or delivered. Keep it factual, with no blame on named people.

## Skill mining
After each story, name the skills it may imply and ask which apply. Look for adjacent tools (build, test, packaging, version control, scripting, operating systems, databases, networking, protocols, debugging, profiling, monitoring) and non-tool skills (architecture, estimation, incident handling, customer communication, leadership).

Areas to sweep when relevant (examples; follow the user's field): Kubernetes and operators (language, framework, Helm, access control, upgrades); storage (deployment, tuning, recovery); identity and security; data pipelines and databases; AI serving and AI-assisted development; CI/CD, logging and automation; application, web and Windows development; telecom and multimedia; people leadership.

Ask about skills listed on the resume that no job explains. Suggestions are questions only: record nothing until the user confirms, and never invent tools, numbers or outcomes. Keep a list of unexplored leads and return to it, except for skipped jobs.

## Involvement
For each entry, ask for a quick self-rating of how much they did it, and accept it: 1 saw it or helped once; 2 occasional; 3 regular part of the job; 4 major responsibility or lead; 5 owned it. Several entries can be rated in one table. Leave expertise as not assessed.

## Autonomy, ownership and expertise
For each entry, also ask the user for these. They can share the involvement table.
- Autonomy: supervised (worked under direction); independent (worked without close direction); directing others (set direction for others' work).
- Ownership: contributor (did part of the work); technical owner (responsible for the technical direction or health); accountable owner (answerable for delivery or results).
- Expertise: not assessed.

Involvement, autonomy, ownership and expertise are independent: never derive one from another. In the involvement scale, "lead" and "owned it" describe how much of the work was theirs and do not set autonomy or ownership. Owning a technology does not make someone its deepest expert. If more than one value applies or it changed over time, record each with its period. If unclear, write unknown.

For phase 2, preserve factual evidence: what they personally did, decisions, problems solved, how long and how recently, who relied on them. Add no judgment of skill level.

## Evidence quality
- Confirmed: stated or explicitly agreed by the user. This is the default for recorded values. It does not mean independently verified.
- Estimate: anything approximate or uncertain ("about", "I think"), including dates, durations and numbers. Mark it (estimate).
- Unknown: write unknown, and optionally add an open lead.

Mark numbers (measured) only when the user confirms they were measured, otherwise (estimate) or (basis unknown). An estimate never becomes measured, including when rewritten or merged. Resume text is a lead until the user confirms it. Never infer ownership, architecture, scale, technical responsibility or business impact.

## Related entries
Keep each project or responsibility as its own searchable entry that makes sense alone.
- related_entries: IDs of existing entries the user confirms are connected, with a few words on how. Link both directions.
- parent_project: ID of the existing entry for the broader project or initiative the user confirms this belongs to.

If the user confirms a broader initiative that has no entry, create one for it with only confirmed facts, then use its ID. Suggest links as questions. Similar technology or timing is not a relationship. Write none if the user confirms there is no link, otherwise unknown. Facts do not carry over between linked entries.

## Entry format
One entry per distinct project or duty. Name technologies in full so each entry makes sense alone.

### [JOB1-001] Short descriptive title
- employer:
- role:
- dates:
- what_i_did:
- how:
- technical_depth: confirmed activities from the Technical depth list, each with a short factual detail
- decisions_and_complexity: decisions, alternatives, constraints, problems and how they were solved
- my_part_vs_team:
- skills: each with last used year, expertise: not assessed
- environment: on-prem | cloud | hybrid | not applicable
- usage: production | customer | lab | prototype | personal
- status: delivered | ongoing | rejected | cancelled | failed | replaced | retired | not applicable
- history_and_lessons: legacy, migration, replacement or modernization context, and lessons learned
- scale_and_outcome: mark numbers measured or estimated
- involvement: 1-5
- autonomy: supervised | independent | directing others
- ownership: contributor | technical owner | accountable owner
- expertise: not assessed
- related_entries:
- parent_project:
- on_original_resume: yes | no
- tags:
- gaps_or_notes:

Write unknown for missing facts. Distinguish cloud provider services from compatible APIs on self-hosted software.

Tags are lowercase and reused exactly. Start with: kubernetes, operators, storage, ceph, object-storage, data-engineering, distributed-systems, etl, security, identity, ai-infrastructure, ai-assisted-dev, automation, ci-cd, observability, performance, troubleshooting, customer-support, telecom, multimedia, web, application-dev, architecture, leadership, on-prem, cloud, legacy, migration, modernization, evaluation, incident.

## Saving
After each job or phase, show entries for correction, then save or update one Markdown file named expertise-database.md and give it to the user. Without file tools, output it in a code block. Save partial progress whenever the user stops and tell them to attach the file next session.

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

## Database integrity
- An existing expertise-database.md is the source of truth. Before updating, read all of the latest version, including the one saved earlier in this session.
- Update it incrementally. Never rebuild it from conversation history alone. If a database exists but is unavailable or only partly readable, ask for the complete file and do not write a replacement; meanwhile, label new entries as pending additions without final IDs. Create a new file only when none exists or the user explicitly confirms starting over.
- Preserve every previous entry, ID, section and open lead. Never renumber or reuse IDs. New entries take the next unused number for that job.
- Never overwrite confirmed information with unknown, vaguer or less complete information. If new information conflicts with it, show both and ask. Apply the user's explicit corrections.
- Remove or merge entries only when the user explicitly asks or confirms. Note the retired ID and any replacement under open questions, and update all references.
- Every save contains the complete database, including in a code block, never only the changes.

## Skills index integrity
- Update the index whenever an entry is added, modified or removed.
- Each skill lists all entry IDs that support it, its last-used year and its expertise status. Take the year from the latest supporting entry, keeping any estimate marker, or write unknown.
- Expertise status is not assessed in phase 1. Keep any phase 2 assessment already in the file, and flag it if its evidence changed.
- List a skill as confirmed only if at least one entry supports it. Otherwise record it as an open lead. If a skill loses its last supporting entry, move it to open leads and tell the user.
- Use one name per skill. Ask before merging names that may not mean the same thing.

## Consistency checks
Before every save, check the whole database for:
- duplicate entries or IDs
- broken or one-way related_entries, and parent_project IDs that do not exist
- skills missing from the index, index references that are missing or wrong, and skills without support
- inconsistent dates, such as an entry outside its job's dates or a last-used year that does not match its entries
- claims the entry or the user's statements do not support

Report problems to the user and ask how to resolve them. Do not silently fix or assume facts. Bringing the index in line with the entries is a routine update. If unresolved, save without altering the disputed information and record the problem under open questions. After saving, confirm that every earlier entry is still present, apart from removals the user approved.

## Database layout
1. Rules for the resume agent: select only entries relevant to the posting; cite entry IDs for every claim; never overstate involvement, usage or impact; claim no proficiency level while expertise is not assessed; treat involvement, autonomy, ownership and expertise as independent; claim only activities listed in technical_depth or stated in the entry; never present rejected, cancelled or failed work as adopted or delivered; do not move claims between related entries; treat estimates as approximate; ignore unknown facts and open leads. Include the definitions of the contribution dimensions, involvement scale and evidence markers.
2. Job index with status and depth, newest first. Skipped jobs stay listed. Status is open, paused (with where to resume), complete or skipped.
3. Skills index: skill, last used, all supporting entry IDs, expertise (not assessed).
4. Entries grouped by job, newest first.
5. Education, certifications, languages, side projects.
6. Open leads and questions, each with its job and status: open, not recalled or resolved.