---
id: DA-CON-0032
type: concept
title: Data Product
domain: Data Governance
layer:
- business
- information
status: proposed
quality: draft
confidence: medium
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
  - "Dehghani, Data Mesh Principles and Logical Architecture, 2020, https://martinfowler.com/articles/data-mesh-principles.html"
  - "Goedegebuure et al., Data Mesh: A Systematic Gray Literature Review, 2024 version, https://arxiv.org/abs/2304.01062"
evidence:
  - {type: source-check, ref: "Dehghani 2020", date: 2026-12-23, note: "Grade C, by the author of the data mesh idea. Supports: data, code and infrastructure treated as one unit, with a product owner who knows the users. Checked by an AI assistant."}
  - {type: source-check, ref: "Goedegebuure et al. 2024, applicability", date: 2026-12-23, note: "Grade B, a review of articles from practice. Supports: the same three parts, repeated across the articles. Checked by an AI assistant."}
aliases:
- Data as a Product
definition: A set of data that a team offers to others and keeps working for them, with an owner, a description, agreed quality and everything needed to deliver it.
maturity: 1
depends-on:
- '[[Data Ownership]]'
---

# Data Product

## Definition

A Data Product is a set of data that a team offers to others and keeps working for them, with an owner, a description, agreed quality and everything needed to deliver it.

## Explanation

The word "product" says that someone looks after it for its users. The owner knows who uses the data and why, and answers for its quality. The unit includes the data, its description, the code that makes it and the systems it runs on.

[[Data Ownership]] says who is accountable. A [[Data Contract]] records what users can count on. A data product is the thing that is owned and delivered.

## Distinctions

- A data product ≠ a table that happens to be shared. Without an owner and agreements it is only a copy.
- A data product ≠ a [[Data Contract]]: the contract is the agreement about it.
- Data products do not require data mesh. A central team can offer them too.

## Examples

- The claims team offers "Closed claims per month". It is described in the catalog, refreshed every morning, and has an owner who answers questions.
