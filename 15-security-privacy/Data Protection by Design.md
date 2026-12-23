---
id: DA-CON-0031
type: concept
title: Data Protection by Design
domain: Data Security & Privacy
layer:
- cross-layer
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources:
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
evidence:
  - {type: source-check, ref: "GDPR, article 25", date: 2026-12-23, note: "Grade A for the duty in the EU: measures such as pseudonymisation in the design, and by default only the personal data needed for each purpose. Read in the text of the EU Publications Office. Checked by an AI assistant."}
aliases:
- Privacy by Design
part-of:
- '[[Data Governance]]'
constrained-by:
- '[[GDPR]]'
definition: Building the protection of personal data into a system from the start, so that by default only the data needed for each purpose is used.
maturity: 1
---

# Data Protection by Design

## Definition

Data Protection by Design is building the protection of personal data into a system from the start, so that by default only the data needed for each purpose is used.

## Explanation

Article 25 of the [[GDPR]] asks for this when the design is made and while the system runs. "By default" covers four things: how much data is collected, what is done with it, how long it is kept, and who can reach it.

For architecture this means asking early whether a purpose needs to know who people are, and how data will be deleted. [[Select Personal Data Protection Technique]] helps with both questions.

## Distinctions

- Data protection by design vs **security**: security keeps data away from people who may not see it. Data protection by design also asks whether you need the data at all.

## Examples

- A report on care use gets totals per district, so personal data never reaches the reporting platform.
