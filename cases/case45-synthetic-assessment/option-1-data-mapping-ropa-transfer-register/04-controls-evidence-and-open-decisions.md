# Controls, evidence and open decisions

## Status

**Synthetic control design.** These controls are proposed portfolio evidence. They are not claims about Case45 systems.

## Control set

| Control | Synthetic design | Evidence |
|---|---|---|
| Named owner | One accountable owner for data route, transfers and rights | RACI and approval log |
| Role decision | Controller, joint-controller or processor decided per activity | Role assessment and contract |
| Lawful basis | Article 6 basis and Article 9 condition recorded before processing | ROPA row and legal review note |
| Minimisation | Coded package, minimum metadata, separate key | Intake specification and field list |
| Access | MFA, least privilege, named roles, quarterly access review | Identity report and review sign-off |
| Transfer gate | No London to Houston transfer until route and recipient checks pass | Transfer register and approval record |
| Retention | Trigger, period, owner and deletion evidence for every record type | Retention schedule and deletion log |
| Rights | London and Houston search route, identity check, redaction and one-month clock | SAR case log |
| Model change | Version, validation, subgroup performance, drift and human override | Model card and monitoring log |
| Security | Encryption, immutable logs, vulnerability management and incident playbook | Security review and tabletop record |
| Supplier control | Sub-processor list, region, contract and change alerts | Supplier register |
| Review | ROPA review after new partner, purpose, country, system or model use | Change log |

## Open decisions before any real use

1. Who is controller for partner intake, research, inference and training?
2. Which Article 6 basis applies to each activity?
3. Which Article 9 condition and Data Protection Act 2018 Schedule 1 condition apply?
4. Is an appropriate policy document required and approved?
5. Is the Houston recipient eligible for the UK-US data bridge for this data?
6. If not, will the organisation use the IDTA or UK addendum, and what does the transfer risk assessment conclude?
7. Where is the re-identification key held, and who can use it?
8. Is model training permitted, or is the service inference only?
9. What retention period applies to tissue images, metadata, outputs, logs and rights cases?
10. Which systems must be searched for a SAR in London and Houston?
11. Who can stop a transfer, model release or result release?
12. What evidence will hospital and pharmaceutical partners receive during diligence?

## Stop rules

Stop the synthetic design from becoming a real process if:

- role, lawful basis or Article 9 condition is unresolved.
- coded data is treated as anonymous without a re-identification assessment.
- the transfer route is assumed rather than evidenced.
- training use is wider than the original purpose or contract allows.
- retention has no owner or deletion evidence.
- rights requests cannot be searched across London and Houston.
- model output can be released without human accountability.

## Truth boundary

This document demonstrates structure and judgement. It does not claim prior hands-on ROPA delivery, privacy-notice drafting, breach handling, AIGP, ISO/IEC 42001 or CIPP/E.
