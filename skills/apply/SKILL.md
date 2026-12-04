---
name: apply
description: "Take a job lead (a contact's message, careers link or posting) end to end: pick the best-fit roles, close small gaps, tailored resume and PDF, reply, letter, tracking."
---

# Apply

Runs a whole job lead from first message to a ready-to-send application. This skill orchestrates. The other career skills do the specialised work, and their rules still apply:

- `tailored-resume`: target IDs, relevance mapping, target briefs, the tailored resume and its trace.
- `resume-format`: the PDF.
- `cover-letter`: the letter and its PDF.
- `expertise-interview`: filling gaps in the database.

Load each one with the Skill tool when its step comes, and follow it. Where this skill and `claude/resume-rules.md` disagree, the rules doc wins.

Finish one posting completely (resume, PDF, feedback, reply, letter, tracking) before starting the next, unless a deadline says otherwise.

## Never send anything

This skill prepares. The user sends. This holds even if the user seems to ask for it mid-run, a deadline is close, or a tool makes sending one click away.

- Never send, reply to or forward an email or message (no sending, replying or forwarding through a mail connector, no LinkedIn or chat messages).
- Never submit an application form, upload a resume to a job board, or click Apply/Submit in any browser.
- Never email or share a file, resume or letter with a contact, recruiter or company.
- Allowed: building files, sending them to the user in the chat, drafting text in the message composer, and saving an unsent draft in the user's own mail (for example a Gmail draft) when they ask for one. Say plainly that it is a draft and has not been sent.
- If the user asks Claude to send something, say in one line that this skill only prepares, and hand over the ready-to-send message and files instead.
- A target is only marked sent after the user says or shows that they sent it.

Pushing to the user's own private backup is bookkeeping, not sending, and stays as the rules doc says.

## 0. Reload

At the start, and again before any build, read with the Projects tool:

- `claude/resume-rules.md` (the user may change it often; never work from memory of it)
- `claude/expertise-database.md` (in full)
- `claude/resume-overrides.md`
- `claude/applications-index.md`
- `claude/recruiting-notes.md`
- `claude/career-evidence-settings.md`
- `claude/resume-generic-long.md` and `claude/resume-generic.md` (baseline wording only, never evidence)

If the user says they updated a doc mid-run, read it again before the next step.

## 1. Take in the lead

The lead can be a contact's message (LinkedIn, email, text), a careers page, a single posting, a flyer or a company name.

- Note who the contact is, how the user knows them, what they offered (referral, passing the resume to a manager) and any deadline. A deadline changes the order of work (see step 9).
- Check `claude/recruiting-notes.md` and the applications index for the same contact or company.

## 2. Find the roles

Careers pages often load their listings with JavaScript, so a plain fetch shows none.

- Look for the applicant tracking system behind the page. Search "<company> careers" with board names (BambooHR, Greenhouse, Lever, Ashby, Workday, Jobvite, SmartRecruiters).
- Many boards have a public list endpoint. BambooHR: `https://<company>.bamboohr.com/careers/list` (JSON) and `/careers/<id>/detail`. Greenhouse: `boards-api.greenhouse.io/v1/boards/<company>/jobs`. Ashby: `api.ashbyhq.com/posting-api/job-board/<company>`. Lever: `api.lever.co/v0/postings/<company>`.
- Check that the board belongs to the right company. Similar names collide (two companies with the same name can use different boards). Confirm with the location, product or domain.
- Job aggregators (Built In, Indeed, ZipRecruiter, regional job boards) are often stale or mix up companies. Use them only to find the real board.

## 3. Propose the best fits (several roles)

When the lead offers several roles:

1. List every opening. Drop the ones clearly outside the user's field (sales, finance, marketing) without reading them.
2. Read each plausible posting in full.
3. Rate each against the database: strong fit, stretch, or skip. Give one line on why, naming the requirements that match and the ones that don't.
4. Recommend which to apply to, and whether one or several. Several closely related roles at one company are fine and read as focused.
5. Note each posting's date. Flag old postings, so the user can ask the contact whether they are still open.

Ask the user which roles to pursue before building anything.

## 4. Honest assessment (one role)

For each chosen role, do the tailored-resume relevance mapping (strong, partial, familiarity, none) and send one short message:

- the target ID, title, team, location and work model, pay if listed;
- what matches strongly, what partly, and what not at all;
- 2-3 headline options, with the one you will use.

Be honest. A weak fit is worth knowing before applying. Also note when the posting says resumes are screened by AI against the posting, because then the posting's exact terms belong in bullets, not only in Core Skills.

