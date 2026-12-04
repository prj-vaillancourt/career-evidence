---
name: cover-letter
description: Write a one-page cover letter from the expertise database for a job posting (link, pasted text, image or PDF) or a company with no posting, with one or two STAR stories, rendered as a PDF that matches the resume. Use when asked for a cover letter.
---

# Cover letter

Writes a cover letter for one target and renders it as a one-page PDF in the same style as the resume. The letter is built from the same evidence as the resume and tells one or two short stories that prove the target's main criteria.

It takes the same three modes as the tailored-resume skill, and shares its target IDs, target briefs and applications index, so a resume and a letter for the same posting always belong to the same target.

| Mode | Input | Letter kind |
|---|---|---|
| Link | A URL to a posting | answers the posting |
| Pasted | Posting text, screenshot, photo of a flyer or brochure, PDF or Word file | answers the posting |
| Company | A company name, often with a recruiter's message, and no posting | biased: a letter of interest that leans on the company's signals |
| Existing target | A company, role or target ID already in the applications index | reuses its brief |

Model letter: if the overrides have a "Model cover letter" Choice, read that letter and match its shape, tone and sentence length. Where the model letter and a Choice disagree (for example the model has a gaps paragraph), the Choice wins. When the user approves a letter and none is set, offer in one line to record it there.

## Inputs

Read these with the Projects tool at the start of every run:

- `claude/resume-rules.md`: evidence rules (sections 1 and 2), plain English rules (section 5), applications index (section 9), edits after a run (section 11) and the private backup (section 12). Follow them. If the doc is missing, stop and tell the user.
- `claude/expertise-database.md`: the only evidence. Read in full.
- `claude/expertise-database-pending.md`, if present: facts the user confirmed that wait for a merge. They may be used, cited as pending. Leads marked "not evidence until explored" may not.
- `claude/resume-overrides.md`: contact details, Avoid list, and Choices (including "PDF file names").
- `claude/applications-index.md`: find an existing target or pick a new target ID (rules doc, section 9).
- `claude/target-<id>.md`, if the target exists: requirements, fit summary, gaps and Target overrides.
- `claude/resume-<id>.md` and its trace, if present: the letter must agree with the resume, and its header comes from that resume's front matter. Without one, the header comes from `claude/resume-generic.md`.

## Gathering the target

Use exactly the steps of the tailored-resume skill for its Modes 1, 2 and 3 (fetching a link and its fallbacks, reading pasted text, images and files, confirming an unclear title or ID, choosing among several roles, closed postings, thin flyers, company research with sourced signals and confidence, and switching to a real posting when one turns up). If that skill is available, read its SKILL.md for the details rather than guessing. In short:

- Link: fetch the posting with WebFetch (title, company, requisition ID, location and work model, seniority, required and preferred qualifications, responsibilities, tech named, posting and closing dates, full text for the snapshot). If the board needs JavaScript or a sign-in, try the company's careers page, then a browser if available, then ask for the text or a screenshot.
- Pasted: read the text, image or file. If the title, company or ID is not clear, state your reading and ask.
- Company: research the company's public footprint (site, careers page and current openings, engineering blog, public code, docs, recent news, size, government or security work). Record each signal with its source URL and a confidence (strong, medium, weak). Weight toward any role or team the outreach names.
- Closed or expired posting: tell the user before doing more work and ask whether to continue.

Then do the relevance mapping from the tailored-resume skill (requirements or signals, each rated strong, partial, familiarity or none against entries) and write the fit summary. Send the user, in one short message, the target ID, the target as understood, the fit summary and the main gaps. Ask only what blocks the letter.

For a new target, write `claude/target-<id>.md` in the tailored-resume skill's target brief format, add its row to the applications index (status draft), and save the posting snapshot to the private backup only. A later tailored resume for the same posting reuses this brief.

When there is no tailored resume for the target, say so in one line and offer to build it too, because the letter and the resume should be sent together and agree. Do not block on it: the letter can be written first.

## Process

1. Identify the mode. If the user's words name a target already in the applications index (company, role, posting ID or target ID) with the same posting, reuse its brief and keep its Target overrides. If it is unclear which, ask in one line. Otherwise gather the target as above.
2. Check the closing date. If it is today, say how long is left and keep the run short.
3. Pick the main criteria: the two or three must-haves or responsibilities that matter most for the role (usually what the role does all day, not tools). In company mode, the strong and medium signals, weighted toward the role the outreach names.
4. Pick one or two STAR stories, one per main criterion, from entries that rate strong or partial for it. Prefer entries with a clear result (adopted, kept, reused, measured). Skip a criterion that no entry supports. Never stretch an entry to fit.
5. Draft the letter (shape below). Then run the checks.
6. Save the Markdown to the project as `claude/cover-letter-<id>.md`.
7. Render the PDF (below), look at it, and send it with SendUserFile.
8. Push to the private backup automatically, as for tailored resumes: `applications/<id>/cover-letter.md`, the PDF in `applications/<id>/`, and for a new target its `target.md`, `posting.md` snapshot and the index as `applications/README.md`. Report the commit in one line.
9. In the reply: which stories were used and for which criterion, what was cut, and anything the user should check (for example an assumption). List the unmet must-haves from the fit summary as interview preparation, since the letter does not raise them. Do not paste the letter back into the chat.

