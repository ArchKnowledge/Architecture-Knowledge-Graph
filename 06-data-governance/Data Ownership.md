---
id: DA-CON-0019
type: concept
title: Data Ownership
domain: Data Governance
layer:
- business
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "UK Government, Data ownership model, https://www.gov.uk/government/publications/data-ownership-in-government/data-ownership-model"
evidence:
  - {type: source-check, ref: "UK Government, Data ownership model, section 2 and data owners", date: 2026-12-23, note: "Grade B. Supports: ownership is about accountability and not about possession; an owner is a senior person accountable for meaning, content, quality and management of a group of data. Differs on the lifecycle: disposal is usually with a separate information asset owner. Checked by an AI assistant."}
definition: The assignment of accountability for a defined set of data — its meaning, quality, access and lifecycle — to a business role with the authority to make decisions about it.
part-of:
- '[[Data Governance]]'
constrained-by:
- '[[Data Has an Accountable Owner]]'
validated-by:
- '[[Ownership Control]]'
---

# Data Ownership

## Definition

Data Ownership is the assignment of accountability for a defined set of data — its meaning, quality, access and lifecycle — to a business role with the authority to make decisions about it.

## Explanation

Ownership is **accountability**, not possession or technical administration. The owning role ([[Data Owner]]) decides; [[Data Stewardship|stewardship]] executes day-to-day care; the [[Data Custodian]] operates the technical environment.

Ownership must be scoped: a data domain, a data set, a [[Business Concept|concept]] or a [[Data Product]]. Whether the owning team also does the work is a separate choice: [[Select Data Ownership Model]].

## Distinctions

- Ownership ≠ custody: IT operating a database does not own the data.
- Ownership ≠ authorship: the system or team creating data is not automatically its owner.

## Examples

- The head of Claims owns claims data, including approval of the definition of "Open Claim".
