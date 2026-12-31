---
id: DA-ROL-0014
type: role
title: Privacy Specialist
domain: Data Security & Privacy
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Regulation (EU) 2016/679 (GDPR), Articles 24, 38 and 39, https://gdpr-info.eu/art-38-gdpr/"
evidence:
  - {type: source-check, ref: "GDPR, articles 24, 38 and 39", date: 2026-12-31, note: "Grade A in the EU. Supports: the organisation that decides about the data has to ensure and show that its use is lawful; a data protection officer informs, advises and monitors, gets no instructions about that, and may not have conflicting tasks. The example with the data owner is our own. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Specialist who assesses personal data processing for privacy compliance and advises on privacy by design.
constrained-by:
- '[[GDPR]]'
part-of:
- '[[Governance Roles]]'
---

# Privacy Specialist

## Purpose

Help the organisation to use personal data lawfully, to use no more than needed, and to be open about it. The organisation itself stays responsible.

An official data protection officer under the [[GDPR]] works independently, and may not get other tasks that conflict with this one. Do not combine it with a role that decides why personal data is used, such as [[Data Owner]].

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Perform or support privacy impact assessments.
- Advise on retention, erasure and minimisation.
- Review designs for privacy by design.

## Decision Rights

Advisory; can block via escalation to accountable management. Legal interpretation remains with legal counsel.

## Inputs

Designs; processing records; regulation ([[GDPR]]).

## Outputs

Privacy assessments; requirements.

## Required Competencies

Privacy law; privacy engineering.

## Escalation Paths

Unresolved privacy risk → data protection officer / management.

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
