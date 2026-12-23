---
id: DA-CON-0030
type: concept
title: Data Access Control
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
  - "NIST, Computer Security Resource Center Glossary, Access Control (from CNSSI 4009), https://csrc.nist.gov/glossary/term/access_control"
evidence:
  - {type: source-check, ref: "NIST glossary, Access Control", date: 2026-12-23, note: "Grade B. Supports: granting or denying specific requests to obtain and use information. The source also covers access to buildings, which is left out here. Checked by an AI assistant."}
part-of:
- '[[Data Governance]]'
definition: The process of granting or denying requests to read, change or use data, based on agreed rules.
maturity: 1
---

# Data Access Control

## Definition

Data Access Control is the process of granting or denying requests to read, change or use data, based on agreed rules.

## Explanation

Three questions belong together: who is asking, what may they do, and which data is it about? The [[Data Owner]] decides on the rules, and the [[Security Architect]] on how they are enforced. The [[Security Classification Control]] tells how sensitive the data is.

[[Select Data Access Model]] helps to choose between rules by role and rules by attributes.

## Distinctions

- Access control vs **authentication**: authentication checks who someone is. Access control decides what this person may do.
- Access control vs [[Data Protection by Design]]: access control limits who sees data. Data protection by design also limits which data exists and for how long.

## Examples

- A claims handler may read claims, but may not change the bank account of a customer.
