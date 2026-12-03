# Expertise database (sample)

This is a made-up example. The engineer, employers and projects are fictional. It shows the format the expertise-interview skill produces and the generic-resume skill reads. A real database is much longer and stays private.

Last updated: 2026-12-01. Phase 1 (discovery): JOB1 and JOB2 complete.

## 1. Rules for the resume agent

- Select only entries relevant to the posting.
- Cite entry IDs for every claim.
- Never overstate involvement, usage or impact.
- Claim no proficiency level while expertise is not assessed.
- Treat involvement, autonomy, ownership and expertise as independent.
- Claim only activities listed in technical_depth or stated in the entry.
- Never present rejected, cancelled or failed work as adopted or delivered.
- Do not move claims between related entries.
- Treat estimates as approximate.
- Ignore unknown facts and open leads.

### Contribution dimensions
- Involvement: 1 saw it or helped once; 2 occasional; 3 regular part of the job; 4 major responsibility or lead; 5 owned it.
- Autonomy: supervised, independent, or directing others.
- Ownership: contributor, technical owner, or accountable owner.
- Expertise: not assessed in phase 1.

### Evidence markers
- Unmarked values: confirmed by the user.
- (estimate): approximate or uncertain.
- (measured): the user confirmed the number was measured.
- (familiarity): touched a few times; not a claim of depth.
- unknown: not known.

## 2. Job index

| Job | Employer | Role | Dates | Status | Depth |
|---|---|---|---|---|---|
| JOB1 | Northwind Logistics | Senior Software Developer | 2020-03 to present | complete | full |
| JOB2 | Example Telecom | Software Developer | 2015-06 to 2020-02 | complete | quick |

## 3. Skills index

| Skill | Last used | Entries | Expertise |
|---|---|---|---|
| Go | 2026 | JOB1-001 | not assessed |
| Kubernetes | 2026 | JOB1-001, JOB1-002 | not assessed |
| PostgreSQL | 2026 | JOB1-002 | not assessed |
| Performance optimization | 2026 | JOB1-002 | not assessed |
| Python | 2019 (estimate) | JOB2-001 | not assessed |
| Argo CD (familiarity) | 2025 (estimate) | JOB1-001 | not assessed |
| Technical team leadership | 2019 (estimate) | JOB2-002 | not assessed |

## 4. Entries

## JOB1: Northwind Logistics

### [JOB1-001] Kubernetes operator for nightly batch jobs
- employer: Northwind Logistics
- role: Senior Software Developer
- dates: 2024 to 2025 (estimate)
- what_i_did: Designed and built a Kubernetes operator in Go that schedules and retries the company's nightly batch jobs.
- how: Go with controller-runtime. Custom resource per job type. Retries with backoff.
- technical_depth:
  - designed the solution: operator design and custom resource schema
  - implemented components: the operator and its tests
- decisions_and_complexity: Replaced a set of cron jobs that failed silently. Chose an operator over a workflow engine to keep the footprint small.
- my_part_vs_team: Design and most of the code. A teammate wrote the dashboards.
- skills (expertise: not assessed): Go; Kubernetes; Argo CD (familiarity) (last used 2025, estimate)
- environment: cloud
- usage: production
- status: delivered
- history_and_lessons: Silent cron failures were the main driver.
- scale_and_outcome: about 40 jobs a night (estimate). Missed runs dropped to near zero (estimate).
- involvement: 5
- autonomy: independent
- ownership: technical owner
- expertise: not assessed
- related_entries: none
- parent_project: none
- on_original_resume: no
- tags: kubernetes, operators, automation
- gaps_or_notes: Argo CD was used by another team to deploy it; familiarity only.

### [JOB1-002] Slow report query fixed with an index and query rewrite
- employer: Northwind Logistics
- role: Senior Software Developer
- dates: 2026 (estimate)
- what_i_did: Found why the monthly shipping report took minutes and fixed it.
- how: EXPLAIN ANALYZE in PostgreSQL showed a sequential scan. Added a composite index and rewrote one join.
- technical_depth:
  - troubleshot complex problems: traced the slow report to a missing index
  - optimized performance: index plus query rewrite
- decisions_and_complexity: Checked the index cost on write-heavy tables before adding it.
- my_part_vs_team: All of it.
- skills (expertise: not assessed): PostgreSQL; Performance optimization; Kubernetes (last used 2026)
- environment: cloud
- usage: production
- status: delivered
- history_and_lessons: unknown
- scale_and_outcome: from about 4 minutes to 3 seconds (measured)
- involvement: 4
- autonomy: independent
- ownership: contributor
- expertise: not assessed
- related_entries: none
- parent_project: none
- on_original_resume: no
- tags: performance, troubleshooting
- gaps_or_notes: none

## JOB2: Example Telecom

### [JOB2-001] Python tools for call record analysis
- employer: Example Telecom
- role: Software Developer
- dates: 2016 to 2019 (estimate)
- what_i_did: Wrote Python scripts that parsed call detail records and flagged billing mismatches.
- how: Python. Output went to a weekly CSV report.
- technical_depth:
  - implemented components: the parsing and comparison scripts
- decisions_and_complexity: unknown
- my_part_vs_team: unknown
- skills (expertise: not assessed): Python (last used 2019, estimate)
- environment: on-prem
- usage: production
- status: retired
- history_and_lessons: Retired when billing moved to a new platform.
- scale_and_outcome: unknown
- involvement: 3
- autonomy: independent
- ownership: contributor
- expertise: not assessed
- related_entries: none
- parent_project: none
- on_original_resume: yes
- tags: telecom, data-engineering, automation
- gaps_or_notes: Quick depth.

### [JOB2-002] Acting team lead during a release
- employer: Example Telecom
- role: Software Developer, acting team lead
- dates: 2019 (estimate)
- what_i_did: Led a team of 5 for one release while the lead was on leave.
- how: unknown
- technical_depth: not applicable
- decisions_and_complexity: unknown
- my_part_vs_team: Acting lead for about 3 months (estimate).
- skills (expertise: not assessed): Technical team leadership (last used 2019, estimate)
- environment: not applicable
- usage: not applicable
- status: not applicable
- history_and_lessons: unknown
- scale_and_outcome: team of 5
- involvement: 3
- autonomy: directing others
- ownership: contributor
- expertise: not assessed
- related_entries: none
- parent_project: none
- on_original_resume: yes
- tags: leadership
- gaps_or_notes: none

## 5. Education, certifications, languages, side projects

- Education: B.Sc. Computer Science (fictional).
- Languages: English.

## 6. Open leads and questions

| Job | Lead or question | Status |
|---|---|---|
| JOB1 | Batch operator: was the near-zero missed runs figure ever measured? | open |
| JOB2 | Which billing platform replaced the scripts? | not recalled |
