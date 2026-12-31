---
id: DA-CON-0005
type: concept
title: Data Model
domain: Data Modeling
layer:
- conceptual
- information
- logical
- physical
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
updated: 2026-12-31
sources:
  - "NIST, FIPS 184, Integration Definition for Information Modeling (IDEF1X), 1993, https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub184.pdf"
evidence:
  - {type: source-check, ref: "FIPS 184, definitions 2.17 and 2.59", date: 2026-12-26, note: "Grade B. Supports: a representation of the data an organisation needs, with entities, attributes and relationships; and separate conceptual, external and internal descriptions of data. Its definition does not name constraints, and covers the conceptual view only. The standard was withdrawn in 2008 (73 FR 51276). Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
definition: A structured representation of data — its entities, attributes, relationships and constraints — at a stated level of abstraction and for a stated purpose.
part-of:
- '[[Data Architecture]]'
validated-by:
- '[[Model Validation Control]]'
---

# Data Model

## Definition

A Data Model is a structured representation of data — its entities, attributes, relationships and constraints — at a stated level of abstraction and for a stated purpose.

## Explanation

"Data model" is an umbrella term. A model is only meaningful when its **level** is explicit. This knowledge base distinguishes four model levels, each belonging to an [[Architecture Layer]]:

| Model | Layer | Answers |
|---|---|---|
| [[Conceptual Data Model]] | Conceptual | Which things matter and how they relate? |
| [[Information Model]] | Information | How is meaning represented, paradigm-independent? |
| [[Logical Data Model]] | Logical | How is it structured in a paradigm (relational, dimensional, graph)? |
| [[Physical Data Model]] | Physical | How is it realized in a specific store? |

How to make one is a separate choice: [[Select Data Modeling Method]]. For a new project, begin with a [[Small Start with a Data Model]].

Meaning itself is defined in the [[Semantic Model]], not in the data model ([[Meaning Before Representation]]).

## Distinctions

- A data model is not a database schema; a schema is one realization of a physical model.
- A data model is not a [[Semantic Model]]: data models represent meaning, semantic models define it.

## Examples

- An ER diagram of Party, Agreement and Product (conceptual); see [[Entity-Relationship Modeling]].
- A star schema with a Sales fact and Customer dimension (logical, dimensional paradigm).

## Open Questions

- FIPS 184 uses "data model" for the conceptual view only. Here it is the name for all four levels.
