---
id: DA-STD-0007
type: standard
title: GDPR
domain: Standards & Regulations
status: proposed
quality: draft
confidence: high
epistemic_status: external-standard
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources:
- Regulation (EU) 2016/679, Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj
evidence: []
summary: General Data Protection Regulation (Regulation (EU) 2016/679) — EU regulation on the protection of natural persons with regard to the processing of personal data.
aliases:
- General Data Protection Regulation
- AVG
issuing_organization: European Parliament and Council of the European Union
standard_version: Regulation (EU) 2016/679
standard_date: 2016-04-27
constrains:
- '[[Event Sourcing]]'
---

# GDPR

## Scope

Processing of personal data in the EU/EEA and of EU data subjects; applicable since 25 May 2018.

## Requirements

Architecture-relevant principles (paraphrased): lawfulness, purpose limitation, data minimisation, accuracy, storage limitation, integrity and confidentiality, accountability; data subject rights (access, rectification, erasure, portability); data protection by design and by default.

## Applicability

Any data architecture processing personal data; strongly affects history, retention, immutable logs and copies.

## Related Architecture Concepts

[[Data Lifecycle]], [[Temporal Data Management]], [[Event Sourcing]].

## Related Controls

[[Security Classification Control]].

## Verification Notes

Article-level references are intentionally omitted until verified. Legal interpretation belongs to the [[Privacy Specialist]] and legal counsel, not to this knowledge base.
