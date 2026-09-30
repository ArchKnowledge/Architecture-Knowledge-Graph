---
id: DA-CON-0007
type: concept
title: Information Model
domain: Data Modeling
layer:
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
maturity: 2
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
definition: A paradigm-independent model that represents governed meaning as information structures — classes, attributes, relationships, cardinalities and information-level constraints including history requirements.
specializes:
- '[[Data Model]]'
---

# Information Model

## Definition

An Information Model represents governed meaning as information structures — classes, attributes, relationships, cardinalities and information-level constraints (including history requirements) — independent of any data paradigm or technology.

## Explanation

The information model answers: *how is the meaning defined in the [[Semantic Model]] represented in an information model?* It is typically expressed in UML class diagrams or an equivalent notation. It is the layer at which information-level [[Temporal Data Management|history requirements]] (valid time, transaction time) are stated, before a technical mechanism is chosen.

## Distinctions

- Versus [[Semantic Model]]: the semantic model defines meaning (e.g. "a Customer is a Party with an active Agreement"); the information model represents it ("Customer: attribute `customerSince` 1..1").
- Versus [[Logical Data Model]]: the information model is paradigm-independent; the logical model commits to relational, dimensional, graph or document structures.
- Some frameworks use "information model" and "logical data model" as synonyms. This knowledge base does not — flagged as interpretation.

## Examples

- A UML class model of Party, Role, Agreement with multiplicities and a note "Agreement must be reconstructable as known at any past date".

## Open Questions

- Needs validation whether the separation from the logical data model is useful for all target audiences.