## Shape

One page, about 330 to 400 words of body text, five paragraphs:

1. Opening (3 to 4 sentences): the role by its exact title, identity and years, one line of the most relevant experience, and what draws the user to the role. No "I am writing to express my interest". In company mode with no posting, name the likely role or team ("your platform team") and how the contact came about (a recruiter's message, a referral), without guessing a title the company has not used.
2. STAR story for the first main criterion (6 to 8 short sentences). Lead with a one-sentence claim ("I have built team training from scratch."), then the situation, the task, what the user did, and the result.
3. STAR story for the second main criterion, same shape. If only one story fits, use this paragraph for supporting evidence instead (two or three related achievements, each traced).
4. Another strength: a third must-have or responsibility the target asks for, backed by entries (for example AI tooling, leadership or a supporting achievement). Never a gaps paragraph by default: the letter's job is to get the user an interview, and unmet requirements are discussed there. Do not hide a gap with misleading wording either. The letter simply does not raise it. Write a gaps paragraph only when the user asks for one, or when the overrides' Choices say to.
5. Close (2 to 3 sentences): languages and clearances when the posting asks, then one line asking for a conversation, naming the employer's program or team.

Salutation "Dear Hiring Committee," unless the posting names a person or team. Sign-off "Sincerely," then the name with credentials. The employer may be named (unlike in the resume summary).

## STAR rules

- Keep the order situation, task, action, result, but do not label the parts.
- Situation and task in one or two sentences. Spend most words on the action. End on the result.
- The result must be what the entry records (`scale_and_outcome`, `status`, `history_and_lessons`). Never invent an effect. If the root cause or a number is unknown, leave it out. Do not imply it.
- Use "I" for the user's part and "we" or "a colleague and I" for shared work, as `my_part_vs_team` says.
- Keep customers, sites and code names out, as in the resume.

## Sentence style (user's preference)

- Short sentences. Aim for 10 to 18 words, never over 25. One idea per sentence.
- No run-on sentences. When a sentence joins two ideas with "and" or "which", or strings several clauses together, split it.
- No semicolons, no dashes used as punctuation, no colons inside sentences. Hyphens inside words are fine.
- Plain verbs (built, started, wrote, led, fixed). No cliches ("passionate", "results-driven", "team player", "dynamic") and none of the banned AI words in the rules doc.
- Canadian spelling for en-CA (centre, licence, behaviour, organization).
- After drafting, list every sentence over 20 words and split it unless splitting loses meaning.

## Evidence

- Every claim traces to an entry ID, a section 5 fact or a pending fact. Same verb rules as the resume: contributor work is "worked on", "helped", "was part of".
- Familiarity skills never appear in the letter.
- Numbers keep their qualifiers ("about 15").
- The letter must not contradict the resume or the screening answers the user gave (ask if unsure).
- Add an HTML comment at the end of the Markdown listing the entry IDs behind each paragraph. The renderer drops it.

## File format (cover-letter-md/1)

```markdown
---
target_id: acme-r12345
date: YYYY-MM-DD
recipient: "Hiring Committee, Acme"
subject: "Role title (Requisition R12345)"
---

Dear Hiring Committee,

Paragraph.

Paragraph.

Sincerely,

Full Name, P.Eng.

<!-- Evidence: P1 JOB1-015; P2 JOB3-005; ... -->
```

Paragraphs are separated by one blank line. No headings, lists, bold or links in the body.

## Render

```
python3 <skill folder>/scripts/render_letter.py cover-letter.md resume.md "/mnt/user-data/outputs/<file name>.pdf"
```

- `resume.md` is the target's resume Markdown for the header, or `claude/resume-generic.md` when the target has no tailored or biased resume yet. The renderer matches the resume-format layout (Carlito, navy name and rule, grey contact line, US Letter, same margins) and stops if a placeholder is left.
- File name, from the "PDF file names" Choice in the overrides: `<First>_<Last>_Cover_Letter_<Company>_<Posting ID>.pdf`, for example `Alex_Example_Cover_Letter_Acme_R12345.pdf`. Use the role title when the posting has no ID, and the company alone for a biased target. It must pair with the resume's name.
- Check with `pdfinfo` that it is one page, and look at it as an image (`pdftoppm -r 80 -png`). If it runs over, shorten the supporting paragraph or the stories. Never shrink the type or margins.
- Needs Python with `reportlab` and `pyyaml`, and the Carlito font (`fonts-crosextra-carlito`). If one is missing and cannot be installed, say which.

## Edits after a run

Follow the rules doc, section 11. Wording the user wants for this letter only goes under Target overrides in the target brief. Standing preferences for every letter (tone, length, a phrase to avoid) go under Choices or Avoid in the overrides. A change of fact goes to the expertise database, never into the letter alone. Re-render, re-send and push after each round.
