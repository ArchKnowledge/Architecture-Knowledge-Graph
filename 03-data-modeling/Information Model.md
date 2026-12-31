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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Pras & Schoenwaelder, On the Difference between Information Models and Data Models, RFC 3444, IETF, 2003, https://www.rfc-editor.org/rfc/rfc3444"
evidence:
  - {type: source-check, ref: "RFC 3444, sections 2 and 3", date: 2026-12-23, note: "Grade B. Supports: a model independent of implementation, with relationships between objects, often drawn as UML class diagrams, and separate from data models. Written for network management. Not covered: a separate semantic model above it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: A paradigm-independent model that represents meaning as information structures — classes, attributes, relationships, cardinalities and information-level constraints including history requirements.
specializes:
- '[[Data Model]]'
---

# Information Model

## Definition

An Information Model represents meaning as information structures — classes, attributes, relationships, cardinalities and information-level constraints (including history requirements) — independent of any data paradigm or technology.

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
