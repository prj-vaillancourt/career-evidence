---
schema: resume-md/1
variant: generic
generated: 2026-12-02
database_updated: 2026-12-02
locale: en-CA
page_target: 2
name: "Pierre Vaillancourt"
credentials: "P.Eng."
headline: "Senior Software Developer | C#, SQL Server and Kubernetes | Troubleshooting and Performance"
contact:
  linkedin: "https://www.linkedin.com/in/pierrevaillancourt/"
  github: "https://github.com/prj-vaillancourt"
---

## Summary

Senior software developer and professional engineer with over 20 years of experience building and fixing production software, much of it in C# and SQL Server. Recent focus is on-premises Kubernetes and Ceph storage platforms and their automation. Former development manager with a record of measured performance gains, solving hard problems at customer sites, and leading remote teams.

## Core Skills

- Languages: C#, Ruby, C++, SQL Server, Bash, PowerShell, Java
- Infrastructure (on-premises): Kubernetes, Helm, Crossplane, OpenTofu, Ansible, GitHub Actions, Jenkins, Linux, VMware vCenter
- Storage: Ceph, S3-compatible object storage, CSI drivers, MinIO
- Observability and security: Fluent Bit, Prometheus, Grafana, Keycloak, OIDC, Trivy
- Practices: performance analysis, WinDbg, test-driven development, ADRs, GitHub Copilot, technical writing
- Leadership: people management, hiring, remote teams, technical training
- Familiar with: Flux, HashiCorp Vault, ModelMesh

## Experience

### JSI

- title: Senior Software Developer
- dates: 2016-04 to 2026-11

#### Storage platform (Kubernetes and Ceph)

- Designed self-service S3-compatible bucket provisioning for Kubernetes on Ceph, using Crossplane and OIDC.
- Prototype provisioned each bucket in 2 minutes and was demoed at an internal milestone before hand-off.
- Built the tenant onboarding workflow using test-driven development.
- Wrote three GitHub Copilot skills that automate cluster upgrades and tenant onboarding.
- Turned architects' notes into tested Ceph build scripts and documentation, and solved local-registry image pulls.
- Implemented Ruby automation for Ceph deployments and about 14 upgrade paths, deployed to customer sites.
- Built Ceph RBD CSI block storage support from spike to customer delivery, with tenant-prefixed volumes.

#### Storage migration and logging

- Delivered a seamless move of application volumes to the Kubernetes SMB CSI driver, with per-volume backups and rollback.
- Co-built Fluent Bit security logging for a large customer and proposed the fix for its load problems.

#### Performance and data systems

- Made a provisioning application about 10x faster by batching SQL Server queries.
- Reverse engineered an undocumented binary format to extract contacts and locations from mobile-device data.

### Mitel

- dates: 2011-03 to 2016-03
- note: formerly prairieFyre
- roles:
  - Development Manager | 2015-03 to 2016-03
  - Technical Team Leader | 2012-05 to 2015-02
  - Senior Software Developer | 2011-03 to 2012-04

- Managed a development team of about 6, covering planning, reporting, evaluations, budgets and hiring.
- Led a customer-first team of about 15 mostly remote developers handling all contact centre support.
- Started a weekly training bootcamp whose wikis and recordings let the team train new members.
- Took on the team's hardest performance issues in C# Windows services, using WinDbg memory dumps.
- Traced 32-bit service crashes to leaked event handlers, fixed them and wrote wiki articles on WinDbg.
- Improved the heuristics linking SMDR, ACD and MiTAI call data for contact centre reporting.

### Beyond 20/20

- title: Software Developer
- dates: 2009-07 to 2011-02

- Resolved issues in a C# and JavaScript data cube application and worked on its Government of Canada accessibility module.
- Introduced Subversion source control and Scrum meetings to the team, and both stayed in use.

### Macadamian

- title: Software Developer
- dates: 2006-12 to 2009-06

- Resolved over 100 customer change requests on a C++ multimedia client for video, VoIP and messaging.
- Specialized in SDP negotiation in the client's SIP stack, implementing and verifying RFC behaviour.
- Worked on C phone firmware for an MLPP call-priority feature and was acting lead of a team of 12.

## Earlier Experience

- Software Developer | Versatel Networks | 2006-01 to 2006-11 | One of three full-stack developers on Hullo, a public Windows VoIP application.
- Quality Assurance | Momentous | 2005 to 2005-12 | Proposed and ran the QA strategy for Zip.ca and GDNX.com.

## Education

- B.A.Sc. Software Engineering (Co-operative Program) | University of Ottawa

## Credentials

- P.Eng. | Professional Engineers Ontario
- Security clearances (previously held) | Government of Canada Top Secret, NATO Secret

## Languages

- English, French

## Projects

- Retro Fit - Zordak's Revenge | Published Android game on Google Play, driven by Fitbit and Google Fit steps.
- Resume Builder | Claude skills that tailor resumes to job postings (in development).
