---
id: DA-CON-0011
type: concept
title: Business Concept
domain: Semantic Architecture
layer:
- business
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-09-29
updated: 2026-12-31
sources:
  - "W3C, SKOS Simple Knowledge Organization System Primer, 2009, https://www.w3.org/TR/skos-primer/"
  - "W3C, SKOS Reference, Recommendation of 18 August 2009, https://www.w3.org/TR/skos-reference/"
evidence:
  - {type: source-check, ref: "SKOS Primer, section 2.1", date: 2026-12-26, note: "Grade A for SKOS. Supports: a concept is a unit of thought that exists apart from the terms used to label it. Checked by an AI assistant."}
  - {type: source-check, ref: "SKOS Reference, sections on concepts and labels", date: 2026-12-26, note: "Grade A for SKOS. Supports: a concept can have one preferred term per language and other terms besides. Neither source is about business concepts in particular, or asks for a governed definition with an owner. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: A unit of business meaning — a thing, event, role or idea the organisation talks and decides about — identified by a preferred term and a governed definition.
aliases:
- Governed Concept
part-of:
- '[[Semantic Model]]'
owned-by:
- '[[Data Owner]]'
governed-by:
- '[[Terminology Governance]]'
represented-by:
- '[[Conceptual Data Model]]'
---

# Business Concept

## Definition

A Business Concept is a unit of business meaning — a thing, event, role or idea the organisation talks and decides about — identified by a preferred term and a governed definition.

## Explanation

Business concepts are the anchor of the chain *Business Meaning → Governed Concept → Semantic Model → Information Model → Logical → Physical*. A business concept becomes a **governed concept** once its definition has an owner, a status and approval (see [[Terminology Governance]] and [[Governance Lifecycle]]).

A well-formed concept has: preferred term, definition, identity criterion ("when are two X the same X?"), synonyms, forbidden terms, broader/narrower concepts and an owner. A [[Business Glossary]] is the place to write these down.

## Distinctions

- A concept is not a term: one concept can have several terms (synonyms), and one term can denote several concepts (homonyms). Governance manages the mapping.
- A concept is not an entity: an entity in a [[Data Model]] *represents* one or more concepts.

## Examples

- "Customer", "Policy", "Claim", "Registration" in an insurance or public-sector context.
