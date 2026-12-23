---
id: DA-STD-0007
type: standard
title: GDPR
domain: Standards & Regulations
status: proposed
quality: draft
confidence: high
epistemic_status: external-standard
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
- Regulation (EU) 2016/679, Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj
evidence:
  - {type: source-check, ref: "Regulation (EU) 2016/679, articles 4(5), 17 and 25, recital 26", date: 2026-12-23, note: "Grade A. Supports the article references in this object. Read in the text of the EU Publications Office (CELEX 32016R0679). Checked by an AI assistant."}
summary: General Data Protection Regulation (Regulation (EU) 2016/679) — EU regulation on the protection of natural persons with regard to the processing of personal data.
aliases:
- General Data Protection Regulation
- AVG
issuing_organization: European Parliament and Council of the European Union
standard_version: Regulation (EU) 2016/679
standard_date: 2016-04-27
constrains:
- '[[Event Sourcing]]'
- '[[Bitemporal Data Model]]'
- '[[System-Versioned History Table]]'
- '[[Slowly Changing Dimension Type 2]]'
- '[[Data Lake]]'
---

# GDPR

## Scope

Processing of personal data in the EU/EEA and of EU data subjects; applicable since 25 May 2018.

## Requirements

Architecture-relevant principles (paraphrased): lawfulness, purpose limitation, data minimisation, accuracy, storage limitation, integrity and confidentiality, accountability; data subject rights (access, rectification, erasure, portability); data protection by design and by default.

Provisions that shape a design (paraphrased):

- **Article 4(5), pseudonymisation:** data that can be linked to a person only with additional information that is kept separately and protected. Recital 26: such data is still personal data; anonymous information falls outside the regulation.
- **Article 17, erasure:** a person can ask for deletion of their data in the cases listed there. There are exceptions, for example when a law requires processing.
- **Article 25, by design and by default:** build protection into the design, and by default process only the data needed for each purpose. This covers the amount, the period of storage and who can reach it.

## Applicability

Any data architecture processing personal data; strongly affects history, retention, immutable logs and copies.

## Related Architecture Concepts

[[Data Lifecycle]], [[Temporal Data Management]], [[Event Sourcing]], [[Pseudonymisation]], [[Anonymisation]], [[Crypto-Shredding]]. [[Select Personal Data Protection Technique]] helps to choose.

## Related Controls

[[Security Classification Control]].

## Verification Notes

Only the articles named above were checked. Legal interpretation belongs to the [[Privacy Specialist]] and legal counsel, not to this knowledge base.