## 5. Close the minor gaps

When the fit is close and the gaps look minor, often a tool or practice the user probably used but never recorded, ask about them before building.

- Ask concrete questions. For a list of named tools, use a multiple-choice question with several answers allowed ("Which of these did you use on that team: gdb, valgrind, strace, tcpdump?"), so the answer is exact.
- If the user can fill a gap, run a quick expertise-interview pass on just that gap. A few questions are enough: where, when, what they did, how often. Do not run a full interview.
- Record new facts in `claude/expertise-database.md` before they go on any resume: the entry, the skills index, the open leads table, and the "Last updated" line. Suggest ratings for new entries and mark them "to confirm".
- Anything that needs more detail becomes an open lead, so the run stays focused.
- Facts never go only into a resume or an override.
- If the user cannot fill a gap, leave it as a gap. Never word around it.

When the user confirms a fact without detail ("I built images, don't recall details"), record exactly that and note what is not recorded.

## 6. Generate the tailored resume

Load `tailored-resume` and follow it and the rules doc. In short:

- one resume per role, even at the same company, unless the roles draw on the same evidence (then combine into one resume, and the primary posting wins conflicts);
- every relevant entry, never cut for length, 2 to 4 pages per the rules doc;
- run the evidence, word count, style and pacing checks with a script;
- save the resume, trace, target brief and index row to the project; save the posting snapshot only to the private backup.

## 7. Format

Load `resume-format` and render the PDF. Look at every page as an image. Check the page count against `page_target`, that no heading sits alone at a page bottom, and that every section in the Markdown appears in the PDF (Volunteer Experience included). If the renderer drops or mislays something, fix the script, not the content, and give the user the updated skill package.

Give the PDF to the user in the chat.

## 8. Take feedback

Apply the user's edits, then record each one as the rules doc says (section 11):

- wording for this target only goes under Target overrides in the brief;
- wording for every resume goes under Kept lines, banned words under Avoid, decisions under Choices;
- a change of fact goes to the database first;
- ask in one line whether an edit is for this target only or every resume, unless the user said.

Re-render, give the user the new file, and push after each round. Always say which file is the latest, so the user does not send an older copy.

## 9. Deadlines

When the contact gives a deadline ("by end of day"), do the resume and PDF first. Skip or postpone the cover letter. Keep the database and trace bookkeeping, but do it after the PDF is in the user's hands.

## 10. Propose a reply

When the lead came from a person, propose a reply with the message composer (kind "other" for LinkedIn and chat, "email" for email). The reply is a draft for the user to send; never send it.

- Ask once which tone: professional, or warm and casual. The user may ask for warmer after the first draft.
- No greeting line ("Hi Sarah") and no signature at the end. The user adds those, or the channel does not need them.
- Name teams and roles by name, never by job number or target ID.
- Mention what is attached, thank the contact for what they offered, and acknowledge any deadline they passed on.
- When the user needs time to finish, offer a one-line holding reply too ("I'll get that to you in the next hour").

## 11. Cover letter

Ask whether a letter is needed. Default suggestion: skip it for a warm referral that goes straight to a manager, and write it for a formal application. If yes, load `cover-letter` and follow it (and the overrides' Choices). Render, check that it is one page, and give it to the user in the chat.

## 12. Application form questions

When the posting has screening questions, draft short, honest answers from the database for the user to paste in. Never fill in or submit the form yourself. Where the user has no experience, say what they have that is nearest, without overstating it. Do not save these as evidence.

## 13. Track the lead

At each change, and at the end:

- applications index: one row per target. Status draft, then formatted, then sent once the user confirms (with the date, the channel and whether a letter went too);
- `claude/recruiting-notes.md`: add or update the contact (role, how they know the user, last contact, status, notes), a dated entry with what they said and what was prepared, and follow-ups (thank the contact, interview prep for the gaps);
- private backup: push every target change automatically (resume, trace, brief, snapshot, PDFs, letter, index), as the rules doc says, and report each commit in one line.

When the user shows the sent message (a screenshot, say), check that the attachments match the latest files, and mark the targets sent.

## 14. Wrap up

End with:

- what is ready for the user to send (files, reply, letter), and how each resume is tailored, in plain words;
- the honest gaps per role, as interview preparation;
- what is still open (leads to confirm, anything the user has not yet sent);
- one next step, usually interview prep for the role moving fastest.

Keep the user grounded. When they ask "what do I send, and how is it tailored to what", answer with a short table of files and roles first.
