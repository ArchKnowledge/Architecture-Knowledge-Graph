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
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
- Regulation (EU) 2016/679, Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj
- "Court of Justice of the EU, EDPS v SRB, case C-413/23 P, 4 September 2025, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62023CJ0413"
evidence:
  - {type: source-check, ref: "Regulation (EU) 2016/679, articles 4(5), 17 and 25, recital 26", date: 2026-12-23, note: "Grade A. Supports the article references in this object. Read in the text of the EU Publications Office (CELEX 32016R0679). Checked by an AI assistant."}
  - {type: source-check, ref: "EDPS v SRB, paragraphs 52, 76, 77, 86, 111 and 112", date: 2026-12-30, note: "Grade A for the rules for EU institutions; the Court calls their definition of personal data essentially identical to that of the GDPR. Supports: pseudonymised data stays personal data for whoever can link it to a person, need not be so for a recipient who cannot, and the duty to inform is judged from the side of the sender when the data is collected. Checked by an AI assistant."}
  - {type: source-check, ref: "Regulation (EU) 2016/679, articles 13(1)(e) and 14(1)(e)", date: 2026-12-30, note: "Grade A. Supports: people are told the recipients of their data, or the categories of recipients. Read in the text of the EU Publications Office. Checked by an AI assistant."}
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

- **Article 4(5), pseudonymisation:** data that can be linked to a person only with additional information that is kept separately and protected. Recital 26: such data still counts as information on a person who can be identified; anonymous information falls outside the regulation. The Court of Justice made this more precise in 2025: it stays personal data for whoever can link it to a person, but it need not be personal data for a recipient who cannot.
- **Articles 13 and 14, information:** people must be told who receives their data, or which kinds of recipients. According to the same judgment this is judged from the side of the sender, also when the recipient cannot recognise anybody.
- **Article 17, erasure:** a person can ask for deletion of their data in the cases listed there. There are exceptions, for example when a law requires processing.
- **Article 25, by design and by default:** build protection into the design, and by default process only the data needed for each purpose. This covers the amount, the period of storage and who can reach it.

## Applicability

Any data architecture processing personal data; strongly affects history, retention, immutable logs and copies.

## Related Architecture Concepts

[[Data Lifecycle]], [[Temporal Data Management]], [[Event Sourcing]], [[Pseudonymisation]], [[Anonymisation]], [[Crypto-Shredding]]. [[Select Personal Data Protection Technique]] helps to choose.

## Related Controls

[[Security Classification Control]].

## Verification Notes

Only the articles and the judgment named above were checked. The judgment is about the similar rules for EU institutions. Legal interpretation belongs to the [[Privacy Specialist]] and legal counsel, not to this knowledge base.
