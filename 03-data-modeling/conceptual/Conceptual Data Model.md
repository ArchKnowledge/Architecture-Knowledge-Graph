---
id: DA-CON-0006
type: concept
title: Conceptual Data Model
domain: Data Modeling
layer:
- conceptual
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "NIST, FIPS 184, Integration Definition for Information Modeling (IDEF1X), 1993, https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub184.pdf"
evidence:
  - {type: source-check, ref: "FIPS 184, definition 2.59, section 3.10.1 and annex A2.2", date: 2026-12-26, note: "Grade B. Supports: a conceptual description of data does not depend on how data is stored or shown, and its first level has entities and relationships but no keys. Not covered: that it stays at a high level; there, the conceptual description can go down to all attributes and keys. The standard was withdrawn in 2008 (73 FR 51276). Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
definition: A data model that identifies the business things of interest and their high-level relationships, without attributes' technical detail and independent of any implementation.
specializes:
- '[[Data Model]]'
precedes:
- '[[Information Model]]'
---

# Conceptual Data Model

## Definition

A Conceptual Data Model identifies the business things of interest and their high-level relationships, without technical detail and independent of any implementation.

## Explanation

It fixes **scope** and **vocabulary**: which [[Business Concept|business concepts]] are in view and how they relate. It is the first data model to be agreed with business stakeholders and a key input to the [[Information Model]]. Every entity should trace to a governed concept ([[Concept-to-Model Traceability]]).

## Distinctions

- Versus [[Semantic Model]]: a conceptual model shows *which* concepts and relationships matter; the semantic model states *precisely what they mean* (definitions, identity criteria, specialization, equivalence). In many practices these are merged; this knowledge base keeps them separate (see [[Architecture Layer]]).
- Versus [[Logical Data Model]]: no keys, no normalization, no paradigm.

## Examples

- "A Customer holds one or more Agreements; an Agreement covers one or more Products."

## Open Questions

- FIPS 184 also calls a model with all attributes and keys conceptual, as long as it does not depend on storage. This object stops earlier and leaves keys to the [[Logical Data Model]].
